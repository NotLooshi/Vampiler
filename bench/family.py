"""Local CPython/Windows benchmark harness; use trusted commands and a new log
in an access-restricted directory. stdout and stderr share that file, stdin is
NUL. argv uses subprocess.list2cmdline, not shell escaping. Launch and job
errors raise; exit is the root's unsigned Windows status, not its children's.

start_ns/end_ns are perf_counter_ns around process creation through observed
job drain. ms includes launch_ms (through resume), root_ms is cumulative to
observed root exit, drain_ms the remainder. Sampling, scheduler and polling
lag are included. No timeout: use finite commands. CPU (user + kernel), faults
(including soft), process count and IO include exited job members, not existing
helpers or the observer. IO counts operations and transfers, not physical disk.
job_peak_bytes is Windows PeakJobMemoryUsed (commit context), not RAM.

Other peak_*_bytes and *_mib_s are sequential family sums and trapezoids
between sweep midpoints with zero at launch and drain. ws counts shared pages
repeatedly; private_ws is non-shareable residency, private_commit need not be
resident. None means unavailable. Neither peaks nor integrals are bounds or
PSS. Short workers/spikes can vanish; partial sweeps omit missed_reads and
empty failed sweeps leave gaps. sampled_processes counts distinct members read.
No host-wide enumeration or attribution of activity outside this job.
"""

import _winapi as win
import ctypes as c
from ctypes.wintypes import BOOL, DWORD, HANDLE, LPCWSTR
import msvcrt
import os
import subprocess
from contextlib import ExitStack
from time import perf_counter_ns, sleep


SIZE = c.c_size_t
U64 = c.c_uint64
POLL_MS = 20
CREATE_SUSPENDED = 4
KILL_ON_JOB_CLOSE = 0x2000
BASIC_PID_LIST = 3
BASIC_AND_IO = 8
EXTENDED_LIMIT = 9
IO_FIELDS = ('read_ops', 'write_ops', 'other_ops', 'read_bytes', 'write_bytes', 'other_bytes')


class Accounting(c.Structure):
    _fields_ = [('user', U64), ('kernel', U64), ('period', U64 * 2),
                ('faults', DWORD), ('processes', DWORD), ('active', DWORD),
                ('terminated', DWORD), ('io', U64 * 6)]


class Limits(c.Structure):
    _fields_ = [('time', U64 * 2), ('flags', DWORD), ('working_set', SIZE * 2),
                ('active_limit', DWORD), ('affinity', SIZE), ('priority', DWORD),
                ('scheduling', DWORD), ('io', U64 * 6), ('memory_limits', SIZE * 2),
                ('process_peak', SIZE), ('job_peak', SIZE)]


class Memory(c.Structure):
    _fields_ = [('cb', DWORD), ('faults', DWORD), ('peak_ws', SIZE), ('ws', SIZE),
                ('quota', SIZE * 4), ('pagefile', SIZE * 2), ('private_commit', SIZE),
                ('private_ws', SIZE), ('shared_commit', U64)]


kernel = c.WinDLL('kernel32', use_last_error=True)


def _api(name, result, *args):
    fn = getattr(kernel, name)
    fn.restype, fn.argtypes = result, args
    return fn


_create = _api('CreateJobObjectW', HANDLE, c.c_void_p, LPCWSTR)
_set = _api('SetInformationJobObject', BOOL, HANDLE, DWORD, c.c_void_p, DWORD)
_query = _api('QueryInformationJobObject', BOOL, HANDLE, DWORD, c.c_void_p, DWORD, c.c_void_p)
_assign = _api('AssignProcessToJobObject', BOOL, HANDLE, HANDLE)
_resume = _api('ResumeThread', DWORD, HANDLE)
_open = _api('OpenProcess', HANDLE, DWORD, BOOL, DWORD)
_member = _api('IsProcessInJob', BOOL, HANDLE, HANDLE, c.POINTER(BOOL))
_memory = _api('K32GetProcessMemoryInfo', BOOL, HANDLE, c.POINTER(Memory), DWORD)


def _check(value):
    if not value:
        raise c.WinError(c.get_last_error())
    return value


def _launch(stack, job, argv, cwd, log, stderr_log=None):
    with ExitStack() as files:
        def inherit(path, mode):
            file = files.enter_context(open(path, mode))
            handle = msvcrt.get_osfhandle(file.fileno())
            os.set_handle_inheritable(handle, True)
            return handle

        stdin, output = inherit(os.devnull, 'rb'), inherit(log, 'xb')
        error = output if stderr_log is None else inherit(stderr_log, 'xb')
        info = subprocess.STARTUPINFO(dwFlags=subprocess.STARTF_USESTDHANDLES,
                                      hStdInput=stdin, hStdOutput=output, hStdError=error,
                                      lpAttributeList={'handle_list': list(dict.fromkeys([stdin, output, error]))})
        command = subprocess.list2cmdline(argv)
        start = perf_counter_ns()
        process, thread, _, _ = win.CreateProcess(None, command, None, None, True,
                                                  CREATE_SUSPENDED, None, cwd, info)
        stack.callback(win.CloseHandle, process)
        files.callback(win.CloseHandle, thread)
        if not _assign(job, process):
            error = c.WinError(c.get_last_error())
            win.TerminateProcess(process, 1)
            raise error
        if _resume(thread) == 0xFFFFFFFF:
            raise c.WinError(c.get_last_error())
        resumed = perf_counter_ns()
    return process, start, resumed


class _Sampler:
    def __init__(self, job, stack):
        self.job, self.stack = job, stack
        self.members = {}
        self.sampled = set()
        self.missed = 0
        self.buffer = c.create_string_buffer(8 + 16 * c.sizeof(SIZE))
        self.memory = Memory()
        self.memory.cb = c.sizeof(Memory)
        self.ex2 = True

    def pids(self):
        while not _query(self.job, BASIC_PID_LIST, self.buffer, len(self.buffer), None):
            if c.get_last_error() != 234:  # ERROR_MORE_DATA
                raise c.WinError(c.get_last_error())
            self.buffer = c.create_string_buffer(len(self.buffer) * 2)
        count = DWORD.from_buffer(self.buffer, 4).value
        return (SIZE * count).from_buffer(self.buffer, 8)

    def read(self, pid):
        # Keep validated handles until drain so a recycled PID cannot alias a member.
        if pid not in self.members:
            handle = _open(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                return False
            member = BOOL()
            if not _member(handle, self.job, c.byref(member)) or not member.value:
                win.CloseHandle(handle)
                return False
            self.stack.callback(win.CloseHandle, handle)
            self.members[pid] = handle
        handle = self.members[pid]
        mem = self.memory
        if not _memory(handle, c.byref(mem), mem.cb):
            if not self.ex2 or c.get_last_error() != 87:  # ERROR_INVALID_PARAMETER
                return False
            mem.cb = Memory.private_ws.offset
            if not _memory(handle, c.byref(mem), mem.cb):
                mem.cb = c.sizeof(Memory)
                return False
        self.ex2 = self.ex2 and mem.cb == c.sizeof(Memory)
        self.sampled.add(pid)
        return True

    def sweep(self, pids):
        ws = private_ws = commit = reads = 0
        for pid in pids:
            if not self.read(pid):
                self.missed += 1
                continue
            reads += 1
            ws += self.memory.ws
            private_ws += self.memory.private_ws
            commit += self.memory.private_commit
        if reads:
            return ws, private_ws, commit


def run(argv, cwd, log):
    """Run a single family; cwd and log are absolute path strings."""
    with ExitStack() as stack:
        job = _check(_create(None, None))
        stack.callback(win.CloseHandle, job)
        limits = Limits(flags=KILL_ON_JOB_CLOSE)
        _check(_set(job, EXTENDED_LIMIT, c.byref(limits), c.sizeof(limits)))
        totals = Accounting()
        sampler = _Sampler(job, stack)
        root, start, resumed = _launch(stack, job, argv, cwd, log)
        root_end = None
        samples = max_gap = max_sweep = 0
        previous = (0, 0, 0)
        peaks = [0, 0, 0]
        areas = [0, 0, 0]
        last = start
        while True:
            before = perf_counter_ns()
            pids = sampler.pids()
            if not pids and root_end is not None:
                _check(_query(job, BASIC_AND_IO, c.byref(totals), c.sizeof(totals), None))
                if not totals.active:
                    break
            values = sampler.sweep(pids)
            after = perf_counter_ns()
            max_sweep = max(max_sweep, after - before)
            if values:
                mid = (before + after) // 2
                gap = mid - last
                max_gap = max(max_gap, gap)
                for i, value in enumerate(values):
                    peaks[i] = max(peaks[i], value)
                    areas[i] += (previous[i] + value) * gap
                last, previous = mid, values
                samples += 1
            if root_end is None:
                if win.WaitForSingleObject(root, POLL_MS) == win.WAIT_OBJECT_0:
                    root_end = perf_counter_ns()
            else:
                sleep(POLL_MS / 1000)
        end = perf_counter_ns()
        _check(_query(job, EXTENDED_LIMIT, c.byref(limits), c.sizeof(limits), None))
        result = dict(exit=win.GetExitCodeProcess(root), start_ns=start, end_ns=end,
                      ms=(end - start) / 1e6, launch_ms=(resumed - start) / 1e6,
                      root_ms=(root_end - start) / 1e6, drain_ms=(end - root_end) / 1e6,
                      cpu_ms=(totals.user + totals.kernel) / 1e4,
                      user_ms=totals.user / 1e4, kernel_ms=totals.kernel / 1e4,
                      processes=totals.processes, faults=totals.faults,
                      job_peak_bytes=limits.job_peak, sampled_processes=len(sampler.sampled),
                      samples=samples, missed_reads=sampler.missed,
                      max_gap_ms=max(max_gap, end - last) / 1e6, max_sweep_ms=max_sweep / 1e6)
        result.update(zip(IO_FIELDS, totals.io))
        for i, field in enumerate(('ws', 'private_ws', 'private_commit')):
            known = samples and (field != 'private_ws' or sampler.ex2)
            result[f'peak_{field}_bytes'] = peaks[i] if known else None
            area = areas[i] + previous[i] * (end - last)
            result[f'{field}_mib_s'] = area / (2e9 * 1024**2) if known else None
        return result

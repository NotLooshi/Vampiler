'use strict';

// Run from the pinned date-fns tree. The driver holds the filesystem stable
// for each request; only the agreed predicate edit or rename occurs between them.
const { performance, PerformanceObserver } = require('node:perf_hooks');
const { createHash } = require('node:crypto');
const { createInterface } = require('node:readline');
const path = require('node:path');
const v8 = require('node:v8');
const root = process.cwd();
const ts = require(path.join(root, 'node_modules/typescript/lib/typescript.js'));
const mode = process.argv[2];
const target = 'src/isWeekend/index.ts';
const consumer = 'src/addBusinessDays/index.ts';
const test = 'src/addBusinessDays/test.ts';
const absolute = file => path.resolve(root, file);
const predicatePath = absolute(target).split(path.sep).join('/');
const relative = file => path.relative(root, file).split(path.sep).join('/');
const hash = text => createHash('sha256').update(text).digest('hex');
const cpu = start => {
  const { user, system } = process.cpuUsage(start);
  return user + system;
};

// Compiler-host calls, not kernel I/O. Bytes are decoded text re-encoded as
// UTF-8. TS's ResolveModule marks count batches, not individual specifiers.
// Stable callbacks matter: the language service can retain host methods.
// Requests in a single process never overlap.
const sys = { ...ts.sys };
let counters;
const probes = ['fileExists', 'directoryExists', 'readDirectory', 'realpath', 'getDirectories'];
for (const name of probes) {
  sys[name] = (...args) => {
    const start = performance.now();
    const result = ts.sys[name](...args);
    counters.hostMs[name] += performance.now() - start;
    counters[name]++;
    if (result === false) counters.misses[name]++;
    return result;
  };
}
sys.readFile = (...args) => {
  const start = performance.now();
  const text = ts.sys.readFile(...args);
  counters.hostMs.readFile += performance.now() - start;
  counters.reads++;
  if (text === undefined) counters.readMisses++;
  else counters.readBytes += Buffer.byteLength(text);
  return text;
};

// One-based UTF-16 line and column, exclusive end; include literal quotes.
function span(file, node) {
  const point = pos => {
    const { line, character } = file.getLineAndCharacterOfPosition(pos);
    return [line + 1, character + 1];
  };
  return { start: point(node.getStart(file)), end: point(node.end) };
}

function edge(file, statement, resolved) {
  const literal = statement.moduleSpecifier;
  if (!resolved) return undefined;
  return {
    file: relative(file.fileName), specifier: literal.text,
    target: relative(resolved.resolvedFileName),
    kind: ts.isImportDeclaration(statement) ? 'import' : 're-export',
    span: span(file, literal),
  };
}

// Scope: top-level static imports and re-exports in the config's root files.
function importers(program, metrics) {
  const matches = [];
  metrics.specifiers = 0;
  const predicate = program.getSourceFile(predicatePath);
  for (const name of program.getRootFileNames()) {
    const file = program.getSourceFile(name);
    for (const statement of file.statements) {
      if (!(ts.isImportDeclaration(statement) || ts.isExportDeclaration(statement))) continue;
      const literal = statement.moduleSpecifier;
      if (!literal) continue;
      metrics.specifiers++;
      const resolution = program.getResolvedModuleFromModuleSpecifier(literal, file)?.resolvedModule;
      if (predicate && resolution && program.getSourceFile(resolution.resolvedFileName) === predicate) {
        matches.push(edge(file, statement, resolution));
      }
    }
  }
  return matches;
}

function namedEdge(program, file, name) {
  const statement = file.statements.find(node => {
    if (!ts.isImportDeclaration(node) || node.importClause?.isTypeOnly) return false;
    const bindings = node.importClause?.namedBindings;
    return bindings && ts.isNamedImports(bindings) && bindings.elements.some(item =>
      !item.isTypeOnly && !item.propertyName && item.name.text === name);
  });
  return statement && edge(file, statement,
    program.getResolvedModuleFromModuleSpecifier(statement.moduleSpecifier, file)?.resolvedModule);
}

function literalDate(node) {
  if (!node || !ts.isNewExpression(node) || node.expression.getText() !== 'Date' ||
      node.arguments?.length !== 3 || !node.arguments.every(ts.isNumericLiteral)) return;
  return new Date(...node.arguments.map(arg => Number(arg.text)));
}

// Find a direct Friday + 1 assertion rather than pinning the case name,
// location, or expected date. No Vitest execution or failure claim here.
function fridayAssertion(file) {
  function visit(node) {
    if (ts.isCallExpression(node) && node.expression.getText(file) === 'it' &&
        ts.isStringLiteral(node.arguments[0]) && ts.isArrowFunction(node.arguments[1])) {
      const body = node.arguments[1].body;
      if (!ts.isBlock(body)) return;
      for (const statement of body.statements) {
        if (!ts.isExpressionStatement(statement)) continue;
        const call = statement.expression;
        if (!ts.isCallExpression(call) || !ts.isPropertyAccessExpression(call.expression) ||
            call.expression.name.text !== 'toEqual') continue;
        const expect = call.expression.expression;
        if (!ts.isCallExpression(expect) || expect.expression.getText(file) !== 'expect') continue;
        const input = expect.arguments[0];
        if (!input || !ts.isCallExpression(input) || input.expression.getText(file) !== 'addBusinessDays' ||
            input.arguments.length !== 2 || input.arguments[1].getText(file) !== '1') continue;
        const start = literalDate(input.arguments[0]);
        const expected = literalDate(call.arguments[0]);
        if (start?.getDay() === 5 && expected) {
          return { name: node.arguments[0].text, assertion: span(file, call), start, expected };
        }
      }
    }
    return ts.forEachChild(node, visit);
  }
  return visit(file);
}

const dateLabel = date => [date.getFullYear(), date.getMonth() + 1, date.getDate()]
  .map(value => String(value).padStart(2, '0')).join('-');

function candidate(program) {
  const source = program.getSourceFile(absolute(test));
  const first = namedEdge(program, source, 'addBusinessDays');
  if (first?.target !== consumer) return { status: 'unresolved' };
  const implementation = program.getSourceFile(absolute(first.target));
  const second = namedEdge(program, implementation, 'isWeekend');
  if (second?.target !== target) return { status: 'unresolved' };
  const predicate = program.getSourceFile(absolute(second.target));
  const body = (file, name) => file.statements.find(node =>
    ts.isFunctionDeclaration(node) && node.name?.text === name)?.body;
  const weekend = body(predicate, 'isWeekend');
  const result = weekend?.statements.find(ts.isReturnStatement);
  const loop = body(implementation, 'addBusinessDays')?.statements.find(ts.isWhileStatement);
  const witness = fridayAssertion(source);
  // This is a static prediction for the pinned loop and the two supported
  // predicate bodies only. Refuse to extrapolate to other shapes.
  const condition = result?.expression?.getText(predicate);
  if (!witness || !['day === 6', 'day === 0 || day === 6'].includes(condition) ||
      weekend.statements[0].getText(predicate) !== 'const day = toDate(date, options?.in).getDay();' ||
      loop?.getText(implementation).replace(/\s+/g, '') !==
        'while(restDays>0){_date.setDate(_date.getDate()+sign);if(!isWeekend(_date,options))restDays-=1;}') {
    return { status: 'unsupported' };
  }
  const skipsSunday = condition.includes('day === 0');
  const predicted = new Date(witness.start);
  predicted.setDate(predicted.getDate() + (skipsSunday ? 3 : 2));
  return {
    status: 'candidate', test, case: witness.name, assertion: witness.assertion,
    chain: [first, second], loop: span(implementation, loop), predicate: span(predicate, result),
    condition, start: dateLabel(witness.start), expected: dateLabel(witness.expected),
    predicted: dateLabel(predicted), prediction: +predicted === +witness.expected ? 'match' : 'mismatch',
    reason: 'Friday + 1 leaves one business day. The loop advances before counting a non-weekend. ' +
      (skipsSunday ? 'It skips Saturday and Sunday and counts Monday.' :
        'It skips Saturday but counts Sunday instead of waiting for Monday.'),
    sourceSha256: { [test]: hash(source.text), [consumer]: hash(implementation.text) },
  };
}

// Positive witness only, not an inventory. Pinned NodeNext ESM imports;
// deliberately no program, type checking, directory scan or retained result.
function narrow(options) {
  const files = new Map();
  return candidate({
    getSourceFile(name) {
      name = absolute(name);
      if (!files.has(name)) {
        const text = sys.readFile(name);
        if (text === undefined) throw Error('Missing witness');
        const file = ts.createSourceFile(name, text, options.target, true);
        if (file.parseDiagnostics.length ||
            ts.getImpliedNodeFormatForFile(name, undefined, sys, options) !== ts.ModuleKind.ESNext) {
          throw Error('Unsupported witness');
        }
        files.set(name, file);
      }
      return files.get(name);
    },
    getResolvedModuleFromModuleSpecifier(literal, file) {
      return ts.resolveModuleName(literal.text, file.fileName, options, sys, undefined, undefined, ts.ModuleKind.ESNext);
    },
  });
}

// Editor simulation: retain a real language service, not a watch process.
// Only the predicate can change between lines. Reopen on membership changes
// so a formerly missing resolution cannot survive the rename/restore pair.
let editor;
function diagnostics(config, text, version, snapshots) {
  const present = text !== undefined;
  if (!editor || editor.present !== present) {
    editor?.service.dispose();
    const host = {
      ...sys, useCaseSensitiveFileNames: () => ts.sys.useCaseSensitiveFileNames,
      getCompilationSettings: () => config.options,
      getScriptFileNames: () => config.fileNames,
      getDefaultLibFileName: ts.getDefaultLibFilePath,
      getScriptVersion: name => name === predicatePath ? editor.version : '0',
      ...(snapshots && { getProjectVersion: () => editor.version }),
      getScriptSnapshot(name) {
        if (snapshots?.has(name)) return snapshots.get(name);
        const contents = name === predicatePath ? editor.text : sys.readFile(name);
        if (contents === undefined) return;
        const snapshot = ts.ScriptSnapshot.fromString(contents);
        if (name !== predicatePath) snapshots?.set(name, snapshot);
        return snapshot;
      },
    };
    editor = { present, service: ts.createLanguageService(host) };
  }
  editor.text = text;
  editor.version = version ?? 'missing';
  const files = present ? [target, consumer, test] : [consumer, test];
  const codes = files.flatMap(file => {
    const name = absolute(file);
    return [...editor.service.getSyntacticDiagnostics(name), ...editor.service.getSemanticDiagnostics(name)]
      .map(d => ({ file, code: d.code, start: d.start }));
  });
  return { files, codes };
}

// Only for the exclusive, fixed-input replay. No general watcher guarantee.
let project;
const snapshots = new Map();
async function request(action) {
  const start = performance.now();
  const cpuStart = process.cpuUsage();
  const allocated = v8.getHeapStatistics().total_allocated_bytes;
  const metrics = { memoryBefore: process.memoryUsage(), reads: 0, readMisses: 0, readBytes: 0,
    phases: {}, gc: { count: 0, ms: 0 } };
  const observer = new PerformanceObserver(list => {
    for (const event of list.getEntries()) {
      metrics.gc.count++;
      metrics.gc.ms += event.duration;
    }
  });
  observer.observe({ entryTypes: ['gc'] });
  ts.performance.enable();
  function phase(name, work) {
    const then = performance.now();
    const before = process.cpuUsage();
    const value = work();
    metrics.phases[name] = { elapsedMs: performance.now() - then, cpuUs: cpu(before) };
    return value;
  }
  counters = metrics;
  metrics.hostMs = { readFile: 0 };
  metrics.misses = { fileExists: 0, directoryExists: 0 };
  for (const key of probes) metrics[key] = metrics.hostMs[key] = 0;
  const trial = mode === 'trial';
  if (trial && ['fresh', 'gap'].includes(action)) {
    phase('invalidate', () => {
      editor?.service.dispose();
      editor = project = undefined;
      snapshots.clear();
    });
  }
  const configFile = absolute('tsconfig.json');
  const configText = project?.configText ?? sys.readFile(configFile);
  const config = (action !== 'walk' && project?.config) || phase('config', () => {
    const parsed = ts.parseConfigFileTextToJson(configFile, configText);
    if (parsed.error) throw Error('Invalid project config');
    return ts.parseJsonConfigFileContent(parsed.config, sys, root, undefined, configFile);
  });
  if (ts.version !== '5.4.5' || config.errors.length || config.options.moduleResolution !== ts.ModuleResolutionKind.NodeNext) {
    throw Error('Unexpected project');
  }
  metrics.roots = config.fileNames.length;
  const answer = { typescript: ts.version, snapshot: { target, configSha256: hash(configText) } };
  if (action === 'narrow') {
    answer.snapshot.sha256 = hash(sys.readFile(predicatePath));
    answer.B = phase('B', () => narrow(config.options));
  } else if (trial) {
    if (project && action === 'walk' && JSON.stringify(config.fileNames) !== JSON.stringify(project.config.fileNames)) {
      throw Error('Membership changed');
    }
    project = { configText, config };
    const text = phase('proof', () => {
      const contents = sys.readFile(predicatePath);
      answer.snapshot.sha256 = contents === undefined ? null : hash(contents);
      return contents;
    });
    if (action === 'compare') phase('compare', () => {
      for (const [name, snapshot] of snapshots) {
        if (sys.readFile(name) !== snapshot.getText(0, snapshot.getLength())) throw Error('Changed source');
      }
    });
    answer.diagnostics = phase('diagnostics', () => diagnostics(config, text, answer.snapshot.sha256, snapshots));
    const program = phase('acquire', () => editor.service.getProgram());
    metrics.sources = program.getSourceFiles().length;
    metrics.retainedSnapshots = snapshots.size;
    answer.B = phase('B', () => candidate(program));
    answer.A = phase('A', () => importers(program, metrics));
  } else if (mode === 'editor') {
    const text = sys.readFile(predicatePath);
    answer.snapshot.sha256 = text === undefined ? null : hash(text);
    answer.diagnostics = phase('diagnostics', () => diagnostics(config, text, answer.snapshot.sha256));
  } else {
    const host = ts.createCompilerHost(config.options, true);
    for (const key of ['readFile', ...probes]) host[key] = sys[key];
    const program = phase('program', () => ts.createProgram(config.fileNames, config.options, host));
    metrics.sources = program.getSourceFiles().length;
    const text = program.getSourceFile(predicatePath)?.text;
    answer.snapshot.sha256 = text === undefined ? null : hash(text);
    if (mode.includes('A')) answer.A = phase('A', () => importers(program, metrics));
    if (mode.includes('B')) answer.B = phase('B', () => candidate(program));
  }
  metrics.parses = ts.performance.getCount('beforeParse');
  metrics.resolutions = ts.performance.getCount('beforeResolveModule');
  metrics.compilerMs = {};
  ts.performance.forEachMeasure((name, ms) => { metrics.compilerMs[name] = ms; });
  ts.performance.disable();
  const payload = JSON.stringify(answer);
  metrics.answerBytes = Buffer.byteLength(payload);
  metrics.memoryAfter = process.memoryUsage();
  metrics.allocatedBytes = allocated === undefined ? null : v8.getHeapStatistics().total_allocated_bytes - allocated;
  metrics.elapsedMs = performance.now() - start;
  metrics.cpuUs = cpu(cpuStart);
  // GC notifications are asynchronous; do not force a collection.
  await new Promise(resolve => setImmediate(resolve));
  await new Promise(resolve => setImmediate(resolve));
  observer.disconnect();
  process.stdout.write(`{"answer":${payload},"metrics":${JSON.stringify(metrics)}}\n`);
}

async function main() {
  if (mode === 'trial') {
    const lines = createInterface({ input: process.stdin, crlfDelay: Infinity });
    for await (const action of lines) {
      if (!['reuse', 'fresh', 'gap', 'walk', 'compare', 'narrow'].includes(action)) throw Error('Invalid action');
      await request(action);
    }
    editor?.service.dispose();
    return;
  }
  if (!['A', 'B', 'AB', 'editor'].includes(mode)) throw Error('Invalid mode');
  await request();
  if (mode === 'editor') {
    const lines = createInterface({ input: process.stdin, crlfDelay: Infinity });
    for await (const _ of lines) await request();
    editor.service.dispose();
  }
}

main().catch(error => {
  process.stderr.write(`Consumer failed: ${error.name}\n`);
  process.exitCode = 1;
});

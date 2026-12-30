# Vampiler

Vampiler helps developers and agents answer questions about a changing JavaScript or TypeScript workspace. A useful finding and a completed check are different outcomes.

## Language

**Workspace snapshot**:
The identifiable state of a workspace relevant to a particular question, including uncommitted inputs and effective settings. Two worktrees at the same commit need not represent the same state.
_Avoid_: HEAD, current checkout

**Finding**:
A specific claim about a **workspace snapshot**, including its stated scope, evidence and limits. A reason to run one test and a complete test inventory are different findings.
_Avoid_: Cache hit, verdict

**Validity evidence**:
The observations, provenance and guarantees that justify a **finding** for the requested **workspace snapshot** and recipient. Evidence can be shared across findings without making their conclusions interchangeable.
_Avoid_: Freshness hint, unchanged timestamp

**Superseded**:
A newer target has replaced the **workspace snapshot** requested for interactive feedback. A finding for the earlier state can still be historically correct.
_Avoid_: Failed check, invalid input

**Actionable feedback**:
A finding tied to a **workspace snapshot** with enough evidence and stated limits to guide the next action. For example, one located import can justify inspecting a caller without establishing that every caller was found.
_Avoid_: Progress update, partial pass

**Explained downstream test candidate**:
A specific test of a consumer of the changed code, with evidence linking its assertion to the change in the same **workspace snapshot**. It gives a reason to run the test, not a **verified result**.
_Avoid_: Confirmed failure, complete test selection

**Canonical check**:
The project’s own check under its intended inputs, environment and permissions, including any required outputs and observable effects.
_Avoid_: Equivalent-looking command

**Verified result**:
An outcome established for the requested **workspace snapshot** against the full obligations of the **canonical check**. A failure can be verified; a list of likely affected tests is not a verified pass.
_Avoid_: Prediction, green hint

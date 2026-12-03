---
name: seed-synthesis
description: Turn a new product idea, legacy documents or code, or a mix of existing and proposed behavior into a reviewable, traceable Spec Kit seed and feature handoff. Use when asked to write, recover, reconcile, or review a Spec Kit seed, extract requirements from existing material, or prepare feature-sized inputs for Spec Kit. Also matches requests for 시드 문서 작성, 레거시 요구사항 발굴, or Spec Kit 인계. Start from approved inputs and keep unresolved decisions visible.
license: MIT
---

# Seed synthesis

Produce a draft that explains the problem, the intended behavior, and the evidence behind it. Keep one stable identifier for each source, observation, requirement, conflict, decision, question, and feature. Write in the user's language unless asked otherwise.

Use `SRC-001`, `OBS-001`, `REQ-001`, `CON-001`, `DEC-001`, `Q-001`, and `FEAT-001` for the first record of each kind. If supporting files are unavailable, state that limit and apply the core workflow below.

## 1. Scope the work and choose a route

Confirm the goal, authorized source set, and output destination from the request. If essential details are missing, ask one focused question and continue with whatever evidence is available. Default to a new `seeds/<project-slug>/` folder in the authorized workspace. Use inline labeled sections if the host cannot safely write files. Before updating an existing seed, read its current revision and preserve prior IDs and approval history.

- **Greenfield** starts with ideas or interviews. Record the brief and material answers as sources. Explore the actor, desired outcome, the usual path, and a concrete exception first. Omit `as-is.md` when there is no existing behavior to document.
- **Brownfield** starts from existing material. Inventory it, extract evidence of current behavior and historical intent, then interview the owner about differences and desired changes. Create `as-is.md` when there is current-state evidence.
- **Hybrid** uses both paths. For each affected capability, record the baseline and ask whether the future behavior should be retained, changed, retired, or added. Include transition and compatibility only where they affect outcomes.

Read [source handling](references/source-handling.md) before opening or processing source material. Read [elicitation and synthesis](references/elicitation.md) before extracting requirements or interviewing the user.

## 2. Build the evidence and resolve what matters

Inventory supplied and inaccessible sources in `sources.md`. Anchor evidence to the version and the smallest share-safe locator available. Extract one claim per record and label it as observed, reported, or inferred. Separate historical intent, AS-IS evidence, and TO-BE intent. Normalize actor, trigger, business rule, observable outcome, and acceptance conditions. Merge duplicates with all their references and preserve existing IDs on revision.

Record incompatible claims in `conflicts.md` with both sides, their locators, affected IDs, possible resolutions, decision owner, and impact. Code and tests can show or constrain behavior as of a stated version. Ask what should happen in the future when a change or policy choice is at issue.

Ask the highest-impact unresolved question first. Build on previous answers and evidence. For consequential branches, give concrete options and explain what each changes. Record deferrals with an owner when known, affected IDs, and a blocking assessment per feature. Keep unknown, inferred, deferred, and approved items distinct.

## 3. Synthesize and check

Follow the [output contract](references/output-contract.md). Model the domain using the actors, terms, entities, states, transitions, and invariants that matter to the requested behavior. Use stable identifiers and cross-references. Include measurable outcomes when available and leave unknown thresholds as questions. Check source coverage, scope, and traceability using `coverage.md`.

Start from the applicable templates:

- [Seed](templates/seed.md), [source inventory](templates/sources.md), [conflicts](templates/conflicts.md), [coverage](templates/coverage.md), and [feature map](templates/feature-map.md)
- [AS-IS](templates/as-is.md) when there is baseline evidence

Review each feature independently using the [readiness and handoff rules](references/speckit-handoff.md). Prepare a feature-sized handoff and list open questions with their blocking status. Show the user the draft revision, scope, significant choices, and eligible features, then request explicit approval for that revision and feature scope. Record approval only when the user confirms it. Keep draft text separate from approved handoffs and reopen affected approvals when substantive evidence, requirements, or decisions change.

## 4. Hand off

For each approved, eligible feature, return its paste-ready prompt for the installed Spec Kit integration. Include requirement and decision IDs, scope, observable acceptance conditions, and non-blocking questions. Invoke a Spec Kit step only when separately requested for that approved scope and available on the host. Keep application files, source materials, and Spec Kit configuration read-only throughout seed synthesis.

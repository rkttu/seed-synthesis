# Output contract

Use the provided Markdown templates. Keep related IDs visible so a reviewer can move from a feature to a requirement, from a requirement to evidence and decisions, and from a conflict or question to the affected features.

| Files | Purpose |
| --- | --- |
| `seed.md` | Revision, route, goal, scope, TO-BE requirements, acceptance conditions, domain model, constraints, approval state |
| `sources.md` | Source inventory with versions, access, coverage, and safe evidence locators |
| `as-is.md` | Relevant baseline observations, exceptions, and limits when baseline evidence exists |
| `conflicts.md` | Conflicts, decisions, and open or deferred questions |
| `coverage.md` | Forward and reverse traceability, inaccessible and unused material, and gaps |
| `feature-map.md` | Feature slices, dependencies, eligibility, approvals, and approved handoffs |

Use `SRC-001` for a source, `OBS-001` for a baseline observation, `REQ-001` for a future requirement, `CON-001` for a conflict, `DEC-001` for a decision, `Q-001` for a question, and `FEAT-001` for a feature. Use the next available ID in each series and preserve IDs across edits. Record merged or withdrawn IDs and their successors where applicable.

Cite evidence as `SRC-001 section 2.1`, `SRC-002 lines 52–61`, or `SRC-003 answer 2` using a share-safe locator and a version or date in the inventory. The section marker can be spelled out as “section” where preferred. Preserve the evidence classification in extracted observations and proposals. For requirements in draft, resolved, deferred, or withdrawn states, use a provenance reference, an explicit gap, or a decision reference with its own evidence trail. Include user answers in the inventory when they supply evidence.

Prefer a requirement that describes one observable outcome. Include trigger and acceptance conditions, including boundary and error behavior when they affect the feature. Track questions with owner or unknown, state, affected IDs, potential impact, and which features they block. Decisions record authorization, rationale, scope, revision, and evidence. User confirmation can supply a decision and approval in one reply if it explicitly covers both.

For inline hosts, use the same file names as section headings and the same identifiers. If exporting an existing seed, preserve share-safe locators and omit data the user has not authorized for export.

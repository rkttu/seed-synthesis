# Seed Synthesis

[한국어](README.ko.md)

Seed Synthesis is an [Agent Skill](https://agentskills.io/specification) that turns a product idea, legacy evidence, or both into a reviewable seed for [Spec Kit](https://github.github.com/spec-kit/). It traces candidate requirements to their sources, records disagreements and decisions, and prepares one prompt per approved feature.

## Install and try it

Clone this repository or download its source. Copy the entire `skills/seed-synthesis` directory into **your target project** at one of the locations below. Keep the final directory name `seed-synthesis`. If you already have a copy, review your local changes before replacing it.

| Tier | Platform | Project skill path or installation guide | Explicit invocation |
| --- | --- | --- | --- |
| 1 | Codex | [`.agents/skills/seed-synthesis`](docs/platforms/codex.md) | `$seed-synthesis` |
| 1 | Claude Code | [`.claude/skills/seed-synthesis`](docs/platforms/claude-code.md) | `/seed-synthesis` |
| 1 | GitHub Copilot | [`.github/skills/seed-synthesis`](docs/platforms/github-copilot.md) | `/seed-synthesis` in Copilot CLI |
| 2 | Microsoft 365 Copilot | [Experimental ZIP for Copilot Chat and Agent Builder](docs/platforms/microsoft-365-copilot.md) | Select the installed skill or test it in the agent |
| 2 | Microsoft Copilot Studio | [Experimental ZIP for the Microsoft Copilot harness](docs/platforms/copilot-studio.md) | Test in the agent preview |

Restart the agent session if it has already indexed skills. Then invoke the skill with a concrete starting point, for example:

> Use seed-synthesis to prepare a Spec Kit seed for a room booking pilot. Staff need to release unused rooms, and coordinators need to see released rooms quickly. Start with the question that most affects the pilot.

In Brownfield or Hybrid projects, specify the files the agent may inspect and use a sanitized copy for sensitive material. The default output is `seeds/<project-slug>/` or labeled Markdown sections on chat-only hosts. Spec Kit itself is optional until handoff.

## What you get

- **Greenfield** starts with a brief and focused interviews. **Brownfield** starts with a source inventory and current behavior. **Hybrid** accounts for existing behavior and planned changes together.
- The seed connects AS-IS evidence and TO-BE requirements to a glossary, rules, sources, conflicts, decisions, coverage, and remaining questions.
- The feature map shows which slices are blocked, reviewable, or ready. A feature becomes ready after its evidence and acceptance conditions pass review and the user approves its scope and revision. Unresolved questions stay visible.
- The handoff gives each ready feature a paste-ready Spec Kit Specify prompt. Application code and originals stay read-only during synthesis.

See the [worked Hybrid example](examples/hybrid-room-booking/README.md) and the [input handling guide](skills/seed-synthesis/references/source-handling.md).

## Verification

Run `python scripts/verify.py` with Python 3.10 or later for offline checks of the package, local links, evaluation fixtures, the example's traceability, and the Microsoft upload bundle. Follow the [evaluation guide](skills/seed-synthesis/evals/README.md) for agent behavior tests and see [validation status](docs/validation.md) for the checks actually run. The [contribution guide](CONTRIBUTING.md) describes fixture and source-handling expectations.

[MIT License](LICENSE). This community project is independently maintained.

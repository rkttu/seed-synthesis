# Seed Synthesis

[한국어](README.ko.md)

Seed Synthesis is an [Agent Skill](https://agentskills.io/specification) that turns a product idea, legacy evidence, or both into a reviewable seed for [Spec Kit](https://github.github.com/spec-kit/). It traces candidate requirements to their sources, records disagreements and decisions, and prepares one prompt per approved feature.

## Quick install

From the root of your target project, clone the source once into a sibling directory. If you already have a checkout, use its path instead.

```text
git clone --depth 1 https://github.com/rkttu/seed-synthesis.git ../seed-synthesis-source
```

| Agent | Project skill directory to copy into | In agent chat | Spec Kit integration |
| --- | --- | --- | --- |
| [Codex](docs/platforms/codex.md) | `.agents/skills` | `$seed-synthesis` | `codex` |
| [Claude Code](docs/platforms/claude-code.md) | `.claude/skills` | `/seed-synthesis` | `claude` |
| [GitHub Copilot](docs/platforms/github-copilot.md) | `.github/skills` | `Use the /seed-synthesis skill to …` | `copilot` |

Set the skill directory in the first line to the value for your agent. The examples below use Codex and copy the entire directory, including its templates and references.

**PowerShell**

```powershell
$skillDir = '.agents/skills'
if (Test-Path -LiteralPath "$skillDir/seed-synthesis") { throw 'Review the existing skill before replacing it.' }
New-Item -ItemType Directory -Force -Path $skillDir | Out-Null
Copy-Item -Recurse -LiteralPath '../seed-synthesis-source/skills/seed-synthesis' -Destination "$skillDir/seed-synthesis"
```

**Bash or Zsh**

```bash
skill_dir='.agents/skills'
if [ -e "$skill_dir/seed-synthesis" ]; then
  echo 'Review the existing skill before replacing it.'
else
  mkdir -p "$skill_dir" && cp -R ../seed-synthesis-source/skills/seed-synthesis "$skill_dir/seed-synthesis"
fi
```

Open the project in your agent. Restart an existing session if needed. In Claude Code, check `/skills`. In Copilot CLI, use `/skills reload` and `/skills list`. The [Microsoft 365 Copilot](docs/platforms/microsoft-365-copilot.md) and [Copilot Studio](docs/platforms/copilot-studio.md) ports use an experimental ZIP upload.

## Try it and hand off to Spec Kit

Invoke the skill in agent chat with a concrete starting point.

> Use seed-synthesis to prepare a Spec Kit seed for a room booking pilot. Staff need to release unused rooms, and coordinators need to see released rooms quickly. Start with the question that most affects the pilot.

In Brownfield or Hybrid projects, specify the files the agent may inspect and use a sanitized copy for sensitive material. The default output is `seeds/<project-slug>/` or labeled Markdown sections on chat-only hosts. Spec Kit itself is optional until handoff.

For handoff, [initialize Spec Kit with the matching integration](https://github.github.com/spec-kit/installation.html) or use an existing Spec Kit project. Review and approve the seed revision and one feature. Paste that feature's handoff prompt into `$speckit-specify` in Codex, or `/speckit-specify` in Claude Code and GitHub Copilot's default skills layout. A new Codex project can select the skills layout explicitly with `--integration-options=--skills`. Follow the [room-booking smoke test](docs/validation.md#room-booking-smoke-test) to reproduce this flow.

## What you get

- **Greenfield** starts with a brief and focused interviews. **Brownfield** starts with a source inventory and current behavior. **Hybrid** accounts for existing behavior and planned changes together.
- The seed connects AS-IS evidence and TO-BE requirements to a glossary, rules, sources, conflicts, decisions, coverage, and remaining questions.
- The feature map shows which slices are blocked, reviewable, or ready. A feature becomes ready after its evidence and acceptance conditions pass review and the user approves its scope and revision. Unresolved questions stay visible.
- The handoff gives each ready feature a paste-ready Spec Kit Specify prompt. Application code and originals stay read-only during synthesis.

See the [worked Hybrid example](examples/hybrid-room-booking/README.md) and the [input handling guide](skills/seed-synthesis/references/source-handling.md).

## Verification

Run `python scripts/verify.py` with Python 3.10 or later for offline checks of the package, local links, evaluation fixtures, the example's traceability, and the Microsoft upload bundle. Follow the [evaluation guide](skills/seed-synthesis/evals/README.md) for agent behavior tests and see [validation status](docs/validation.md) for the checks actually run. The [contribution guide](CONTRIBUTING.md) describes fixture and source-handling expectations.

[MIT License](LICENSE). This community project is independently maintained.

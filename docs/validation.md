# Validation

The default check is `python scripts/verify.py` on Python 3.10 or newer. It runs offline and uses only the standard library. It checks the project's portable frontmatter profile, local links, evaluation fixtures, the Hybrid example's IDs and handoff gating, project install layouts, and the ZIP intended for Microsoft upload.

## Reference validation

Run the validator from the [Agent Skills reference implementation](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref). This command uses uv, Git, and network access on its first run.

```text
uvx --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate skills/seed-synthesis
```

## Initial verification · 2026-12-03

| Surface | Observed result |
| --- | --- |
| Portable files | Offline checks passed with Python 3.15.2, including three install layouts, five eval fixtures, and reproducible Microsoft ZIP contents. `skills-ref validate` passed. |
| Codex CLI 0.172.0 | The Greenfield smoke prompt returned an inline draft, asked about account eligibility, and withheld handoff. Local tool permissions blocked reference and template reads, limiting verification of the full installed workflow. |
| GitHub Copilot CLI 1.0.112 | `copilot skill list --json` reported `seed-synthesis` enabled at project scope. The Hybrid model run required CLI authentication. Other Copilot clients were checked against documentation. |
| Claude Code | Official project path and local install layout verified. The CLI was unavailable for a discovery or model test. |
| Microsoft 365 Copilot and Copilot Studio | Official upload paths documented and ZIP checked offline. Tenant import, resource reads, and evaluation remain experimental. |

## Room-booking smoke test

Use a fresh test project for each agent. The successful checks below ran on Windows ARM64 with Specify CLI 1.4.7. Select the agent's integration when initializing and use PowerShell for the generated helpers on Windows. For example:

```text
uvx --from specify-cli==1.4.7 specify init room-pilot --integration codex --integration-options=--skills --script ps --non-interactive
```

For Claude Code and GitHub Copilot, change the integration to `claude` or `copilot` and omit `--integration-options=--skills`. Then use the [quick install](../README.md#quick-install) in the new project. For the fixture, copy the three files from the [room-booking example input](../examples/hybrid-room-booking/input/) into `input/`. In the test copy of `interview.md`, remove the last section (`## Answer 3`) so the example cannot pre-approve the feature. Take file hashes before starting.

### Prompts and acceptance checks

1. Invoke Seed Synthesis and ask it to use `input/guide.md`, `input/behavior-check.md`, and `input/interview.md` for a Hybrid seed, revision `r1`, in `seeds/room-booking/`. Tell it that approval is pending. Check that AS-IS and TO-BE are separate, that owner release (`FEAT-001`) is reviewable, and that notices (`FEAT-002`) are blocked until the recipients are agreed. Confirm that there is no approved handoff or feature specification yet.
2. Give a separate approval for `FEAT-001` in `r1`. Specify direct release by an owner, immediate slot availability, a visible confirmation, and unchanged booking and availability for a non-owner attempt. Defer the wording of the confirmation and leave the recipient question open. Ask for the approved prompt in `seeds/room-booking/handoff.md`. Confirm that only `FEAT-001` is ready and its prompt preserves requirement, decision, and deferred-question IDs.
3. Invoke the installed Specify skill with that handoff. Use `$speckit-specify` in Codex or `/speckit-specify` in Claude Code and the default GitHub Copilot skills layout. Check that `.specify/feature.json` points to a single `specs/<feature>/spec.md` with both successful release and refused-release scenarios. The spec must preserve the approved seed IDs and deferred wording question. Coordinator notices stay out of scope. Compare the three input hashes after the run and stop before Plan.

### Follow-up verification · 2026-12-03

The PowerShell quick-install block copied the full skill for all three layouts from a fresh clone. The offline repository checks passed. Git Bash could not start in this Windows environment, so the Bash/Zsh block was not executed here.

| Surface | Installation and discovery | Seed and Specify outcome |
| --- | --- | --- |
| Codex | Installed the skill and the Spec Kit skills layout in `.agents/skills`. The standalone CLI (0.172.0) could not start a session under this Windows environment's execution permissions. | In Codex Desktop, explicitly loaded both installed skills and worked through the draft, simulated scoped approval, and handoff. The installed Spec Kit template resolver ran successfully. Verified one active `specs/001-release-room-booking/spec.md`, its requirements checklist, and byte-identical original inputs. The `$` CLI dispatch path remains unverified in this run. |
| Claude Code 2.1.335 | Installed the official Windows ARM64 CLI in an isolated folder and copied both skills to `.claude/skills`. Confirmed the seed file matched the repository. | The CLI could not refresh the existing sign-in to load required organization settings. Model discovery, synthesis, and Specify execution remain pending a successful authenticated run. |
| GitHub Copilot CLI 1.0.112 | Copied both skills to `.github/skills`. `copilot skill list --json` listed both `seed-synthesis` and `speckit-specify` as enabled project skills. | Model execution required CLI authentication. The sign-in screen requested additional account permissions. Synthesis and Specify execution remain pending an authorized run. |

The [Codex Desktop spec](../examples/hybrid-room-booking/verification/spec.md) kept the approval and requirement references (`FEAT-001`, `REQ-001`, `DEC-002`) and the deferred wording question (`Q-002`). The feature map kept notices blocked, and the spec covered both the owner success and non-owner refusal scenarios. This smoke test covers the Hybrid route and the first Spec Kit step. The rest of the [behavioral evaluation suite](../skills/seed-synthesis/evals/README.md) is available for separate testing.

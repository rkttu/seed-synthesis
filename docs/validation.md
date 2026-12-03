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

Spec Kit invocation and the complete cross-platform [behavioral evaluation suite](../skills/seed-synthesis/evals/README.md) remain to be run. A package or discovery check does not measure model behavior.

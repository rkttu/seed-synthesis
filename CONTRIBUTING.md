# Contributing

Changes to the portable workflow go in `skills/seed-synthesis`. Keep vendor-specific paths, syntax, and claims in the platform guides. Keep the two README files in sync when changing install or support instructions.

1. Use synthetic inputs for issues, examples, and evals. Remove real identifiers, credentials, conversation history, and organization-specific material before posting to GitHub. Write original fixtures and instructions.
2. Run `python scripts/verify.py` from the repo root. Add an example or eval when a workflow change creates a new failure mode.
3. For behavior changes, run the relevant prompts in fresh agent sessions and score the graders. Record host, version, mode, and observed results. Compare input files before and after when a case checks non-modification.
4. For platform claims, link to the provider's official docs and describe what you tested. Specify the integration layout and distinguish static checks, discovery, model runs, and tenant validation.

Contributions are accepted under the repository's [MIT License](LICENSE).

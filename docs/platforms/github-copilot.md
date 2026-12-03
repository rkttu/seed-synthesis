# GitHub Copilot

**Tier 1** · Project skill layout, with the CLI as the reference smoke-test surface

1. Copy `skills/seed-synthesis` to `.github/skills/seed-synthesis` in the target repository. Copilot CLI also documents `~/.copilot/skills/seed-synthesis` for personal use.
2. Open Copilot CLI in the target repository. Run `copilot skill list` from the terminal or `/skills list` in a session. If the skill was added during the session, use `/skills reload`.
3. In chat, ask “Use the /seed-synthesis skill to ...” with a concrete request. Try the [Hybrid case](../../skills/seed-synthesis/evals/hybrid-partial-approval/prompt.md).
4. For agent mode in VS Code or Copilot cloud agent, follow the official guide for the surface and check that one installed copy is discoverable in the target repository. Cloud agent needs access to the copy in that repository.

Spec Kit's default `copilot` integration exposes `/speckit-specify` in skills mode. Follow the installed integration's instructions if your project uses an alternate layout.

- [GitHub Copilot agent skills and supported surfaces](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- [Copilot CLI skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- [Spec Kit Copilot integration](https://github.github.com/spec-kit/integrations/copilot.html)

# Claude Code

**Tier 1** · Claude Code with project skills

1. Copy `skills/seed-synthesis` to `.claude/skills/seed-synthesis` in the target project. The optional personal location is `~/.claude/skills/seed-synthesis`.
2. Start Claude Code in the project and complete its workspace trust flow where applicable. Check `/skills` for the skill, then type `/seed-synthesis` followed by your request.
3. Run the [Brownfield case](../../skills/seed-synthesis/evals/brownfield-conflict/prompt.md) and check that the conflicted feature remains blocked. Check the eval guide for how to provide the fixture.

For the current Spec Kit `claude` integration, the feature prompt goes into `/speckit-specify`. Some older projects may have installed a different command layout.

- [Claude Code skill guide](https://code.claude.com/docs/en/skills)
- [Spec Kit Claude Code integration](https://github.github.com/spec-kit/integrations/claude.html)

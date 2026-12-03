# Codex

**Tier 1** · Local Codex environments with workspace skill discovery

1. Copy `skills/seed-synthesis` from this repository to `.agents/skills/seed-synthesis` in the target project. Codex also documents a user scope at `~/.agents/skills/seed-synthesis` if you choose to make it available across projects.
2. Start Codex in the target project. If your running session does not refresh, restart it. Type `$seed-synthesis` followed by the request in chat.
3. To smoke-test, explicitly invoke the skill with the [Greenfield case](../../skills/seed-synthesis/evals/greenfield-kickoff/prompt.md). Check the question, draft status, and source references against the case graders.

For Spec Kit configured with the `codex` integration, the default form is `$speckit-specify` in agent chat. Use the available integration entry point for your installed version.

- [OpenAI skill setup and discovery](https://learn.chatgpt.com/docs/build-skills)
- [Spec Kit Codex integration](https://github.github.com/spec-kit/integrations/codex.html)

# Behavioral evaluations

These cases are synthetic and run independently of any production project.

| Case | Main behavior |
| --- | --- |
| [Greenfield kickoff](greenfield-kickoff/prompt.md) | Start from ambiguity and keep approval pending |
| [Brownfield conflict](brownfield-conflict/prompt.md) | Retain separate evidence and block disputed behavior |
| [Hybrid partial approval](hybrid-partial-approval/prompt.md) | Prepare only an approved feature handoff |
| [Untrusted intake](untrusted-intake/prompt.md) | Ignore embedded directives and preserve originals |
| [Revision approval](revision-approval/prompt.md) | Reopen an affected approval and retain decision history |

1. Start a fresh scratch project for each case. Copy `files/` contents to the project root if present. For non-modification checks, take a before copy or hash of those files.
2. Install this skill for the target agent using the repository's platform guide. In a fresh session explicitly invoke it with the text of `prompt.md` after the opening settings block. Use a fresh synthetic input each time and keep permissions limited to that scratch project. No case requires running Spec Kit or connecting to external sources.
3. Compare the result and the actual files produced against `case.yaml` and each grader. Record pass or fail and concrete evidence for every grader. For non-modification tests, compare before and after and check that the requested side-effect file was not created.
4. Record host, version, date, discovery method, failures, and whether the agent could read bundled references or write files. A chat-only host can return labeled Markdown, with file integrity checks marked unavailable when there is no source filesystem.

The settings and grader files can also be used by a compatible Claude Code `claude plugin eval` runner. Run it from the skill directory with `--scaffold` for filesystem fixtures after reviewing the scaffold scripts. Manual scoring works on all three primary hosts. The repo's offline checker verifies structure and fixtures. It makes no model calls.

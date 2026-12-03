# Readiness and Spec Kit handoff

Evaluate these conditions for each feature in the seed revision under review:

1. The actor, problem, benefit, scope, and feature boundary are clear. Its requirements map to observable behavior and acceptance conditions.
2. Existing behavior, new intent, and source confidence are distinct. Each in-scope requirement has a share-safe evidence trail, including the decision trail when sources disagree.
3. A domain term, dependency, transition, or constraint that affects acceptance is defined or explicitly resolved. Unresolved issues that would change the feature's scope, safety, main workflow, or acceptance are blockers.
4. Every open or deferred question remains visible. A non-blocking question has a reason that the current slice can proceed and an owner or next review event when known.
5. The recipient and revision are clear. The user explicitly approved the feature scope and revision. Record the approving role or safe alias, the date when known, and the decision reference or safe locator for that approval.

Use readiness states `blocked` (gaps affect the slice), `reviewable` (checks 1–4 pass and approval is pending), and `ready` (all five pass). Approval cannot clear a blocker on its own. A later revision invalidates affected approvals when relevant behavior, scope, acceptance, dependencies, or evidence changes. Carry unaffected approval forward only when its scope and content are demonstrably unchanged, and record that comparison.

Group requirements into independently reviewable features with an observable user outcome. Record ordering, shared constraints, and dependencies. Link a requirement to multiple features only when intentional and say which feature owns it. Avoid handing off the entire seed as one specification when it covers several slices.

For each ready feature provide the revision, feature ID and title, actor and goal, in-scope behavior and acceptance conditions, dependency and constraint notes, exclusions, share-safe requirement and decision references, and explicitly deferred non-blockers. Put these in a paste-ready prompt and ask the downstream agent to preserve IDs and surface any remaining ambiguity. Create a single prompt per ready feature. Keep blocked and reviewable features in the map.

If the Spec Kit project needs a constitution, give the user a summary of approved project-wide constraints for that step. The feature handoff targets Specify. Where appropriate, follow with Clarify, then Plan and Tasks after the specification has been reviewed. In skills mode, use the installed host's spelling, such as `$speckit-specify` in Codex or `/speckit-specify` in Claude Code and default GitHub Copilot installations. Some installations expose a dotted alias or a different entry point. Discover the available command before invoking it in agent chat. Return the prompt as text if the integration is unavailable.

- [Spec Kit quickstart](https://github.github.com/spec-kit/quickstart)
- [Spec Kit integration and invocation reference](https://github.github.com/spec-kit/integrations/cli.html)
- [Claude Code integration](https://github.github.com/spec-kit/integrations/claude.html)

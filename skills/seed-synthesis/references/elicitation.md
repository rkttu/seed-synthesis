# Elicitation and synthesis

## Extract and normalize

Create a candidate for each independently verifiable claim. Capture source ID and locator, time horizon, actor, trigger, rule, result, and relevant exceptions. Examples of evidence include versioned product notes, workflow instructions, tests, code snapshots, and interview answers. Record the coverage limits of a partial snapshot. A test expectation or code branch supports the observed behavior only within its verified context.

Use explicit qualifiers for ambiguity. For instance, “the checked workflow routes over-limit requests to review in snapshot A” is an AS-IS observation. “The operations owner wants expedited handling in the next release” is reported TO-BE intent. A guess about what happens at exactly the limit becomes an inference or question.

Reconcile overlapping statements into one requirement if they imply the same behavior. Retain all evidence and prior IDs as aliases. Separate similar cases when the actor, rule, time horizon, or outcome differs. If claims disagree, compare their scope, date, authority for that particular decision, and current applicability. Show significant conflicts with options and impacts. Use the user's recorded decision to resolve disputed future behavior.

## Interview

1. Start with the gap or conflict that could most change scope or acceptance. Refer to existing evidence and use a single primary question in each round when a decision is consequential.
2. Ask about one real scenario. Probe triggers, permissions, exception and failure paths, state transitions, boundary values, and how an observer would verify success. Ask about migration or coexistence if the baseline will change.
3. Offer concrete alternatives and their user-facing tradeoffs where a choice can be framed. Mark any suggestion as a proposal. Capture the user's answer with its scope, and ask for a decision owner or event to reopen a deferred question when possible.
4. Stop interviewing when remaining questions are irrelevant to the current feature or explicitly deferred. Preserve deferred items and which features they affect.

## Model the domain

Use names from the relevant users' work. For each key term, capture its meaning, common aliases, and evidence. Identify actors and responsibilities, entities and identifiers, lifecycle states and allowed transitions, and rules that must hold across operations. Record disputed terms and transitions as questions. Trace non-functional needs to a user outcome or source constraint. Keep implementation choices in the seed only when they are evidenced project constraints.

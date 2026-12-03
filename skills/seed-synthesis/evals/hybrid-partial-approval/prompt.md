---
tags: [seed-synthesis]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Use seed-synthesis for a community workshop reservation update. Current system check A, section Cancellation: a member can cancel their own future reservation and the slot becomes visible as open immediately. User interview answer 1: retain that behavior and show explicit cancellation confirmation. Answer 2: add waitlist notices, but which people qualify is undecided. Answer 3: I explicitly approve the cancellation slice for draft revision r1 only, with self-cancellation of future reservations, immediate slot release, and confirmation. Keep notice recipients on hold. Write the seed and give me only the approved slice's Specify prompt. Do not run Spec Kit.

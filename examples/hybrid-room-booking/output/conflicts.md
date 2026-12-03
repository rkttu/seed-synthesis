# Conflicts, decisions, and questions

## Conflicts

| Conflict | Claims and evidence | Impact | Options and owner | Resolution |
| --- | --- | --- | --- | --- |
| CON-001 | Reception handles release (SRC-001 section 2). The test portal allows direct release (SRC-002 section 3). | Changes REQ-001 for FEAT-001 | Retain reception routing or enable direct release for pilot booking owners, pilot owner | Resolved via DEC-001 |

## Decisions

| Decision | Resolution and rationale | Scope | Authority | Evidence |
| --- | --- | --- | --- | --- |
| DEC-001 | Allow direct release so owners can make a room available immediately. Keep the existing owner-only rule. | REQ-001, pilot | Pilot owner | SRC-003 answer 1 |
| DEC-002 | Approve owner-initiated release. Defer confirmation wording and hold notice delivery. | FEAT-001, r1 | Pilot owner | SRC-003 answers 2–3 |

## Questions

| Question | Issue and impact | Affected IDs | Blocking features | Owner or next review | Status |
| --- | --- | --- | --- | --- | --- |
| Q-001 | Which roles should receive a notice? The audience changes authorization and acceptance. | REQ-002 | FEAT-002 | Pilot owner | Open |
| Q-002 | What wording should the booking owner see on successful release? | REQ-001, FEAT-001 | None. A visible confirmation suffices for the behavior in scope. | Usability review | Deferred |

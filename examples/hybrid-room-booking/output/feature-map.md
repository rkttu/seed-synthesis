# Feature map

| Feature | Outcome | Requirement | Dependency | Open or deferred | Readiness | Approval |
| --- | --- | --- | --- | --- | --- | --- |
| FEAT-001 | Free an unused room slot | REQ-001 | Booking ownership | Q-002 non-blocking | ready | DEC-002, r1 |
| FEAT-002 | Notify authorized coordinators | REQ-002 | FEAT-001 | Q-001 blocking | blocked | pending |

## Approved handoffs

### FEAT-001 — Free an unused room slot

> Specify owner-initiated release for the room booking pilot, approved in seed r1 (FEAT-001, REQ-001, DEC-001, DEC-002). An owner releasing their active future booking sees confirmation, the booking leaves the active list, and that room slot becomes available. A release attempt by another staff member leaves the booking and availability as they were. Assume existing booking ownership data. Exclude coordinator notices and changes to the reception process outside the pilot. Track Q-002 for the wording of the confirmation at usability review. Preserve requirement and decision references in the specification.

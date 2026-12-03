# Room booking pilot seed

| Revision | Route | Approval summary |
| --- | --- | --- |
| r1 | Hybrid | FEAT-001 approved via DEC-002 |

## Problem and outcomes

Booking owners need to make a room available when they no longer need it. A released room appears available to other staff once the release succeeds. Coordinators also want a notice of release. See SRC-003 answers 1–2.

## Scope

- In scope — releasing a future pilot booking and updating room availability.
- Out of scope for FEAT-001 — notice delivery and changes to reception's process outside the pilot.
- Baseline — keep the owner-only check in OBS-001. Direct release resolves the difference with the older guide under DEC-001.

## TO-BE requirements

### REQ-001 — Release a future booking

- State — resolved
- Actor and trigger — the booking owner requests release of a future booking.
- Behavior — mark the booking released, make the room available, and confirm success. Deny a request by another staff member and keep the booking active.
- Acceptance — given an active future booking, when its owner releases it, then it stops appearing in active bookings, the room appears available for that slot, and the owner sees confirmation. When another staff member attempts release, the booking and availability stay as they were.
- Evidence — SRC-002 section 3 and SRC-003 answers 1–2, DEC-001.
- Related — OBS-001, FEAT-001, Q-002.

### REQ-002 — Notify coordinators about release

- State — draft
- Actor and trigger — a room booking is released.
- Behavior — notify the agreed coordinator audience.
- Acceptance — recipient authorization is pending in Q-001.
- Evidence — SRC-003 answer 2.
- Related — FEAT-002, Q-001.

## Domain model

| Term | Meaning and invariant | Source |
| --- | --- | --- |
| Booking owner | Staff member who holds a booking and can release it | SRC-003 answer 1 |
| Future booking | Active reservation for a future room and slot. An owner release changes it to released and frees that slot. | SRC-002 section 3, SRC-003 answer 1 |

## Constraints and dependencies

Notice delivery depends on a successful release event. The release itself has no notice-delivery dependency.

## Review

FEAT-001 is ready under DEC-002. Q-002 remains deferred. FEAT-002 stays blocked pending Q-001.

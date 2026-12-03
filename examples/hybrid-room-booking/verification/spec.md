# Feature specification · Release a room booking

**Created** 2026-12-03

**Status** Draft for feature review

**Seed** r1 · FEAT-001 · REQ-001 · DEC-001 · DEC-002

## User scenarios and testing

### P1 · Release an unused future room slot

A booking owner wants to make a room available to other staff as soon as they know they will not use it. Independently test this slice by attempting to release the same kind of active future booking as its owner and as another staff member.

1. Given an active future booking, when its owner requests release, then the booking leaves the active list, that slot becomes available, and the owner sees confirmation once both changes take effect.
2. Given an active future booking, when a different staff member requests release, then the request is refused and both the booking and slot availability stay as they were.

### Scope boundaries

Past and already-released bookings are outside this pilot flow. Coordinator notices and outside-pilot reception changes remain out of scope.

## Requirements

- **FR-001** Allow an owner to release their active future booking. Source: REQ-001 and DEC-001.
- **FR-002** Remove a successfully released booking from the active list and make the slot available by the time the owner sees confirmation. Source: REQ-001 and DEC-002.
- **FR-003** Refuse another staff member's release request and preserve the active booking and reserved slot. Source: REQ-001 and DEC-002.

### Key entities

- **Booking** associates an owner, a room, and a time slot. Released bookings no longer reserve their slot.
- **Booking owner** is the staff member authorized to release the booking in the pilot.

## Success criteria

- **SC-001** Every successful release in the pilot acceptance tests makes its slot available by confirmation and removes its booking from the active list.
- **SC-002** Every non-owner release attempt in the pilot acceptance tests leaves both booking state and slot availability unchanged.

## Assumptions and follow-up

Booking ownership is available in the pilot's existing data. The follow-up Q-002 is to choose the success message wording at usability review. Acceptance depends on observing a confirmation and can be evaluated before its wording is chosen.

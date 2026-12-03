# Feature Specification: Owner Release of Room Bookings (FEAT-001)

**Feature Branch**: `master` (no feature branch created; feature directory is `specs/001-release-room-booking`)

**Created**: 2026-12-03

**Status**: Draft

**Input**: User description: "Specify feature FEAT-001 "Owner release" from room-booking seed revision r1 (approved scope, DEC-002), using the approved paste-ready prompt in `seeds/room-booking/handoff.md`. Preserve every REQ-, DEC-, Q-, and FEAT- ID, and surface remaining ambiguity as explicit clarification items instead of resolving it by assumption. Coordinator notification (FEAT-002) is out of scope."

**Source traceability**: Seed `seeds/room-booking/` revision r1 · Feature FEAT-001 · Approval DEC-002 (SRC-004) · Requirements REQ-001, REQ-002, REQ-003, REQ-004 · Decisions DEC-001, DEC-002 · Questions Q-001 (FEAT-002 only), Q-002 (deferred), Q-003, Q-004, Q-005 (open, non-blocking)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Owner releases their own future booking (Priority: P1)

A signed-in staff member who owns a future room booking (the "booking owner") releases it directly in the pilot, without going through reception. The room slot becomes available again right away, and the owner sees that the release succeeded.

**Traces to**: REQ-001, REQ-002, REQ-004, DEC-001

**Why this priority**: This is the core value of FEAT-001. Without it, owners still depend on reception to free a room they no longer need.

**Independent Test**: Sign in as the owner of a future booking, release it, and check three things: no reception step was needed, the owner saw a success confirmation, and the room's availability shows the released time as available.

**Acceptance Scenarios** (successful release):

1. **Given** a signed-in owner with a future booking, **When** they release it, **Then** the release succeeds without any reception step. *(REQ-001)*
2. **Given** a future booking that its owner has released, **When** anyone views that room's availability afterward, **Then** the room immediately shows as available for the released booking's time. *(REQ-002)*
3. **Given** a successful release, **When** the release completes, **Then** the owner is shown an observable confirmation of success. The exact wording is not part of acceptance. *(REQ-004, Q-002)*

---

### User Story 2 - A release that does not succeed changes nothing (Priority: P1)

If an owner's release attempt does not succeed, the booking stays in place, the room is not made available, and the owner is not told it succeeded.

**Traces to**: REQ-001, REQ-002, REQ-004

**Why this priority**: The invariant "the room becomes available only when a release succeeds" protects against double-booking and false reassurance. It has the same importance as the success path.

**Independent Test**: Make an owner's release attempt fail. Then check that the booking still exists, the room's availability for that time has not changed, and no success confirmation was shown.

**Acceptance Scenarios** (rejected or failed release by the owner):

1. **Given** a release attempt that does not succeed, **When** the attempt ends, **Then** the booking stays in place and the room is not made available. *(REQ-001, REQ-002)*
2. **Given** a release that did not succeed, **When** the attempt ends, **Then** no success confirmation is shown. *(REQ-004)*

---

### User Story 3 - Non-owners cannot release someone else's booking (Priority: P1)

A signed-in staff member who does not own a booking tries to release it. The release is refused, and the booking and the room's availability stay unchanged.

**Traces to**: REQ-003, DEC-001, DEC-002

**Why this priority**: Only owners may release their own bookings (DEC-001). Allowing anyone else to release would let staff take rooms away from colleagues.

**Independent Test**: Sign in as staff member B. Try to release a future booking owned by staff member A. Then check that the booking still exists, the room's availability is unchanged, and no success confirmation is shown.

**Acceptance Scenarios** (refused release by a non-owner):

1. **Given** a booking owned by someone else, **When** a signed-in non-owner asks to release it, **Then** the release does not happen, the booking stays in place, and the room's availability is unchanged. *(REQ-003, confirmed in DEC-002)*
2. **Given** a refused non-owner release, **When** the attempt ends, **Then** no success confirmation is shown. *(REQ-004)*

---

### Edge Cases

- **Booking already started or ended**: Out of scope. FEAT-001 covers future bookings only. Whether such bookings can be released is open (Q-004).
- **Release fails partway**: The booking and availability must stay as they were. A partial outcome must never happen, such as the booking removed while the room is not available, or the room available while the booking remains (invariant, REQ-001 and REQ-002).
- **Non-owner attempt**: The release is refused with no state change (REQ-003). What the non-owner sees is open (Q-005).
- **Feedback on failure**: The owner must not see a success confirmation (REQ-004). The content of failure feedback is open (Q-005).
- **Released booking in the owner's list**: Whether a released booking leaves the owner's active list, and whether "release" is the same action as the test portal's "cancel", is open (Q-003). Acceptance depends on room availability, not on list contents.
- **Reception's desk-calendar process**: It is not changed, retired, or synchronized by this feature (DEC-001).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** *(REQ-001, DEC-001)*: Within the pilot, the system MUST let a signed-in booking owner release their own future booking directly, without any reception step.
- **FR-002** *(REQ-001, REQ-002)*: When a release does not succeed, the system MUST leave the booking in place and MUST NOT make the room available for that booking's time.
- **FR-003** *(REQ-002)*: When a release succeeds, the system MUST immediately show the room as available for the released booking's time to anyone who views that room's availability afterward.
- **FR-004** *(REQ-003, DEC-001, DEC-002)*: The system MUST refuse a release requested by a signed-in staff member who does not own the booking, and MUST leave that booking and the room's availability unchanged.
- **FR-005** *(REQ-004)*: The system MUST show the owner an observable confirmation when a release succeeds. The exact wording is deferred (Q-002) and is not an acceptance condition.
- **FR-006** *(REQ-004)*: The system MUST NOT show a success confirmation for any release that did not succeed, including a refused non-owner attempt.
- **FR-007** *(REQ-001, REQ-002, REQ-003 invariant)*: The room MUST become available only as the result of a successful release by the booking's owner.

### Key Entities

- **Booking**: A reservation of one room for a time period, held by one owner. Relevant state: whether it is in place or released, and whether it is in the future (FEAT-001 applies only to future bookings).
- **Booking owner**: The signed-in staff member who holds a booking. Only this person may release it.
- **Room availability**: Whether a room is free for a given time, as seen by anyone who views it. It changes to available for a booking's time only after a successful release of that booking.
- **Release confirmation**: An observable signal to the owner that a release succeeded. Its wording is deferred (Q-002).

## Success Criteria *(mandatory)*

The approved handoff sets no numeric, performance, or platform targets. Each criterion below is a pass/fail check on observable outcomes.

### Measurable Outcomes

- **SC-001** *(REQ-001)*: A booking owner can release one of their own future bookings from start to finish with no reception involvement.
- **SC-002** *(REQ-002)*: After every successful release, the next view of that room's availability shows the released time as available.
- **SC-003** *(REQ-001, REQ-002, REQ-003)*: In every release attempt that fails or is refused, the booking stays in place and the room's availability is identical to before the attempt.
- **SC-004** *(REQ-004)*: Every successful release shows the owner a success confirmation, and no failed or refused attempt does.
- **SC-005** *(DEC-001)*: Pilot owners no longer need reception to release their own future bookings.

## Scope Boundaries

**In scope (FEAT-001, seed r1, approved under DEC-002)**: REQ-001, REQ-002, REQ-003, REQ-004 for future bookings within the pilot.

**Out of scope**:

- Release notices to coordinators or any other role. This is FEAT-002 (REQ-005). Its recipients are undecided (Q-001, open), which blocks FEAT-002 only. FEAT-002 depends on this feature but is not part of it.
- Releasing bookings that have already started or ended (Q-004).
- Reception's desk-calendar release process outside the pilot. It is not changed, retired, or synchronized (DEC-001).
- Exact confirmation wording (Q-002).

## Open and Deferred Questions

These items stay visible as explicit clarification items. They are **not** resolved by assumption in this spec, and none of them blocks FEAT-001 acceptance.

| ID | Status | Question | Why it does not block FEAT-001 |
| --- | --- | --- | --- |
| Q-002 | **Deferred** to the next usability review (confirmed by the user in DEC-002) | What wording should the release confirmation use? | Acceptance requires an observable success confirmation, not specific text (FR-005). |
| Q-003 | Open | Should a released booking be removed from the owner's active list, as the test portal's "cancel" does today? Does "release" mean the same action as portal "cancel"? | The confirmed outcome is room availability (FR-003). |
| Q-004 | Open | Can an owner release a booking that has started or ended? | This feature covers future bookings only. |
| Q-005 | Open | What feedback does the owner get when a release fails, and what does a refused non-owner see? | The state outcome is defined (FR-002, FR-004, FR-006). The feedback may follow the same usability review as Q-002. |
| Q-001 | Open, blocks FEAT-002 only | Who receives release notices? | Notices are out of scope for FEAT-001. |

`/speckit-clarify` can take up Q-003 to Q-005 after this specification is reviewed.

## Assumptions

- Staff are already signed in through the pilot's existing sign-in. Sign-in is not part of this feature.
- Every booking has exactly one identifiable owner.
- "Future booking" means a booking whose start time has not yet been reached.
- "Pilot" means the pilot boundary defined in DEC-001. Behavior outside the pilot is unchanged.
- No technology, platform, performance, or numeric success targets are given, and none are introduced here.
- If a later seed revision changes REQ-001 to REQ-004, DEC-001, the FEAT-001 scope, or its evidence, the DEC-002 approval reopens and this spec must be regenerated from a new handoff.

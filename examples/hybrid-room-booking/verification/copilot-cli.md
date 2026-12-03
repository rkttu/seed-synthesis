# Feature Specification: Owner Releases Own Future Booking Directly

**Feature Branch**: `001-release-room-booking`

**Created**: 2026-12-03

**Status**: Draft

**Input**: User description: "Seed revision r1 (seeds/room-booking). Feature: FEAT-001 — Booking owner releases own future booking directly. A booking owner directly releases a future room booking they own, so the slot becomes available immediately, without going through reception."

**Traceability**: FEAT-001 · REQ-001 · REQ-002 · DEC-001 · DEC-002 (deferred) · Q-002, Q-003, Q-004 (open, non-blocking). Evidence: SRC-002, OBS-002, OBS-003. Superseded baseline: OBS-001 (CON-001, DEC-001).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Owner releases own future booking (Priority: P1)

A booking owner chooses to release a future room booking they own. The room slot becomes available immediately, the booking leaves the active list, and the owner sees a confirmation that clearly indicates the release succeeded. No reception involvement is needed during the pilot.

**Traceability**: REQ-001, DEC-001

**Why this priority**: This is the core value of the feature: freeing unused rooms right away without a reception hand-off.

**Independent Test**: Create a future booking owned by user A, have A release it, then check slot availability, the active list, and the confirmation shown to A.

**Acceptance Scenarios**:

1. **Given** a future booking owned by user A, **When** A releases it, **Then** the slot is available, the booking is not in the active list, and A is told the release succeeded.
2. **Given** a future booking owned by user A that A has just released, **When** another user views availability for that slot, **Then** the slot is shown as available immediately.

---

### User Story 2 - Non-owner release is refused (Priority: P1)

A signed-in staff user who does not own a booking attempts to release it. The request is refused and nothing changes.

**Traceability**: REQ-002, DEC-001

**Why this priority**: Without this protection, anyone could free another person's room, so the direct release is unsafe to pilot.

**Independent Test**: Create a booking owned by A, have signed-in user B attempt to release it, then confirm the refusal, that the booking is still active, and that the slot is still unavailable.

**Acceptance Scenarios**:

1. **Given** a booking owned by A, **When** signed-in user B attempts to release it, **Then** the request is refused, the booking stays active, and the slot remains unavailable.
2. **Given** a refused release attempt by B, **When** the booking and slot are inspected, **Then** they are exactly as they were before the attempt.

---

### Edge Cases

- Release of a past or in-progress booking: out of scope (REQ-001 covers future bookings only). Whether and how these are handled is open (Q-004).
- Repeated release of an already-released booking: the owner is not told a new release succeeded and no further state change occurs. [Assumption]
- Whether "release" is the same action as the portal's existing "cancel": open (Q-004).
- Interaction with the reception desk calendar when a slot is released directly: open (Q-003).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** (REQ-001, DEC-001): A booking owner MUST be able to release a future booking they own directly, without going through reception.
- **FR-002** (REQ-001): On a successful release, the room slot MUST become available immediately.
- **FR-003** (REQ-001): On a successful release, the booking MUST no longer appear in the active list.
- **FR-004** (REQ-001, DEC-002): The owner MUST receive an observable confirmation that clearly indicates the release succeeded. The final confirmation wording is not fixed by this spec.
- **FR-005** (REQ-002, DEC-001): A release request from any staff user other than the booking owner MUST be refused.
- **FR-006** (REQ-002): A refused request MUST leave the booking active and the slot availability exactly as before.

### Out of Scope

- Reception's release process outside the pilot.
- Notices to coordinators (REQ-003, FEAT-002), which is blocked by Q-001 and not approved. Q-001 (which roles receive release notices) is not part of this feature.
- Past or in-progress bookings.

### Open Questions (deferred, non-blocking)

- **Q-002 / DEC-002**: Release confirmation wording is explicitly deferred to the next usability review. Open; not answered here.
- **Q-003**: Coexistence of direct release with the reception desk calendar. Open; revisit before rollout beyond the pilot.
- **Q-004**: Whether "release" equals the portal's "cancel", and handling of past or in-progress bookings. Open.

### Key Entities *(include if feature involves data)*

- **Booking**: A room reservation for a future time period, with an owner and a status (active or released).
- **Room Slot**: The room and time period a booking occupies; either available or unavailable.
- **Booking Owner**: The staff user who owns the booking; the only user who may release it.
- **Staff User**: A signed-in user who may attempt a release but is refused unless they own the booking.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In 100% of owner releases of future bookings, the slot is shown as available immediately after the release.
- **SC-002**: In 100% of owner releases, the booking is absent from the active list and the owner sees a success confirmation.
- **SC-003**: In 100% of non-owner release attempts, the request is refused and the booking and slot state are unchanged.
- **SC-004**: An owner can release a future booking without any reception involvement during the pilot.

## Assumptions

- Applies to the pilot only (CON-001); the reception-mediated baseline (OBS-001) is superseded for the pilot.
- The existing test portal already supports owner cancellation (SRC-002, OBS-002, OBS-003) and is the reference for current behavior.
- Users are signed in staff users; identity of the owner is known at release time.
- FEAT-002 (coordinator notification) depends on this feature and is specified separately.

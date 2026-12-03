# Feature Specification: FEAT-001 — Owner release

**Feature Branch**: Not created; no branch hook configured

**Created**: 2026-12-03

**Status**: Draft specification of approved seed r1 scope

**Input**: Complete approved prompt in `handoff.md`, seed revision r1; FEAT-001 only. User approval: SRC-004, DEC-003, 2026-12-03. Short name: `release-room-booking`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Release my future booking (Priority: P1)

As a booking owner in the pilot portal, I want to release my active future room booking directly so its time slot becomes immediately available and I can see that release succeeded.

**Why this priority**: This is the approved owner outcome and frees unused room time without reception involvement (REQ-001, REQ-003; DEC-001, DEC-002, DEC-003).

**Independent Test**: Use an active future booking owned by the signed-in staff member. Release it and verify that the booking ends, the room is available for its time, and the owner sees success confirmation.

**Acceptance Scenarios**:

1. **Given** the owner's active future room booking in the pilot portal, **When** the owner successfully releases it directly, **Then** the booking ends and the room becomes immediately available for that booking's time (REQ-001; DEC-001, DEC-003).
2. **Given** that the owner's release succeeds, **When** the release outcome is presented, **Then** the owner sees observable confirmation that release succeeded; acceptance does not depend on exact wording (REQ-003; DEC-002, DEC-003; Q-002).

---

### User Story 2 - Preserve another person's booking (Priority: P1)

As a booking owner, I need my booking protected when another signed-in staff member attempts to release it.

**Why this priority**: Ownership enforcement is part of the approved release boundary and protects existing room allocations (REQ-002; DEC-001, DEC-003).

**Independent Test**: Sign in as a staff member who does not own an active future booking, attempt release, and compare booking and room availability before and after the attempt.

**Acceptance Scenarios**:

1. **Given** another person's active future booking, **When** a signed-in staff member requests its release, **Then** the request is denied and both the booking and availability remain intact (REQ-002; DEC-001, DEC-003).
2. **Given** that a release request is denied, **When** the outcome is presented, **Then** no success confirmation is shown (REQ-003; DEC-002, DEC-003).

### Edge Cases

- A staff member who is signed in but is not the booking owner must be denied; being signed in alone does not grant release permission (REQ-002).
- A denied request must neither free the slot nor show success, even if the attempted action resembles an owner's release (REQ-002, REQ-003).
- Exact success wording remains deferred; visible communication of success is still required (REQ-003, Q-002).
- Already-ended, ongoing, and past bookings fall outside the active future-booking slice. This specification introduces no release policy for those cases.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 / REQ-001**: The pilot portal MUST allow a booking owner to release their active future room booking directly. Successful release MUST end that booking and immediately make the room available for the booking's time (User Story 1, scenario 1; DEC-001, DEC-003).
- **FR-002 / REQ-002**: The pilot portal MUST deny a signed-in staff member's request to release another person's active future booking, preserving both the booking and its availability (User Story 2, scenario 1; DEC-001, DEC-003).
- **FR-003 / REQ-003**: Successful owner release MUST produce visible success confirmation to the owner. A denied request MUST produce no success confirmation. Exact wording is deferred under Q-002 (User Story 1, scenario 2; User Story 2, scenario 2; DEC-002, DEC-003).

### Key Entities *(include if feature involves data)*

- **Booking**: A room reservation with an owner, a reserved time, and an active or ended state. This feature concerns active future bookings.
- **Booking owner**: The staff member who owns the booking and may release it directly within this feature.
- **Other staff member**: A signed-in staff member who does not own the booking and cannot release it.
- **Room availability**: Whether the room is available for the booking's time; successful release frees that time and denied release preserves its prior state.
- **Success confirmation**: Visible feedback to the owner that a release succeeded, with exact wording deferred.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In every accepted owner-release scenario, the active future booking ends and its room time is available immediately on successful release (REQ-001).
- **SC-002**: In every tested release attempt by another signed-in staff member, the request is denied and the booking and availability remain unchanged (REQ-002).
- **SC-003**: Every successful owner release visibly communicates success to the owner; zero denied requests show success confirmation (REQ-003).

These outcomes measure correctness and observable user feedback. No numerical latency, load, or usability target was supplied; none is introduced. Immediate availability is the approved business condition, not a newly inferred timing threshold.

## Assumptions

- The pilot provides a signed-in staff identity, booking ownership, booking time and status, and room availability sufficient to evaluate the approved scenarios. This specification does not prescribe their implementation.
- The active future-booking boundary is retained from snapshot A under DEC-001 and DEC-003; no new policy for other booking states is assumed.
- The project constitution is an unfilled template and supplies no adopted project-specific principles.
- `as-is.md` records bounded snapshot evidence, not verified production behavior. Active-list disappearance is baseline evidence and has no separate approved acceptance requirement.
- Scope is the pilot portal only. Reception's process outside the pilot, coordinator notification, release notices, and recipient policy are excluded. FEAT-002 / REQ-004 is unapproved and receives no specification here; Q-001 remains open outside this feature. FEAT-001 does not depend on notice delivery or recipient policy.

### Traceability and Decisions

| Approved requirement | Specification coverage | Decisions and evidence |
| --- | --- | --- |
| REQ-001 | FR-001; User Story 1 scenario 1; SC-001 | DEC-001, DEC-003; SRC-002 section 3, SRC-003 answer 1, SRC-004 approval statement; OBS-003, OBS-004 |
| REQ-002 | FR-002; User Story 2 scenario 1; SC-002 | DEC-001, DEC-003; SRC-002 section 3, SRC-003 answer 1, SRC-004 approval statement; OBS-006 |
| REQ-003 | FR-003; User Story 1 scenario 2 and User Story 2 scenario 2; SC-003 | DEC-002, DEC-003; SRC-003 answer 2, SRC-004 approval statement and wording deferral; Q-002 |

DEC-001 retains direct owner release and ownership enforcement, resolving CON-001 for the pilot. DEC-002 requires success feedback while deferring wording. DEC-003 approves only r1 FEAT-001, including immediate availability and the explicit deferrals.

Source and coverage records: `seed.md`, `conflicts.md`, `sources.md`, `coverage.md`, and `feature-map.md`.

### Deferred Non-Blocking Question

**Q-002 — What wording should the owner see when release succeeds?** Affects REQ-003 and FEAT-001. Explicitly deferred to the next usability review under DEC-002 and DEC-003 (SRC-003 answer 2; SRC-004 wording deferral). Resolution event: usability review; individual owner unspecified. Observable success feedback is required now, so exact wording does not block this feature. No wording choice is made by this specification.

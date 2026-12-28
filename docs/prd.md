# Product Requirements Document (PRD)

## Document Metadata

- **Product/Application:** Multi-Branch Gym Management Platform
- **Version:** 1.2

---

## 1. Executive Summary

A small gym business needs one platform for members, front-desk staff, trainers, and managers. The Member Mobile App, Front-Desk/Trainer App, and Management Portal will launch together, sharing records for memberships, payments, bookings, and check-ins so staff no longer have to reconcile the same activity across separate tools.

The first release delivers core operations, including branch closeout and group-class commissions. The next phase adds deeper real-time reporting, lead management, and business automation.

## 2. Problem Statement

Front-desk staff spend too much time reconciling memberships, payments, bookings, and check-ins across tools. The immediate priority is to reduce that work by giving staff a shared operational record and a way to track payment discrepancies through resolution. The current weekly effort has not yet been measured; it will be baselined before launch.

## 3. Product Vision

Members can renew, pay, book, and present a check-in code from their phones. Staff and trainers work from the same records, while managers oversee branches, review operational activity, and manage trainer commissions from one portal. Over time, live reporting, lead tracking, and automation reduce the need for manual follow-up.

## 4. Goals and Success Measures

### 4.1 Goals

- Reduce weekly front-desk reconciliation time without losing visibility into unresolved discrepancies.
- Give members self-service online renewals and class booking, with staff-verified QR check-in.
- Centralize branch access, schedules, attendance, payments, and group-class commissions.
- Extend the shared platform to real-time reporting, lead management, and automated operations after the core rollout.
- Improve on-time membership renewal rates by emailing members before their memberships expire.

### 4.2 Success Measures

| ID | Measure | Baseline | Target | Measurement Method |
|---|---|---:|---:|---|
| KPI-001 | Front-desk staff minutes per week spent reconciling memberships, payments, bookings, and check-ins | TBD — measure before launch | TBD — set a reduction target after measuring baseline | Have staff log reconciliation time by branch and activity. Compare weekly totals before and after launch using the same branch cohort and activity definitions. See OQ-001. |
| KPI-002 | Share of expiring memberships renewed by their expiry date | TBD — measure before reminder rollout | TBD — see OQ-015 | For each measurement window, divide the number of membership terms due to expire in that window with a confirmed renewal by their expiry date by the total number of terms due to expire in that window. Use the expiry date of the term being renewed, not the new expiry date. Compare the share before and after reminder rollout. |

## 5. Scope

### 5.1 In Scope

- **First release:** All three apps; centralized branch and plan management; memberships and manual online renewals; staff-recorded cash and external card-terminal payments; branch closeout; group-class schedules and bookings; staff-scanned QR check-ins; group-class commissions; email notifications, including configurable membership expiry reminders; and basic operational reporting.
- **First-release feedback:** Private member ratings and optional written comments for completed group classes, staff-recorded completed personal training sessions, and facilities at branches where the member has checked in successfully.
- **First-release migration:** Member profiles, current memberships, and upcoming bookings. Older history stays in the existing tools.
- **Later phase:** Deeper real-time reporting, lead management, and business automation. Detailed workflows and service targets remain open.

### 5.2 Out of Scope

- **First release:** Automatic recurring payments, integrated front-desk payment terminals, and automatic matching of settlements or terminal batches.
- **First release:** Member self-check-in, gate or turnstile integration, class waitlists, and push or SMS notifications.
- **First release:** Commissions for one-on-one training or sales, and migration of historical transactions, bookings, and check-ins.
- **Feedback scope:** Personal training booking and public ratings or comments.

## 6. Personas and Users

### PERSONA-001 — Member

- **Description:** A gym customer using the Member Mobile App.
- **Primary Need:** View membership status, renew and pay, book eligible classes, check in, and submit private feedback on eligible classes, personal training sessions, and facilities.
- **Key Pain Point:** Needs a clear answer about membership status, branch access, and booking status without asking the front desk.

### PERSONA-002 — Front-Desk Staff

- **Description:** A branch employee who assists members, records in-person payments, and verifies entry.
- **Primary Need:** Resolve member and payment questions using one set of records and record completed personal training sessions so members can rate them.
- **Key Pain Point:** Spends too much time reconciling activity across separate tools.

### PERSONA-003 — Trainer

- **Description:** A trainer assigned to group classes who uses the Front-Desk/Trainer App.
- **Primary Need:** See assigned classes and ensure eligible completed classes are reflected in commissions.
- **Key Pain Point:** Needs a way to trace a commission amount back to the class that earned it.

### PERSONA-004 — Manager

- **Description:** A manager or owner overseeing one or more gym branches.
- **Primary Need:** Manage plans, branches, schedules, commissions, and business activity centrally, and review member feedback within authorized scope.
- **Key Pain Point:** Needs a consolidated view of branch performance and outstanding discrepancies.

## 7. Assumptions and Dependencies

### Assumptions

- ASM-001 — (assumption) First-release reporting uses branch and consolidated operational views over shared records; deeper analytics and a defined reporting freshness target follow later.
- ASM-002 — (assumption) Access is restricted by role and assigned branch, with cross-branch management access explicitly granted. Exact permissions are open in OQ-008.
- ASM-003 — (assumption) Trainers see their assigned group classes at launch; authority to record completion and the need for one-on-one scheduling are open in OQ-004.

### Dependencies

- DEP-001 — An online payment provider that supports the launch country and currency and returns a verifiable payment outcome.
- DEP-002 — An email delivery service and usable member email addresses for transactional notifications.
- DEP-003 — Usable exports of member profiles, current memberships, and upcoming bookings, with enough schedule and branch information to map records to their destinations.
- DEP-004 — Member devices that can display QR codes and front-desk devices that can scan them.

## 8. Functional Requirements

Requirements are labeled by release. A Must applies to the release shown; later-phase Musts are not first-release gates.

### PRD-FR-001 — Branch and Plan Management

- **Priority:** Must
- **Feature:** FEAT-001
- **Persona:** PERSONA-004
- **Release:** First release

**Requirement**

The system shall let managers administer branches and membership plans centrally and configure which branches each plan permits for booking and check-in.

**Business Rationale**

Branch access needs to come from the membership plan rather than being reconciled manually at each location.

**Acceptance Criteria**

1. When a plan permits one branch but not another, a member with an active membership on that plan can book an available class and pass a valid QR check-in at the permitted branch; both actions are denied at the excluded branch.
2. A manager with access to both branches can see the plan's branch permissions in the Management Portal without switching to another tool.

### PRD-FR-002 — Membership Records

- **Priority:** Must
- **Feature:** FEAT-001
- **Persona:** PERSONA-002
- **Release:** First release

**Requirement**

The system shall let authorized staff manage member profiles and memberships and let members view their own plan, membership status, and expiry in the Member Mobile App.

**Acceptance Criteria**

1. After staff assign a plan and membership term, the member and authorized staff see the same plan, status, and expiry.
2. An expired membership is shown as expired and does not grant branch check-in access. Rules for booking a class beyond the membership expiry are open in OQ-003.

### PRD-FR-003 — Manual Online Renewal

- **Priority:** Must
- **Feature:** FEAT-002
- **Persona:** PERSONA-001
- **Release:** First release

**Requirement**

The system shall let members initiate and pay for a renewal online and apply the renewal only after confirmed payment.

**Acceptance Criteria**

1. A confirmed payment appears in both the member's renewal history and the staff transaction view, and updates the membership using the agreed renewal rules in OQ-002.
2. A failed or cancelled payment leaves the membership term unchanged. A pending payment is not shown as a successful renewal.
3. Processing the same successful provider confirmation again does not create another payment or extend the membership again.

### PRD-FR-004 — In-Person Payment Records

- **Priority:** Must
- **Feature:** FEAT-002
- **Persona:** PERSONA-002
- **Release:** First release

**Requirement**

The system shall let authorized staff record cash payments and payments completed on an external card terminal, and display them alongside online payments.

**Acceptance Criteria**

1. After staff record a cash payment and an external-terminal payment, each appears in the shared transaction view with its amount, branch, member, and payment method.
2. Recording an external-terminal payment does not initiate a card charge. Staff can distinguish the staff-recorded entry from a provider-confirmed online payment.

### PRD-FR-005 — Branch Payment Closeout

- **Priority:** Must
- **Feature:** FEAT-002
- **Persona:** PERSONA-002
- **Release:** First release

**Requirement**

The system shall let authorized staff compare recorded branch totals by payment method with observed totals, flag discrepancies, and track their resolution.

**Acceptance Criteria**

1. For the selected branch and closeout period, recorded totals are separated by payment method and exclude transactions belonging to other branches.
2. When an observed total differs from the recorded total, staff can record the variance and a reason or note. The discrepancy remains visible until an authorized user records a resolution.
3. A manager can review the recorded total, observed total, variance, and resolution without the original transaction amounts being overwritten by closeout.

### PRD-FR-006 — Group-Class and Trainer Schedules

- **Priority:** Must
- **Feature:** FEAT-003
- **Persona:** PERSONA-004
- **Release:** First release

**Requirement**

The system shall let managers publish group-class sessions with a branch, time, capacity, and assigned trainer, and let trainers see their assignments.

**Acceptance Criteria**

1. A published class appears at the correct branch in the member timetable and on the assigned trainer's schedule.
2. When a published class is reassigned or rescheduled, the affected staff and member views reflect the change; affected booked members receive the applicable email under PRD-FR-010.

### PRD-FR-007 — Class Booking and Capacity

- **Priority:** Must
- **Feature:** FEAT-003
- **Persona:** PERSONA-001
- **Release:** First release

**Requirement**

The system shall let members book eligible group classes with available capacity and display full classes without offering a waitlist.

**Acceptance Criteria**

1. A successful booking appears in the member's bookings and the class roster, and reduces available capacity.
2. If members attempt to book the last place at the same time, only one booking succeeds; the others see that the class is full. Repeating a booking request does not add a duplicate roster entry.
3. When a spot is released, the class becomes bookable again for eligible members. The app does not automatically reserve it or offer a waitlist.

### PRD-FR-008 — Staff-Scanned QR Check-In

- **Priority:** Must
- **Feature:** FEAT-004
- **Persona:** PERSONA-002
- **Release:** First release

**Requirement**

The system shall display a member QR code in the Member Mobile App and let front-desk staff scan it in the Front-Desk/Trainer App to verify eligibility at the current branch.

**Acceptance Criteria**

1. When staff scan a valid code for an eligible member at a permitted branch, the scanner shows approval and the system records the member, branch, and check-in time.
2. An unreadable code, expired membership, or branch that the plan does not permit yields no successful check-in. Staff see why verification failed or that it could not be completed.

### PRD-FR-009 — Group-Class Commissions

- **Priority:** Must
- **Feature:** FEAT-005
- **Persona:** PERSONA-004
- **Release:** First release

**Requirement**

The system shall calculate trainer commissions from completed group classes using manager-configured rates and show which classes contributed to the total.

**Acceptance Criteria**

1. After an authorized user records completion of an eligible group class, the assigned trainer's commission reflects the applicable configured rate and references the completed class.
2. Scheduled but incomplete classes, cancelled classes, and one-on-one training do not earn a commission. Reprocessing the same class completion does not add a second commission.

### PRD-FR-010 — Member Email Notifications

- **Priority:** Must
- **Feature:** FEAT-006
- **Persona:** PERSONA-001, PERSONA-004
- **Release:** First release

**Requirement**

The system shall send membership expiry reminders and class booking updates by email only. Authorized managers shall be able to add, edit, or remove multiple expiry reminders in the Management Portal, each set to a number of days before expiry. One reminder schedule applies across all branches and membership plans.

**Acceptance Criteria**

1. An authorized manager can save multiple distinct lead times, edit a saved lead time, and remove a saved reminder. For eligible memberships on different plans or at different branches, the system automatically sends an email on each configured reminder date, calculated from the membership's current expiry date.
2. When a manager changes the schedule, active memberships follow the new schedule for future reminder dates. A removed or replaced reminder no longer sends on its former date, and a newly configured reminder whose date has already passed does not trigger a catch-up email.
3. If a renewal is confirmed after one reminder sends and before another is due, the system skips the remaining reminders for the old expiry date and determines future reminder dates from the new expiry date. A pending renewal does not suppress a reminder that is otherwise due.
4. A successful booking and an applicable change to a booked class trigger emails that identify the affected class and branch. No push or SMS message is sent for these events.

### PRD-FR-011 — Operational Reports

- **Priority:** Must
- **Feature:** FEAT-007
- **Persona:** PERSONA-004
- **Release:** First release

**Requirement**

The system shall give authorized managers branch-level and consolidated operational views of memberships, payments, bookings, check-ins, closeout discrepancies, and commissions.

**Acceptance Criteria**

1. Selecting a branch shows only that branch's activity; the consolidated view includes only branches the manager is authorized to see.
2. For a selected reporting period, displayed totals can be verified against the underlying records using the same branch, period, and status filters.

### PRD-FR-012 — Launch Data Migration

- **Priority:** Must
- **Feature:** FEAT-001
- **Persona:** PERSONA-004
- **Release:** First release

**Requirement**

The system shall import member profiles, current memberships, and upcoming bookings without requiring older history to be moved from the existing tools.

**Acceptance Criteria**

1. A migration dry run identifies rejected, duplicate, or unmapped records for review rather than silently discarding them.
2. After import, validated profiles link to the correct current memberships and upcoming bookings; bookings appear on the correct class rosters without consuming capacity twice.
3. Staff can use the agreed legacy access process to retrieve older records not imported into the platform.

### PRD-FR-013 — Real-Time Management Reporting

- **Priority:** Must
- **Feature:** FEAT-007
- **Persona:** PERSONA-004
- **Release:** Later phase

**Requirement**

The system shall provide deeper branch and consolidated reporting that updates from shared operational records without manual exports or re-entry.

**Acceptance Criteria**

1. For an agreed metric, a source transaction changes the correct branch and consolidated result without manual re-entry.
2. The time from the source change to its visibility in the report meets the agreed freshness target under the agreed load. Metrics, freshness, and load conditions are open in OQ-009.

### PRD-FR-014 — Lead Management

- **Priority:** Must
- **Feature:** FEAT-008
- **Persona:** PERSONA-004
- **Release:** Later phase

**Requirement**

The system shall provide centralized lead records that authorized users can create, update, and review across branches they manage.

**Acceptance Criteria**

1. An authorized user can create a lead and change its status; the updated record is visible to another authorized user without entering it again.
2. A branch-filtered lead view omits leads outside that branch, and users cannot view leads outside their access scope. Lead stages, ownership, and capture sources are open in OQ-010.

### PRD-FR-015 — Business Operations Automation

- **Priority:** Must
- **Feature:** FEAT-008
- **Persona:** PERSONA-004
- **Release:** Later phase

**Requirement**

The system shall run agreed business workflows automatically when their configured triggers and conditions are met.

**Acceptance Criteria**

1. For each approved workflow, a qualifying event produces the expected action without staff intervention; a nonqualifying event does not produce that action.
2. An authorized manager can determine whether the expected action succeeded or failed. The workflows, exceptions, and escalation rules are open in OQ-011.

### PRD-FR-016 — Completed Personal Training Session Records

- **Priority:** Must
- **Feature:** FEAT-009
- **Persona:** PERSONA-002
- **Release:** First release

**Requirement**

The system shall let authorized staff record a completed personal training session against the member who received it in the Front-Desk/Trainer App so that member can select the session for feedback. Recording a session does not require a personal training booking.

**Acceptance Criteria**

1. When authorized staff record a completed personal training session for a member without an existing personal training booking, the correct session becomes selectable by that member for feedback in the Member Mobile App.
2. The session does not become selectable for feedback by another member and does not generate a group-class commission.

### PRD-FR-017 — Private Member Ratings and Feedback

- **Priority:** Must
- **Feature:** FEAT-009
- **Persona:** PERSONA-001, PERSONA-004
- **Release:** First release

**Requirement**

The system shall let members submit a required 1–5 star rating and an optional written comment in the Member Mobile App for a completed group class they booked, a completed personal training session staff recorded for them, or a facility at a branch where they successfully checked in. Only the submitting member and authorized managers shall be able to view the submitted rating and comment. Authorized managers shall be able to review submissions in the Management Portal.

**Acceptance Criteria**

1. A member with a booking for a completed group class can select and rate that class. A member without a booking, or with a booking for a class that is not completed, cannot submit feedback for it.
2. A member can rate a completed personal training session staff recorded for them. A submission for a session that was not recorded as completed for that member is rejected.
3. A member can rate a facility after a successful check-in at its branch. Plan access, a failed check-in, or a successful check-in at a different branch does not satisfy this condition.
4. For each eligible target type, a rating from 1 to 5 stars saves with or without a written comment. A missing or out-of-range rating produces a validation error without saving a submission.
5. The submitting member can view the saved rating and comment, and an authorized manager can review them in the Management Portal. Other members, staff and trainers without the authorized manager role, and managers outside the applicable access scope cannot retrieve them through the app or a direct service request.

## 9. Non-Functional Requirements

### PRD-NFR-001 — Role and Branch Access

- **Category:** Security
- **Priority:** Must

**Requirement**

The system shall enforce agreed role and branch access rules when protected records are read or changed (assumption; permission matrix in OQ-008).

**Acceptance Criteria**

1. A member cannot retrieve or change another member's record through either the app or a direct service request.
2. An account restricted to one branch cannot read or alter protected records from an unassigned branch; an authorized manager can access the branches assigned to them.

### PRD-NFR-002 — Card Data Handling

- **Category:** Security
- **Priority:** Must

**Requirement**

The system shall use the selected payment provider to collect online card details and shall not store full card numbers or card security codes in gym platform records or logs (assumption; provider and compliance review in OQ-006).

**Acceptance Criteria**

1. A test renewal completes using provider-managed card collection. Inspection of application records and logs from that transaction finds no full card number or card security code.
2. The external-terminal payment recording screen does not request a full card number or card security code.

## 10. User Journeys

### JOURNEY-001 — Renew, Book, and Check In

1. A member views their membership, starts a manual online renewal, and returns to a renewed membership after payment confirmation.
2. The member books an available class at a branch their plan permits.
3. At the branch, the member presents their QR code and front-desk staff scan it. The app displays the eligibility result and records a successful check-in only if approved.

**Related Requirements:** PRD-FR-001, PRD-FR-002, PRD-FR-003, PRD-FR-007, PRD-FR-008, PRD-NFR-002

### JOURNEY-002 — Close Out Branch Payments

1. Staff record cash and external-terminal payments alongside provider-confirmed online payments.
2. At closeout, staff compare platform totals with observed totals and flag a mismatch.
3. An authorized user records the resolution; a manager can review it without changing the original transaction values.

**Related Requirements:** PRD-FR-004, PRD-FR-005, PRD-FR-011, PRD-NFR-001

### JOURNEY-003 — Review a Group-Class Commission

1. A manager publishes a group class with an assigned trainer and configures the applicable rate.
2. The trainer sees the assignment, and an authorized user records completion after the class takes place.
3. The manager reviews the calculated commission and traces it back to the completed class.

**Related Requirements:** PRD-FR-006, PRD-FR-009, PRD-FR-011

### JOURNEY-004 — Submit and Review Private Feedback

1. A member selects a completed class they booked, a completed personal training session staff recorded for them, or a facility at a branch where they successfully checked in.
2. The member selects a star rating, optionally writes a comment, and submits feedback in the Member Mobile App.
3. The member can view their own submission, and an authorized manager can review it in the Management Portal.

**Related Requirements:** PRD-FR-007, PRD-FR-008, PRD-FR-016, PRD-FR-017, PRD-NFR-001

## 11. Feature Breakdown

### FEAT-001 — Memberships and Branch Administration

- **Summary:** Centralize member records, plans, branch eligibility, and launch data import.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-001, PRD-FR-002, PRD-FR-012, PRD-NFR-001

### FEAT-002 — Payments and Closeout

- **Summary:** Confirm online renewals, record in-person payments, and track closeout discrepancies.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-003, PRD-FR-004, PRD-FR-005, PRD-NFR-002

### FEAT-003 — Classes and Trainer Schedules

- **Summary:** Publish group classes, show trainer assignments, and manage bookings within capacity.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-006, PRD-FR-007

### FEAT-004 — QR Check-In

- **Summary:** Verify member entry through staff-scanned QR codes and branch eligibility checks.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-008, PRD-NFR-001

### FEAT-005 — Trainer Commissions

- **Summary:** Calculate and report commissions for completed group classes.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-009

### FEAT-006 — Member Notifications

- **Summary:** Email members about upcoming membership expiry using one manager-configurable schedule across branches and plans, and email members about class booking updates.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-010

### FEAT-007 — Management Reporting

- **Summary:** Deliver operational views first and deeper real-time reporting later.
- **Priority:** Must — operational views in the first release; deeper reporting in the later phase
- **Related Requirements:** PRD-FR-011, PRD-FR-013, PRD-NFR-001

### FEAT-008 — Leads and Business Automation

- **Summary:** Track prospects centrally and automate agreed workflows.
- **Priority:** Must — later phase
- **Related Requirements:** PRD-FR-014, PRD-FR-015, PRD-NFR-001

### FEAT-009 — Member Ratings and Feedback

- **Summary:** Record completed personal training sessions and collect private ratings and optional comments on eligible classes, sessions, and facilities for authorized managers to review.
- **Priority:** Must — first release
- **Related Requirements:** PRD-FR-007, PRD-FR-008, PRD-FR-016, PRD-FR-017, PRD-NFR-001

## 12. Constraints

- CON-001 — The client is a small business. No fixed go-live deadline or budget cap has been set.
- CON-002 — All launch branches share one country and currency. Provider selection and applicable payment, privacy, and notification obligations depend on the launch jurisdiction (OQ-006).
- CON-003 — At launch, online renewals are member-initiated, card-terminal payments are recorded rather than processed by the gym platform, QR check-in is staff-operated, and outbound member notifications use email only.
- CON-004 — Only member profiles, current memberships, and upcoming bookings migrate. Older history remains in the legacy tools.

## 13. Risks

Impact and likelihood are initial planning estimates (assumption).

| ID | Risk | Impact | Likelihood | Mitigation |
|---|---|---|---|---|
| RISK-001 | Inconsistent legacy records cause incorrect expiry dates, branch access, or class rosters. | High | Medium | Dry-run the import and resolve duplicate or unmapped records before cutover. |
| RISK-002 | Cash totals, terminal batches, and provider settlements use different timing, creating apparent variances. | High | Medium | Agree comparison rules by payment method and keep the observed totals and explanations with the closeout. |
| RISK-003 | A network or scanner failure prevents staff from verifying entry at the desk. | High | Medium | Test at launch sites and agree a staff fallback before rollout. |
| RISK-004 | Ambiguous completion or rate-change rules cause trainer commission disputes. | Medium | Medium | Agree completion authority and rate rules; verify that each commission traces to a completed class. |

## 14. Open Questions

Owners below are proposed decision roles (assumption). Milestones indicate when each decision is needed, not committed dates.

| ID | Question | Owner | Status | Decision/Due Date |
|---|---|---|---|---|
| OQ-001 | What pre-launch measurement window and branch cohort will establish the weekly reconciliation baseline, and what reduction and post-launch evaluation window will define success? | Operations lead | Open | Baseline protocol before launch; target after baseline |
| OQ-002 | Which membership terms and prices launch, how do early or expired renewals set the new term, and how do refunds, reversals, or disputed payments affect membership status? | Business owner | Open | Before membership and payment implementation |
| OQ-003 | What are the booking eligibility rules for classes after membership expiry, and what cancellation, no-show, and schedule-conflict rules apply? | Operations lead | Open | Before booking implementation |
| OQ-004 | Who confirms and corrects class completion, which rate applies after a rate change or trainer substitution, and is one-on-one scheduling needed independently of commissions? | Gym manager | Open | Before schedule and commission implementation |
| OQ-005 | Which booking changes trigger emails, and how should staff handle undeliverable email? | Member operations lead | Open | Before notification implementation |
| OQ-006 | What are the launch country, currency, and payment provider, and what payment, tax, privacy, notification, and data retention obligations apply? | Business owner | Open | Before provider commitment and compliance sign-off |
| OQ-007 | Which branches go live first, what mobile platforms and staff devices are supported, and what legacy access, import sign-off, and cutover process will be used? | Rollout lead | Open | Before rollout planning is finalized |
| OQ-008 | What is the role and branch permission matrix, who can adjust payments or resolve discrepancies, and what are the closeout comparison rules by payment method? | Operations lead | Open | Before access and closeout testing |
| OQ-009 | Which deeper metrics are required, and what reporting freshness and operating load must the later phase support? | Management sponsor | Open | Before later-phase reporting specification |
| OQ-010 | What lead stages, capture sources, assignment rules, and conversion steps should be supported? | Sales lead | Open | Before later-phase lead specification |
| OQ-011 | Which operations should be automated first, with what triggers, exceptions, and escalation paths? | Operations lead | Open | Before later-phase automation specification |
| OQ-012 | What QR validity, repeat-scan behavior, manual lookup, and outage fallback should the front desk use? | Operations lead | Open | Before QR workflow sign-off |
| OQ-013 | What launch volumes, response-time expectations, supported accessibility standard, and availability or recovery targets apply across the three apps? | Product and technical leads | Open | Before launch quality criteria are finalized |
| OQ-014 | What reminder lead times should be configured at launch, what limits apply to lead times, what send time and time zone determine when a reminder is due, and how should same-day schedule edits or missed sends be handled? | Member operations lead | Open | Before expiry reminder implementation |
| OQ-015 | Which comparable membership cohorts, data sources, and measurement windows will be used for KPI-002, and what increase in on-time renewals will define success? | Member operations lead | Open | Measurement protocol before reminder rollout; target after baseline |
| OQ-016 | Can members submit again for the same class, session, or facility, edit or withdraw submitted feedback, and submit after an eligibility window has elapsed? | Member operations lead | Open | Before feedback implementation |
| OQ-017 | Is a facility rated as a whole branch or as a separately listed facility within a branch, and which managers are authorized to review each submission? | Operations lead | Open | Before feedback implementation |
| OQ-018 | Which staff roles can record or correct completed personal training sessions, what session details identify the record to the member, and how should corrections affect feedback already submitted? | Gym manager | Open | Before personal training session recording implementation |

## 15. Release and Rollout Considerations

- **Target Release:** First release launches all three apps with core operations. Later phase adds deeper real-time reporting, leads, and automation. No launch date is committed.
- **Rollout Approach:** Phase delivery by capability. Confirm the initial branch cohort and sequence under OQ-007. Before go-live, verify that a renewal, booking, check-in, and branch closeout can be completed across the three apps using the same records.
- **Migration Considerations:** Dry-run the import, review exceptions, and verify member-to-membership and booking-to-class links before cutover. Retain legacy access to older history under the agreed process.
- **Training/Support Considerations:** (assumption) Train front-desk staff on payment recording, closeout, and QR exceptions; trainers on schedules and class completion; and managers on plan access, rates, and reporting. Give members instructions for renewal, booking, and QR check-in.

## 16. Definition of Product Success

The product is successful when:

- Comparable pre- and post-launch measurements show that weekly front-desk reconciliation time meets the reduction target agreed for KPI-001.
- Members can renew, book eligible classes, and check in through the first-release workflows; staff and managers can trace the same activity and resolve branch discrepancies without re-entering it in separate tools.
- All Must-priority requirements are accepted for their respective releases.
- Required quality, security, and compliance outcomes are evidenced.
- Comparable pre- and post-rollout measurements show that on-time membership renewals meet the improvement target agreed for KPI-002.
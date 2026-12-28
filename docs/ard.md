# Architecture Requirements Document (ARD)

## Document Metadata

- **Product/Application:** Multi-Branch Gym Management Platform
- **Version:** 1.2

---

## 1. Architecture Summary

The three React applications share one modular Python backend using FastAPI and one managed PostgreSQL system of record. The Member Mobile App and Front-Desk/Trainer App are installable web apps; the Management Portal is a browser app. A separate Python worker uses PostgreSQL for durable jobs and recovery of missed payment confirmations. Keeping memberships, payments, bookings, and check-ins in one transactional system reduces the need for staff to reconcile the same activity across tools.

The first release includes core operations, basic reports, and private member ratings and feedback. Members can see membership expiry and booking status in the Member Mobile App; the platform does not send expiry reminders or class booking notifications. Deeper real-time reporting, lead management, and broader automation remain later-phase capabilities. Launch readiness depends on validating camera scanning on supported staff devices, confirming payment and migration behavior, and meeting numeric service targets derived from branch traffic and outage tolerance.

## 2. Architecture Drivers

- PRD-FR-001, PRD-FR-002, PRD-FR-008 — Enforce plan-based branch eligibility from current membership records, including at the point of QR verification.
- PRD-FR-003, PRD-FR-004, PRD-FR-005 — Distinguish confirmed online payments from staff-recorded payments, apply each paid renewal once, and preserve original transaction amounts during closeout.
- PRD-FR-006, PRD-FR-007, PRD-FR-009 — Keep trainer schedules and rosters consistent; prevent overbooking and duplicate commissions.
- PRD-FR-002, PRD-FR-006, PRD-FR-007, PRD-FR-011 — Show current membership expiry and booking status in the Member Mobile App without reminders or notifications; report operational metrics from shared records.
- PRD-FR-012 — Migrate current operational records and leave older history accessible in legacy tools.
- PRD-FR-013, PRD-FR-014, PRD-FR-015 — Preserve a path to later reporting, lead management, and automation without making them launch dependencies.
- PRD-NFR-001, PRD-NFR-002 — Enforce record and branch authorization server-side and keep full card numbers and card security codes out of the platform.
- CON-001 — Small business; no fixed launch deadline or budget cap. Keep production operations manageable for a small team.
- PRD-FR-016, PRD-FR-017 — Record completed personal training sessions without booking or commission processing; verify feedback eligibility against operational records and restrict submission visibility to the submitting member and authorized managers.

## 3. Architecture Principles

1. Keep operational records authoritative in PostgreSQL. Enforce business invariants at the transaction boundary, not in the user interface.
2. Persist work that must survive a restart, and make repeated requests and external confirmations safe to process.
3. Reuse established repository and platform patterns where appropriate.
4. Keep presentation, orchestration, domain, integration, and persistence concerns separated.

## 4. System Context

### 4.1 Actors

- **Member** — Views membership, starts hosted renewal checkout, books classes, presents a QR code for staff verification, and submits and views their own feedback.
- **Front-desk staff** — Looks up authorized member records, scans codes, records cash and external-terminal payments, performs branch closeout, and records completed personal training sessions when authorized.
- **Trainer** — Views assigned classes; completion access depends on the approved permission matrix.
- **Manager** — Administers authorized branches and plans, manages schedules and commission rates, and reviews reports, discrepancies, and private feedback within authorized scope.
- **Gym account owner / delegated support team** — Owns production accounts / operates under scoped grants, respectively. Support access is not a substitute for application authorization.

### 4.2 External Systems

| ID | System | Purpose | Interface | Owner |
|---|---|---|---|---|
| EXT-001 | Managed cloud and PostgreSQL service | Host applications, runtime, managed database, and backups | HTTPS, PostgreSQL over TLS, cloud control plane | Gym owns production account; provider operates managed services |
| EXT-002 | Managed identity service | Member and employee sign-in; employee MFA | OIDC over HTTPS (assumption; ARC-OQ-001) | Gym owns production account |
| EXT-003 | Online payment provider | Hosted checkout, authoritative payment outcome, missed-confirmation recovery | HTTPS redirect, signed webhook, HTTPS status API | Gym owns merchant account |
| EXT-005 | Legacy tools | Source of migration exports and older history | File export for migration; no live synchronization proposed | Legacy access and export owner TBD (ARC-OQ-006) |
| EXT-006 | External card terminal | Operate in-person card payments independently | No platform integration; authorized staff record completed payments | Terminal account and operational owner TBD (ARC-OQ-009) |

## 5. Technology Stack

| Layer | Technology | Version/Constraint | Rationale |
|---|---|---|---|
| Frontend | React | Use the repository-supported React stack | Standard frontend technology stack for generated applications. |
| Backend | Python with FastAPI | Use the repository-supported FastAPI stack | Standard backend API technology stack for generated applications. |
| Data | Managed PostgreSQL | Supported major version TBD (ARC-OQ-001) | Shared relational records, transactional constraints, durable jobs, and operational reporting without a separate broker at launch. |
| Hosting | Managed cloud platform | Provider, region, and service tiers TBD (ARC-OQ-001); gym-owned production account | Avoids gym-managed servers while preserving ownership and scoped delegation. |
| Background worker | Python | Use the same repository-supported Python runtime as the backend | Share backend domain logic without introducing a second server-side language. |

## 6. Logical Architecture

### 6.1 Components

Repository paths are TBD (ARC-OQ-011); the component boundaries do not prescribe a repository layout.

#### COMP-001 — Member Mobile App

- **Responsibility:** Installable React app for membership, renewals, bookings, QR display, and private feedback. Show current membership expiry and booking status without notifications.
- **Inputs:** Member actions and authenticated API responses.
- **Outputs:** Renewal, booking, QR, and feedback requests; checkout navigation.
- **Dependencies:** COMP-004, EXT-002, EXT-003.
- **Repository Area:** `TBD`

#### COMP-002 — Front-Desk/Trainer App

- **Responsibility:** Installable React app for staff payment records, closeout, camera scanning, trainer schedules, and authorized recording of completed personal training sessions (PRD-FR-016).
- **Inputs:** Employee session, branch selection, scanner input, and staff actions.
- **Outputs:** Verification and operational requests; approved, denied, or unavailable check-in result.
- **Dependencies:** COMP-004, EXT-002, supported camera-capable devices.
- **Repository Area:** `TBD`

#### COMP-003 — Management Portal

- **Responsibility:** React browser app for branch and plan administration, schedules, commissions, reporting, and authorized review of private feedback (PRD-FR-017).
- **Inputs:** Authorized management actions and report filters.
- **Outputs:** Configuration changes and scoped operational views.
- **Dependencies:** COMP-004, EXT-002.
- **Repository Area:** `TBD`

#### COMP-004 — Modular Application API

- **Responsibility:** Enforce identity, role, branch, and domain rules; own synchronous reads and transaction boundaries; receive payment callbacks. Maintain logical modules for membership and access, payments and closeout, scheduling and booking, check-in, commissions, reporting, and feedback (including completed personal training session records under PRD-FR-016 and eligibility and access under PRD-FR-017).
- **Inputs:** Authenticated application requests and signed provider events.
- **Outputs:** Application responses, committed records, audit entries, and durable jobs.
- **Dependencies:** COMP-006, EXT-002, EXT-003.
- **Repository Area:** `TBD`

#### COMP-005 — Background Worker

- **Responsibility:** Claim durable jobs and query the payment provider for unresolved checkout outcomes. Reuse backend domain logic rather than maintain a second payment implementation.
- **Inputs:** Due jobs and provider results.
- **Outputs:** Payment observations, retry state, and actionable failures.
- **Dependencies:** COMP-006, shared backend domain modules, EXT-003.
- **Repository Area:** `TBD`

#### COMP-006 — Transactional Storage

- **Responsibility:** Store operational records, audit entries, and durable jobs; enforce integrity and support backup and recovery.
- **Inputs:** Authorized application, worker, and import transactions.
- **Outputs:** Committed state and branch-scoped report inputs.
- **Dependencies:** EXT-001.
- **Repository Area:** `TBD`

#### COMP-007 — Migration Utility

- **Responsibility:** Validate, map, and import the approved launch records and produce a reconciliation report.
- **Inputs:** Legacy export files and approved mappings.
- **Outputs:** Dry-run exceptions, import counts, and linked records.
- **Dependencies:** EXT-005, COMP-006.
- **Repository Area:** `TBD`

### 6.2 Data Flow

1. Apps sign users in through EXT-002 and call COMP-004. The API resolves the authenticated identity to current platform permissions and applies member ownership and branch scope on reads and writes.
2. For a renewal, the API records a pending attempt and starts provider-hosted checkout. The return page shows status but does not confirm payment. A verified webhook or worker status lookup feeds the same confirmation logic. The transaction records payment and applies renewal at most once.
3. Staff record completed cash or external-terminal payments separately from provider-confirmed payments. Closeout compares branch and period totals with staff-entered observations. Discrepancy resolution is recorded separately from the original amounts.
4. Booking validates membership and branch access, then reserves class capacity and writes the roster entry in one transaction. Class completion records the applicable commission once.
5. A member presents a QR code. The authenticated staff app submits it and the selected branch. The API checks staff scope and current member eligibility before writing a successful check-in. If the API cannot verify, the app shows unavailable, not approved.
6. The Member Mobile App reads current membership expiry and booking status through the API. No expiry reminder schedule or class booking notification jobs are created. The portal reads scoped reports from the same committed operational data.
7. Authorized staff record a completed personal training session for a member without creating a booking or commission. On feedback submission, the API verifies the target and its branch using a completed group class booked by the caller, a completed personal training session recorded for the caller, or a successful check-in by the caller at the facility's branch. It validates the rating and saves the private submission. Only the submitting member and authorized managers can read it (PRD-FR-016, PRD-FR-017).

## 7. Architecture Decisions

### ARD-DEC-001 — One Modular API and Separate Worker

- **Status:** Accepted
- **Related Requirements:** PRD-FR-001, PRD-FR-007, PRD-FR-011

**Decision**

Deploy one modular Python API using FastAPI for all apps and a separate Python background worker. Use managed PostgreSQL as the shared transactional system of record. For launch, query operational data directly with authorized branch and period filters (assumption; validate under ARC-OQ-002).

**Rationale**

The core workflows require shared state and transactional consistency. Separating background execution keeps slow provider calls and retries out of interactive workflows.

**Consequences**

- Logical module boundaries are required even though the modules share one API deployment. Reports and job polling must be included in database load tests.

**Alternatives Considered**

- Independent domain services would add coordination and operations overhead. Managed functions for scheduled work were not selected; the worker is the chosen execution model.

### ARD-DEC-002 — Managed Hosting, Ownership, and Environment Isolation

- **Status:** Accepted
- **Related Requirements:** PRD-FR-012, PRD-NFR-001, PRD-NFR-002

**Decision**

Use managed cloud hosting, with local development and isolated staging and production. The gym owns production cloud, identity, and payment accounts and delegates scoped access. Staging uses separate databases, credentials, and sandbox integrations.

**Rationale**

The gym avoids maintaining servers and retains control of its accounts, while staging can exercise integrations without touching live member records.

**Consequences**

- Provider capabilities, support access, region, and service tiers must be evaluated before production provisioning.

**Alternatives Considered**

- Client-managed infrastructure adds server operations; partner-owned accounts reduce direct gym control.

### ARD-DEC-003 — Installable Apps and Online QR Verification

- **Status:** Accepted
- **Related Requirements:** PRD-FR-008, PRD-NFR-001

**Decision**

Deliver installable React web apps for members and staff and a React browser portal for managers. QR approval requires online API verification; use a separate staff procedure during outages.

**Rationale**

Web distribution avoids app-store overhead, and online verification uses current membership and branch eligibility without distributing offline eligibility data.

**Consequences**

- Verify camera permission, scanning, and the unavailable state on actual supported staff devices. The outage procedure and repeat-scan behavior remain open.

**Alternatives Considered**

- App-store distribution increases release and support work. Offline approvals or provisional records add stale-eligibility and reconciliation risks.

### ARD-DEC-004 — Managed Identity and Platform Authorization

- **Status:** Accepted
- **Related Requirements:** PRD-NFR-001

**Decision**

Use one managed identity provider for members and employees, require employee MFA, and enforce role, ownership, and branch access in the application.

**Rationale**

Managed identity avoids operating credential infrastructure while keeping gym-specific policy in the platform.

**Consequences**

- Employee lifecycle and MFA enforcement must be verified. The platform must not trust a branch selected by the client without checking the caller's grants.

**Alternatives Considered**

- Separate employee and member identity systems add integration work. Application-managed accounts add credential and MFA maintenance.

### ARD-DEC-005 — Hosted Checkout and Verified Confirmation

- **Status:** Accepted
- **Related Requirements:** PRD-FR-003, PRD-FR-004, PRD-FR-005, PRD-NFR-002

**Decision**

Use provider-hosted checkout, signed webhooks, and provider status lookup to recover missed confirmations. Apply only verified successful outcomes matched to the intended renewal, amount, and currency. Use transaction and uniqueness controls to prevent duplicate payment or renewal effects across both confirmation paths.

**Rationale**

Hosted checkout keeps card collection outside the platform. Recovery does not depend on a member returning from checkout or a single webhook delivery.

**Consequences**

- Pending renewals remain visible as pending. Failed or cancelled payments do not extend terms. Refund, reversal, dispute, and branch attribution rules require sign-off.

**Alternatives Considered**

- Polling only would increase routine provider calls; embedded collection adds integration work without a launch requirement.

### ARD-DEC-006 — Durable PostgreSQL Jobs

- **Status:** Accepted
- **Related Requirements:** PRD-FR-003

**Decision**

Persist payment recovery jobs and retries in PostgreSQL. When a business change triggers a job, commit both together.

**Rationale**

Queued work survives a process restart without introducing a separate broker or a gap between committing a business change and recording its job.

**Consequences**

- Worker logic must handle concurrent claims, abandoned jobs, and ambiguous provider responses.

**Alternatives Considered**

- A managed queue plus outbox or a managed workflow service would add another operational dependency at launch.

### ARD-DEC-007 — Append-Only Application Audit Trail

- **Status:** Accepted
- **Related Requirements:** PRD-FR-005, PRD-NFR-001

**Decision**

Store sensitive change history in a dedicated PostgreSQL audit trail. Normal application credentials may append but not update or delete audit records. Reads are restricted; retention is approved before launch.

**Rationale**

Managers need to trace sensitive changes without letting application users rewrite their history.

**Consequences**

- Retention requires a separately authorized process. Application-level append-only controls do not make the trail immutable to privileged database operators.

**Alternatives Considered**

- A separate log store or immutable archive adds infrastructure and has not been selected.

### ARD-DEC-008 — Numeric Launch Targets from Branch Evidence

- **Status:** Accepted
- **Related Requirements:** PRD-FR-007, PRD-FR-008, PRD-FR-011

**Decision**

Set numeric response-time, peak-load, availability, and recovery targets before launch from expected branch traffic and outage tolerance. Validate them with load, availability, and restore evidence as defined in Section 11.

**Rationale**

Provider commitments alone do not describe end-to-end performance at a branch.

**Consequences**

- Service sizing and launch readiness remain conditional on agreed targets and observed results.

**Alternatives Considered**

- Using provider commitments alone would not validate scanner, application, or restore behavior.

## 8. API and Integration Architecture

Operation names and internal contract details below are proposed (assumption; ARC-OQ-011).

### ARD-API-001 — Application API

- **Type:** REST
- **Operation/Topic:** `/api/v1/*` for memberships, renewal attempts, classes, bookings, QR credentials and check-ins, payments, closeouts, commissions, reports, completed personal training sessions, and private feedback.
- **Provider:** COMP-004
- **Consumers:** COMP-001, COMP-002, COMP-003
- **Authentication:** Managed sign-in; API verifies the session or token and enforces platform policy on each request.
- **Versioning:** Versioned API prefix and OpenAPI contract.

**Request/Input Contract**

Typed operation inputs include resource IDs, branch where relevant, and request keys for retriable writes. Caller identity and permissions come from verified server-side context. Staff session recording identifies the member and branch; session details are TBD (ARC-OQ-013). A feedback submission identifies the target type and record and contains a required whole-number rating from 1 to 5 and an optional comment. The API resolves the submitting member, target branch, and eligibility from verified identity and stored records (PRD-FR-016, PRD-FR-017).

**Response/Output Contract**

Return only authorized fields, server-issued identifiers, and explicit business status. QR verification distinguishes approved, denied, and unavailable. A booking response distinguishes a confirmed booking from a full class. Feedback responses expose eligible targets to the member and return stored ratings and comments only to the submitting member or authorized managers.

**Error Handling**

Use stable validation, authorization, conflict, and unavailable error codes. Repeated write requests must not create duplicate records. Do not report an unconfirmed operation as successful when the outcome is unknown. Reject missing or invalid ratings and ineligible targets without saving a submission.

### ARD-API-002 — Payment Provider Integration

- **Type:** REST
- **Operation/Topic:** `POST /integrations/payments/webhook`; provider checkout creation and payment-status lookup via provider API.
- **Provider:** COMP-004 for callback; EXT-003 for checkout and status.
- **Consumers:** EXT-003 for callback; COMP-004 and COMP-005 for provider operations; COMP-001 follows hosted checkout redirect.
- **Authentication:** Signed callbacks verified against the provider contract; scoped secrets for outbound server calls.
- **Versioning:** Pin the provider version or event schema where supported; exact contract TBD (ARC-OQ-001).

**Request/Input Contract**

Correlate provider event and checkout/payment identifiers to a known renewal attempt. Validate event authenticity and match amount, currency, and outcome against the expected transaction before applying renewal.

**Response/Output Contract**

Create a hosted checkout reference, return payment state on lookup, and acknowledge valid callbacks only after durable handling. No card details pass to the gym apps or backend.

**Error Handling**

Reject invalid or mismatched confirmations, monitor unresolved attempts, and retry transient lookup failures. Webhook and lookup races converge on the same payment record; a delayed non-success event must not overwrite confirmed success.

### ARD-API-003 — Durable Work

- **Type:** Queue
- **Operation/Topic:** `postgresql:jobs` for payment recovery.
- **Provider:** COMP-006 for job persistence.
- **Consumers:** COMP-005 claims work produced by COMP-004 or the scheduler.
- **Authentication:** Scoped database credentials.
- **Versioning:** Version job payloads by job type.

**Request/Input Contract**

Job type, payload version, business reference, deduplication key, due time, and retry state. Payment recovery jobs reference the renewal attempt to reconcile through ARD-API-002.

**Response/Output Contract**

Record processing status and the payment recovery outcome.

**Error Handling**

Recover abandoned claims; retry transient failures on a bounded policy; surface permanent failures for review.

### ARD-API-004 — Legacy Import

- **Type:** File
- **Operation/Topic:** `member-profiles`, `current-memberships`, `upcoming-bookings` export batches.
- **Provider:** EXT-005
- **Consumers:** COMP-007
- **Authentication:** Restricted transfer location and authorized import operator (assumption).
- **Versioning:** Freeze per-source field mappings for each signed-off batch.

**Request/Input Contract**

Files carry source identifiers and enough member, plan, branch, and class references to resolve destination records. Formats and field dictionary are TBD (ARC-OQ-006).

**Response/Output Contract**

Report accepted, rejected, duplicate, and unmapped rows and linkage counts for sign-off.

**Error Handling**

Reject bad rows visibly, require review of unresolved mappings, and make reruns idempotent using stable source identities. Do not consume a second class spot on rerun.

## 9. Data Architecture

Classifications are proposed (assumption); retention schedules remain TBD under ARC-OQ-003 unless noted.

### DATA-001 — Branches, Plans, and Access Grants

- **Purpose:** Define branches, plan eligibility, and employee role/branch scope.
- **System of Record:** PostgreSQL; EXT-002 is authoritative for identity and credentials.
- **Classification:** Internal
- **Retention:** TBD (ARC-OQ-003).
- **Key Relationships:** Plans map to eligible branches; employee identities map to authorized roles and branches. Employee-linked grant records are Confidential.

### DATA-002 — Member Profiles and Membership Terms

- **Purpose:** Track member contact information, plan, status, and expiry.
- **System of Record:** PostgreSQL.
- **Classification:** Confidential
- **Retention:** TBD (ARC-OQ-003).
- **Key Relationships:** Profile links to a managed identity and membership terms; each term references a plan and can link to a renewal.

### DATA-003 — Payments and Closeouts

- **Purpose:** Record renewal attempts, confirmed and staff-recorded payments, observed totals, discrepancies, and resolutions.
- **System of Record:** PostgreSQL for the gym ledger and closeouts; EXT-003 for online payment outcomes; EXT-006 remains separate from platform records.
- **Classification:** Restricted
- **Retention:** TBD (ARC-OQ-003); subject to applicable financial and tax obligations.
- **Key Relationships:** Transactions link to member, branch, method, and provider reference where applicable. Closeouts link to branch and period; resolutions do not overwrite originating transactions.

### DATA-004 — Class Sessions, Bookings, and Commissions

- **Purpose:** Track capacity, roster, assignments, completion, and attributable commission.
- **System of Record:** PostgreSQL.
- **Classification:** Confidential
- **Retention:** TBD (ARC-OQ-003).
- **Key Relationships:** Session links to branch and assigned trainer; bookings link members to sessions; earned commission links to one eligible completed group class and its applicable rate.

### DATA-005 — Check-In Events

- **Purpose:** Record successful staff-verified visits.
- **System of Record:** PostgreSQL.
- **Classification:** Confidential
- **Retention:** TBD (ARC-OQ-003).
- **Key Relationships:** Check-in links member, branch, time, and verifying staff context. QR validity and repeat-scan behavior are TBD (ARC-OQ-005).

### DATA-006 — Durable Jobs

- **Purpose:** Preserve due times, retries, deduplication, and processing outcomes independently of worker uptime.
- **System of Record:** PostgreSQL for orchestration; EXT-003 for online payment outcomes.
- **Classification:** Confidential
- **Retention:** TBD (ARC-OQ-003); minimize payloads and retain deduplication state for the agreed replay window.
- **Key Relationships:** Payment recovery jobs reference renewal attempts.

### DATA-007 — Sensitive Change Audit History

- **Purpose:** Trace sensitive administrative actions, including role assignments, payment corrections, and discrepancy resolutions.
- **System of Record:** Dedicated PostgreSQL audit trail.
- **Classification:** Restricted
- **Retention:** Approval required before launch (ARC-OQ-003).
- **Key Relationships:** Entry references actor, action, timestamp, target, applicable branch, and correlation identifier without duplicating secrets or unnecessary personal data.

### DATA-009 — Completed Personal Training Sessions

- **Purpose:** Store staff-recorded completed sessions as feedback targets under PRD-FR-016, independently of booking and commission records.
- **System of Record:** PostgreSQL.
- **Classification:** Confidential
- **Retention:** TBD (ARC-OQ-003).
- **Key Relationships:** Session links to the member, the branch, and the recording staff identity. Member-visible session details and correction policy are TBD (ARC-OQ-013).

### DATA-010 — Private Member Feedback

- **Purpose:** Store the required 1–5 star rating and optional written comment under PRD-FR-017.
- **System of Record:** PostgreSQL.
- **Classification:** Confidential
- **Retention:** TBD (ARC-OQ-003).
- **Key Relationships:** Submission links to its author and exactly one eligible target: a completed group class in DATA-004, a completed personal training session in DATA-009, or a facility associated with the branch of a successful check-in in DATA-005. The target's branch determines management scope. Facility granularity and feedback lifecycle rules are TBD (ARC-OQ-013).

### Data Migration

- **Required:** Yes.
- **Approach:** Dry-run approved exports, map identifiers, reconcile counts and links, and import profiles, current memberships, and upcoming bookings only. Validate branch eligibility, expiry, and class rosters before sign-off. Keep older history in legacy tools. Approve cutover, final change capture, and legacy access under ARC-OQ-006.

## 10. Security Architecture

### ARD-SEC-001 — Identity, Role, and Branch Scope

- **Related Requirements:** PRD-FR-001, PRD-FR-008, PRD-FR-016, PRD-FR-017, PRD-NFR-001

The implementation must:

- Require employee MFA and enforce member ownership, role permissions, and branch scope for API reads and writes, including reports and QR verification.
- Restrict import, audit access, and production support to explicitly authorized roles.
- Enforce staff permission and branch scope for completed personal training session recording. Allow feedback reads only by the submitting member or managers with feedback review permission for the target's branch; staff or trainer access alone does not grant feedback visibility.

The implementation must not:

- Trust client-supplied role or branch claims as authorization, or use UI navigation restrictions as the access-control boundary.

### ARD-SEC-002 — Card Data and Payment Integrity

- **Related Requirements:** PRD-FR-003, PRD-FR-004, PRD-NFR-002

The implementation must:

- Use hosted checkout and validate provider confirmation before applying a renewal. Keep staff-recorded methods distinguishable from online provider payments.
- Review applicable payment, tax, privacy, and data retention obligations for the single launch country and currency before production sign-off (ARC-OQ-003).

The implementation must not:

- Collect or store full card numbers or card security codes in gym records, forms, logs, analytics, or support exports; initiate external-terminal charges; or accept a browser redirect as proof of payment.

### ARD-SEC-003 — Sensitive Data, Secrets, and Audit

- **Related Requirements:** PRD-NFR-001, PRD-NFR-002

The implementation must:

- Encrypt protected data in transit and at rest, isolate environment credentials, and keep restricted audit entries append-only for normal application access.
- Keep protected data out of persistent app caches and exclude credentials and QR values from logs (assumption; ARC-OQ-005 and ARC-OQ-007).

The implementation must not:

- Share production credentials or live member records with development or staging, expose privileged secrets to clients, or allow normal application credentials to modify audit history.

### Security Controls

- **Authentication:** One managed identity provider; employee MFA; validate session or token authenticity and expiry on protected requests.
- **Authorization:** Server-side role, branch, and ownership checks; separate service and privileged operational access.
- **Secrets Management:** Managed cloud secret storage, restricted runtime access, and an approved rotation and emergency revocation process (assumption; ARC-OQ-007).
- **Encryption:** TLS for apps, service integrations, and database connections; managed encryption at rest for database, backups, and any retained import files (assumption; ARC-OQ-007).
- **Audit Logging:** Dedicated restricted PostgreSQL trail; verify that normal application credentials cannot update or delete entries.
- **Dependency/CVE Scanning:** Enforced by BuildIQ's build checks
- **SBOM:** Not in scope for now

## 11. Reliability, Performance, and Scalability

### ARD-OPS-001 — Check-In Response Time and Peak Load

- **Target:** End-to-end scan-to-result latency at the agreed percentile, sustained requests per second, concurrent actors, and error budget at peak branch load: numeric values TBD before launch (ARC-OQ-002).
- **Validation Method:** Measure camera scan to displayed outcome on representative devices and branch networks under mixed QR, booking, payment, reporting, and worker load. Report latency distribution and error rate.

### ARD-OPS-002 — Availability and Recovery

- **Target:** Availability percentage over an agreed observation window, maximum restoration time (RTO), and maximum acceptable data loss (RPO): TBD before launch (ARC-OQ-002).
- **Validation Method:** Measure protected workflow availability with synthetic probes and run a timed restore to an isolated environment; compare restored transaction timestamps with the recovery point. Exercise connectivity loss and verify the scanner shows unavailable, never approved.

### ARD-OPS-003 — Transactional Correctness

- **Target:** Exactly one successful booking for the last available spot, one payment record and one term extension per confirmed renewal, and one commission per eligible completed class, even when requests are repeated or concurrent.
- **Validation Method:** Run concurrent requests and replay provider events, status lookups, and completion events against PostgreSQL. Compare persisted rows, capacity, and term results to expected outcomes.

### ARD-OPS-004 — Background Job Recovery

- **Target:** No committed job is lost on worker restart. Payment recovery lag and terminal failure escalation windows are TBD before launch (ARC-OQ-002).
- **Validation Method:** Interrupt the worker before and after job claim and provider status lookup; restart it and verify retry, deduplication, and visibility of unresolved attempts.

### ARD-OPS-005 — Later-Phase Report Freshness

- **Target:** Maximum source-commit-to-report lag at agreed load, TBD before later-phase reporting design (ARC-OQ-010).
- **Validation Method:** Timestamp representative source changes and verify their first appearance in authorized branch and consolidated views under the agreed load.

## 12. Observability

The proposed baseline and ownership are tracked in ARC-OQ-007.

- **Logging:** Structured logs for API and worker outcomes, job retries, payment confirmation, and import summaries; operational logs remain separate from audit history.
- **Metrics:** API latency and errors, QR verification latency and unavailable rate, database connections and contention, overdue jobs and failures, aged pending payments, and availability probes.
- **Tracing:** Correlate API requests, checkout attempts, provider callbacks, and job runs with non-sensitive identifiers; keep enough context to diagnose a failed renewal.
- **Alerting:** Alert on service unavailability, persistent database problems, stalled jobs, and aged payment attempts; route to the agreed support owner using thresholds tied to Section 11.
- **Sensitive Data Restrictions:** Omit card data, tokens, secrets, raw QR values, full webhook bodies, private feedback content, and unnecessary member identifiers or contact details from telemetry.

## 13. Deployment Architecture

- **Environments:** Local development, isolated staging, and production. Staging and production use separate databases and credentials; staging uses sandbox integrations and synthetic or approved non-production data.
- **Deployment Model:** Managed hosting for React interfaces, separately runnable Python processes for the FastAPI API and background worker, and managed PostgreSQL. Production accounts are gym-owned with scoped delegated access. No application email provider, credentials, or sending jobs are required.
- **Configuration Management:** Keep environment-specific endpoints and non-secret settings separate from secrets. Store secrets in the managed secret service (assumption).
- **Rollback:** Not in scope for now
- **Infrastructure as Code:** Not in scope for now

## 14. Testing Architecture

Required test levels:

- **Unit tests:** Exercise eligibility, amount matching, renewal state transitions, commission rules, and validation of feedback ratings and target types.
- **Integration tests:** Use PostgreSQL to verify capacity, idempotency, closeout preservation, branch filters, audit restrictions, and durable jobs. Verify feedback eligibility against completed class bookings, member-specific completed training sessions, and successful same-branch check-ins. Verify completed personal training records do not generate group-class commissions.
- **Contract tests:** Verify OpenAPI contracts, provider webhook and status mapping, and legacy file mappings.
- **End-to-end tests:** Complete renewal, booking, staff QR scan, and closeout across the three apps; exercise camera permission denial, network loss, and missed confirmation. Verify membership expiry and booking status are visible in the Member Mobile App without creating reminder or notification jobs. Record a completed personal training session without booking, submit feedback for each eligible target type, and verify member and manager views (PRD-FR-016, PRD-FR-017).
- **Security tests:** Verify employee MFA, cross-member and cross-branch denial, protected audit access, and absence of card data in records and logs. Verify that other members, staff and trainers without review permission, and managers outside the target branch scope cannot read private feedback through the API.
- **Performance tests:** Validate the targets and recovery scenarios in Section 11 under the agreed launch load.

Minimum quality expectations:

- **Coverage Threshold:** Enforced by BuildIQ's build checks
- **Blocking Security Severity:** Enforced by BuildIQ's build checks
- **Required Build/Lint Checks:** Enforced by BuildIQ's build checks

## 15. Architecture Constraints

- ARC-CON-001 — The implementation must follow the mandated technology stack in Section 5: React for all three frontend apps, Python with FastAPI for the backend API, and Python for the background worker.
- ARC-CON-002 — All launch branches share one country and currency. Confirm applicable payment, tax, privacy, and retention obligations for that jurisdiction before launch. Card collection stays with the online provider; the gym platform does not store full card numbers or card security codes.
- ARC-CON-003 — The launch supports manual online renewal, recorded cash and external-terminal payments, staff-scanned online QR verification, and group-class commissions. No recurring payments, terminal integration or automatic settlement matching, gates, waitlists, membership expiry reminders or reminder schedules, class booking notifications, or application email delivery at launch. Membership expiry and booking status remain visible in the Member Mobile App.
- ARC-CON-004 — Migrate only member profiles, current memberships, and upcoming bookings. Keep older history available in the legacy tools.
- ARC-CON-005 — Production accounts belong to the gym; staged tests use separate credentials, database, and sandbox integrations. No fixed budget cap or go-live date has been set.
- ARC-CON-006 — Deeper real-time reporting, lead management, and broader automation are not first-release gates. One-on-one commissions are out of launch scope; whether independent one-on-one scheduling is required remains open.
- ARC-CON-007 — First-release feedback is private. Completed personal training records support feedback without adding personal training booking (PRD-FR-016, PRD-FR-017).

## 16. Risks and Trade-offs

| ID | Risk/Trade-off | Impact | Mitigation |
|---|---|---|---|
| ARC-RISK-001 | Browser camera or branch connectivity fails | Front desk cannot verify entry | Test supported devices and branch networks; show unavailable and rehearse the separate staff procedure |
| ARC-RISK-002 | Reports and worker polling contend with booking and check-in | Higher latency or capacity failures | Include reports and jobs in mixed-load testing; tune indexes, connection limits, and job batching before increasing infrastructure complexity |
| ARC-RISK-003 | Provider confirmation is delayed or arrives over both paths | Stale pending state or incorrect renewal if duplicated | Use signed webhooks, status recovery, and one idempotent confirmation transaction; monitor aged attempts |
| ARC-RISK-005 | Legacy mismatches or incompatible payment cutoff times | Invalid eligibility, incorrect rosters, or misleading closeout variances | Dry-run migration and reconcile mappings; validate comparison rules by method and retain observations separately from transactions |
| ARC-RISK-006 | Class completion or rate changes are ambiguous | Disputed commission amounts | Agree completion authority, correction workflow, and effective rate policy; trace each result to its source class |
| ARC-RISK-007 | Feedback eligibility or review scope is derived from client input rather than stored records | Ineligible submissions or disclosure of private ratings and comments | Verify eligibility server-side and test access as the submitting member, authorized manager, and out-of-scope callers |

## 17. Open Architecture Questions

Owners are proposed roles (assumption). Due milestones are sequencing requirements, not committed dates.

| ID | Question | Owner | Status | Decision/Due Date |
|---|---|---|---|---|
| ARC-OQ-001 | Select cloud, region, tiers, supported PostgreSQL major version, identity/payment providers and provider contracts. Confirm launch country and currency. | Gym account owner and technical lead | Open | Before provisioning and provider commitment |
| ARC-OQ-002 | Set numeric targets for peak volumes, QR latency, errors, availability, RTO/RPO, and job age; agree workload and accessibility standard. Define the reconciliation baseline collection and success review with operations. | Technical and operations leads | Open | Before launch validation; baseline measured before go-live |
| ARC-OQ-003 | Confirm legal obligations, data classifications, retention and deletion schedules for operational data, audit, logs, imports, and backups. | Gym owner and compliance lead | Open | Before production data approval |
| ARC-OQ-005 | Confirm supported app platforms and staff devices, QR validity and repeat-scan rules, manual lookup, and outage procedure. | Front-desk operations lead | Open | Before QR workflow sign-off |
| ARC-OQ-006 | Confirm launch branch order, legacy export owner, formats and mappings, final import timing, exception acceptance, cutover sign-off, and access to older history. | Rollout lead | Open | Before final migration rehearsal |
| ARC-OQ-007 | Confirm the permission matrix, identity enrollment and revocation, observability tooling and alert routing, and cloud encryption, secrets, and key access controls. | Security and support leads | Open | Before production access and readiness review |
| ARC-OQ-008 | Confirm membership pricing and term rules, renewal and reversal behavior, class eligibility at expiry, booking cancellation and conflict rules, class completion authority, commission rate and substitution rules, and independent one-on-one scheduling scope. | Business owner and gym manager | Open | Before implementing affected domain rules |
| ARC-OQ-009 | Confirm branch attribution for online payments, terminal ownership, closeout source and period rules per method, and who can correct payments or resolve discrepancies. | Finance and operations leads | Open | Before payment and closeout sign-off |
| ARC-OQ-010 | Define later report metrics, freshness and load; lead sources, ownership and stages; and automation triggers, exceptions, and escalation. | Management sponsor | Open | Before later-phase architecture refinement |
| ARC-OQ-011 | Assign repository areas and finalize API routes, schemas, versioning, and app/API origin and session configuration. | Technical lead | Open | Before implementation scaffolding |
| ARC-OQ-013 | Confirm whether a facility is a branch or a separately listed facility, feedback resubmission/edit/withdrawal and eligibility windows, manager review grants, and personal training session fields, recording permissions, and correction effects on existing feedback (OQ-016, OQ-017, OQ-018). | Operations and technical leads | Open | Before feedback and personal training record implementation |

## 18. Feature Mapping

Later-phase mappings identify current architectural touchpoints, not a commitment to a later-phase deployment design.

| Feature | Relevant Components | Decision IDs | Interface IDs | Security IDs |
|---|---|---|---|---|
| FEAT-001 | COMP-001, COMP-002, COMP-003, COMP-004, COMP-006, COMP-007 | ARD-DEC-001, ARD-DEC-002, ARD-DEC-004 | ARD-API-001, ARD-API-004 | ARD-SEC-001, ARD-SEC-003 |
| FEAT-002 | COMP-001, COMP-002, COMP-003, COMP-004, COMP-005, COMP-006 | ARD-DEC-005, ARD-DEC-006, ARD-DEC-007 | ARD-API-001, ARD-API-002, ARD-API-003 | ARD-SEC-001, ARD-SEC-002, ARD-SEC-003 |
| FEAT-003 | COMP-001, COMP-002, COMP-003, COMP-004, COMP-006 | ARD-DEC-001, ARD-DEC-008 | ARD-API-001 | ARD-SEC-001 |
| FEAT-004 | COMP-001, COMP-002, COMP-004, COMP-006 | ARD-DEC-003, ARD-DEC-004, ARD-DEC-008 | ARD-API-001 | ARD-SEC-001, ARD-SEC-003 |
| FEAT-005 | COMP-002, COMP-003, COMP-004, COMP-006 | ARD-DEC-001, ARD-DEC-004, ARD-DEC-007 | ARD-API-001 | ARD-SEC-001, ARD-SEC-003 |
| FEAT-007 | COMP-003, COMP-004, COMP-006 | ARD-DEC-001, ARD-DEC-004, ARD-DEC-008 | ARD-API-001 | ARD-SEC-001, ARD-SEC-003 |
| FEAT-008 | COMP-003, COMP-004, COMP-005, COMP-006 | ARD-DEC-001, ARD-DEC-004, ARD-DEC-006 | ARD-API-001, ARD-API-003 | ARD-SEC-001, ARD-SEC-003 |
| FEAT-009 | COMP-001, COMP-002, COMP-003, COMP-004, COMP-006 | ARD-DEC-001, ARD-DEC-004 | ARD-API-001 | ARD-SEC-001, ARD-SEC-003 |
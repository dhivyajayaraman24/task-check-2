<!-- sha256:d5b46be5f666382985d78e9f98fac03cdd08d497621979bade93527c759c9a8c -->

## Navigation
- Management portal: Operational reports, Branches, Membership plans, Class schedule, Commissions, Expiry reminders, Launch import, Member feedback
- Member app: Membership, Classes, Check-in code, Email updates, Private feedback
- Front desk app: Members, Transactions, Branch closeout, QR check-in, Personal training
- Trainer app: My schedule

## Screen: Operational reports · Memberships (`reports--memberships`)
- heading: Operational reports
- heading: Membership terms in period
- heading: Report scope
- heading: Memberships records
- field: Branch (select): Consolidated · all authorized branches, Riverside, North Loop
- field: Period start (date, required)
- field: Period end (date, required)
- field: Status (select): All statuses, Active, Expired, Upcoming
- action: Apply filters
- table: Memberships records: Member, Branch, Plan, Term start, Expiry, Status
- statuses: Active, Expired
- personas: Manager

## Screen: Operational reports · Payments (`reports--payments`)
- heading: Operational reports
- heading: Payment total
- heading: Report scope
- heading: Payments records
- field: Branch (select): Consolidated · all authorized branches, Riverside, North Loop
- field: Period start (date, required)
- field: Period end (date, required)
- field: Status (select): All statuses, Confirmed, Recorded
- action: Apply filters
- table: Payments records: Reference, Date, Member, Branch, Method, Amount, Source
- statuses: Provider confirmed, Staff recorded
- personas: Manager

## Screen: Operational reports · Bookings (`reports--bookings`)
- heading: Operational reports
- heading: Bookings
- heading: Report scope
- heading: Bookings records
- field: Branch (select): Consolidated · all authorized branches, Riverside, North Loop
- field: Period start (date, required)
- field: Period end (date, required)
- field: Status (select): All statuses, Booked, Cancelled
- action: Apply filters
- table: Bookings records: Booked on, Member, Class, Branch, Status
- statuses: Booked
- personas: Manager

## Screen: Operational reports · Check-ins (`reports--check-ins`)
- heading: Operational reports
- heading: Approved check-ins
- heading: Report scope
- heading: Check-ins records
- field: Branch (select): Consolidated · all authorized branches, Riverside, North Loop
- field: Period start (date, required)
- field: Period end (date, required)
- field: Status (select): All statuses, Approved
- action: Apply filters
- table: Check-ins records: Time, Member, Branch, Result
- statuses: Approved
- personas: Manager

## Screen: Operational reports · Discrepancies (`reports--discrepancies`)
- heading: Operational reports
- heading: Discrepancies
- heading: Report scope
- heading: Discrepancies records
- field: Branch (select): Consolidated · all authorized branches, Riverside, North Loop
- field: Period start (date, required)
- field: Period end (date, required)
- field: Status (select): All statuses, Open, Resolved
- action: Apply filters
- table: Discrepancies records: Period, Branch, Method, Recorded, Observed, Variance, Note, Resolution
- statuses: Open
- personas: Manager

## Screen: Operational reports · Commissions (`reports--commissions`)
- heading: Operational reports
- heading: Commission total
- heading: Report scope
- heading: Commissions records
- field: Branch (select): Consolidated · all authorized branches, Riverside, North Loop
- field: Period start (date, required)
- field: Period end (date, required)
- field: Status (select): All statuses, Completed
- action: Apply filters
- table: Commissions records: Date, Class, Branch, Trainer, Commission
- personas: Manager

## Screen: Branches (`branches`)
- heading: Branches
- heading: Riverside
- heading: North Loop
- action: Add branch
- action: Edit branch
- dialogs: add-branch, edit-branch
- personas: Manager

## Screen: Membership plans (`plans`)
- heading: Membership plans
- heading: Riverside Monthly
- heading: North Loop Monthly
- heading: All Branch Monthly
- action: Add plan
- action: Edit plan
- dialogs: add-plan, edit-plan
- personas: Manager

## Screen: Class schedule (`schedule`)
- heading: Class schedule
- action: Publish class
- action: View class
- table: Class schedule: Class, Branch, Date and time, Trainer, Booked / capacity, Status
- statuses: Scheduled, Completed, Cancelled
- dialogs: publish-class
- personas: Manager

## Screen: Expiry reminders (`reminders`)
- heading: Expiry reminders
- action: Add reminder
- action: Edit
- action: Remove
- table: Expiry reminder schedule: Send before expiry, Channel, Actions
- dialogs: add-reminder, edit-reminder, remove-reminder
- personas: Manager

## Screen: Launch import (`migration`)
- heading: Launch import
- heading: Migration dry run
- dialogs: import-records
- personas: Manager

## Screen: Member feedback (`feedback-review`)
- heading: Member feedback
- personas: Manager

## Screen: Membership (`membership`)
- heading: Membership
- heading: Riverside Monthly
- heading: Upcoming bookings
- heading: Mobility flow
- heading: Check-in code
- heading: Renewal history
- action: Renew membership
- action: View timetable
- action: View class
- action: Show QR code
- table: Renewal history: Date, Amount, Outcome
- statuses: Active, Confirmed
- dialogs: renew-membership, online-payment
- personas: Member

## Screen: Classes · Timetable (`classes--timetable`)
- heading: Classes
- heading: Strength circuit
- heading: Mobility flow
- heading: Studio ride
- heading: Conditioning
- field: Branch (select): All branches, Riverside, North Loop
- action: View class
- statuses: 2 places left, Booked, Full, Not eligible
- personas: Member

## Screen: Classes · My bookings (`classes--bookings`)
- heading: Classes
- heading: Mobility flow
- action: View class
- statuses: Booked
- personas: Member

## Screen: Check-in code (`check-in-code`)
- heading: Check-in code
- heading: Maya Chen
- heading: Branch access
- statuses: Active
- personas: Member

## Screen: Email updates (`member-emails`)
- heading: Email updates
- heading: Email address
- heading: Recent emails
- table: Recent emails: Date, Subject, Branch
- personas: Member

## Screen: Private feedback (`feedback`)
- heading: Private feedback
- heading: Leave feedback
- heading: My feedback
- personas: Member

## Screen: Members (`members`)
- heading: Members
- action: Add member
- action: View member
- table: Members: Member, Membership plan, Status, Expires
- statuses: Active, Expired
- dialogs: add-member
- personas: Front-Desk Staff

## Screen: Transactions (`transactions`)
- heading: Transactions
- action: Record payment
- table: Transactions: Reference, Date, Member, Branch, Method, Amount, Source
- statuses: Provider confirmed, Staff recorded
- dialogs: record-payment
- personas: Front-Desk Staff

## Screen: Branch closeout · Payment totals (`closeout--totals`)
- heading: Branch closeout
- field: Closeout date (date, required)
- action: Compare totals
- table: Closeout totals: Payment method, Recorded, Observed, Variance
- dialogs: flag-discrepancy, resolve-discrepancy
- personas: Front-Desk Staff

## Screen: Branch closeout · Discrepancies (`closeout--discrepancies`)
- heading: Branch closeout
- action: Resolve
- table: Discrepancies: Period, Branch, Method, Recorded, Observed, Variance, Note, Resolution, Action
- statuses: Open
- dialogs: flag-discrepancy, resolve-discrepancy
- personas: Front-Desk Staff

## Screen: QR check-in (`scanner`)
- heading: QR check-in
- heading: Branch
- personas: Front-Desk Staff

## Screen: Personal training (`personal-training`)
- heading: Personal training
- action: Record completed session
- dialogs: record-personal-training
- personas: Front-Desk Staff

## Screen: Member details (`member-detail`)
- heading: Maya Chen
- heading: Membership
- heading: Member profile
- action: Back to members
- action: Edit profile
- action: Assign membership
- statuses: Active
- dialogs: edit-member, assign-membership
- personas: Front-Desk Staff

## Screen: My schedule (`trainer-schedule`)
- heading: My schedule
- action: View class
- table: Class schedule: Class, Branch, Date and time, Trainer, Booked / capacity, Status
- statuses: Scheduled, Completed, Cancelled
- personas: Trainer

## Screen: Commissions (`commissions`)
- heading: Commissions
- heading: Total earned
- heading: Eligible completed classes
- heading: Current configured rate
- action: Configure rate
- action: View commission
- table: Commissions: Completed class, Date, Branch, Trainer, Commission
- dialogs: commission-rate
- personas: Manager, Trainer

## Screen: Class details (`class-detail`)
- heading: Strength circuit
- heading: Session details
- heading: Class roster
- heading: Your booking
- action: Back to schedule
- action: Edit class
- action: Back to classes
- action: Book class
- table: Class roster: Member, Status
- statuses: Scheduled, Booked
- dialogs: edit-class, complete-class, book-class
- personas: Manager, Member, Trainer

## Screen: Commission details (`commission-detail`)
- heading: Commission details
- heading: Commission source
- action: Back to commissions
- action: View completed class
- personas: Manager, Trainer

## Dialog: Add branch (`add-branch`)
- screen: branches
- heading: Add branch
- field: Branch name (text, required)
- action: Close dialog
- action: Cancel
- action: Add branch
- footer: Cancel, Add branch
- personas: Manager

## Dialog: Edit branch (`edit-branch`)
- screen: branches
- heading: Edit branch
- field: Branch name (text, required)
- action: Close dialog
- action: Cancel
- action: Save branch
- footer: Cancel, Save branch
- personas: Manager

## Dialog: Add plan (`add-plan`)
- screen: plans
- heading: Add plan
- field: Plan name (text, required)
- field: Price (USD) (number, required)
- field: Riverside (checkbox)
- field: North Loop (checkbox)
- action: Close dialog
- action: Cancel
- action: Add plan
- footer: Cancel, Add plan
- personas: Manager

## Dialog: Edit plan (`edit-plan`)
- screen: plans
- heading: Edit plan
- field: Plan name (text, required)
- field: Price (USD) (number, required)
- field: Riverside (checkbox)
- field: North Loop (checkbox)
- action: Close dialog
- action: Cancel
- action: Save plan
- footer: Cancel, Save plan
- personas: Manager

## Dialog: Publish class (`publish-class`)
- screen: schedule
- heading: Publish class
- field: Class name (text, required)
- field: Branch (select, required): Riverside, North Loop
- field: Date (date, required)
- field: Time (UTC) (time, required)
- field: Capacity (number, required)
- field: Assigned trainer (select, required): Ellis Brooks, Avery Morgan
- action: Close dialog
- action: Cancel
- action: Publish class
- footer: Cancel, Publish class
- personas: Manager

## Dialog: Edit class (`edit-class`)
- screen: class-detail
- heading: Edit class
- field: Class name (text, required)
- field: Branch (select, required): Riverside, North Loop
- field: Date (date, required)
- field: Time (UTC) (time, required)
- field: Capacity (number, required)
- field: Assigned trainer (select, required): Ellis Brooks, Avery Morgan
- action: Close dialog
- action: Cancel
- action: Save class
- footer: Cancel, Save class
- personas: Manager

## Dialog: Record completion (`complete-class`)
- screen: class-detail
- heading: Record completion
- action: Close dialog
- action: Cancel
- action: Record completion
- footer: Cancel, Record completion
- personas: Manager

## Dialog: Configure commission rate (`commission-rate`)
- screen: commissions
- heading: Configure commission rate
- field: Rate per completed group class (USD) (number, required)
- action: Close dialog
- action: Cancel
- action: Save commission rate
- footer: Cancel, Save commission rate
- personas: Manager

## Dialog: Add reminder (`add-reminder`)
- screen: reminders
- heading: Add reminder
- field: Days before expiry (number, required)
- action: Close dialog
- action: Cancel
- action: Add reminder
- footer: Cancel, Add reminder
- personas: Manager

## Dialog: Edit reminder (`edit-reminder`)
- screen: reminders
- heading: Edit reminder
- field: Days before expiry (number, required)
- action: Close dialog
- action: Cancel
- action: Save reminder
- footer: Cancel, Save reminder
- personas: Manager

## Dialog: Remove reminder (`remove-reminder`)
- screen: reminders
- heading: Remove reminder
- action: Close dialog
- action: Cancel
- action: Remove reminder
- footer: Cancel, Remove reminder
- personas: Manager

## Dialog: Import validated records (`import-records`)
- screen: migration
- heading: Import validated records
- action: Close dialog
- action: Cancel
- action: Import validated records
- footer: Cancel, Import validated records
- personas: Manager

## Dialog: Renew membership (`renew-membership`)
- screen: membership
- heading: Renew membership
- action: Close dialog
- action: Cancel
- action: Continue to payment
- footer: Cancel, Continue to payment
- personas: Member

## Dialog: Online payment (`online-payment`)
- screen: membership
- heading: Online payment
- action: Close dialog
- action: Cancel
- action: Apply payment outcome
- footer: Cancel, Apply payment outcome
- personas: Member

## Dialog: Book class (`book-class`)
- screen: class-detail
- heading: Book class
- action: Close dialog
- action: Cancel
- action: Confirm booking
- footer: Cancel, Confirm booking
- personas: Member

## Dialog: Add member (`add-member`)
- screen: members
- heading: Add member
- field: Full name (text, required)
- field: Email (email, required)
- field: Branch (select, required): Riverside
- action: Close dialog
- action: Cancel
- action: Add member
- footer: Cancel, Add member
- personas: Front-Desk Staff

## Dialog: Edit member profile (`edit-member`)
- screen: member-detail
- heading: Edit member profile
- field: Full name (text, required)
- field: Email (email, required)
- action: Close dialog
- action: Cancel
- action: Save profile
- footer: Cancel, Save profile
- personas: Front-Desk Staff

## Dialog: Assign membership (`assign-membership`)
- screen: member-detail
- heading: Assign membership
- field: Membership plan (select, required): Riverside Monthly, North Loop Monthly, All Branch Monthly
- field: Term start (date, required)
- field: Expiry date (date, required)
- action: Close dialog
- action: Cancel
- action: Save membership
- footer: Cancel, Save membership
- personas: Front-Desk Staff

## Dialog: Record payment (`record-payment`)
- screen: transactions
- heading: Record payment
- field: Member (select, required): Maya Chen, Noah Patel, Zoe Davis
- field: Payment method (select, required): Cash, External card terminal
- field: Amount (USD) (number, required)
- action: Close dialog
- action: Cancel
- action: Record payment
- footer: Cancel, Record payment
- personas: Front-Desk Staff

## Dialog: Flag discrepancy (`flag-discrepancy`)
- screen: closeout
- heading: Flag discrepancy
- field: Observed total (USD) (number, required)
- field: Reason or note (textarea, required)
- action: Close dialog
- action: Cancel
- action: Flag discrepancy
- footer: Cancel, Flag discrepancy
- personas: Front-Desk Staff

## Dialog: Resolve discrepancy (`resolve-discrepancy`)
- screen: closeout
- heading: Resolve discrepancy
- field: Resolution note (textarea, required)
- action: Close dialog
- action: Cancel
- action: Record resolution
- footer: Cancel, Record resolution
- personas: Front-Desk Staff

## Dialog: Record completed session (`record-personal-training`)
- screen: personal-training
- heading: Record completed session
- field: Member (select, required): Select a member, Maya Chen, Noah Patel, Zoe Davis
- field: Session branch (select, required): Riverside
- field: Trainer (select, required): Ellis Brooks, Avery Morgan
- field: Completion date (date, required)
- field: Completion time (UTC) (time, required)
- action: Close dialog
- action: Cancel
- action: Record completed session
- footer: Cancel, Record completed session
- personas: Front-Desk Staff

## Formats
- date: "2026-01-04" -> Jan 4, 2026
- date: "2027-01-04" -> Jan 4, 2027
- dateTime: 1799055000000 -> Jan 4, 2027, 9:30 AM UTC
- period: [2027, 1] -> Q1 2027

## Prototype only, never build
- persona-switcher: Switches between the four documented personas for review
- provider-outcome: Simulates provider confirmation, pending, failure and cancellation without collecting card data
- scan-simulation: Simulates a camera scan and permits unreadable, expired and branch-denied outcomes
- sample-qr: Displays the illustrative member QR rather than authenticating entry
- dry-run-fixture: Uses an example legacy export to demonstrate dry-run exceptions and import
- email-simulation: Shows email events and reminder behavior without sending email
- released-place: Demonstrates a roster place released outside the member app, without defining cancellation rules
- last-place: Simulates another member taking the final place at booking confirmation
- feedback-member-preview: Simulates signing in as a sample member for feedback only
- feedback-review-scope-preview: Simulates managers with different branch assignments for feedback review

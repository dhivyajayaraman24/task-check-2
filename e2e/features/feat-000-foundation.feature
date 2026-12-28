Feature: FEAT-000 Project and UI Foundation

  @FEAT-000 @FAC-001
  Scenario: Preview shell and health check are available
    Given the gym management preview is opened
    When the browser loads the React preview
    Then the foundation page is available for sign in
    When the API health check is requested
    Then the health response reports status ok

  @FEAT-000 @FAC-002
  Scenario Outline: Signed-in users see their role navigation in prototype order
    Given <person> is signed in with the <role> session
    When they open the gym management preview
    Then the navigation group "<group>" lists "<items>" in prototype order

    Examples:
      | person        | role       | group             | items                                                                                                   |
      | Elena Park    | member     | Member app        | Membership, Classes, Check-in code, Private feedback                                                    |
      | Jonah Reed    | front desk | Front desk app    | Members, Transactions, Branch closeout, QR check-in, Personal training                                  |
      | Talia Brooks  | trainer    | Trainer app       | My schedule                                                                                             |
      | Priya Nair    | manager    | Management portal | Operational reports, Branches, Membership plans, Class schedule, Commissions, Launch import, Member feedback |

  @FEAT-000 @FAC-002
  Scenario: Dialog controls keep the approved header and footer order
    Given Priya Nair is signed in with the manager session
    And the Add branch dialog content is prepared
    When she opens the dialog titled "Add branch"
    Then the dialog header shows the close control as a multiplication sign
    And the right-aligned footer places "Cancel" before "Add branch"

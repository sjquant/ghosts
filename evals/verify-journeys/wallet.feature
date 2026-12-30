Feature: Wallet
  @payment
  Scenario Outline: Settle a payment
    Given a new wallet with 10 credits
    When I pay <amount>
    Then the decision is <decision> and the remaining balance is <balance>

    Examples:
      | amount | decision | balance |
      | 4      | approved | 6       |
      | 10     | approved | 0       |
      | 11     | declined | 10      |

  @preview
  Scenario: Quote a payment
    Given a new wallet with 10 credits
    When I preview a payment of 3
    Then the quote is 7 and the balance stays 10

  @sync
  Scenario: Sync a wallet
    Given a linked provider account
    When I sync
    Then the provider shows my current balance

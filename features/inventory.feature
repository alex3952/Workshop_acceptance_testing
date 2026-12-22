Feature: Manage inventory stock
  As a stock manager
  I want to manage products and stock quantities
  So that my inventory reflects the actual stock

  Scenario: Add a product to an empty inventory
    Given the inventory is empty
    When the user adds "Coffee" with quantity "10"
    Then the inventory shows "Coffee" with quantity "10"
  
  Scenario: Update the quantity of an existing product
    Given the inventory contains "Coffee" with quantity "10"
    When the user updates "Coffee" to quantity "25"
    Then the inventory shows "Coffee" with quantity "25"

  Scenario: Remove a product that does not exist
    Given the inventory contains "Coffee" with quantity "10"
    When the user removes "Sugar"
    Then the removal should be rejected
    And the inventory shows "Coffee" with quantity "10"

  Scenario: Remove an existing product
    Given the inventory contains "Coffee" with quantity "10"
    When the user removes "Coffee"
    Then the inventory does not show "Coffee"

  Scenario: Reject a negative stock quantity
    Given the inventory contains "Coffee" with quantity "10"
    When the user updates "Coffee" to quantity "-5"
    Then the update should be rejected
    And the inventory shows "Coffee" with quantity "10"
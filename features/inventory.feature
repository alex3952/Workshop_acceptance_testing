Feature: Manage inventory stock
  As a stock manager
  I want to manage products and stock quantities
  So that my inventory reflects the actual stock

  Scenario: Add a product to an empty inventory
    Given the inventory is empty
    When the user adds "Coffee" with quantity "10"
    Then the inventory shows "Coffee" with quantity "10"

Feature: Smoke Test for GreenKart Homepage.
   This feature includes smoke-level UI and basic functional checks to ensure core elements of the "GreenKart" Homepage are
   visible and behaving as expected.

  Scenario: Verify that the GreenKart Logo is visible on the Homepage
    Given the "GreenKart homepage" is loaded
    Then the "Brand logo" is visible at the top-left corner of the page
    And the "Brand logo" is not editable
    And the "Brand logo" is not redirectable

  Scenario: Verify that the Search Bar is visible on the homepage
    Given the "GreenKart homepage" is loaded
    Then the "Search input" is visible
    And the "Search input" contains a clearly visible placeholder text "Search for Vegetables and Fruits"
    And the "Search input" is editable
    And the "Search button" is visible
    And the "Search button" is not editable
    And the "Search button" is clickable

  Scenario: Verify that the "Top Deals" section is visible on the homepage
    Given the "GreenKart homepage" is loaded
    Then the "Top Deals" section is visible to the right of the search bar
    And the "Top Deals" section is not editable
    And the "Top Deals" section is clickable
    And the "Top Deals" section is redirectable

  Scenario: Verify that the "Flight Booking" section is visible on the homepage
    Given the "GreenKart homepage" is loaded
    Then the "Flight Booking" section is visible between the Top Deals section and Items:0 Price:0 section on the homepage
    And the "Flight Booking" section is not editable
    And the "Flight Booking" section is clickable
    And the "Flight Booking" section is redirectable

  Scenario: Verify that the "Items:0 Price:0" section is visible on the homepage
    Given the "GreenKart homepage" is loaded
    Then the "Cart Info" is visible between the Cart and the Flight Booking section on the homepage
    And the "Items" is not editable
    And the "Price" is not editable
    And value for "Items count" is set to "0"
    And value for "Price count" is set to "0"
    And the "Items count" is not editable
    And the "Price count" is not editable

  Scenario: Verify that the a "Cart" icon is visible on the homepage
    Given the "GreenKart homepage" is loaded
    Then the "Cart icon" is visible at the top right corner of the homepage
    And the "Cart icon" is not editable
    And the "Cart icon" is clickable
    And the "Cart preview" exists
    And the "Empty cart" with message "You cart is empty!" in "Cart preview" should be displayed
    And the "Proceed to Checkout" button exists with "disabled" state in the "Cart preview"
    # checks if "Cart preview" exists means this class becomes active when clicked on "Cart icon"

  Scenario: Verify that the "vegetables and fruits" section is visible on homepage
    Given the "GreenKart homepage" is loaded
    Then the "Products" section is visible on the homepage
    And each product in "Products" contains all required elements and has quantity set correctly


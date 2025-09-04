Feature: Smoke Test for Top Deals Page.
   This feature includes smoke-level UI and basic functional checks to ensure core elements of the "Top Deals" page are
   visible and behaving as expected.

#  @cur_test
  Scenario: Verify that the GreenKart logo is visible and functional
    Given the "Top Deals page" is loaded
    Then the "Brand logo" is visible
    And the "Brand logo" is not editable
    And the "Brand logo" is clickable
#  @cur_test
  Scenario: Verify that the "Page Size" is visible and functional
    Given the "Top Deals page" is loaded
    Then the "Page Size label" is visible on the "Top Deals" page
    And the "Page Size select" is clickable
    And the value of "Page Size select" is set to "5"
    And the "Page Size select" is not editable
#  @cur_test
  Scenario: Verify that the search bar is visible and functional
    Given the "Top Deals page" is loaded
    Then the "Search label" is visible
    And the "Search label" is not editable
#  @cur_test
  Scenario: Verify that the search input box is visible and functional
    Given the "Top Deals page" is loaded
    Then the "Search input box" is visible
    And the "Search input box" is clickable
    And the "Search input box" is editable
#     search input box - place to provide name of items to be searched
#  @cur_test
  Scenario: Verify that the navigation bar elements are visible and functional
    Given the "Top Deals page" is loaded
    Then the "Navigation bar" is visible with elements
      # | Element Type    | Expected Values         |
      #| Text-based navigation| FIRST, PREVIOUS,NEXT,LAST |
      #| Page number navigation | 1, 2, 3, 4              |
    And the value of "Page Size select" is set to "5"
    And the navigation "1,2,3,4,Next,Last" are clickable but "Previous,First" are not clickable
      # as page number 1 is already selected
#  @cur_test
  Scenario: Verify the Vegetable/Fruit table is visible and functional
    Given the "Top Deals page" is loaded
    Then the "Vegetable/Fruit table" is visible and contains data
      #| Veg/Fruit Name | price | Discounted Price |
      #|<<available fruits>> | <<current price>> | <<Discounted price for that veg/fruit>>
    And the "Veg/fruit name,Price,Discount price" column is visible but not editable
    And the "Veg/fruit name" is sorted in "descending" by default
    And a "descending" icon is visible next to the "Veg/fruit name" label
#  @cur_test
  Scenario: Verify that the "Delivery Date" is visible and functional
    Given the "Top Deals page" is loaded
    Then the "Delivery Date label" is visible
    And the "Delivery Date label" is not editable
    And the "Delivery Date input box" is visible
    And the "Delivery Date input box" is clickable
    And the "Delivery Date Clear" is clickable
    And the "Delivery Date Calender" is clickable
    # Delivery Date Clear - clears the date field
    # Delivery Date Calender - opens the calender to pick a date

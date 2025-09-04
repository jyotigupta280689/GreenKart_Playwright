Feature: Functional Test for TopDeals page.
  This feature includes functional checks to ensure the core elements of TopDeals page are functioning as expected.

#  @cur_test
  Scenario: Verify that the "GreenKart" Logo redirection works
    Given the "Top Deals page" is loaded
    When the user clicks on the "Brand logo"
    Then the user should be redirected to the "GreenKart homepage"

#  @cur_test
  Scenario Outline: Verify that the "Page Size select" works
    Given the "Top Deals page" is loaded
    And the value of "Page Size select" is set to "5"
    And The display window should show "5" product items
    When the user selects "<page_select>", the "<item_count>" are updated accordingly
    Examples:
      | page_select  | item_count |
      | 10           | 10         |
      | 20           | 20         |

#  @cur_test
  Scenario: Verify that the search bar filters the items by valid name, price and discounted price
    Given the "Top Deals page" is loaded
    When the user enters a valid item "name" then the display window should show only details of "Banana"
    | name   |
    | Banana |
    | banana |
    | BANANA |
      #Banana should be available in the available list of fruits or vegetables
    When the user enters a valid value "37"
      #there should be items with price/discount price 37
    Then the display window should show only items with "37" as price or discount price value
#  @cur_test
  Scenario Outline: Verify that the search bar handles invalid and special character inputs gracefully
    Given the "Top Deals page" is loaded
    When the user enters a invalid "<value>", display window should show message "No data"
    Examples:
      | value   |
      | Bananaa |
      | Mang@   |
      | 37.6    |
      | 90      |
      | Tom@to  |
      | %%7     |
      | $omato  |
      | Tom ato |
      | $50     |
      | 20.00!  |
      # either value is invalid or doesn't exists in available list of vegetables and fruits
      # contains special chars

#  @cur_test
  Scenario: Verify the "Vegetable /Fruit" table sorting functionality
    Given the "Top Deals page" is loaded
    And "Vegetable and Fruit table" is displayed
    And the columns are as "Veg/fruit name" in "descending" order and "Price", "Discount price" as in "none"
    When the user clicks on the column "Veg/fruit name"
    Then the columns are as "Veg/fruit name" in "ascending" order and "Price", "Discount price" as in "none"
    When the user clicks on the column "Price"
    Then the columns are as "Price" in "ascending" order and "Veg/fruit name", "Discount price" as in "none"
    When the user clicks on the column "Price"
    Then the columns are as "Price" in "descending" order and "Veg/fruit name", "Discount price" as in "none"
    When the user clicks on the column "Discount price"
    Then the columns are as "Discount price" in "ascending" order and "Veg/fruit name", "Price" as in "none"
    When the user clicks on the column "Discount price"
    Then the columns are as "Discount price" in "descending" order and "Veg/fruit name", "Price" as in "none"

#  @cur_test
  Scenario: Verify the "Delivery Date" functionality
    Given the "Top Deals page" is loaded
#    When the user selects "current" date in "Delivery Date" date picker
    Then the "current" date is displayed in "Delivery Date" date picker
    When the user clicks on "cross sign" besides the selected date
    Then the "delivery date" is set to blank successfully

  @cur_test
  Scenario: Navigate through pages using navigation options based on page size
    Given the "Top Deals page" is loaded
    And the "Navigation bar" is visible
    And with the informations, check the navigation options

    | Page Size select | Total pages        | Current page        | Nav option - clicked  | Nav options - active   | Nav options - available -numbers  | Nav options - available -names | Nav options - disabled  |
    | 5                | 4                  | 1                   | 1                     | 1                      | 1,2,3,4                           | Next,Last                      | First,Previous          |
    | 5                | 4                  | 1                   | Last                  | 4                      | 2,3,4                             | First,Previous                 | Next,Last               |
#    | 5                | 3                  | 4                   | First                 | 1                      | 1,2,3,4                           | Next,Last                      | First,Previous          |
#    | 5                | 4                  | 1                   | 3                     | 3                      | 1,2,3,4                           | First,Previous,Next,Last       | None                    |
#    | 5                | 4                  | 3                   | 4                     | 4                      | 2,3,4                             | First,Previous                 | Next,Last               |
#    | 10               | 2                  | 2                   | 1                     | 1                      | 1,2                               | Next,Last                      | First,Previous          |
#    | 10               | 2                  | 1                   | Next                  | 2                      | 1,2                               | First,Previous                 | Next,Last               |
#    | 10               | 2                  | 2                   | Previous              | 1                      | 1,2                               | Next,Last                      | First,Previous          |
#    | 10               | 2                  | 1                   | 2                     | 2                      | 1,2                               | First,Previous                 | Next,Last               |
#    | 20               | 1                  | 1                   | 1                     | 1                      | 1                                 | None                           | First,Previous,Next,Last|


      # Below details for choosing test data
      # Pairwise Testing (BlackBox - Combinatorial testing)
      #===================================================
      #
      #classifications - Page Size select, Nav options
      #
      #Classes
      #Page Size select - 5,10,15
      #Nav options - FIRST,PREVIOUS,1,2,3,4,NEXT,LAST
      #
      #Page Size select | Nav options
      #===============================
      #5                | FIRST
      #5                | PREVIOUS
      #5                | 1
      #5                | 2
      #5                | 3
      #5                | 4
      #5                | NEXT
      #5                | LAST
      #10               | FIRST
      #10               | PREVIOUS
      #10               | 1
      #10               | 2
      #10               | NEXT
      #10               | LAST
      #20               | 1
      #
      #
      #TC_1 - (20,1),(10,2),(10,1),(10,NEXT),(10,PREVIOUS),(5,LAST),(5,FIRST),(5,3),(5,4)
      #
      #| Page Size select | Total pages        | Current page        | Nav option | Respective page        | Nav options - active              | Nav options - inactive  | Nav options - selected
      #| 5                | 4                  | 1                   | -          | 1                      | 1,2,3,4,NEXT,LAST                 | FIRST,PREVIOUS          | 1
      #| 5                | 4                  | 1                   | LAST       | 4                      | FIRST,PREVIOUS,1,2,3,4            | -                       | 4
      #| 5                | 4                  | 4                   | FIRST      | 1                      | 1,2,3,4,FIRST,PREVIOUS            | NEXT,LAST               | 1
      #| 5                | 4                  | 1                   | 3          | 3                      | 1,2,3,4,FIRST,PREVIOUS,NEXT,LAST  | -                       | 3
      #| 5                | 4                  | 3                   | 4          | 4                      | FIRST,PREVIOUS,1,2,3,4            | NEXT,LAST               | 4
      #| 10               | 2                  | 1                   | -          | 1                      | 1,2,NEXT,LAST                     | FIRST,PREVIOUS          | 1
      #| 10               | 2                  | 1                   | 2          | 2                      | FIRST,PREVIOUS,1,2                | NEXT,LAST               | 2
      #| 10               | 2                  | 2                   | 1          | 1                      | 1,2,NEXT,LAST                     | FIRST,PREVIOUS          | 1
      #| 10               | 2                  | 1                   | NEXT       | 2                      | FIRST,PREVIOUS,1,2                | NEXT,LAST               | 2
      #| 10               | 2                  | 2                   | Previous   | 1                      | 1,2,NEXT,LAST                     | FIRST,PREVIOUS          | 1
      #| 20               | 1                  | 1                   | -          | 1                      | 1                                 | FIRST,PREVIOUS,NEXT,LAST| 1
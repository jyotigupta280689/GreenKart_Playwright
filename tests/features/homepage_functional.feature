Feature: Functional Test for GreenKart Homepage.
  This feature includes functional checks to ensure the core elements of GreenKart Homepage are functioning as expected.

#  @cur_test
  Scenario: Verify that the "Top Deals" page redirection works
    Given the "GreenKart homepage" is loaded
    And the user should be redirected to "Top Deals" page on clicking on the "Top Deals" section
    Then the "Top Deals" page should load successfully

#  @cur_test
  Scenario: Verify that the "Flight Booking" page redirection works
    Given the "GreenKart homepage" is loaded
    And the user should be redirected to "Flight Booking" page on clicking on the "Flight Booking" section
    Then the "Flight Booking" page should load successfully
#  @cur_test
  Scenario: Verify that the Cart popup window works
    Given the "GreenKart homepage" is loaded
    When the user clicks on the "Cart icon"
    Then the "Cart preview" should be "active"
    And the "Cart Popup" window should load successfully
    And the "Cart message" - "You cart is empty!" is displayed
    And the "Proceed to Checkout" button should be present with "disabled" state in the "Cart preview"
    When the user clicks on the "Cart icon"
    Then the "Cart preview" should not be "active"
#  @cur_test
  Scenario: Verify that the quantity selector feature in "Vegetable/Fruit" section is working
    Given the "GreenKart homepage" is loaded
    When the user clicks "2" times on the quantity selector "increment" for "Banana"
    Then the quantity for "Banana" is updated to "3"
    When the user clicks "1" times on the quantity selector "decrement" for "Banana"
    Then the quantity for "Banana" is updated to "2"
    When the user sets the desired quantity (minimum is 0) to "4" for "Banana"
    Then the quantity for "Banana" is updated to "4"
    When the user clicks on the "Add to Cart" for "Banana"
    Then "Banana" is present in the cart
    And value for "Items count" is updated to "1"
    And value for "Price count" is updated to "180"
#  @cur_test
  Scenario Outline: Verify that the search bar filters the items by name for valid input
    Given the "GreenKart homepage" is loaded
    When the user enters a valid "<value>" in lowercase or uppercase in the "Search input" box
      # a valid input means provided input exists in system.
    Then "<value>" should be found successfully and the display window should contain only information for "<value>"
    And "Banana" should be displayed with relevant information
      #Name, Vegetable picture, Price, Weight, Option to increase/decrease quantity (default value should be 0),"Add to cart" option
    Examples:
      | value |
      | Banana   |
      | BANANA   |
      | banana   |
#  @cur_test
  Scenario Outline: Verify that the search bar shows no results for invalid/non-existent item names
    Given the "GreenKart homepage" is loaded
    When the user enters a "<value>" which is an invalid input item in the "Search input" box
    Then the display window should show message "Sorry, no products matched your search!"
    Examples:
      | value   |
      | Karela      |
      | banna       |
#  @cur_test
  Scenario: Verify that the search bar handles empty input gracefully (e.g., shows all items or prompts user)
    Given the "GreenKart homepage" is loaded
    When the user clicks on "Search button" without providing any input
    Then The display window remains unchanged
#  @cur_test
  Scenario Outline: Verify that the search bar prevents special characters or handles them without crashing
    Given the "GreenKart homepage" is loaded
    When the user enters a invalid input "<value>" with special characters as a input or part of a input in the "Search input" box
    Then the display window should show message "Sorry, no products matched your search!"
    Examples:
      | value     |
      | Ban@na    |
      | #Banana   |
      | $,.,.     |

  @cur_test
  Scenario: Verify vegetable/s and fruit/s purchase process
    Given the "GreenKart homepage" is loaded
    When the user adds the following items using the "Search input" box:
      | name            | quantity |
      | Brocolli - 1 Kg | 2        |
      | Banana - 1 Kg   | 4        |
      | Corn - 1 Kg     | 1        |
    When the user clicks on the "Cart icon"
    Then the cart should be displayed with Items:
#      | name           | quantity | each_item_price| price_value |
#      | Brocolli - 1 Kg| 2 Nos.   | 120            | 240         |
#      | Banana - 1 Kg  | 4 Nos.   | 45             | 180         |
#      | Corn - 1 Kg    | 1 No.    | 75             | 75          |
#
#    When the user clicks on the "cross icon" next to the "Banana - 1 Kg"
#    Then value for "Items count" is updated to "2"
#    And value for "Price count" is updated to "315"
#      # for eg. If Banana is removed then  cart information should be updated as below : Items: 2, price: 315
#    When the user clicks on the "Proceed to Checkout"
#    Then the user is redirected to the "Checkout Page" with information:
#      | name           | quantity | each_item_price| price_value |
#      | Brocolli - 1 Kg| 2 Nos.   | 120            | 240         |
#      | Corn - 1 Kg    | 1 No.    | 75             | 75          |
##    When the user enters "Promo code"(if available)
##    Then the "Promo code" is applied successfully
#    And Items on the checkout page should contain information:
#      | No. of Items | Total Amounts | Discounts | Total After Discount |
#      | 3            | 315           | 0%        | 315                  |
#    When the user clicks on the "Place Order"
#    Then the user is redirected to page to accept "Terms and conditions"
#    When the user selects country as "India"
#    And the user clicks on "Agree to Terms & Conditions" options
#    And the user clicks on the "Proceed"
#    Then the order should be placed successfully and the confirmation message "Thank you. Your order has been placed successfully ...!!! Wait ... Redirecting back to cart" should be displayed
#    And the user should be redirected to homepage successfully

#  @cur_test
  Scenario: Verify that the invalid Promo Code is not accepted
    Given the "GreenKart homepage" is loaded
     When the user adds the following items using the "Search input" box:
      | name            | quantity |
      | Brocolli - 1 Kg | 2        |
      | Banana - 1 Kg   | 4        |
      | Corn - 1 Kg     | 1        |
    When the user clicks on the "Cart icon"
    Then the cart should be displayed with Items:
      | name           | quantity | each_item_price| price_value |
      | Brocolli - 1 Kg| 2 Nos.   | 120            | 240         |
      | Banana - 1 Kg  | 4 Nos.   | 45             | 180         |
      | Corn - 1 Kg    | 1 No.    | 75             | 75          |
    When the user clicks on the "cross icon" next to the "Banana - 1 Kg"
    Then value for "Items count" is updated to "2"
    And value for "Price count" is updated to "315"
      # for eg. If Banana is removed then  cart information should be updated as below : Items: 2, price: 315
    When the user clicks on the "Proceed to Checkout"
    Then the user is redirected to the "Checkout Page" with information:
      | name           | quantity | each_item_price| price_value |
      | Brocolli - 1 Kg| 2 Nos.   | 120            | 240         |
      | Corn - 1 Kg    | 1 No.    | 75             | 75          |
    When the user enters invalid promo code such as "000L"
    Then The "Invalid code ..!" should be displayed
    And Items on the checkout page should contain information:
      | No. of Items | Total Amounts | Discounts | Total After Discount |
      | 3            | 315           | 0%        | 315                  |
    When the user clicks on the "Place Order"
    Then the user is redirected to page to accept "Terms and conditions"
    When the user selects country as "India"
    And the user clicks on "Agree to Terms & Conditions" options
    And the user clicks on the "Proceed"
    Then the order should be placed successfully and the confirmation message "Thank you. Your order has been placed successfully ...!!! Wait ... Redirecting back to cart" should be displayed
    And the user should be redirected to homepage successfully
#  @cur_test
  Scenario: Verify that the user can not "Place order" without any product
    Given the "GreenKart homepage" is loaded
    When the user adds the following items using the "Search input" box:
      | name           | quantity | each_item_price| price_value |
      | Brocolli - 1 Kg| 2 Nos.   | 120            | 240         |
      | Banana - 1 Kg  | 4 Nos.   | 45             | 180         |
    When the user clicks on the "Cart icon"
    Then the cart should be displayed with Items:
      | name           | quantity | each_item_price| price_value |
      | Brocolli - 1 Kg| 2 Nos.   | 120            | 240         |
      | Banana - 1 Kg  | 4 Nos.   | 45             | 180         |
    When the user clicks on the "cross icon" next to the "Banana - 1 Kg, Brocolli - 1 Kg"
    Then the "Cart message" - "You cart is empty!" is displayed
    And the "Proceed to Checkout" button should be present with "disabled" state in the "Cart preview"
    And value for "Items count" is updated to "0"
    And value for "Price count" is updated to "0"




from selenium.webdriver.common.by import By


def get_locators(name):
    name = str(name).replace('/', ' ')
    name = str(name).lower().split(' ')
    name = "_".join(name)
    return getattr(Locators, name, None)


class Locators:
    brand_logo = "xpath=//div[@class ='brand greenLogo']"
    search_input = ".search-keyword"
    search_button = ".search-button"
    top_deals = "text=Top Deals"
    flight_booking = "text=Flight Booking"
    cart_info = "xpath=//div[@ class ='cart-info']"
    items = "xpath=//div[@ class ='cart-info'] // td[text() ='Items']"
    price = "xpath=//td[contains(text(), 'Price')]"
    items_count = "xpath=//div[@ class ='cart-info'] / table / tbody / tr[1] / td[3] / strong"
    price_count = "xpath=//div[@ class ='cart-info'] / table / tbody / tr[2] / td[3]"
    cart_icon = ".cart-icon"
    cart_preview = ".cart-preview"
    cart_items = "xpath=//div[@ class ='cart-preview active'] / div / div / ul" # used cart-preview active..bcz..after user clicks on cart icon, it becomes active
    products = "xpath=//div[@ class ='products']" # contains info abt each product
    product = "xpath=//div[@ class ='product']"  # contains info abt each product
    empty_cart = "xpath=/html/body/div/div/header/div/div[3]/div[2]/div[1]/div[1]/div/h2"
    cart_message = "xpath=/html/body/div/div/header/div/div[3]/div[2]/div[1]/div[1]/div/h2"
    proceed_to_checkout = "xpath=//button[contains(text(), 'PROCEED TO CHECKOUT')]"
    vegetable_fruit_table = "xpath=//table[@ class ='table table-bordered']"
    no_result = "xpath=//div[@ class ='no-results'] / h2"
    no_of_items = "xpath=//b[contains(text(), 'No. of Items')]/following-sibling=text()[1)]"
    total_amount = "xpath=//span[@ class ='totAmt']"
    discount = "xpath=//span[@ class ='discountPerc']"
    total_after_discount = "xpath=//span[@ class ='discountAmt']"
    place_order = "xpath=//button[text() ='Place Order']"
    select_country_option = "xpath=//div[@class ='wrapperTwo']/div/select"
    agree = "xpath=//input[@ class ='chkAgree']"
    proceed = "xpath=//button[text() ='Proceed']"
    confirmation_message = "xpath=//div[@ class ='wrapperThree']"
    promo_code = "xpath=//input[@ class ='promoCode']"
    apply_promo = "xpath=//button[@ class ='promoBtn']"
    promo_info = "xpath=//span[@ class ='promoInfo']"

    # topdeals page
    page_size_label = "xpath=//label[text()='Page size:']"
    page_size_select = "xpath=//select[@id='page-menu']"
    search_label = "xpath=//label[contains(text(),'Search:')]"
    search_input_box = "xpath=//input[@id='search-field']"
    navigation_bar = "xpath=//ul[@class='pagination pull-right']"
    price_label = "xpath=//span[text()='Price']"
    discount_price_label = "//span[text()='Discount price']"
    delivery_date_label = "xpath=//label[text()='Delivery Date']"
    delivery_date_input_box = "xpath=//div[@class='react-date-picker__wrapper']"
    delivery_date = "xpath=//div[@class='react-date-picker__inputGroup']/input"
    delivery_date_clear = "xpath=//button[@class='react-date-picker__clear-button react-date-picker__button']"
    delivery_date_calender = "xpath=//button[@class='react-date-picker__calendar-button react-date-picker__button']"
    # Nav options - when page selected is 5
    first = "xpath=//ul[@class='pagination pull-right']/li[1]"
    previous = "xpath=//ul[@class='pagination pull-right']/li[2]"
    one = "xpath=//ul[@class='pagination pull-right']/li[3]"
    two = "xpath=//ul[@class='pagination pull-right']/li[4]"
    three = "xpath=//ul[@class='pagination pull-right']/li[5]"
    four = "xpath=//ul[@class='pagination pull-right']/li[6]"
    next = "xpath=//ul[@class='pagination pull-right']/li[7]"
    last = "xpath=//ul[@class='pagination pull-right']/li[8]"

    ### problem with Ui - case
    new_two = "xpath=//ul[@class='pagination pull-right']/li[3]"
    new_three = "xpath=//ul[@class='pagination pull-right']/li[4]"
    new_four = "xpath=//ul[@class='pagination pull-right']/li[5]"
    new_next = "xpath=//ul[@class='pagination pull-right']/li[6]"
    new_last = "xpath=//ul[@class='pagination pull-right']/li[7]"

    # Nav options - when page selected is 10
    first_with_page_select_ten = "xpath=//ul[@class='pagination pull-right']/li[1]"
    previous_with_page_select_ten = "xpath=//ul[@class='pagination pull-right']/li[2]"
    one_with_page_select_ten = "xpath=//ul[@class='pagination pull-right']/li[3]"
    two_with_page_select_ten = "xpath=//ul[@class='pagination pull-right']/li[4]"
    next_with_page_select_ten = "xpath=//ul[@class='pagination pull-right']/li[5]"
    last_with_page_select_ten = "xpath=//ul[@class='pagination pull-right']/li[6]"

    # sort icon with columns
    veg_fruit_name_sort_icon = "xpath=//table[@class='table table-bordered']/thead/tr/th[@aria-label='Veg/fruit name: activate to sort column ascending']/span[@class='sort-icon sort-descending']"
    price_sort_icon = "xpath=//table[@class='table table-bordered']/thead/tr/th[@aria-label='Price: activate to sort column ascending']/span[@class='sort-icon sort-descending']"
    discount_price_sort_icon = "xpath=//table[@class='table table-bordered']/thead/tr/th[@aria-label='Discount price: activate to sort column ascending']/span[@class='sort-icon sort-descending']"

    vegetable_and_fruit_table = ".table.table-bordered"
    topdeals_table_content_header = "xpath=//table[@class='table table-bordered']/thead/tr"
    topdeals_table_content = "xpath=//table[@class='table table-bordered']/tbody"
    # topdeals_display_window_message = ".text-center"
    veg_fruit_name = "xpath=//table[@class='table table-bordered']/thead/tr/th[1]"
    topdeals_price = "xpath=//table[@class='table table-bordered']/thead/tr/th[2]"
    discount_price = "xpath=//table[@class='table table-bordered']/thead/tr/th[3]"

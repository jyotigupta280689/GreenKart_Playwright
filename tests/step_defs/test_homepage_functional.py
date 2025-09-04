# import time
#
# from playwright.sync_api import expect
# from pytest_bdd import given, when, then, scenarios, parsers
# from tests.pages.homepage import HomePage
# from tests.step_defs.test_common_steps import snapshot_element, get_dict
#
# scenarios("../features/homepage_functional.feature")
#
# @given('the "GreenKart homepage" is loaded')
# def step_load_homepage(homepage: HomePage):
#     homepage.load()
#
# @given(parsers.cfparse('the user should be redirected to "{name}" page on clicking on the "Top Deals" section'))
# @given(parsers.cfparse('the user should be redirected to "{name}" page on clicking on the "Flight Booking" section'))
# def step_is_element_visible(homepage: HomePage, name):
#     with homepage.page.context.expect_page() as new_page_info:
#         homepage.click_element(name)
#     new_page = new_page_info.value
#
#     if name == "Top Deals":
#         expect(new_page).to_have_url("https://rahulshettyacademy.com/seleniumPractise/#/offers")
#     elif name == "Flight Booking":
#         expect(new_page).to_have_url("https://rahulshettyacademy.com/dropdownsPractise/")
#
# @then(parsers.cfparse('the "{name}" page should load successfully'))
# @then(parsers.cfparse('the "{name}" page should load successfully'))
# @then(parsers.cfparse('the "{name}" window should load successfully'))
# @then(parsers.cfparse('"{name}" should be displayed with relevant information'))
# @then(parsers.cfparse('The display window remains unchanged'))
# @then(parsers.cfparse('the user should be redirected to homepage successfully'))
# def step_is_page_loaded(homepage: HomePage, name="GreenKart homepage"):
#     snapshot_element(homepage, name)
#
# @when(parsers.re(r'^the user clicks on the "(?P<name>[^"]+)"$'))
# @when(parsers.cfparse('the user clicks on "{name}" without providing any input'))
# def step_click_element(homepage: HomePage, name):
#     homepage.click_element(name)
#
# @then(parsers.cfparse('the "{name}" should be "{state}"'))
# @then(parsers.cfparse('the "{name}" button should be present with "{state}" state in the "Cart preview"'))
# def step_element_in_state(homepage: HomePage, name, state):
#     expect(homepage.find(name)).to_contain_class(state)
#
# @then(parsers.cfparse('the "{name}" - "{value}" is displayed'))
# @then(parsers.cfparse('value for "{name}" is updated to "{value}"'))
# def step_get_element_value(homepage: HomePage, name, value):
#     expect(homepage.find(name)).to_have_text(value)
#
# @then(parsers.cfparse('the "{name}" should not be "{state}"'))
# def step_element_not_in_state(homepage: HomePage, name, state):
#     expect(homepage.find(name)).not_to_contain_class(state)
#
# @when(parsers.cfparse('the user clicks "{num}" times on the quantity selector "{selector}" for "{name}"'))
# def step_modify_quantity_using_selector(homepage: HomePage, name, selector, num):
#     homepage.click_quantity_selector(name, selector, num)
#
# @then(parsers.cfparse('the quantity for "{name}" is updated to "{num}"'))
# def step_check_quantity(homepage: HomePage, name, num):
#     expect(homepage.get_quantity(name)).to_have_value(num)
#
# @when(parsers.cfparse('the user sets the desired quantity (minimum is 0) to "{value}" for "{name}"'))
# def step_set_item_quantity(homepage: HomePage, name, value):
#     homepage.set_quantity(name, value)
#
# @when(parsers.cfparse('the user clicks on the "Add to Cart" for "{name}"'))
# def step_add_item(homepage: HomePage,name):
#     homepage.add_product(name)
#
# @then(parsers.cfparse('"{name}" is present in the cart'))
# def step_item_present_in_cart(homepage: HomePage, name):
#     homepage.click_element("cart_icon")
#     assert name in homepage.is_item_present_in_cart()
#
# @when(parsers.cfparse('the user enters a valid "{value}" in lowercase or uppercase in the "{name}" box'))
# @when(parsers.cfparse('the user enters a "{value}" which is an invalid input item in the "{name}" box'))
# @when(parsers.cfparse('the user enters a invalid input "{value}" with special characters as a input or part of a input in the "{name}" box'))
# def step_set_search_keyword(homepage: HomePage, name, value):
#     homepage.set(name, value)
#
# @then(parsers.cfparse('"{value}" should be found successfully and the display window should contain only information for "{value}"'))
# def step_verify_display_window(homepage: HomePage, value):
#     products_count, name = homepage.products_display_window()
#     assert products_count == 1
#     assert str(value).lower() in name.lower()
#
# @then(parsers.cfparse('the display window should show message "{msg}"'))
# def step_verify_message_in_display_window(homepage: HomePage, msg):
#     ele = homepage.find("no_result")
#     expect(ele).to_have_text(msg,use_inner_text=True)
#
# @when('the user adds the following items using the "Search input" box:')
# def step_step_adds_items_using_search_input(homepage: HomePage, datatable):
#     homepage.add_product_items_using_search_input_box(datatable)
#
# @then('the cart should be displayed with Items:')
# def step_verify_items_in_the_cart(homepage: HomePage, datatable):
#     cart_items = homepage.cart_items()
#     data = get_dict(datatable)
#
#     for item in cart_items:
#         for ele in item.all():
#             name = ele.locator(".product-name").inner_text()
#
#             if  name in data:
#                 inner_data = data[name]
#                 expect(ele.locator(".product-price")).to_have_text(inner_data["item_price"])
#                 expect(ele.locator(".amount")).to_have_text(inner_data["total_price"])
#                 expect(ele.locator(".quantity")).to_have_text(inner_data["quantity"])
#
# @when(parsers.cfparse('the user clicks on the "cross icon" next to the "{name}"'))
# def step_remove_product_from_cart(homepage: HomePage, name):
#     names = [ele.strip() for ele in name.split(",")]
#     assert homepage.remove_product_items(names)
#
# @then('the user is redirected to the "Checkout Page" with information:')
# def step_verify_checkout_page_product_info(homepage: HomePage, datatable):
#     data = get_dict(datatable)
#
#     expect(homepage.page).to_have_url(url_or_reg_exp="https://rahulshettyacademy.com/seleniumPractise/#/cart")
#     items = homepage.checkout_items()
#
#     for row in items:
#         cells = row.locator("td").all_inner_texts()
#         name = cells[0]
#
#         if  name in data:
#             assert data[name]["quantity"] == cells[1]
#             assert data[name]["item_price"] == cells[2]
#             assert data[name]["total_price"] == cells[3]
#
# @then('Items on the checkout page should contain information:')
# def step_verify_checkout_page_info(homepage: HomePage, datatable):
#     el = homepage.page.locator("//b[contains(text(),'No. of Items')]")
#     value = el.evaluate("b => b.nextSibling.textContent.trim()")
#
#     assert value == datatable[1][0]
#     expect(homepage.page.locator(".totAmt")).to_have_text(datatable[1][1])
#     expect(homepage.page.locator(".discountPerc")).to_have_text(datatable[1][2])
#     expect(homepage.page.locator(".discountAmt")).to_have_text(datatable[1][3])
#
# @then('the user is redirected to page to accept "Terms and conditions"')
# def step_terms_condition_page(homepage: HomePage):
#     expect(homepage.page).to_have_url(url_or_reg_exp="https://rahulshettyacademy.com/seleniumPractise/#/country")
#     snapshot_element(homepage, "Terms and condition page")
#
# @when(parsers.cfparse('the user selects country as "{name}"'))
# def step_select_country(homepage: HomePage, name):
#     ele = homepage.find("select_country_option")
#     ele.select_option(name)
#
# @when(parsers.cfparse('the user clicks on "Agree to Terms & Conditions" options'))
# def step_select_agree_to_terms_and_conditions(homepage: HomePage):
#     homepage.find("agree").check()
#
# @then(parsers.cfparse('the order should be placed successfully and the confirmation message "{msg}" should be displayed'))
# def step_verify_order_status(homepage: HomePage, msg):
#     page_text = homepage.page.inner_text(selector=".wrapperThree")
#     assert msg in page_text
#
# @when(parsers.cfparse('the user enters invalid promo code such as "{value}"'))
# def step_provide_promo_code(homepage: HomePage, value):
#     homepage.set("promo_code", value)
#     homepage.find("apply_promo").click()
#
# @then(parsers.cfparse('The "{msg}" should be displayed'))
# def step_verify_promo_code_msg(homepage: HomePage, msg):
#     expect(homepage.find("promo_info")).to_have_text(msg,timeout=10000)
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#

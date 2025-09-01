import time

from playwright.sync_api import expect
from pytest_bdd import given, when, then, scenarios, parsers
from tests.pages.homepage import HomePage
from tests.step_defs.test_common_steps import snapshot_element

scenarios("../features/homepage_functional.feature")

@given('the "GreenKart homepage" is loaded')
def step_load_homepage(homepage: HomePage):
    homepage.load()

@given(parsers.cfparse('the user should be redirected to "{name}" page on clicking on the "Top Deals" section'))
@given(parsers.cfparse('the user should be redirected to "{name}" page on clicking on the "Flight Booking" section'))
def step_is_element_visible(homepage: HomePage, name):
    with homepage.page.context.expect_page() as new_page_info:
        homepage.click_element(name)
    new_page = new_page_info.value

    if name == "Top Deals":
        expect(new_page).to_have_url("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    else:
        expect(new_page).to_have_url("https://rahulshettyacademy.com/dropdownsPractise/")

@then(parsers.cfparse('the "{name}" page should load successfully'))
@then(parsers.cfparse('the "{name}" page should load successfully'))
@then(parsers.cfparse('the "{name}" window should load successfully'))
@then(parsers.cfparse('"{name}" should be displayed with relevant information'))
@then(parsers.cfparse('The display window remains unchanged'))
def step_is_page_loaded(homepage: HomePage, name="GreenKart homepage"):
    snapshot_element(homepage, name)

@when(parsers.re(r'^the user clicks on the "(?P<name>[^"]+)"$'))
@when(parsers.cfparse('the user clicks on "{name}" without providing any input'))
def step_click_element(homepage: HomePage, name):
    homepage.click_element(name)

@then(parsers.cfparse('the "{name}" should be "{state}"'))
@then(parsers.cfparse('the "{name}" button should be present with "{state}" state in the "Cart preview"'))
def step_element_in_state(homepage: HomePage, name, state):
    expect(homepage.find(name)).to_contain_class(state)

@then(parsers.cfparse('the "{name}" - "{value}" is displayed'))
@then(parsers.cfparse('value for "{name}" is updated to "{value}"'))
def step_get_element_value(homepage: HomePage, name, value):
    expect(homepage.find(name)).to_have_text(value)

@then(parsers.cfparse('the "{name}" should not be "{state}"'))
def step_element_not_in_state(homepage: HomePage, name, state):
    expect(homepage.find(name)).not_to_contain_class(state)

@when(parsers.cfparse('the user clicks "{num}" times on the quantity selector "{selector}" for "{name}"'))
def step_modify_quantity_using_selector(homepage: HomePage, name, selector, num):
    homepage.click_quantity_selector(name, selector, num)

@then(parsers.cfparse('the quantity for "{name}" is updated to "{num}"'))
def step_check_quantity(homepage: HomePage, name, num):
    expect(homepage.get_quantity(name)).to_have_value(num)

@when(parsers.cfparse('the user sets the desired quantity (minimum is 0) to "{value}" for "{name}"'))
def step_set_item_quantity(homepage: HomePage, name, value):
    homepage.set_quantity(name, value)

@when(parsers.cfparse('the user clicks on the "Add to Cart" for "{name}"'))
def step_add_item(homepage: HomePage,name):
    homepage.add_product(name)

@then(parsers.cfparse('"{name}" is present in the cart'))
def step_item_present_in_cart(homepage: HomePage, name):
    homepage.click_element("cart_icon")
    assert name in homepage.is_item_present_in_cart()

@when(parsers.cfparse('the user enters a valid "{value}" in lowercase or uppercase in the "{name}" box'))
@when(parsers.cfparse('the user enters a "{value}" which is an invalid input item in the "{name}" box'))
@when(parsers.cfparse('the user enters a invalid input "{value}" with special characters as a input or part of a input in the "{name}" box'))
def step_set_search_keyword(homepage: HomePage, name, value):
    homepage.set(name, value)

@then(parsers.cfparse('"{value}" should be found successfully and the display window should contain only information for "{value}"'))
def step_verify_display_window(homepage: HomePage, value):
    products_count, name = homepage.products_display_window()
    assert products_count == 1
    assert str(value).lower() in name.lower()

@then(parsers.cfparse('the display window should show message "{msg}"'))
def step_verify_message_in_display_window(homepage: HomePage, msg):
    ele = homepage.find("no_result")
    expect(ele).to_have_text(msg,use_inner_text=True)

@when('the user adds the following items using the "Search input" box:')
def step_step_adds_items_using_search_input(homepage: HomePage, datatable):
    homepage.add_product_items_using_search_input_box(datatable)

@then('the cart should be displayed with Items:')
def step_verify_items_in_the_cart(homepage: HomePage, datatable):
    cart_items = homepage.cart_items()

    for row in datatable[1:]:
        for item in cart_items:
            name = item














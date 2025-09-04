import pytest
from playwright.sync_api import expect
from pytest_bdd import given,when,then, scenarios,parsers
from tests.pages.homepage import HomePage
from tests.step_defs.test_common_steps import snapshot_element


scenarios("../features/homepage_smoke.feature")


@given('the "GreenKart homepage" is loaded')
def step_load_homepage(homepage: HomePage):
    homepage.load()

@then(parsers.cfparse('the "{name}" is visible at the top-left corner of the page'))
@given(parsers.cfparse('the "{name}" is visible'))
@then(parsers.cfparse('the "{name}" is visible'))
@then(parsers.cfparse('the "{name}" section is visible to the right of the search bar'))
@then(parsers.cfparse('the "{name}" section is visible between the Top Deals section and Items:0 Price:0 section on the homepage'))
@then(parsers.cfparse('the "{name}" is visible between the Cart and the Flight Booking section on the homepage'))
@then(parsers.cfparse('the "{name}" is visible at the top right corner of the homepage'))
@then(parsers.cfparse('the "{name}" section is visible on the homepage'))
def step_is_element_visible(homepage: HomePage, name):
    element = homepage.find(name)
    expect(element).to_be_visible(timeout=5000)

    if name == "Products":
        snapshot_element(homepage, name)

@then(parsers.cfparse('the "{name}" is not editable'))
@then(parsers.cfparse('the "{name}" section is not editable'))
def step_is_element_not_editable(homepage: HomePage,name):
    assert homepage.is_element_editable(name) == False

@then(parsers.cfparse('the "{name}" is not redirectable'))
def step_is_element_redirectable(homepage: HomePage, name):
    href = homepage.find(name).get_attribute("href")
    assert href is None, f"{name} should not be redirectable!"

@then(parsers.cfparse('the "{name}" section is redirectable'))
def step_is_element_not_redirectable(homepage: HomePage, name):
    href = homepage.find(name).get_attribute("href")
    assert href is not None, f"{name} should be redirectable to {href}!"

@then(parsers.cfparse('the "{name}" contains a clearly visible placeholder text "{msg}"'))
def step_match_element_placeholder_data(homepage: HomePage, name, msg):
    element = homepage.find(name)
    expect(element).to_have_attribute("placeholder",msg)

@then(parsers.cfparse('the "{name}" is editable'))
def step_is_element_editable(homepage: HomePage, name):
    expect(homepage.find(name)).to_be_editable()

@then(parsers.cfparse('the "{name}" is clickable'))
@then(parsers.cfparse('the "{name}" section is clickable'))
def step_is_element_clickable(homepage: HomePage,name):
    assert homepage.is_element_clickable(name)

@then(parsers.cfparse('value for "{name}" is set to "{value}"'))
@then(parsers.cfparse('the "{name}" with message "{value}" in "Cart preview" should be displayed'))
def step_match_element_text(homepage: HomePage, name, value):
    element = homepage.find(name)
    expect(element).to_have_text(value, use_inner_text=True)

@then(parsers.cfparse('the "{name}" exists'))
def step_does_element_exist(homepage: HomePage, name):
    element = homepage.find(name)
    expect(element).to_have_count(1)

@then(parsers.cfparse('the "{name}" button exists with "{state}" state in the "Cart preview"'))
def step_verify_element_state(homepage: HomePage,name,state):
    expect(homepage.find(name)).to_have_class(state)

@then('each product in "Products" contains all required elements and has quantity set correctly')
def step_verify_product_content(homepage: HomePage):
    products = homepage.find("Product").all()

    for product in products:
        ele_img = product.locator(".product-image")
        expect(ele_img).to_be_visible(timeout=5000)

        ele_name = product.locator(".product-name")
        expect(ele_name).to_be_visible(timeout=5000)
        assert homepage.is_element_editable(ele_name, True) is False

        ele_price = product.locator(".product-price")
        expect(ele_price).to_be_visible(timeout=5000)
        assert homepage.is_element_editable(ele_price, True) is False

        ele_decrement = product.locator(".decrement")
        assert homepage.is_element_clickable(ele_decrement, True) == True

        ele_quantity = product.locator(".quantity")
        expect(ele_quantity).to_be_editable()
        expect(ele_quantity).to_have_attribute("value", "1")

        ele_increment = product.locator(".increment")
        assert homepage.is_element_clickable(ele_increment, True) == True

        ele_add_to_cart_button = product.locator(".product-action")
        assert homepage.is_element_clickable(ele_add_to_cart_button, True) == True

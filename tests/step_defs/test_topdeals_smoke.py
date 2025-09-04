from playwright.sync_api import expect
from pytest_bdd import given, when, then, parsers, scenarios
import pytest
from tests.pages.topdeals_page import TopDealsPage
from tests.step_defs.test_common_steps import snapshot_element, topdeals_page_elements

scenarios("../features/topdeals_smoke.feature")


@given('the "Top Deals page" is loaded')
def step_load_topdeals_page(topdeals_page: TopDealsPage):
    topdeals_page.load_url()

@then(parsers.cfparse('the "{name}" is visible'))
@then(parsers.cfparse('the "{name}" is visible on the "Top Deals" page'))
@then(parsers.cfparse('the "{name}" is visible with elements'))
def step_is_element_visible(topdeals_page: TopDealsPage, name):
    expect(topdeals_page.find(name)).to_be_visible(timeout=5000)

@then(parsers.cfparse('the "{name}" is not editable'))
def step_is_element_not_editable(topdeals_page: TopDealsPage, name):
    assert topdeals_page.is_element_editable(name) == False

@then(parsers.cfparse('the "{name}" is clickable'))
@then(parsers.cfparse('the "{name}" is clickable'))
def step_is_element_clickable(topdeals_page: TopDealsPage, name):
    assert topdeals_page.is_element_clickable(name)

@then(parsers.cfparse('the value of "{name}" is set to "{value}"'))
def step_select_value(topdeals_page: TopDealsPage, name, value):
    assert topdeals_page.find(name).input_value() == value

@then(parsers.cfparse('the "{name}" is editable'))
def step_is_element_not_editable(topdeals_page: TopDealsPage, name):
    assert topdeals_page.is_element_editable(name)

@then(parsers.cfparse('the navigation "{names_1}" are clickable but "{names_2}" are not clickable'))
def step_is_navigation_option_clickable_and_not_editable(topdeals_page: TopDealsPage, names_1, names_2):

    names_1 = [ele.strip() for ele in str(names_1).split(",")]
    names_2 = [ele.strip() for ele in str(names_2).split(",")]

    for name in names_1:
        name = topdeals_page_elements[name]
        assert topdeals_page.is_element_clickable(name)

    for name in names_2:
        name = topdeals_page_elements[name]
        assert not topdeals_page.is_element_clickable(name)

@then(parsers.cfparse('the "{name}" is visible and contains data'))
def step_is_vegetable_table_visible(topdeals_page: TopDealsPage, name):
    snapshot_element(topdeals_page, name)

@then(parsers.cfparse('the "{names}" column is visible but not editable'))
def step_are_vegetable_headers_visible_and_not_editable(topdeals_page: TopDealsPage, names):
    names = [ele.strip() for ele in str(names).split(",")]

    for name in names:
        name = topdeals_page_elements[name]
        assert not topdeals_page.is_element_editable(name)
        expect(topdeals_page.find(name)).to_be_visible()

@then(parsers.cfparse('the "{name}" is sorted in "{order}" by default'))
def step_verify_vegetable_table_header_sorting_order(topdeals_page: TopDealsPage, name, order):
    expect(topdeals_page.find(name)).to_have_attribute("aria-sort", order)

@then(parsers.cfparse('a "{order}" icon is visible next to the "{name}" label'))
def step_is_vegetable_table_header_sorting_icon_visible(topdeals_page: TopDealsPage, name, order):
    expect(topdeals_page.is_sort_icon_present(name,order)).to_be_visible()










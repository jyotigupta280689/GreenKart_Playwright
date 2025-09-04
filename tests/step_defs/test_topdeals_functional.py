from datetime import date, datetime
from playwright.sync_api import expect
from pytest_bdd import given,when,then,scenarios,parsers
from tests.pages.topdeals_page import TopDealsPage
from tests.step_defs.test_common_steps import snapshot_element, topdeals_page_elements

scenarios("../features/topdeals_functional.feature")


@given('the "Top Deals page" is loaded')
def step_load_topdeals_page(topdeals_page: TopDealsPage):
    topdeals_page.load_url()

@when(parsers.cfparse('the user clicks on the "{name}"'))
def step_click_element(topdeals_page: TopDealsPage, name):
    topdeals_page.click_element(name)

@then(parsers.cfparse('the user should be redirected to the "{name}"'))
def step_redirect_to_homepage(topdeals_page: TopDealsPage, name):
    snapshot_element(topdeals_page, name)

@given(parsers.cfparse('the value of "{name}" is set to "{value}"'))
def step_select_value(topdeals_page: TopDealsPage, name, value):
    topdeals_page.find(name).select_option(value)

@given(parsers.cfparse('The display window should show "{value}" product items'))
def step_items_count_in_vegetable_table(topdeals_page: TopDealsPage, value):
    expect(topdeals_page.get_table_content()).to_have_count(int(value))

@when(parsers.cfparse('the user selects "{page_select}", the "{item_count}" are updated accordingly'))
def step_verify_page_select_and_products_count(topdeals_page: TopDealsPage, page_select, item_count):
    topdeals_page.select_page_size(page_select)
    assert topdeals_page.get_table_content().count() <= int(item_count)

@when('the user enters a valid item "name" then the display window should show only details of "Banana"')
def step_verify_valid_item_name_is_provided(topdeals_page: TopDealsPage, datatable):
    for row in datatable[1:]:
        topdeals_page.set("search_input_box", row[0])
        ele = topdeals_page.get_table_content()
        expect(ele).to_have_count(1)
        expect(ele.locator("td").first).to_have_text("Banana")

@when(parsers.cfparse('the user enters a valid value "{value}"'))
def step_verify_valid_item_price_is_provided(topdeals_page: TopDealsPage, value):
    topdeals_page.set("search_input_box", value)

@then(parsers.cfparse('the display window should show only items with "{value}" as price or discount price value'))
def step_verify_display_window_for_valid_price_items(topdeals_page: TopDealsPage, value):
    assert any(value in (price, discount_price)
               for price, discount_price in topdeals_page.get_price_and_discount_price())

@when(parsers.cfparse('the user enters a invalid "{value}", display window should show message "{msg}"'))
def step_verify_display_window_for_invalid_input_data(topdeals_page: TopDealsPage, value, msg):
    topdeals_page.set("search_input_box", value)
    expect(topdeals_page.get_table_content().locator("td")).to_have_text(msg)

@given(parsers.cfparse('"{name}" is displayed'))
@given(parsers.cfparse('the "{name}" is visible'))
def step_verify_vegetable_table_is_displayed(topdeals_page: TopDealsPage, name):
    expect(topdeals_page.find(name)).to_be_visible()

@given(parsers.cfparse('the columns are as "{name1}" in "{name1_order}" order and "{name2}" as in "{name2_order}"'))
@then(parsers.cfparse('the columns are as "{name1}" in "{name1_order}" order and "{name2}" as in "{name2_order}"'))
def step_verify_vegetable_table_header_sorting_order(topdeals_page: TopDealsPage, name1, name1_order, name2, name2_order):
    name2 = [ele.strip() for ele in str(name2).split(",")]

    data = {
        name1: name1_order,
        name2[0]: name2_order,
        name2[1]: name2_order
    }

    elements = topdeals_page.find("topdeals_table_content_header")

    for ele in elements.all():
        name = ele.get_attribute("aria-label")
        if name in data:
            expect(ele.get_attribute("aria-sort")).to_have_text(data[name])

@when(parsers.cfparse('the user clicks on the column "{name}"'))
@when(parsers.cfparse('the user clicks on "{name}" besides the selected date'))
def step_click_table_header(topdeals_page: TopDealsPage, name):
    topdeals_page.click_element(topdeals_page_elements[name])

@then(parsers.cfparse('the "current" date is displayed in "{name}" date picker'))
def step_verify_date_picker(topdeals_page: TopDealsPage, name):
    expect(topdeals_page.find(name).first).to_have_value(str(date.today()))

@then(parsers.cfparse('the "{name}" is set to blank successfully'))
def step_is_date_picker_blank(topdeals_page: TopDealsPage, name):
    expect(topdeals_page.find(name).first).to_have_value("")

@given('with the informations, check the navigation options')
def step_verify_navigation_options(topdeals_page: TopDealsPage, datatable):
    for row in datatable[1:]:
        topdeals_page.find("Page Size select").select_option(row[0])
        assert topdeals_page.page.locator("ul li a:not([aria-label])").count() == int(row[1]) # finds pages
        assert int(topdeals_page.get_active_page()) == int(row[2])
        # topdeals_page.click_element(topdeals_page_elements[row[3]])

        ele = topdeals_page.click_nav_option(row[3])
        print("ele: ", ele)
        topdeals_page.click_nav_option(row[3]).click()

        assert int(topdeals_page.get_active_page()) == int(row[4])

        # available nav option - numbers verification
        nav_list = [ele.strip() for ele in str(row[5]).split(",")]
        if "None" not in nav_list:
            for nav_option in nav_list:
                ele = topdeals_page.page.locator("ul li a:not([aria-label])",has=topdeals_page.page.locator("span", has_text=nav_option))
                # raises an error if not clickable
                ele.click(trial=True)

        # available nav option - names verification
        nav_list = [ele.strip() for ele in str(row[6]).split(",")]
        if "None" not in nav_list:
            for nav_option in nav_list:
                ele = topdeals_page.page.locator(f'ul li a[aria-label="{nav_option}"]')
                # raises an error if not clickable
                ele.click(trial=True)

        # disabled nav options
        nav_list = [ele.strip() for ele in str(row[7]).split(",")]
        if "None" not in nav_list:
            for nav_option in nav_list:
                ele = topdeals_page.page.locator(f"ul li a[aria-label={nav_option}]")
                assert ele.get_attribute("aria-disabled") == "true"










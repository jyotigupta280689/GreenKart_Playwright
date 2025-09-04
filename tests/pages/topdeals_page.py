from dill.pointers import children
from playwright.sync_api import Page
from tests.pages.base_page import BasePage
from utilities.test_data import TestData


class TopDealsPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def load_url(self):
        self.page.goto(TestData.topDeals_url)

    def get_navigation_options(self):
        ele = self.find("navigation bar")
        children = ele.locator("li")
        return children

    def is_sort_icon_present(self, name, sort_order):
        value = ""
        if sort_order == "descending":
            value = ".sort-icon.sort-descending"
        elif sort_order == "ascending":
            value = ".sort-icon.sort-ascending"

        return self.find(name).locator(value)

    def get_table_content(self):
        return self.find("topdeals_table_content").locator("tr")

    def select_page_size(self, value):
        self.find("Page Size select").select_option(value)

    def get_price_and_discount_price(self):
        elements = self.get_table_content()

        for ele in elements.all():
            price = ele.locator("td").nth(1).inner_text()
            discount_price = ele.locator("td").nth(2).inner_text()
            yield price, discount_price

    def get_active_page(self):
        elements = self.page.locator("ul li")

        for ele in elements.all():
            if ele.get_attribute("class") == "active":
                if ele.get_attribute("aria-label"):
                    return ele.get_attribute("aria-label")
                else:
                    return ele.locator("a span").first.inner_text()
        return None

    def click_nav_option(self, name):
        all_ele = self.page.locator("ul li")

        for ele in all_ele.all():
            aria = ele.get_attribute("aria-label")
            if aria and aria == name:
                return ele  # found match on aria-label
            else:
                span = ele.locator("span", has_text=name)
                if span.count() > 0:
                    return span  # found match inside span
        return None



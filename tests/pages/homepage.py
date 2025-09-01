import time

from dill.pointers import children
from playwright.sync_api import Page, Locator, expect
from tests.pages.base_page import BasePage
from utilities.test_data import TestData


class HomePage(BasePage):

    def __init__(self, page: Page) -> None:
        self.page = page
        super().__init__(self.page)

    def load(self) -> None:
        url = getattr(TestData, "url", None)
        self.page.goto(url)

    def click_quantity_selector(self, name, selector, num):
        locator = f"xpath=//h4[contains(text(),'{name}')]/following-sibling::div[@class='stepper-input']/a[@class='{selector}']"
        for _ in range(int(num)):
            self.page.locator(locator).click()

    def get_quantity(self, name):
        x_path = f"xpath=//h4[contains(text(),'{name}')]/following-sibling::div[@class='stepper-input']/input[@class='quantity']"
        time.sleep(10)
        return self.page.locator(x_path)

    def set_quantity(self, name, value):
        x_path = f"xpath=//h4[contains(text(),'{name}')]/following-sibling::div[@class='stepper-input']/input[@class='quantity']"
        element = self.page.locator(x_path)
        element.fill(value)

    def add_product(self,name):
        x_path = f"//h4[contains(text(),'{name}')]/ancestor::div[@class='product']//div[@class='product-action']/button"
        btn = self.page.locator(x_path)
        btn.click()

    def cart_items(self):
        items = self.find('Cart items')
        children = items.locator("xpath=.//*").all()
        return childrens

    def is_item_present_in_cart(self):
        children = self.cart_items()

        for elem in children:
            if elem.get_attribute('class') == 'product-name':
                item_name = elem.inner_text(timeout=5000)
                return item_name
        return None

    def get_products_info(self):
        # to make sure there is only one product,before getting the count
        ele = self.page.locator(".products .product")
        expect(ele).to_have_count(1)

        products_count = ele.count()
        return ele, products_count

    def products_display_window(self):
        # to make sure there is only one product,before getting the count
        name = ""
        products, products_count = self.get_products_info()
        expect(products).to_have_count(1)

        for i in range(products_count):
            name = products.nth(i).locator("h4").inner_text()

        return products_count, name

    def add_product_items_using_search_input_box(self, data):
        for row in data[1:]:
            name = row[0]
            value = row[1]

            self.set("Search input",name)
            products, products_count = self.get_products_info()
            for i in range(products_count):
                products.nth(i).locator(".quantity").fill(value)
                products.nth(i).locator(selector_or_locator="button",has_text="ADD TO CART").click()











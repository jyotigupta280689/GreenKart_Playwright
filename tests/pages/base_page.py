import time
from typing import Optional
from playwright.sync_api import Page, Locator, expect
from utilities.locators import get_locators


class BasePage:

    def __init__(self, page: Page) -> None:
        self.page = page

    def find(self, name) -> Locator:
        locator = get_locators(name)
        return self.page.locator(locator)

    def get_value(self, name) -> Optional[str]:
        locator = get_locators(name)
        return self.page.locator(locator).get_attribute("value")

    def click_element(self, name):
        locator = get_locators(name)
        self.page.locator(locator).click()

    def set(self, name, value):
        locator = get_locators(name)
        ele = self.page.locator(locator)
        ele.fill(value)

    def is_element_clickable(self, name, locator=False) -> bool:
        if locator:
            is_clickable = (name.is_visible(timeout=5000) and
                            name.is_enabled(timeout=5000))
        else:
            locator = get_locators(name)
            is_clickable = (self.page.locator(locator).is_visible(timeout=5000) and
                            self.page.locator(locator).is_enabled(timeout=5000))
        return is_clickable

    def is_element_editable(self, name, locator=False) -> bool:
        # check for non-editable elements.to make sure they are not editable by mistake
        if not locator:
            element = self.find(name)
        else:
            element = name

        """Return True if element is editable, else False."""
        contenteditable = element.get_attribute("contenteditable")
        aria_readonly = element.get_attribute("aria-readonly")
        tag = element.evaluate("el => el.tagName.toLowerCase()")

        # editable if <input>, <textarea>, <select>
        if tag in ["input", "textarea", "select"]:
            return True

        # editable if contenteditable="true"
        if contenteditable and contenteditable.lower() != "false":
            return True

        # editable if aria-readonly is not true
        if aria_readonly and aria_readonly.lower() == "false":
            return True

        return False
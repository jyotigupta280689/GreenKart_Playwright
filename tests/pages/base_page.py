import time
from typing import Optional
from playwright.sync_api import Page, Locator, expect
from utilities.locators import get_locators


class BasePage:

    def __init__(self, page: Page) -> None:
        self.page = page

    def find(self, name) -> Locator:
        locator = get_locators(name)
        return self.page.locator(locator).first

    def get_value(self, name) -> Optional[str]:
        locator = get_locators(name)
        return self.page.locator(locator).get_attribute("value")

    def click_element(self, name):
        locator = get_locators(name)
        self.page.locator(locator).first.click(timeout=5000)

    def set(self, name, value):
        locator = get_locators(name)
        ele = self.page.locator(locator)
        ele.fill(value)

    def is_element_clickable(self, name, locator=False) -> bool:
        ele = name if locator else self.find(name)
        try:
            ele.click(timeout=2000, trial=True) # checks clickability without actually clicking
            return True
        except:
            return False


    def is_element_editable(self, name, locator=False) -> bool:
        # check for non-editable elements.to make sure they are not editable by mistake
        element = name if locator else self.find(name)

        """Return True if element is editable, else False."""
        contenteditable = element.get_attribute("contenteditable")
        aria_readonly = element.get_attribute("aria-readonly")
        tag = element.evaluate("el => el.tagName.toLowerCase()")

        # editable if <input>, <textarea>, <select>
        if tag in ["input", "textarea"]:
            return True

        # editable if contenteditable="true" or aria_readonly="true" or both are true
        if (contenteditable and contenteditable.lower() != "false") or (aria_readonly and aria_readonly.lower() == "false"):
            return True

        return False
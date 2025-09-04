import pytest
from playwright.sync_api import Page
from tests.pages.homepage import HomePage
from tests.pages.topdeals_page import TopDealsPage


@pytest.fixture()
def homepage(page: Page) -> HomePage:
    return HomePage(page)

@pytest.fixture()
def topdeals_page(page: Page) -> TopDealsPage:
    return TopDealsPage(page)


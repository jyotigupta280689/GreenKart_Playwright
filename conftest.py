"""
This Module contains shared fixtures.
"""
import pytest
from playwright.async_api import Page
from tests.pages.homepage import HomePage

@pytest.fixture
def homepage(page: Page) -> HomePage:
    return HomePage(page)

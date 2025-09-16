import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.oreder_page import OrderPage

@pytest.fixture
def login(page: Page):
    lp = LoginPage(page)
    lp.navigate()
    return lp

@pytest.fixture
def order(page: Page):
    od = OrderPage(page)
    od.navigate()
    return od
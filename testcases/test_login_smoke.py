import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

@pytest.mark.smoke
def test_login_page_opens(page,config):
    login_page=LoginPage(page,config["base_url"])
    login_page.open()
    expect(page).to_have_title("Swag Labs")
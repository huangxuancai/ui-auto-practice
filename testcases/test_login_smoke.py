import pytest
from playwright.sync_api import expect

@pytest.mark.smoke
def test_login_page_opens(page,config):
    page.goto(config["base_url"])
    expect(page).to_have_title("Swag Labs")
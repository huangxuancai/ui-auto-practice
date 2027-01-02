import pytest
import yaml
from pathlib import Path
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

ROOT = Path(__file__).resolve().parent.parent
USERS = yaml.safe_load((ROOT / "data" / "users.yaml").read_text(encoding="utf-8"))

@pytest.mark.parametrize("user",USERS["valid"])
def test_login_success(page,config,user):
    login_page=LoginPage(page,config["base_url"])
    login_page.login(user["username"],user["password"])
    inventory_page=InventoryPage(page,config["base_url"])
    expect(page).to_have_url(config["base_url"]+user["expected_path"])
    expect(inventory_page.title).to_have_text(user["expected_title"])

@pytest.mark.parametrize("user",USERS["invalid"])
def test_login_failure(page,config,user):
    login_page=LoginPage(page,config["base_url"])
    login_page.open()
    login_page.submit(user["username"],user["password"])
    expect(login_page.error_message).to_contain_text(user["expected_error"])


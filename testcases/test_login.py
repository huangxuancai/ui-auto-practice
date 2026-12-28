import pytest
import yaml
from pathlib import Path
from playwright.sync_api import expect

ROOT = Path(__file__).resolve().parent.parent
USERS = yaml.safe_load((ROOT / "data" / "users.yaml").read_text(encoding="utf-8"))

@pytest.mark.parametrize("user",USERS["valid"])
def test_login_success(page,config,user):
    page.goto(config["base_url"])
    page.get_by_placeholder("Username").fill(user["username"])
    page.get_by_placeholder("Password").fill(user["password"])
    page.get_by_role("button",name="Login").click()
    expect(page).to_have_url(config["base_url"]+user["expected_path"])
    expect(page.locator(".title")).to_have_text(user["expected_title"])

@pytest.mark.parametrize("user",USERS["invalid"])
def test_login_failure(page,config,user):
    page.goto(config["base_url"])
    page.get_by_placeholder("Username").fill(user["username"])
    page.get_by_placeholder("Password").fill(user["password"])
    page.get_by_role("button",name="Login").click()
    expect(page.locator("[data-test='error']")).to_contain_text(user["expected_error"])


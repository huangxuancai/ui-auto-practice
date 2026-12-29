from playwright.sync_api import expect
def test_fail_demo(page,config):
    page.goto(config["base_url"])
    expect(page).to_have_title("故意失败的标题")
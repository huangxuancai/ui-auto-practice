r"""W7 Day1 实验：Playwright 入门 —— page.goto + CSS 选择器定位。

10 条用例，全部是「能定位到 / 能读出 / 数得清」三件事。
运行：
    cd C:\\Users\\-\\Desktop\\project_UI-Auto-Practice_20251221_v1.0
    ..\\study_Python-Basics_20251108_v1.0\\python-basics\\venv\\Scripts\\python.exe -m pytest -q

夹具 `home`（conftest.py）已经 page.goto 到 mock_site/index.html。
"""


def test_goto_title_and_url(home):
    """page.goto 之后：标题和 URL 都对。"""
    assert home.title() == "ShopLite · 商品列表"
    assert home.url.endswith("/mock_site/index.html")


def test_locator_by_id(home):
    """#id 选一个；.inner_text() 读它的文字。"""
    assert home.locator("#product-list").count() == 1
    assert home.locator("#product-heading").inner_text() == "商品列表"


def test_locator_by_class(home):
    """.class 选一类：3 张商品卡。"""
    assert home.locator(".product-card").count() == 3


def test_locator_by_tag_and_class(home):
    """标签 + 类名：h3.product-name 正好 3 个。"""
    assert home.locator("h3.product-name").count() == 3


def test_locator_by_attribute(home):
    """[属性=值]：data-testid 是给自动化留的钩子。"""
    assert home.locator('[data-testid="product-item"]').count() == 3


def test_locator_descendant(home):
    """后代选择器：空格分开，从 #product-list 往下找 .product-name。"""
    assert home.locator("#product-list .product-name").count() == 3


def test_locator_first_last_nth(home):
    """first / last / nth(0 起) 取第几个。"""
    names = home.locator(".product-name")
    assert names.first.inner_text() == "机械键盘"
    assert names.last.inner_text() == "显示器"
    assert names.nth(1).inner_text() == "无线鼠标"


def test_locator_get_attribute(home):
    """读属性用 get_attribute，不是 inner_text。"""
    first = home.locator('[data-testid="product-item"]').first
    assert first.get_attribute("data-sku") == "SKU-001"
    assert home.locator(".nav-link").first.get_attribute("href") == "#products"


def test_locator_count_zero_when_missing(home):
    """locator 查不到不是报错：count() == 0。"""
    assert home.locator(".not-exist").count() == 0


def test_locator_all_inner_texts_and_filter(home):
    """.all_inner_texts() 一次读全部；.filter(has_text=...) 按文字过滤。"""
    assert home.locator(".product-name").all_inner_texts() == ["机械键盘", "无线鼠标", "显示器"]
    assert home.locator(".product-card").filter(has_text="键盘").count() == 1

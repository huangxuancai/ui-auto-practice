# ui-auto-practice

W7（2026-12-21 - 12-27）的 Playwright UI 自动化练习仓库。

## W7 Day1–Day6 有什么

| 文件 | 是什么 |
|---|---|
| `mock_site/index.html` | 本地被测页 ShopLite（商品列表，file:// 打开；搜索框带 label 供 get_by_label 练习） |
| `mock_site/day3.html` · `frame.html` · `popup.html` | D3 交互练习页（点击/输入/下拉/iframe 里的页面/新窗口） |
| `mock_site/day4.html` | D4 等待与断言练习页（点击后 800ms 才「加载完成」） |
| `tests/test_w7d1_locator.py` | 10 条 CSS 定位用例（主实验） |
| `labs/code_tasks/my_first.py` | **D1 自己从零手写的 26 行脚本**（三层对象 + CSS 选择器 + 读值 + strict mode） |
| `labs/code_tasks/my_day2_locators.py` | **D2 自己手写的 25 行脚本**（XPath + get_by_role / label / placeholder / text / testid） |
| `labs/code_tasks/my_day3_actions.py` | **D3 自己手写的 29 行脚本**（click / fill / select_option / frame_locator / expect_popup） |
| `labs/code_tasks/my_day4_expect.py` | **D4 自己手写的 26 行脚本**（expect 断言 + 自动等待） |
| `labs/code_tasks/my_day5_capture.py` | **D5 自己手写的 28 行脚本**（截图 / 录屏 / trace） |
| `labs/code_tasks/my_day6_saucedemo.py` | **D6 真实网站脚本 1**（saucedemo 登录 + 加购物车） |
| `labs/code_tasks/my_day6_theinternet.py` | **D6 真实网站脚本 2**（the-internet 登录 + 退出） |
| `labs/code_tasks/my_day6_automationexercise.py` | **D6 真实网站脚本 3**（automationexercise 搜索） |
| `artifacts/w7d5/` | D5 产物：before.png / after.png / panel.png、trace.zip、videos/page@*.webm |
| `labs/code_tasks/t01_first_script.py` … `t06_filter.py` | 备用挖空练习 |
| `labs/answers/` | 参考答案（封存：你交卷、我 review 过才看） |
| `conftest.py` | `home` 夹具（page.goto）+ TEMP/TMP 指到 `.tmp` |
| `pytest.ini` / `requirements.txt` | 配置与依赖 |

## 怎么跑

```powershell
cd C:\Users\-\Desktop\project_UI-Auto-Practice_20251221_v1.0
..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe -m pytest -m smoke
# 1 passed
# W7 旧用例： pytest tests/
```

## 项目 2 · W8 起（Web UI 自动化框架）

W7 的练习脚本保留在 `labs/`、`tests/`；项目 2 在仓库根目录按框架分层：

| 文件 | 作用 |
|---|---|
| `config/config.yaml` | 环境配置：`base_url`、`timeout` |
| `conftest.py` | `config` fixture（session 级，`yaml.safe_load` 读配置）+ `pytest_runtest_makereport` hook（失败自动截图） |
| `testcases/test_login_smoke.py` | 第一条冒烟用例：打开 saucedemo 登录页，断言标题 `Swag Labs` |
| `testcases/test_login.py` | 数据驱动登录：`test_login_success`（valid 1 条）+ `test_login_failure`（invalid 3 条），YAML + parametrize；用例调用 `LoginPage` 的 `login()` / `open()` + `submit()` |
| `testcases/test_cart.py` | 购物车 E2E：`test_cart_e2e`（LoginPage → InventoryPage → CartPage；登录 → 加购 Backpack → 进购物车 → 断言商品名/数量/价格，用例层无选择器） |
| `data/users.yaml` | 登录数据：valid 1 条 + invalid 3 条（错误密码 / 空用户名 / locked_out_user） |
| `demos/test_fail_demo.py` | 故意失败的演示用例（不在 testpaths 内，显式 `pytest demos/test_fail_demo.py` 跑） |
| `screenshots/` | 失败自动截图：`用例名_时间戳.png`（例 `test_fail_demo_chromium_20261229-193148.png`） |
| `pytest.ini` | `testpaths = testcases`；注册 `smoke` marker |
| `pages/__init__.py` | 标记 `pages/` 为 Python 包 |
| `pages/base_page.py` | `BasePage` 基类：`__init__` 存 `self.page`；`navigate / click / fill / screenshot` 通用动作 |
| `pages/login_page.py` | `LoginPage(BasePage)`：4 个定位器属性 + `open() / submit() / login()` |
| `pages/inventory_page.py` | `InventoryPage(BasePage)`：`title / cart_badge / cart_link` + `add_to_cart(product_name)` + `go_to_cart()` |
| `pages/cart_page.py` | `CartPage(BasePage)`：`title / items` + `item_name(index) / item_quantity(index) / item_price(index)`（返回行内定位器） |

验收：
- W8 Day1：`pytest -m smoke` → **1 passed in 2.88s**
- W8 Day2：`pytest` → **5 passed**（冒烟 1 + 成功 1 + 失败 3）
- W8 Day3：`pytest demos/test_fail_demo.py` → **1 failed** 且 `screenshots/` 生成截图；`pytest` → **5 passed**
- W8 Day4：`pytest` → **6 passed**（新增 `test_cart_e2e` 购物车 E2E）
- W8 Day5：Page Object 改造一（BasePage + LoginPage，`test_login.py` 改用页面对象）→ **6 passed**
- W8 Day6：Page Object 改造二（InventoryPage + CartPage + `test_cart.py` 改用页面对象）→ **6 passed**

## 环境

- Python: `study_Python-Basics_20251108_v1.0\python-basics\venv`（3.11.9）
- `playwright==1.66.1` / `pytest-playwright==0.10.0`
- 浏览器：`%LOCALAPPDATA%\ms-playwright\chromium-1260`
- 本机注意：Playwright 的 driver 在 `%TEMP%` 建临时目录会 EPERM → `conftest.py` 把 `TEMP`/`TMP` 指到仓库的 `.tmp/`

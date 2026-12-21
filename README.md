# ui-auto-practice

W7（2026-12-21 - 12-27）的 Playwright UI 自动化练习仓库。

## 今天（W7 Day1）有什么

| 文件 | 是什么 |
|---|---|
| `mock_site/index.html` | 本地被测页 ShopLite（商品列表，file:// 打开，不用起服务） |
| `tests/test_w7d1_locator.py` | 10 条 CSS 定位用例（主实验） |
| `labs/code_tasks/my_first.py` | **本次自己从零手写的 26 行脚本**（三层对象 + CSS 选择器 + 读值 + strict mode） |
| `labs/code_tasks/t01_first_script.py` … `t06_filter.py` | 备用挖空练习 |
| `labs/answers/` | 参考答案（封存：你交卷、我 review 过才看） |
| `conftest.py` | `home` 夹具（page.goto）+ TEMP/TMP 指到 `.tmp` |
| `pytest.ini` / `requirements.txt` | 配置与依赖 |

## 怎么跑

```powershell
cd C:\Users\-\Desktop\project_UI-Auto-Practice_20251221_v1.0
..\study_Python-Basics_20251108_v1.0\python-basics\venv\Scripts\python.exe -m pytest
# 10 passed in 2.71s
```

## 环境

- Python: `study_Python-Basics_20251108_v1.0\python-basics\venv`（3.11.9）
- `playwright==1.66.1` / `pytest-playwright==0.10.0`
- 浏览器：`%LOCALAPPDATA%\ms-playwright\chromium-1260`
- 本机注意：Playwright 的 driver 在 `%TEMP%` 建临时目录会 EPERM → `conftest.py` 把 `TEMP`/`TMP` 指到仓库的 `.tmp/`

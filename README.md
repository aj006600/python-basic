# Python 基礎快速上手

> **重整中**：新版一章一章從舊版搬過來，只留面試會考、容易答錯的內容，太細的不收。

新版先收這些主題：變數與物件、list、dict、tuple、set、運算、流程控制、函式。每章是濃縮的教學：一條規則、一個最小範例（輸出直接顯示）、常見錯誤和改法。

| 章 | 內容 |
|---:|---|
| 1 | [變數與物件](01-variables-and-objects.md) |
| 2 | [list](02-list.md) |
| 3 | [dict、tuple、set](03-dict-tuple-set.md) |
| 4 | [運算](04-operators.md) |
| 5 | [流程控制](05-control-flow.md) |
| 6 | [函式](06-functions.md) |
| 7 | [例外處理](07-exceptions.md) |
| 8 | [迭代](08-iteration.md) |
| 9 | [物件導向](09-oop.md) |
| 10 | [GIL、並行與 asyncio](10-concurrency.md) |
| 11 | [AI 應用常用的 Python](11-python-for-ai.md) |

舊版的完整內容在 [legacy/](legacy/README.md)，新版完成後會移除。

## 驗證

每段程式都實際執行過，輸出和錯誤訊息是 **Python 3.13.7** 的真實結果：

```bash
uv run --python 3.13 --no-project scripts/verify.py            # 檢查根目錄的新版章節
uv run --python 3.13 --no-project scripts/verify.py --update   # 用實際執行結果改寫輸出
```

# Python 基礎快速上手

> **重整中**：新版一章一章從舊版搬過來，只留面試會考、容易答錯的內容，太細的不收。

新版先收這些主題：變數與物件、list、dict、tuple、set、運算、流程控制、函式。教學和練習題分開放，教學讀起來不被題目打斷，練習題也不會先告訴你考哪一節。

| 章 | 教學 | 練習 |
|---:|---|---|
| 1 | [變數與物件](01-variables-and-objects.md) | [練習題](practice/01-variables-and-objects.md) |

舊版的完整內容在 [legacy/](legacy/README.md)，新版完成後會移除。

## 驗證

每段程式都實際執行過，輸出和錯誤訊息是 **Python 3.13.7** 的真實結果：

```bash
uv run --python 3.13 --no-project scripts/verify.py            # 檢查根目錄和 practice/
uv run --python 3.13 --no-project scripts/verify.py --update   # 用實際執行結果改寫輸出
```

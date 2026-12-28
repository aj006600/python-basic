# Python 基礎快速上手

> AI 應用工程師面試前的 Python 基礎：每章只留最常見、最重要的觀念，用一條規則、一個最小範例、一個最常見的錯講完。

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

第 1–6 章是語言基礎，第 7–10 章是常被問的進階觀念，第 11 章是 AI 應用常用的寫法。依順序讀；範例的輸出就寫在程式下面，先自己想一下會印出什麼，再看輸出。

## Python 版本與驗證

所有輸出和錯誤訊息都是 **Python 3.13.7** 實際執行的結果，由 [`scripts/verify.py`](scripts/verify.py) 產生和檢查：

```bash
uv run --python 3.13 --no-project scripts/verify.py              # 檢查所有章節
uv run --python 3.13 --no-project scripts/verify.py --update     # 用實際執行結果改寫輸出
uv run --python 3.13 --no-project --with pydantic scripts/verify.py --third-party   # 連第 11 章的 Pydantic 範例一起跑
```

verify 也會檢查每章的版面（標題、一句話重點、節號連續、不用 emoji 圖示）、每個連結都找得到，以及這份 README 有列出每一章。

錯誤訊息裡 `^^^` 的位置標記和部分用字會隨 Python 版本不同。面試時重點是**錯誤類型**和原因，不用背訊息的逐字內容。

自己跑範例時，把程式存成 `main.py` 再執行（`uv run --python 3.13 --no-project main.py`），traceback 就會和文件一樣顯示 `File "main.py"`。

## 舊版

舊版是題目導向的 8 章（猜輸出、A 和 B 哪個會報錯、Debug、口答），保留在 git tag [`v1`](https://github.com/aj006600/python-basic/tree/v1)。

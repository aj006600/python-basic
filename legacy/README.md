# Python 基礎快速上手

> **看到程式 → 先問「改物件還是換貼名字」「可變還是不可變」→ 說出輸出或錯誤類型 → 講出為什麼 → 給出改法**

分成兩部分：

1. **看程式問輸出**，或 A、B 兩段程式哪個會報錯。
2. **Debug**：給程式和錯誤訊息，說出哪裡錯、為什麼報錯、怎麼改。

每段程式都實際執行過，文件中的輸出和錯誤訊息是 **Python 3.13.7** 的真實結果（由 [`scripts/verify.py`](../scripts/verify.py) 產生和檢查）。只用標準函式庫；第 8 章的 Pydantic 範例另外標註。

## 怎麼使用

| 階段 | 做法 |
|---|---|
| **學習** | 依[學習順序](#學習順序)讀章節。每個考點先做題：自己**講出**答案，再展開「答案」對照；不熟的考點再展開「觀念說明」 |
| **練口說** | 每個考點最後的「口答」：先看面試官的問題自己講一次，再展開「20 秒口答與追問」對照，每段控制在 20 秒內 |
| **面試前 10 分鐘** | 看 [cheatsheet.md](cheatsheet.md) |

## Python 版本

錯誤訊息的用字和 `^^^` 標記會隨版本改變。本教材用 **Python 3.13.7** 產生，用其他版本跑會看到以下差異：

| 版本 | 和本教材的差別（用 `verify.py --python` 實際跑全部程式比對） |
|---|---|
| 3.13.x | 完全相同 |
| 3.12 | 錯誤類型和訊息幾乎都相同，差在 `^^^` 標記：3.13 會把被呼叫的函式標成 `~`（例如 `~~~^^^^^^^`），3.12 全部是 `^`。另外 `json` 遇到尾逗號的訊息不同 |
| 3.11 | 同 3.12，再加上幾個訊息的用字不同（例如預設參數順序的 `SyntaxError`、`min()` 遇到空序列、`"is" with a literal` 警告），traceback 裡的 list comprehension 會多一層 `<listcomp>` |
| 3.10 以前 | 沒有 `^^^` 位置標記；部分訊息完全不同，例如 `UnboundLocalError` 是舊說法 `local variable 'x' referenced before assignment` |

這張表是精簡教材之前用各版本實際跑出來的；之後新增的少數題目只用 3.13 驗證過。

面試時面試官的版本不一定是 3.13：**錯誤類型和白話意思**才是答題重點，不需要背訊息的逐字內容。

準備 3.13（擇一）：

```bash
python3.13 --version                         # 已經有就直接用
uv python install 3.13                       # 用 uv 安裝
uv run --python 3.13 --no-project python     # 開一個 3.13 的互動模式（REPL）
```

自己跑範例時，把程式存成 `main.py` 再執行（`uv run --python 3.13 --no-project main.py`），traceback 就會和文件一樣顯示 `File "main.py"`。在 REPL 或 Jupyter 裡跑，檔名和行號的顯示方式不同，但最後一行的錯誤類型和訊息相同。

## 章節總表

圖例：【必考】一定要會 · 【常考】很常出現 · 【加分】點到為止。狀態欄自己更新：⬜ 未讀 · 🟨 讀過但不熟 · ✅ 熟練

| # | 章節 | 優先級 | 一句話重點 | 狀態 |
|---:|---|---|---|:---:|
| 1 | [變數與物件模型](01-variables-and-objects.md) | 【必考】 | 變數是貼在物件上的名字，`=` 不複製；分清「改物件」和「換貼名字」、可變和不可變。所有猜輸出題的根 | ⬜ |
| 2 | [list](02-list.md) | 【必考】 | 取單一元素越界報錯、切片不會；改動 list 的方法原地修改並回傳 `None`；不要邊迭代邊刪 | ⬜ |
| 3 | [tuple、set、dict、str](03-tuple-set-dict-str.md) | 【必考】 | 只考兩件事：能不能改、怎麼取值；`d[k]` 會 `KeyError`、`d.get(k)` 不會；字串方法都回傳新字串 | ⬜ |
| 4 | [型別與運算](04-types-and-operators.md) | 【必考】 | `/` 回傳 float、`//` 往負無窮取整；float 不能用 `==` 比；`and` / `or` 回傳運算元本身 | ⬜ |
| 5 | [流程控制與函式](05-control-flow-and-functions.md) | 【必考】 | `range` 含頭不含尾；沒有 `return` 回傳 `None`；預設參數只建立一次；函式裡賦值就是區域變數 | ⬜ |
| 6 | [讀錯誤訊息與 Debug](06-errors-and-debugging.md) | 【必考】 | traceback 由下往上讀：最後一行是什麼錯、最後一個 `File` 是哪一行；報錯的那一行不一定是寫錯的那一行，要往回追值從哪裡來 | ⬜ |
| 7 | [觀念口答題](07-concepts.md) | 【常考】 | 照「定義 → 差在哪 → 例子」回答；generator 只能走一次、可變的類別屬性被所有實例共用、子類別寫了 `__init__` 要呼叫 `super().__init__()`、I/O-bound 用 asyncio、CPU-bound 用 multiprocessing | ⬜ |
| 8 | [AI 應用工程師會被延伸問的 Python](08-python-for-ai-engineers.md) | 【加分】 | 模型輸出是不可信的字串：先清理再解析、用 Pydantic 驗證；API 呼叫用 async 並行，只對暫時性錯誤重試 | ⬜ |

| 其他檔案 | 內容 |
|---|---|
| [cheatsheet.md](cheatsheet.md) | 一頁小抄：容器比較表、原地修改回傳 `None` 的方法、切片規則、Debug 答題四步驟、常見錯誤對照表。後兩張和容器比較表只放在這裡，第 3、6 章連過來 |

## 學習順序

**最常答錯的 8 個考點**：[1.5 淺複製](01-variables-and-objects.md#15-淺複製copylist必考)、[1.9 `[[0] * 3] * 3`](01-variables-and-objects.md#19-0--3--3-的陷阱必考)、[2.3 索引越界 vs 切片越界](02-list.md#23-取單一元素越界會報錯切片不會必考)、[2.8 原地修改回傳 `None`](02-list.md#28-哪些方法原地修改並回傳-none必考)、[2.9 邊迭代邊刪](02-list.md#29-邊迭代邊修改-list-的陷阱必考)、[4.5 `and` / `or`](04-types-and-operators.md#45-and--or-的回傳值與短路必考)、[5.6 可變預設參數](05-control-flow-and-functions.md#56-預設參數與可變預設參數陷阱必考)、[5.8 函式裡 `count += 1`](05-control-flow-and-functions.md#58-變數作用域legb與-unboundlocalerror必考)。下面的計畫會再回來做一次。

### 只有一晚（約 3 小時）

先保住「物件模型」和「讀錯誤訊息」，這兩個撐起大部分的題目。

| 時間 | 讀什麼 |
|---|---|
| 20 分 | [cheatsheet.md](cheatsheet.md) 整頁 |
| 50 分 | [第 1 章](01-variables-and-objects.md)：每個考點的題目（所有猜輸出題的根），答錯的再展開觀念說明 |
| 40 分 | [第 6 章](06-errors-and-debugging.md)：[6.1](06-errors-and-debugging.md#61-讀-traceback-與答題四步驟必考)、[6.2](06-errors-and-debugging.md#62-報錯的那一行不一定是寫錯的那一行必考) 的題目，再做 [Debug 練習](06-errors-and-debugging.md#67-debug-練習必考)的題 17–21 |
| 40 分 | 第 2、3、5 章：只做「A 和 B 哪個會報錯」的題目 |
| 20 分 | 最常答錯的 8 個考點：每個考點的題目自己答一次再展開 |
| 10 分 | 再看一次 cheatsheet 的錯誤對照表 |

### 三天

| 天 | 讀什麼 |
|---|---|
| 第 1 天 | 第 1–3 章（全部【必考】）：每題都先自己講出答案再展開 |
| 第 2 天 | 第 4–6 章：第 6 章的 Debug 題（20 題）全部用「什麼錯、哪一行、真正原因、怎麼改」講一次 |
| 第 3 天 | 第 7、8 章的口答；最常答錯的 8 個考點；最後看 cheatsheet |

### 一週

| 天 | 讀什麼 |
|---|---|
| 第 1 天 | 第 1 章：每張圖自己畫一次，19 題全做 |
| 第 2 天 | 第 2、3 章 |
| 第 3 天 | 第 4、5 章 |
| 第 4 天 | 第 6 章：[常見錯誤類型](06-errors-and-debugging.md#66-常見錯誤類型必考)，Debug 題每題講出兩種改法 |
| 第 5 天 | 第 7、8 章：每個考點的口答逐題講出來、計時 |
| 第 6 天 | 每章抽 3–5 題，計時、出聲講一輪；講不順的考點把狀態改成 🟨 |
| 第 7 天 | 重做狀態是 🟨 的章節題目、最常答錯的 8 個考點，最後看 cheatsheet |

## 每章的結構

章首只有一段**一句話重點**（這章最精簡的結論，複習時先看這段），接著每個考點一節 `## N.M 考點名稱【必考】`，依序是：

| 部分 | 內容 |
|---|---|
| ▶ 觀念說明 | 白話、圖、表、最小範例；題目答案要用到的觀念都在這裡 |
| **題 k**（猜輸出 / A 和 B 哪個會報錯 / Debug） | 只顯示程式（Debug 題連錯誤訊息一起顯示）；題號整章連續 |
| ▶ 答案 | 實際輸出（A/B 題依序是 A 和 B 的輸出），加一兩句為什麼；Debug 題照四步驟回答，附兩種改法 |
| **口答** | 面試官的問題 |
| ▶ 20 秒口答與追問 | 約 20 秒的回答，照「定義 → 為什麼或差在哪 → 例子」；後面接面試官可能的追問 |

▶ 的部分摺在 `<details>` 裡，點開才看得到。觀念說明會畫出題目的結果，複習時先做題、再展開觀念說明。第 6 章最後一個考點是 Debug 練習。

## 驗證：verify.py

```bash
uv run --python 3.13 --no-project scripts/verify.py                  # 檢查全部教材
uv run --python 3.13 --no-project scripts/verify.py --update         # 用真實執行結果重寫輸出區塊
uv run --python 3.13 --no-project scripts/verify.py 02-list.md       # 只檢查某個檔案
uv run --python 3.13 --no-project --with pydantic scripts/verify.py --third-party   # 連第三方套件的區塊一起跑
```

- 每個 ` ```python ` 區塊都在**獨立的程序**裡執行：存成空資料夾裡的 `main.py` 再跑，stdout 和 stderr 依順序合在一起就是它的輸出。
- 輸出寫在 `<!-- output -->` … `<!-- /output -->` 之間，必須和真實結果一字不差。輸出區塊可以緊接在程式後面，也可以放在後面的 `<details>` 答案裡（A/B 題就是 A 的輸出在前、B 的在後）。
- 區塊前可以加標記（HTML 註解，GitHub 上看不到；看原始 Markdown 時會先看到答案，要注意）：
  - `<!-- verify: error TypeError -->`：這段必須以這種錯誤結束，文件裡貼的是真實的 traceback。
  - `<!-- verify: skip third-party -->`：需要第三方套件，預設略過，加 `--third-party` 才執行。
  - `<!-- verify: skip 原因 -->`：不執行，例如無窮迴圈的示範。
- 執行完會列出所有略過的區塊和原因；import 了第三方套件（`pydantic`、`httpx`、`requests`、`openai`、`anthropic`、`tenacity`）卻沒標記，會直接失敗。
- 每段都用兩個不同的 `PYTHONHASHSEED` 各跑一次，輸出不同就失敗：避免把「字串 set 的順序」這種每次執行都可能不同的結果寫進文件。記憶體位址（`0x...`）比對時忽略。
- traceback 裡的路徑會正規化，讓文件不綁定某台電腦：暫存資料夾拿掉，只留 `main.py`；標準函式庫和第三方套件的 frame 顯示成 `<stdlib>/json/decoder.py`、`<site-packages>/...`，你自己執行時看到的會是實際的安裝路徑。輸出裡如果出現家目錄的路徑，驗證直接失敗。
- 章節檔案（`NN-*.md`）要符合[每章的結構](#每章的結構)：章首只有標題和一句話重點；考點標題是 `## N.M 名稱【必考|常考|加分】`、依序編號，沒有其他層級的標題；每個考點先有「觀念說明」摺疊，題目寫成 `**題 k**（猜輸出|A 和 B 哪個會報錯|Debug）標題`、全章連續編號，每題後面接「答案」摺疊；最後是 `**口答**：` 和「20 秒口答與追問」摺疊。`<details>` 不能巢狀。
- 連到其他檔案和標題（`#錨點`，照 GitHub 產生錨點的規則）的連結都必須存在。

## 目錄結構

```text
.
├── README.md                          # 導覽、版本說明、學習順序
├── 01-variables-and-objects.md        # 第 1–8 章
├── 02-list.md
├── 03-tuple-set-dict-str.md
├── 04-types-and-operators.md
├── 05-control-flow-and-functions.md
├── 06-errors-and-debugging.md
├── 07-concepts.md
├── 08-python-for-ai-engineers.md
├── cheatsheet.md                      # 一頁小抄
└── scripts/verify.py                  # 執行並檢查所有程式區塊、章節版面和連結
```

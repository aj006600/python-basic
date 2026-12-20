# 第 8 章 AI 應用工程師會被延伸問的 Python【加分】

> **一句話重點**：模型的輸出是**不可信的字串**，API 呼叫是**會失敗的網路請求**。所以 JSON 要先清理再解析，結構用 Pydantic 驗證；呼叫用 async 並行，再加上限流、逾時，而且只對**暫時性錯誤**重試。這章點到為止，每個主題只講面試會追問的那一層；除了 8.5 的 Pydantic，其他程式都只用標準函式庫。

---

## 8.1 JSON 的解析與輸出【加分】

<details>
<summary>觀念說明</summary>

JSON 是「文字」，Python 的 dict / list 是「物件」，兩個方向各一個函式：

| 函式 | 方向 | 記法 |
|---|---|---|
| `json.loads(s)` | JSON 字串 → Python 物件 | load **s**tring：從字串讀進來 |
| `json.dumps(obj)` | Python 物件 → JSON 字串 | dump **s**tring：倒出成字串 |
| `json.load(f)` / `json.dump(obj, f)` | 同上，但對象是檔案 | 沒有 s 就是檔案 |

型別對照：

| Python | JSON | 要注意的地方 |
|---|---|---|
| `dict` | object `{}` | key 一律變成字串（題 6） |
| `list`、`tuple` | array `[]` | tuple 會變成 list，`loads` 回來就是 list（題 5） |
| `str` | string | 預設把中文轉成 `\uXXXX`，加 `ensure_ascii=False` 才會保留中文（題 2） |
| `int`、`float` | number | |
| `True` / `False` | `true` / `false` | 小寫 |
| `None` | `null` | |
| `set`、`datetime`、自訂物件 | 不支援 | `dumps` 會報 `TypeError`，要先轉成 list / 字串 |

JSON 的型別比 Python 少，資料經過 `dumps` 再 `loads` 不一定和原本一樣。要存要傳的資料，最好一開始就只用 JSON 有的型別。

`indent` 讓輸出換行縮排，方便人看或寫進 log：

```python
import json

print(json.dumps({"id": 1, "label": "spam"}, indent=2))
```

<!-- output -->
```text
{
  "id": 1,
  "label": "spam"
}
```
<!-- /output -->

`set` 不能直接轉成 JSON，先轉成 list：

```python
import json

try:
    json.dumps({"ids": {3, 1}})
except TypeError as e:
    print("TypeError:", e)
print(json.dumps({"ids": sorted({3, 1})}))
```

<!-- output -->
```text
TypeError: Object of type set is not JSON serializable
{"ids": [1, 3]}
```
<!-- /output -->

</details>

**題 1**（猜輸出）Python 值轉成 JSON

```python
import json

print(json.dumps([None, True, "a"]))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[null, true, "a"]
```
<!-- /output -->

`None` → `null`、`True` → `true`，字串改用雙引號。

</details>

**題 2**（猜輸出）中文的預設輸出

```python
import json

print(json.dumps({"city": "台北"}))
print(json.dumps({"city": "台北"}, ensure_ascii=False))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{"city": "\u53f0\u5317"}
{"city": "台北"}
```
<!-- /output -->

`ensure_ascii` 預設是 `True`，非 ASCII 字元都會轉成 `\uXXXX`。兩種都是合法的 JSON，`loads` 回來一樣；要給人看或存檔時才加 `ensure_ascii=False`。

</details>

**題 3**（猜輸出）`loads` 回來是什麼型別

```python
import json

print(type(json.loads("1.0")).__name__)
print(type(json.loads("[1, 2]")).__name__)
print(type(json.loads('"hi"')).__name__)
print(json.loads('{"ok": true, "score": null}'))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
float
list
str
{'ok': True, 'score': None}
```
<!-- /output -->

`json.loads` 不一定回傳 dict：最外層是什麼，就轉成對應的 Python 型別。`true`、`null` 回來是 `True`、`None`。

</details>

**題 4**（A 和 B 哪個會報錯）最外層是 array

A

<!-- verify: error TypeError -->

```python
import json

data = json.loads('[{"id": 1}, {"id": 2}]')
print(data["id"])
```

B

```python
import json

data = json.loads('[{"id": 1}, {"id": 2}]')
print(data[0]["id"])
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：最外層是 array，`loads` 回來是 list，list 不能用字串當索引。B 先取第 0 個 dict 再取 `id`，印出 `1`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(data["id"])
          ~~~~^^^^^^
TypeError: list indices must be integers or slices, not str
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
1
```
<!-- /output -->

</details>

**題 5**（猜輸出）tuple 經過 JSON 來回

```python
import json

t = (1, 2)
back = json.loads(json.dumps(t))
print(back)
print(back == t)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2]
False
```
<!-- /output -->

JSON 沒有 tuple，`dumps` 時變成 array，`loads` 回來就是 list。`[1, 2] == (1, 2)` 是 `False`：型別不同的序列不會相等。

</details>

**題 6**（猜輸出）整數 key 經過 JSON 來回

```python
import json

d = {1: "a"}
back = json.loads(json.dumps(d))
print(back)
print(back.get(1))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{'1': 'a'}
None
```
<!-- /output -->

JSON object 的 key 只能是字串，`1` 變成 `"1"`。用 `1` 去查就查不到，`get` 回傳 `None`。

</details>

**題 7**（A 和 B 哪個會報錯）模型回了 `null`

A

<!-- verify: error AttributeError -->

```python
import json

data = json.loads('{"tags": null}')
data["tags"].append("new")
print(data)
```

B

```python
import json

data = json.loads('{"tags": null}')
tags = data["tags"] or []
tags.append("new")
print(tags)
```

<details>
<summary>答案</summary>

**A 報錯，`AttributeError`**：`null` 轉成 `None`，`None` 沒有 `append`。B 用 `or []` 把 `None` 換成空 list，印出 `['new']`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    data["tags"].append("new")
    ^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'append'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
['new']
```
<!-- /output -->

</details>

**題 8**（A 和 B 哪個會報錯）解析出來的數字拿去串字串

A

<!-- verify: error TypeError -->

```python
import json

data = json.loads('{"score": 0.9}')
print("score: " + data["score"])
```

B

```python
import json

data = json.loads('{"score": 0.9}')
print(f"score: {data['score']}")
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：JSON 的數字 `loads` 回來是 `float`，不能和字串直接相加。B 用 f-string 自動轉成字串，印出 `score: 0.9`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print("score: " + data["score"])
          ~~~~~~~~~~^~~~~~~~~~~~~~~
TypeError: can only concatenate str (not "float") to str
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
score: 0.9
```
<!-- /output -->

</details>

**口答**：json loads 和 dumps 差在哪？Python 和 JSON 的型別怎麼對應？

<details>
<summary>20 秒口答與追問</summary>

json loads 把 JSON 字串轉成 Python 物件，dumps 反過來轉成字串。JSON 的型別比較少，所以 tuple 會變 list，整數 key 會變字串。中文預設會轉成 u 編碼，加 ensure ascii 等於 False 才保留。

- 追問：`set`、`datetime` 這類不能直接 `dumps` 的型別，除了自己先轉，還有什麼辦法？→ 傳 `default=str` 這類轉換函式，`dumps` 遇到不支援的物件就交給它轉成字串。

</details>

---

## 8.2 解析模型輸出失敗時怎麼處理【加分】

<details>
<summary>觀念說明</summary>

就算 prompt 寫了「只回傳 JSON」，模型還是常常回傳不合法的 JSON。最常見的幾種，`json.loads` 的錯誤訊息（`JSONDecodeError` 的 `msg`）如下：

```python
import json

outputs = [
    'Sure! {"label": "spam"}',
    '```json\n{"label": "spam"}\n```',
    "{'label': 'spam'}",
    '{"label": "spam",}',
    '{"label": "spam"} 以上是結果',
    '{"label": "spam"',
]
for text in outputs:
    try:
        json.loads(text)
    except json.JSONDecodeError as e:
        print(e.msg)
```

<!-- output -->
```text
Expecting value
Expecting value
Expecting property name enclosed in double quotes
Illegal trailing comma before end of object
Extra data
Expecting ',' delimiter
```
<!-- /output -->

| 模型的輸出 | 問題 | `JSONDecodeError` 的訊息 |
|---|---|---|
| `Sure! {...}` | 前面多了說明文字 | `Expecting value` |
| 包在 `` ```json `` 圍欄裡 | 開頭是反引號 | `Expecting value` |
| `{'label': 'spam'}` | 用了單引號（Python 的寫法） | `Expecting property name enclosed in double quotes` |
| `{"label": "spam",}` | 尾逗號 | `Illegal trailing comma before end of object` |
| `{...} 以上是結果` | 後面多了文字 | `Extra data` |
| `{"label": "spam"` | 輸出被截斷（`max_tokens` 不夠） | `Expecting ',' delimiter` |

**處理順序**：

| 步驟 | 做什麼 |
|---|---|
| 1. 清理 | 去掉 `` ```json `` 圍欄，擷取第一個 `{` 到最後一個 `}` |
| 2. 解析 | `json.loads`，成功後再驗證結構（8.5 Pydantic） |
| 3. 帶著錯誤重問 | 失敗時把錯誤訊息附進 prompt，請模型修正，重試 1–2 次 |
| 4. Fallback | 還是失敗就回傳預設值（或 `None`）並記錄原始輸出，不讓整個服務崩潰 |

更根本的做法是從源頭減少失敗：使用模型 API 提供的 JSON mode、structured outputs 或 tool calling，並在 prompt 裡給 schema 和範例。

步驟 1 的寫法是題 9 的 `extract_json`：擷取 `{...}`，前後的說明文字和圍欄一起去掉。

步驟 3、4：失敗時把錯誤訊息回給模型重試，次數用完就回傳 fallback。這裡用一個假模型示範，第一次回單引號，第二次才回對：

```python
import json

replies = iter(["{'label': 'spam'}", '{"label": "spam"}'])

def call_model(prompt):
    return next(replies)

def parse_with_retry(prompt, max_tries=3):
    for attempt in range(1, max_tries + 1):
        text = call_model(prompt)
        try:
            return json.loads(text)
        except json.JSONDecodeError as e:
            print(f"第 {attempt} 次失敗：{e.msg}")
            prompt += f"\n上次的輸出不是合法 JSON（{e.msg}），請只回傳 JSON。"
    return None

print(parse_with_retry("分類這封信"))
```

<!-- output -->
```text
第 1 次失敗：Expecting property name enclosed in double quotes
{'label': 'spam'}
```
<!-- /output -->

</details>

**題 9**（猜輸出）從模型輸出擷取 JSON

```python
import json

def extract_json(text):
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("no JSON object found")
    return json.loads(text[start:end + 1])

data = extract_json('好的，結果如下：\n{"label": "spam", "score": 0.9}\n希望有幫助！')
print(data["label"], data["score"])
print(extract_json('```json\n{"label": "spam"}\n```'))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
spam 0.9
{'label': 'spam'}
```
<!-- /output -->

`find` 找第一個 `{`、`rfind` 找最後一個 `}`，切出中間那段再解析，前後的說明文字和 Markdown 圍欄就被丟掉了。

</details>

**口答**：模型回傳的 JSON 解析失敗，你會怎麼處理？

<details>
<summary>20 秒口答與追問</summary>

模型就算被要求只回 JSON，還是常多了說明文字或包了 Markdown 圍欄。所以我先擷取第一個到最後一個大括號，再用 try 包住 json loads。失敗就帶著錯誤訊息重問一兩次，最後回傳 fallback 並記錄原始輸出。

- 追問：除了 JSON mode 和在 prompt 裡給 schema，還有什麼能降低失敗率？→ 調低 temperature；`max_tokens` 留夠，避免輸出被截斷。
- 追問：fallback 之後呢？→ 記錄原始輸出和錯誤，監控失敗率。失敗率升高通常代表 prompt 或模型版本出了問題。

</details>

---

## 8.3 async 基礎：coroutine、await 與阻塞呼叫【加分】

<details>
<summary>觀念說明</summary>

白話：呼叫模型 API 時，程式大部分時間都在**等網路回應**（I/O bound）。`async` / `await` 讓程式在等待的空檔先去送下一個請求，單一執行緒就能同時等很多個回應。

| 寫法 | 總時間 | 什麼時候用 |
|---|---|---|
| 一個一個 `await` | 每個請求的時間**加總** | 後一個請求需要前一個的結果 |
| `asyncio.gather(...)` | 約等於**最慢的那一個** | 請求彼此獨立 |

```python
import asyncio
import time

async def call_model(prompt):
    await asyncio.sleep(0.1)
    return f"answer to {prompt}"

async def main():
    start = time.perf_counter()
    for p in ["a", "b", "c"]:
        await call_model(p)
    print("依序超過 0.25 秒：", time.perf_counter() - start > 0.25)

    start = time.perf_counter()
    results = await asyncio.gather(*(call_model(p) for p in ["a", "b", "c"]))
    print("並行不到 0.2 秒：", time.perf_counter() - start < 0.2)
    print(results)

asyncio.run(main())
```

<!-- output -->
```text
依序超過 0.25 秒： True
並行不到 0.2 秒： True
['answer to a', 'answer to b', 'answer to c']
```
<!-- /output -->

`asyncio.sleep(0.1)` 代表等 API 回應的 0.1 秒。依序呼叫要 3 × 0.1 秒，`gather` 讓三個請求一起等，總共約 0.1 秒。

寫 async 程式的三條規則：

- 呼叫 async 函式只會建立一個 coroutine 物件，**要 `await` 才會執行**（題 10）。
- `await` 只能寫在 `async def` 裡面；最外層用 `asyncio.run(main())` 啟動 event loop（題 11）。
- async 函式裡不能呼叫會卡住的同步函式：等待要用 `await asyncio.sleep`，不能用 `time.sleep`（題 12）；同步的 HTTP client（例如 `requests`）也一樣會卡住，要換成 async 版本的 client，或丟到 `asyncio.to_thread` 執行。

</details>

**題 10**（猜輸出）呼叫 async 函式，但還沒 await

```python
import asyncio

async def call_model():
    print("calling")
    return "ok"

async def main():
    r = call_model()
    print(type(r).__name__)
    print(await r)
    call_model()
    print("done")

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
coroutine
calling
ok
main.py:11: RuntimeWarning: coroutine 'call_model' was never awaited
  call_model()
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
done
```
<!-- /output -->

呼叫 async 函式只會建立一個 coroutine 物件，**函式本體還沒開始跑**，所以先印 `coroutine`。等到 `await r` 才真的執行，印出 `calling`，再回傳 `ok`。第二次呼叫沒有 `await`，函式本體一行都沒跑（沒有再印 `calling`），Python 會給 `RuntimeWarning: coroutine ... was never awaited`。看到這個警告，就去找哪裡少了 `await`。

</details>

**題 11**（A 和 B 哪個會報錯）在哪裡可以 `await`

A

<!-- verify: error SyntaxError -->

```python
import asyncio

async def call_model():
    return "ok"

result = await call_model()
print(result)
```

B

```python
import asyncio

async def call_model():
    return "ok"

result = asyncio.run(call_model())
print(result)
```

<details>
<summary>答案</summary>

**A 報錯，`SyntaxError`**：`await` 只能寫在 `async def` 裡面，一般腳本的最外層不行（Jupyter 例外，它本身已經在跑 event loop）。程式在編譯階段就被擋下來，一行都沒執行。B 用 `asyncio.run` 啟動 event loop 來跑 coroutine，印出 `ok`。

A 的輸出：

<!-- output -->
```text
  File "main.py", line 6
    result = await call_model()
             ^^^^^^^^^^^^^^^^^^
SyntaxError: 'await' outside function
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
ok
```
<!-- /output -->

</details>

**題 12**（猜輸出）在 async 函式裡用 `time.sleep`

```python
import asyncio
import time

async def call_model():
    time.sleep(0.1)
    return "ok"

async def main():
    start = time.perf_counter()
    await asyncio.gather(call_model(), call_model(), call_model())
    print("超過 0.25 秒：", time.perf_counter() - start > 0.25)

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
超過 0.25 秒： True
```
<!-- /output -->

`time.sleep` 是**同步**的阻塞呼叫，會卡住整個 event loop，其他 coroutine 根本沒有機會執行。就算用了 `gather`，三個請求還是一個一個跑，總共約 0.3 秒。

</details>

---

## 8.4 `asyncio.gather`：結果順序、失敗、限流與逾時【加分】

<details>
<summary>觀念說明</summary>

**`gather` 的結果順序 = 傳入的順序**，不是完成的順序（題 13）。要依完成的順序處理，用 `asyncio.as_completed`（題 14）。

實務上還要加三件事：

| 問題 | 解法 |
|---|---|
| 一次送幾百個請求會被 rate limit（HTTP 429） | `asyncio.Semaphore(n)`：同時最多 n 個在跑（題 15） |
| 其中一個失敗，`gather` 預設把第一個例外丟出來，其他結果拿不到 | `gather(..., return_exceptions=True)`：例外放進結果 list，逐一檢查（題 16） |
| 某個請求卡住不回應 | `asyncio.wait_for(coro, timeout=秒數)` 或 `async with asyncio.timeout(秒數):`（3.11+），逾時丟出 `TimeoutError` |

逾時：

```python
import asyncio

async def call_model():
    await asyncio.sleep(1)
    return "ok"

async def main():
    try:
        await asyncio.wait_for(call_model(), timeout=0.1)
    except TimeoutError:
        print("wait_for 逾時")

    try:
        async with asyncio.timeout(0.1):
            await call_model()
    except TimeoutError:
        print("asyncio.timeout 逾時")

asyncio.run(main())
```

<!-- output -->
```text
wait_for 逾時
asyncio.timeout 逾時
```
<!-- /output -->

Python 3.11 起 `asyncio.TimeoutError` 就是內建的 `TimeoutError`，直接 `except TimeoutError` 即可。

</details>

**題 13**（猜輸出）`gather` 的結果順序

```python
import asyncio

async def call_model(name, delay):
    await asyncio.sleep(delay)
    print("done:", name)
    return name

async def main():
    results = await asyncio.gather(
        call_model("a", 0.3),
        call_model("b", 0.1),
        call_model("c", 0.2),
    )
    print(results)

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
done: b
done: c
done: a
['a', 'b', 'c']
```
<!-- /output -->

`done:` 依**完成**的先後印出（b 最快）；但 `gather` 回傳的 list 依**傳入**的順序排，所以結果可以直接和輸入一一對應。

</details>

**題 14**（猜輸出）用 `as_completed` 依完成順序處理

```python
import asyncio

async def call_model(name, delay):
    await asyncio.sleep(delay)
    return name

async def main():
    tasks = [call_model("a", 0.3), call_model("b", 0.1), call_model("c", 0.2)]
    for fut in asyncio.as_completed(tasks):
        print(await fut)

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
b
c
a
```
<!-- /output -->

`as_completed` 和 `gather` 相反：誰先完成就先拿到誰，適合「先回來的先顯示」（例如串流顯示多個模型的回答）。代價是結果和輸入的對應要自己記（例如讓函式回傳 `name`）。

</details>

**題 15**（猜輸出）`Semaphore` 限制同時數量

```python
import asyncio

sem = asyncio.Semaphore(3)
running = 0
peak = 0

async def call_model():
    global running, peak
    async with sem:
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.05)
        running -= 1

async def main():
    await asyncio.gather(*(call_model() for _ in range(10)))
    print(peak)

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3
```
<!-- /output -->

10 個任務一起開始，但 `Semaphore(3)` 一次只放 3 個進 `async with` 區塊，其他的排隊等前面的離開。

</details>

**題 16**（猜輸出）`gather` 裡有一個失敗

```python
import asyncio

async def call_model(x):
    if x == 2:
        raise ValueError("boom")
    return x * 10

async def main():
    try:
        results = await asyncio.gather(call_model(1), call_model(2), call_model(3))
        print(results)
    except ValueError as e:
        print("只拿到例外：", e)

    results = await asyncio.gather(
        call_model(1), call_model(2), call_model(3),
        return_exceptions=True,
    )
    print(results)

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
只拿到例外： boom
[10, ValueError('boom'), 30]
```
<!-- /output -->

`gather` 預設遇到第一個例外就把它丟出來，第一個 `results` 根本沒被賦值，成功的結果都拿不到（其他請求其實還在背景跑完，只是結果沒人接）。加了 `return_exceptions=True`，失敗的那一個不會丟出例外，而是把**例外物件本身**放進結果 list 的對應位置，之後要用 `isinstance(r, Exception)` 一個一個檢查。

</details>

**口答**：要同時呼叫很多次模型 API，你會怎麼寫？

<details>
<summary>20 秒口答與追問</summary>

呼叫模型 API 大多在等網路，所以用 async，用 gather 同時送出多個請求，總時間約等於最慢的那個，結果順序和傳入順序一樣。實務上再用 Semaphore 限制同時數量，用 return exceptions 收集失敗，並加上逾時。

- 追問：一次送一千個請求，除了被 rate limit 還會怎樣？→ 也可能耗盡連線，一樣用 `asyncio.Semaphore` 限制同時數量。
- 追問：除了 `gather`，還有別的寫法嗎？→ Python 3.11 起有 `asyncio.TaskGroup`：在 `async with` 區塊裡建立任務，其中一個失敗時會取消其他還在跑的任務，例外包成 `ExceptionGroup` 丟出來。

</details>

---

## 8.5 用 Pydantic 驗證結構化輸出【加分】

<details>
<summary>觀念說明</summary>

`json.loads` 成功只代表「是合法的 JSON」，不代表欄位齊全、型別正確（題 17）。Pydantic 讓你用 class 宣告想要的結構，一次完成**解析、型別轉換、驗證**。

> 需要第三方套件：`pip install pydantic`。本節的輸出用 pydantic 2.14.4 產生，`verify.py` 預設略過這些區塊（見 README）。

<!-- verify: skip third-party -->

```python
from pydantic import BaseModel

class Review(BaseModel):
    label: str
    score: int
    tags: list[str] = []

r = Review.model_validate_json('{"label": "positive", "score": "3"}')
print(r)
print(r.score + 1)
print(r.model_dump())
```

<!-- output -->
```text
label='positive' score=3 tags=[]
4
{'label': 'positive', 'score': 3, 'tags': []}
```
<!-- /output -->

- `model_validate_json`：直接吃 JSON 字串，解析和驗證一次完成。
- `"3"` 被轉成 `int` 的 `3`：預設是寬鬆模式（lax mode），能安全轉換的就轉；要完全不轉換可以開 strict 模式。
- 沒給的 `tags` 用預設值 `[]`。

驗證失敗時丟出 `ValidationError`，訊息會列出**哪個欄位、什麼問題**。這段訊息正好可以附進 prompt，請模型修正（8.2 的步驟 3）：

<!-- verify: skip third-party -->

```python
from pydantic import BaseModel, ValidationError

class Review(BaseModel):
    label: str
    score: int

try:
    Review.model_validate_json('{"score": "high"}')
except ValidationError as e:
    print(e)
```

<!-- output -->
```text
2 validation errors for Review
label
  Field required [type=missing, input_value={'score': 'high'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
score
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='high', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```
<!-- /output -->

`Review.model_json_schema()` 可以產生 JSON Schema，拿去給模型 API 的 structured outputs 或寫進 prompt，讓模型知道要回什麼格式。

</details>

**題 17**（A 和 B 哪個會報錯）模型輸出的 key 大小寫不一樣

A

<!-- verify: error KeyError -->

```python
import json

data = json.loads('{"Score": 90}')
print(data["score"])
```

B

```python
import json

data = json.loads('{"Score": 90}')
print(data.get("score", 0))
```

<details>
<summary>答案</summary>

**A 報錯，`KeyError`**：模型回的是 `Score`，用 `score` 去取找不到。B 用 `get` 給預設值，印出 `0`。不過 B 只是不報錯，資料其實拿錯了；實務上應該用 Pydantic 驗證，缺欄位就明確失敗。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(data["score"])
          ~~~~^^^^^^^^^
KeyError: 'score'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
0
```
<!-- /output -->

</details>

**口答**：Pydantic 是做什麼的？和 json loads 差在哪？

<details>
<summary>20 秒口答與追問</summary>

Pydantic 用 class 宣告欄位和型別，一次完成解析、型別轉換和驗證。json loads 成功只代表語法對，Pydantic 才能確認欄位齊全、型別正確。例如驗證失敗會丟 ValidationError，我會把訊息回給模型修正。

- 追問：除了欄位和型別，還要驗證什麼？→ 值在不在允許範圍內，一樣交給 Pydantic 這類工具驗證。
- 追問：Pydantic 還能拿來做什麼？→ `model_json_schema()` 產生的 JSON Schema 也能當 tool calling 的 tool 定義；也常用來定義 API 的 request / response（例如 FastAPI）。

</details>

---

## 8.6 呼叫外部 API 的錯誤處理與重試【加分】

<details>
<summary>觀念說明</summary>

重試的原則：**只重試「再試一次可能會好」的錯誤**。

| 錯誤 | HTTP 狀態碼 | 重試？ | 原因 |
|---|---|:---:|---|
| 逾時、連線中斷 | — | ✅ | 暫時性的網路問題 |
| 請求太多（rate limit） | 429 | ✅ | 等一下就好；有 `Retry-After` header 就照它等 |
| 伺服器錯誤、過載 | 500、502、503、504 | ✅ | 對方暫時有問題 |
| 請求格式錯 | 400 | ❌ | 原封不動再送一次，結果一樣 |
| 認證失敗、沒有權限 | 401、403 | ❌ | 要修 API key 或權限 |
| 輸出格式不對（JSON、Pydantic 驗證失敗） | — | 換方式 | 不是原封不動重送，而是把錯誤附進 prompt 重問（8.2） |

**Exponential backoff + jitter**：每次失敗後等待的時間加倍（1、2、4、8 秒⋯），再加一點隨機時間（jitter），並設定最多重試幾次。

| 設計 | 為什麼 |
|---|---|
| 等待時間加倍 | 對方過載時，馬上重試只會讓它更忙 |
| 加 jitter | 避免大量 client 在同一個時間點一起重試，又把對方打垮（thundering herd） |
| 最大次數 | 不能無限重試；用完就把例外往上丟，或回傳 fallback |

題 18 的 `with_retry` 就是這個寫法（等待時間用毫秒等級，只為了示範）。重點在 `except` 只接住暫時性錯誤：不在清單裡的錯誤第一次就直接往上丟（題 20），把所有例外都接起來重試是反例（題 21）。次數用完時用 `raise` 把最後一次的例外丟給呼叫端（題 19），由呼叫端決定要回傳 fallback 還是顯示錯誤。

實務上不用自己寫迴圈：可以用 `tenacity` 套件的 `@retry` 裝飾器設定次數、等待策略和要重試的例外；很多官方 SDK 也內建了重試設定。

</details>

**題 18**（猜輸出）重試幾次才成功

```python
import random
import time

calls = 0

def call_api():
    global calls
    calls += 1
    if calls < 3:
        raise TimeoutError("slow")
    return "ok"

def with_retry(func, max_tries=5, base=0.001):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except TimeoutError:
            print("retry", attempt)
            time.sleep(base * 2 ** (attempt - 1) + random.uniform(0, base))
    return "fallback"

print(with_retry(call_api))
print(calls)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
retry 1
retry 2
ok
3
```
<!-- /output -->

第 1、2 次逾時，各印一次 `retry`，再分別等 `base` 的 1 倍、2 倍加一點隨機時間；第 3 次成功就直接 `return`，不會用完 5 次。

</details>

**題 19**（A 和 B 哪個會報錯）重試次數不夠

A

<!-- verify: error TimeoutError -->

```python
calls = 0

def call_api():
    global calls
    calls += 1
    if calls <= 2:
        raise TimeoutError(f"timeout on call {calls}")
    return "ok"

def with_retry(func, max_tries):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except TimeoutError:
            if attempt == max_tries:
                raise

print(with_retry(call_api, max_tries=2))
```

B

```python
calls = 0

def call_api():
    global calls
    calls += 1
    if calls <= 2:
        raise TimeoutError(f"timeout on call {calls}")
    return "ok"

def with_retry(func, max_tries):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except TimeoutError:
            if attempt == max_tries:
                raise

print(with_retry(call_api, max_tries=3))
```

<details>
<summary>答案</summary>

**A 報錯，`TimeoutError`**：假 API 前兩次都逾時，A 只給 2 次機會，第 2 次失敗時 `raise` 把例外丟出去。B 第 3 次成功，印出 `ok`。注意 traceback 最後一行是**最後一次**失敗的訊息（`timeout on call 2`）。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 18, in <module>
    print(with_retry(call_api, max_tries=2))
          ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "main.py", line 13, in with_retry
    return func()
  File "main.py", line 7, in call_api
    raise TimeoutError(f"timeout on call {calls}")
TimeoutError: timeout on call 2
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
ok
```
<!-- /output -->

</details>

**題 20**（猜輸出）不在重試清單裡的錯誤

```python
calls = 0

def call_api():
    global calls
    calls += 1
    raise PermissionError("401 invalid api key")

def with_retry(func, max_tries=5):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except TimeoutError:
            print("retry", attempt)
    return "fallback"

try:
    with_retry(call_api)
except PermissionError as e:
    print("error:", e)
print(calls)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
error: 401 invalid api key
1
```
<!-- /output -->

`except TimeoutError` 接不住 `PermissionError`，例外在第一次呼叫就穿過 `with_retry` 丟出去，所以只呼叫了 1 次，也沒有 `retry` 和 `fallback`。這正是想要的行為：認證錯誤重試幾次都一樣。

</details>

**題 21**（猜輸出）把所有例外都接起來重試

```python
calls = 0

def call_api():
    global calls
    calls += 1
    raise ValueError("400 invalid model name")

def with_retry(func, max_tries=4):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except Exception:
            pass
    return "fallback"

print(with_retry(call_api))
print("呼叫了", calls, "次")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
fallback
呼叫了 4 次
```
<!-- /output -->

`except Exception` 連 400 也接住重試。400、401 這類錯誤原封不動重送一定還是失敗，白白浪費時間和額度，還會把真正的錯誤藏起來，最後只看到 `fallback`。只接住暫時性錯誤（逾時、429、5xx）來重試，其他錯誤讓它直接丟出來（題 20）。

</details>

**口答**：呼叫外部 API 失敗時，你怎麼決定要不要重試？

<details>
<summary>20 秒口答與追問</summary>

呼叫外部 API 我只重試暫時性錯誤，像逾時、429 和 5xx，400、401 重送也沒用就直接丟出來。重試用 exponential backoff 加 jitter，等待時間加倍再加點隨機，避免大家同時重試。次數用完就往上丟或回傳 fallback。

- 追問：重試有什麼風險？→ 非冪等的操作（例如扣款、寄信）重試可能做兩次，要搭配 idempotency key。另外總延遲會變長，要另外設定整體逾時。

</details>

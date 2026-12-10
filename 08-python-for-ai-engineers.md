# 第 8 章 AI 應用工程師會被延伸問的 Python【加分】

> **一句話重點**：模型的輸出是**不可信的字串**，API 呼叫是**會失敗的網路請求**。所以 JSON 要先清理再解析，結構用 Pydantic 驗證；呼叫用 async 並行，再加上限流、逾時，而且只對**暫時性錯誤**重試。

這章點到為止：每個主題只講面試會追問的那一層。除了第 4 節的 Pydantic，其他程式都只用標準函式庫。

| 考點 | 優先級 |
|---|---|
| JSON 的解析與輸出：`json.loads` / `json.dumps` | 【加分】 |
| 解析模型輸出失敗時怎麼處理 | 【加分】 |
| 用 async 並行呼叫模型 API：`gather`、`Semaphore`、逾時 | 【加分】 |
| 用 Pydantic 驗證結構化輸出 | 【加分】 |
| 呼叫外部 API 的錯誤處理與重試 | 【加分】 |

---

## 觀念說明與最小範例

### 1. JSON 的解析與輸出【加分】

JSON 是「文字」，Python 的 dict / list 是「物件」，兩個方向各一個函式：

| 函式 | 方向 | 記法 |
|---|---|---|
| `json.loads(s)` | JSON 字串 → Python 物件 | load **s**tring：從字串讀進來 |
| `json.dumps(obj)` | Python 物件 → JSON 字串 | dump **s**tring：倒出成字串 |
| `json.load(f)` / `json.dump(obj, f)` | 同上，但對象是檔案 | 沒有 s 就是檔案 |

型別對照：

| Python | JSON | 要注意的地方 |
|---|---|---|
| `dict` | object `{}` | key 一律變成字串 |
| `list`、`tuple` | array `[]` | tuple 會變成 list，`loads` 回來就是 list |
| `str` | string | 預設把中文轉成 `\uXXXX`，加 `ensure_ascii=False` 才會保留中文 |
| `int`、`float` | number | |
| `True` / `False` | `true` / `false` | 小寫 |
| `None` | `null` | |
| `set`、`datetime`、自訂物件 | 不支援 | `dumps` 會報 `TypeError`，要先轉成 list / 字串 |

```python
import json

data = {"name": "小明", "ok": True, "score": None, "tags": ("a", "b")}
print(json.dumps(data))
print(json.dumps(data, ensure_ascii=False))
```

<!-- output -->
```text
{"name": "\u5c0f\u660e", "ok": true, "score": null, "tags": ["a", "b"]}
{"name": "小明", "ok": true, "score": null, "tags": ["a", "b"]}
```
<!-- /output -->

```python
import json

text = '{"name": "小明", "ok": true, "score": null, "tags": ["a", "b"]}'
data = json.loads(text)
print(data)
print(type(data).__name__, type(data["tags"]).__name__)
```

<!-- output -->
```text
{'name': '小明', 'ok': True, 'score': None, 'tags': ['a', 'b']}
dict list
```
<!-- /output -->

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

### 2. 解析模型輸出失敗時怎麼處理【加分】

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
| 2. 解析 | `json.loads`，成功後再驗證結構（第 4 節 Pydantic） |
| 3. 帶著錯誤重問 | 失敗時把錯誤訊息附進 prompt，請模型修正，重試 1–2 次 |
| 4. Fallback | 還是失敗就回傳預設值（或 `None`）並記錄原始輸出，不讓整個服務崩潰 |

更根本的做法是從源頭減少失敗：使用模型 API 提供的 JSON mode、structured outputs 或 tool calling，並在 prompt 裡給 schema 和範例。

步驟 1：擷取 `{...}`，前後的說明文字和圍欄一起去掉：

```python
import json

def extract_json(text):
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("no JSON object found")
    return json.loads(text[start:end + 1])

print(extract_json('Sure!\n```json\n{"label": "spam"}\n```'))
```

<!-- output -->
```text
{'label': 'spam'}
```
<!-- /output -->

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

### 3. 用 async 並行呼叫模型 API【加分】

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

**`gather` 的結果順序 = 傳入的順序**，不是完成的順序：

```python
import asyncio

async def call_model(name, delay):
    await asyncio.sleep(delay)
    print("done:", name)
    return name

async def main():
    results = await asyncio.gather(
        call_model("slow", 0.3),
        call_model("fast", 0.1),
    )
    print(results)

asyncio.run(main())
```

<!-- output -->
```text
done: fast
done: slow
['slow', 'fast']
```
<!-- /output -->

實務上還要加三件事：

| 問題 | 解法 |
|---|---|
| 一次送幾百個請求會被 rate limit（HTTP 429） | `asyncio.Semaphore(n)`：同時最多 n 個在跑 |
| 其中一個失敗，`gather` 預設把第一個例外丟出來，其他結果拿不到 | `gather(..., return_exceptions=True)`：例外放進結果 list，逐一檢查 |
| 某個請求卡住不回應 | `asyncio.wait_for(coro, timeout=秒數)` 或 `async with asyncio.timeout(秒數):`（3.11+），逾時丟出 `TimeoutError` |

用 `Semaphore` 限制同時請求數：

```python
import asyncio

sem = asyncio.Semaphore(2)
running = 0
peak = 0

async def call_model(i):
    global running, peak
    async with sem:
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.05)
        running -= 1
        return i * 10

async def main():
    results = await asyncio.gather(*(call_model(i) for i in range(5)))
    print(results)
    print("最多同時：", peak)

asyncio.run(main())
```

<!-- output -->
```text
[0, 10, 20, 30, 40]
最多同時： 2
```
<!-- /output -->

`return_exceptions=True` 讓一個失敗不拖垮全部：

```python
import asyncio

async def call_model(prompt):
    await asyncio.sleep(0.01)
    if prompt == "bad":
        raise ValueError("rate limited")
    return prompt.upper()

async def main():
    try:
        await asyncio.gather(call_model("a"), call_model("bad"))
    except ValueError as e:
        print("沒加 return_exceptions，整批失敗：", e)

    results = await asyncio.gather(
        call_model("a"), call_model("bad"), call_model("c"),
        return_exceptions=True,
    )
    for r in results:
        if isinstance(r, Exception):
            print("失敗：", repr(r))
        else:
            print("成功：", r)

asyncio.run(main())
```

<!-- output -->
```text
沒加 return_exceptions，整批失敗： rate limited
成功： A
失敗： ValueError('rate limited')
成功： C
```
<!-- /output -->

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

### 4. 用 Pydantic 驗證結構化輸出【加分】

`json.loads` 成功只代表「是合法的 JSON」，不代表欄位齊全、型別正確。Pydantic 讓你用 class 宣告想要的結構，一次完成**解析、型別轉換、驗證**。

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

驗證失敗時丟出 `ValidationError`，訊息會列出**哪個欄位、什麼問題**。這段訊息正好可以附進 prompt，請模型修正（第 2 節的步驟 3）：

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

### 5. 呼叫外部 API 的錯誤處理與重試【加分】

重試的原則：**只重試「再試一次可能會好」的錯誤**。

| 錯誤 | HTTP 狀態碼 | 重試？ | 原因 |
|---|---|:---:|---|
| 逾時、連線中斷 | — | ✅ | 暫時性的網路問題 |
| 請求太多（rate limit） | 429 | ✅ | 等一下就好；有 `Retry-After` header 就照它等 |
| 伺服器錯誤、過載 | 500、502、503、504 | ✅ | 對方暫時有問題 |
| 請求格式錯 | 400 | ❌ | 原封不動再送一次，結果一樣 |
| 認證失敗、沒有權限 | 401、403 | ❌ | 要修 API key 或權限 |
| 輸出格式不對（JSON、Pydantic 驗證失敗） | — | 換方式 | 不是原封不動重送，而是把錯誤附進 prompt 重問（第 2 節） |

**Exponential backoff + jitter**：每次失敗後等待的時間加倍（1、2、4、8 秒⋯），再加一點隨機時間（jitter），並設定最多重試幾次。

| 設計 | 為什麼 |
|---|---|
| 等待時間加倍 | 對方過載時，馬上重試只會讓它更忙 |
| 加 jitter | 避免大量 client 在同一個時間點一起重試，又把對方打垮（thundering herd） |
| 最大次數 | 不能無限重試；用完就把例外往上丟，或回傳 fallback |

下面的假 API 前兩次呼叫失敗、第三次成功。等待時間用毫秒等級，只為了示範：

```python
import random
import time

class TransientError(Exception):
    pass

class BadRequestError(Exception):
    pass

calls = 0

def call_api():
    global calls
    calls += 1
    if calls <= 2:
        raise TransientError(f"503 on call {calls}")
    return "ok"

def bad_request():
    raise BadRequestError("400 invalid model name")

def with_retry(func, max_tries=4, base=0.001):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except TransientError as e:
            if attempt == max_tries:
                raise
            print(f"第 {attempt} 次失敗（{e}），稍後重試")
            time.sleep(base * 2 ** (attempt - 1) + random.uniform(0, base))

print(with_retry(call_api))
print("總共呼叫", calls, "次")

try:
    with_retry(bad_request)
except BadRequestError as e:
    print("不重試，直接往上丟：", e)
```

<!-- output -->
```text
第 1 次失敗（503 on call 1），稍後重試
第 2 次失敗（503 on call 2），稍後重試
ok
總共呼叫 3 次
不重試，直接往上丟： 400 invalid model name
```
<!-- /output -->

重點在 `except TransientError`：只接住暫時性錯誤，`BadRequestError` 根本沒被接住，第一次就直接往上丟。次數用完時用 `raise` 把最後一次的例外丟給呼叫端，由呼叫端決定要回傳 fallback 還是顯示錯誤。

實務上不用自己寫迴圈：可以用 `tenacity` 套件的 `@retry` 裝飾器設定次數、等待策略和要重試的例外；很多官方 SDK 也內建了重試設定。

---

## 猜輸出練習

先自己猜，寫下答案再打開。由易到難，每題只測一個觀念。

**題 1.** Python 值轉成 JSON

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

**題 2.** 中文的預設輸出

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

**題 3.** `loads` 回來是什麼型別

```python
import json

print(type(json.loads("1.0")).__name__)
print(type(json.loads("[1, 2]")).__name__)
print(type(json.loads('"hi"')).__name__)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
float
list
str
```
<!-- /output -->

`json.loads` 不一定回傳 dict：最外層是什麼，就轉成對應的 Python 型別。

</details>

**題 4.** tuple 經過 JSON 來回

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

**題 5.** 整數 key 經過 JSON 來回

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

**題 6.** 從模型輸出擷取 JSON

```python
import json

text = '好的，結果如下：\n{"label": "spam", "score": 0.9}\n希望有幫助！'
start = text.find("{")
end = text.rfind("}")
data = json.loads(text[start:end + 1])
print(data["label"], data["score"])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
spam 0.9
```
<!-- /output -->

`find` 找第一個 `{`、`rfind` 找最後一個 `}`，切出中間那段再解析，前後的說明文字就被丟掉了。

</details>

**題 7.** 呼叫 async 函式，但還沒 await

```python
import asyncio

async def call_model():
    print("calling")
    return "ok"

async def main():
    r = call_model()
    print(type(r).__name__)
    print(await r)

asyncio.run(main())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
coroutine
calling
ok
```
<!-- /output -->

呼叫 async 函式只會建立一個 coroutine 物件，**函式本體還沒開始跑**，所以先印 `coroutine`。等到 `await r` 才真的執行，印出 `calling`，再回傳 `ok`。

</details>

**題 8.** `gather` 的結果順序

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

**題 9.** `return_exceptions=True` 的結果

```python
import asyncio

async def call_model(x):
    if x == 2:
        raise ValueError("boom")
    return x * 10

async def main():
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
[10, ValueError('boom'), 30]
```
<!-- /output -->

失敗的那一個不會丟出例外，而是把**例外物件本身**放進結果 list 的對應位置。之後要用 `isinstance(r, Exception)` 一個一個檢查。

</details>

**題 10.** `Semaphore` 限制同時數量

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

**題 11.** 重試幾次才成功

```python
calls = 0

def call_api():
    global calls
    calls += 1
    if calls < 3:
        raise TimeoutError("slow")
    return "ok"

def with_retry(func, max_tries=5):
    for attempt in range(1, max_tries + 1):
        try:
            return func()
        except TimeoutError:
            print("retry", attempt)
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

第 1、2 次逾時，各印一次 `retry`；第 3 次成功就直接 `return`，不會用完 5 次。

</details>

**題 12.** 不在重試清單裡的錯誤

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

**題 13.** 用 `as_completed` 依完成順序處理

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

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** 模型輸出的 key 大小寫不一樣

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

**題 2.** 最外層是 array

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

**題 3.** 模型回了 `null`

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

**題 4.** 解析出來的數字拿去串字串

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

**題 5.** 在哪裡可以 `await`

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

**題 6.** 重試次數不夠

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

---

## 常見陷阱

### 陷阱 1：直接 `json.loads` 模型的輸出

❌ 直覺：「prompt 寫了只回傳 JSON，`json.loads` 一定成功。」

```python
import json

reply = '```json\n{"label": "spam"}\n```'
try:
    print(json.loads(reply))
except json.JSONDecodeError as e:
    print("JSONDecodeError:", e)
```

<!-- output -->
```text
JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```
<!-- /output -->

**為什麼錯**：模型很常包上 Markdown 圍欄或加說明文字。一定要用 `try/except json.JSONDecodeError` 包起來，先清理再解析，失敗時重試或 fallback（第 2 節）。

### 陷阱 2：以為資料經過 JSON 來回會完全一樣

❌ 直覺：「`dumps` 再 `loads`，拿回來的就是原本的資料。」

```python
import json

data = {1: "a", "pair": (1, 2)}
back = json.loads(json.dumps(data))
print(back)
print(back == data)
```

<!-- output -->
```text
{'1': 'a', 'pair': [1, 2]}
False
```
<!-- /output -->

**為什麼錯**：JSON 的型別比 Python 少。整數 key 變成字串、tuple 變成 list，`set` 和 `datetime` 則根本轉不過去。要存要傳的資料，最好一開始就只用 JSON 有的型別。

### 陷阱 3：在 async 函式裡用 `time.sleep`

❌ 直覺：「已經用 `gather` 了，所以三個請求會並行。」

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

<!-- output -->
```text
超過 0.25 秒： True
```
<!-- /output -->

**為什麼錯**：`time.sleep` 是**同步**的阻塞呼叫，會卡住整個 event loop，其他 coroutine 根本沒有機會執行，結果變成一個一個跑。async 函式裡等待要用 `await asyncio.sleep`；同步的 HTTP client（例如 `requests`）也一樣會卡住，要換成 async 版本的 client，或丟到 `asyncio.to_thread` 執行。

### 陷阱 4：忘了 `await`

❌ 直覺：「呼叫了 `call_model()`，它就會執行。」

```python
import asyncio

async def call_model():
    print("calling")
    return "ok"

async def main():
    call_model()
    print("done")

asyncio.run(main())
```

<!-- output -->
```text
main.py:8: RuntimeWarning: coroutine 'call_model' was never awaited
  call_model()
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
done
```
<!-- /output -->

**為什麼錯**：沒有 `await`，只是建立了 coroutine 物件，函式本體一行都沒跑（沒有印 `calling`）。Python 會給 `RuntimeWarning: coroutine ... was never awaited`。看到這個警告，就去找哪裡少了 `await`。

### 陷阱 5：所有錯誤都重試

❌ 直覺：「多試幾次總會成功，把所有例外都接起來重試最保險。」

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

<!-- output -->
```text
fallback
呼叫了 4 次
```
<!-- /output -->

**為什麼錯**：400、401 這類錯誤，原封不動重送一定還是失敗，白白浪費時間和額度，還會把真正的錯誤藏起來，最後只看到 `fallback`。只接住暫時性錯誤（逾時、429、5xx）來重試，其他錯誤讓它直接丟出來。

### 陷阱 6：以為 `gather` 裡一個失敗，其他的結果還拿得到

❌ 直覺：「三個請求有兩個成功，我應該拿得到那兩個結果。」

```python
import asyncio

async def call_model(x):
    await asyncio.sleep(0.01)
    if x == 2:
        raise ValueError("boom")
    return x

async def main():
    try:
        results = await asyncio.gather(call_model(1), call_model(2), call_model(3))
        print(results)
    except ValueError as e:
        print("只拿到例外：", e)

asyncio.run(main())
```

<!-- output -->
```text
只拿到例外： boom
```
<!-- /output -->

**為什麼錯**：`gather` 預設遇到第一個例外就把它丟出來，`results` 根本沒被賦值，成功的結果都拿不到（其他請求其實還在背景跑完，只是結果沒人接）。要加 `return_exceptions=True`，再逐一檢查哪些是例外。

---

## 面試追問鏈

**Q1：要模型回傳 JSON，解析失敗怎麼辦？**

答：先清理再解析：去掉 Markdown 圍欄、擷取第一個 `{` 到最後一個 `}`，用 `try/except json.JSONDecodeError` 包住 `json.loads`。失敗就把錯誤訊息附進 prompt 請模型修正，重試一兩次；還是失敗就回傳 fallback，並記錄原始輸出。

- 追問：`json.loads` 成功就夠了嗎？→ 不夠，那只代表語法合法。欄位有沒有缺、型別對不對、值在不在允許範圍內，要再用 Pydantic 這類工具驗證。
- 追問：怎麼從源頭降低失敗率？→ 用模型 API 的 JSON mode、structured outputs 或 tool calling；prompt 裡給 schema 和範例；調低 temperature；`max_tokens` 留夠，避免輸出被截斷。
- 追問：fallback 之後呢？→ 記錄原始輸出和錯誤，監控失敗率。失敗率升高通常代表 prompt 或模型版本出了問題。

**Q2：`json.dumps` 和 `json.loads` 差在哪？有什麼要注意的？**

答：`loads` 把 JSON 字串轉成 Python 物件，`dumps` 反過來；有 s 的處理字串，沒有 s 的 `load` / `dump` 處理檔案。

- 追問：為什麼 `dumps` 出來的中文變成 `\u` 開頭？→ `ensure_ascii` 預設是 `True`。加上 `ensure_ascii=False` 就會保留中文；兩種都是合法的 JSON。
- 追問：哪些型別不能直接 `dumps`？→ `set`、`datetime`、自訂物件會報 `TypeError`。可以先轉成 list 或字串，或傳 `default=str` 這類轉換函式。
- 追問：資料經過 JSON 來回會變嗎？→ 會。tuple 變 list、整數 key 變字串。

**Q3：為什麼呼叫模型 API 適合用 async？**

答：呼叫 API 大部分時間在等網路，是 I/O bound。async 讓單一執行緒在等待時切去送其他請求，用 `asyncio.gather` 同時送多個，總時間約等於最慢的那一個，而不是全部加總。

- 追問：`gather` 回傳的順序是？→ 傳入的順序，不是完成的順序。要依完成順序處理，用 `asyncio.as_completed`。
- 追問：一次送一千個請求會怎樣？→ 很可能被 rate limit（429），也可能耗盡連線。用 `asyncio.Semaphore` 限制同時數量。
- 追問：其中一個失敗呢？→ `gather` 預設把第一個例外丟出來，其他成功的結果拿不到。加 `return_exceptions=True`，例外會放進結果 list，再逐一處理。
- 追問：和 threading 比呢？→ 兩者都適合 I/O bound。async 切換成本低，可以同時等上千個請求，但整條呼叫鏈都要是 async 的 library；用 threading 的話，同步的舊程式不用改寫（第 7 章）。

**Q4：Pydantic 在 AI 應用裡用來做什麼？**

答：驗證結構化輸出。用 class 宣告欄位和型別，`model_validate_json` 一次完成解析、型別轉換和驗證，不合格就丟 `ValidationError`，訊息裡會寫清楚是哪個欄位、什麼問題。

- 追問：`"3"` 傳給 `int` 欄位會過嗎？→ 預設的寬鬆模式會轉成 `3`；開 strict 模式就不會轉，直接驗證失敗。
- 追問：驗證失敗之後呢？→ 接住 `ValidationError`，把錯誤訊息附進 prompt 請模型修正後重試，次數用完就 fallback。
- 追問：還能拿來做什麼？→ `model_json_schema()` 產生 JSON Schema 給模型的 structured outputs 或 tool 定義；也常用來定義 API 的 request / response（例如 FastAPI）。

**Q5：呼叫外部 API 怎麼做錯誤處理和重試？**

答：只重試暫時性錯誤（逾時、429、5xx），用 exponential backoff 加 jitter，設定最多重試幾次；400、401 這類錯誤直接往上丟。次數用完就 `raise`，或回傳 fallback。

- 追問：為什麼要加 jitter？→ 很多 client 同時失敗時，如果等待時間都一樣，會在同一個時間點一起重試，又把對方打垮（thundering herd）。加一點隨機時間把重試錯開。
- 追問：重試有什麼風險？→ 非冪等的操作（例如扣款、寄信）重試可能做兩次，要搭配 idempotency key。另外總延遲會變長，要另外設定整體逾時。
- 追問：收到 429 要等多久？→ 有 `Retry-After` header 就照它等，沒有就用 backoff。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：json loads 和 dumps 差在哪？Python 和 JSON 的型別怎麼對應？

json loads 把 JSON 字串轉成 Python 物件，dumps 反過來轉成字串。JSON 的型別比較少，所以 tuple 會變 list，整數 key 會變字串。中文預設會轉成 u 編碼，加 ensure ascii 等於 False 才保留。

面試官：模型回傳的 JSON 解析失敗，你會怎麼處理？

模型就算被要求只回 JSON，還是常多了說明文字或包了 Markdown 圍欄。所以我先擷取第一個到最後一個大括號，再用 try 包住 json loads。失敗就帶著錯誤訊息重問一兩次，最後回傳 fallback 並記錄原始輸出。

面試官：要同時呼叫很多次模型 API，你會怎麼寫？

呼叫模型 API 大多在等網路，所以用 async，用 gather 同時送出多個請求，總時間約等於最慢的那個，結果順序和傳入順序一樣。實務上再用 Semaphore 限制同時數量，用 return exceptions 收集失敗，並加上逾時。

面試官：Pydantic 是做什麼的？和 json loads 差在哪？

Pydantic 用 class 宣告欄位和型別，一次完成解析、型別轉換和驗證。json loads 成功只代表語法對，Pydantic 才能確認欄位齊全、型別正確。例如驗證失敗會丟 ValidationError，我會把訊息回給模型修正。

面試官：呼叫外部 API 失敗時，你怎麼決定要不要重試？

呼叫外部 API 我只重試暫時性錯誤，像逾時、429 和 5xx，400、401 重送也沒用就直接丟出來。重試用 exponential backoff 加 jitter，等待時間加倍再加點隨機，避免大家同時重試。次數用完就往上丟或回傳 fallback。

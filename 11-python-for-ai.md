# 第 11 章 AI 應用常用的 Python

> 模型和 API 回傳的都是不能完全相信的字串：`json.loads` 要接住失敗，用 Pydantic 檢查欄位和型別；呼叫 API 只重試暫時性的錯誤。

## 11.1 JSON：`json.loads` / `json.dumps`

JSON 是**字串**。`json.loads` 把 JSON 字串變成 Python 的 dict、list；`json.dumps` 反過來。兩邊的寫法不一樣：JSON 是 `true`、`false`、`null`，Python 是 `True`、`False`、`None`；JSON 的字串只能用雙引號：

```python
import json

data = json.loads('{"name": "amy", "ok": true, "tag": null}')
print(data)
print(json.dumps(data))
print(json.dumps({"name": "小明"}))
print(json.dumps({"name": "小明"}, ensure_ascii=False))
```

<!-- output -->
```text
{'name': 'amy', 'ok': True, 'tag': None}
{"name": "amy", "ok": true, "tag": null}
{"name": "\u5c0f\u660e"}
{"name": "小明"}
```
<!-- /output -->

`json.dumps` 預設會把中文轉成 `\uXXXX`，要保留中文就加 `ensure_ascii=False`。

## 11.2 解析模型輸出要接住失敗

就算 prompt 寫了「只回傳 JSON」，模型還是常常回傳不合法的 JSON，例如前面多了一句說明、用了單引號。`json.loads` 失敗會丟出 `json.JSONDecodeError`，一定要接住，不能讓整個服務掛掉：

```python
import json

def parse(reply):
    try:
        return json.loads(reply)
    except json.JSONDecodeError as e:
        print("bad json:", e.msg)
        return None

print(parse('{"label": "spam"}'))
print(parse('Sure! {"label": "spam"}'))
print(parse("{'label': 'spam'}"))
```

<!-- output -->
```text
{'label': 'spam'}
bad json: Expecting value
None
bad json: Expecting property name enclosed in double quotes
None
```
<!-- /output -->

失敗時常見的處理：把錯誤訊息附進 prompt 請模型重新回答，重試一兩次還是失敗就回傳預設值。

## 11.3 Pydantic：檢查欄位和型別

`json.loads` 成功只代表「是合法的 JSON」，不代表欄位齊全、型別正確。Pydantic 用 class 加型別提示宣告想要的結構，**在執行時真的檢查**，一次完成解析、轉型、驗證（需要安裝：`pip install pydantic`）：

<!-- verify: skip third-party -->

```python
from pydantic import BaseModel, ValidationError

class Review(BaseModel):
    label: str
    score: int

r = Review.model_validate_json('{"label": "spam", "score": "3"}')
print(r.score + 1)

try:
    Review.model_validate_json('{"score": "high"}')
except ValidationError as e:
    for err in e.errors():
        print(err["loc"], err["msg"])
```

<!-- output -->
```text
4
('label',) Field required
('score',) Input should be a valid integer, unable to parse string as an integer
```
<!-- /output -->

`"3"` 能安全轉成整數，就自動轉成 `3`；少了 `label`、`score` 不是數字，就丟出 `ValidationError`，並列出哪個欄位、什麼問題。

## 11.4 API 重試：只重試暫時性的錯誤

**再試一次可能會好**的錯誤才重試：

| 錯誤 | 重試 | 原因 |
|---|---|---|
| 逾時、連線中斷 | ✓ | 暫時性的網路問題 |
| 429 請求太多 | ✓ | 等一下就好 |
| 500、502、503 伺服器錯誤 | ✓ | 對方暫時有問題 |
| 400 請求格式錯 | ✗ | 原封不動再送，結果一樣 |
| 401、403 認證失敗 | ✗ | 要修 API key 或權限 |

每次失敗後**等待的時間加倍**（exponential backoff），並設定最多試幾次：

```python
import time

attempts = 0

def call_api():
    global attempts
    attempts += 1
    if attempts < 3:
        raise TimeoutError("timeout")
    return "ok"

def with_retry(func, max_tries=3):
    for i in range(max_tries):
        try:
            return func()
        except TimeoutError:
            if i == max_tries - 1:
                raise
            wait = 0.1 * 2 ** i
            print(f"retry after {wait}s")
            time.sleep(wait)

print(with_retry(call_api))
```

<!-- output -->
```text
retry after 0.1s
retry after 0.2s
ok
```
<!-- /output -->

`except` 只接暫時性的錯誤（這裡是 `TimeoutError`），其他錯誤第一次就直接往外丟。次數用完就用 `raise` 把最後一次的錯誤丟給呼叫的人。

# 第 10 章 GIL、並行與 asyncio

> GIL 讓同一時間只有一個 thread 在跑 Python 程式碼。要「等」的工作（呼叫 API、讀檔）用 `asyncio`，要「算」的工作用 `multiprocessing`。

## 10.1 GIL 與三種並行方式 ★

**GIL**（Global Interpreter Lock）：同一個 process 裡，同一時間只有一個 thread 在執行 Python 程式碼。

所以 thread 開再多，**計算**也不會變快。但 thread 在**等**網路、檔案的時候會放開 GIL，讓別的 thread 執行，所以「等」的工作開多個 thread 還是有用：

| 工作類型 | 例子 | 用什麼 | 為什麼 |
|---|---|---|---|
| I/O-bound：大部分時間在等 | 呼叫 API、查資料庫、讀檔 | `asyncio` 或 `threading` | 等的時候讓別的工作先做 |
| CPU-bound：大部分時間在算 | 大量數學運算、影像處理 | `multiprocessing` | 每個 process 有自己的 GIL，能真的同時算 |

`asyncio` 只用一個 thread，在 `await` 的地方切換工作；`threading` 開多個 thread，由作業系統切換。要同時等很多個請求，`asyncio` 比較省資源。AI 應用呼叫 LLM API 就是典型的 I/O-bound，最常用 `asyncio`。

## 10.2 `async` / `await` 與 `asyncio.gather` ★

`async def` 定義的函式叫 coroutine，呼叫它不會馬上執行，要 `await` 它，或用 `asyncio.run()` 啟動。`await` 在等待的時候會讓出控制權，讓其他工作先跑。`asyncio.gather` 讓多個 coroutine 同時跑，等全部完成：

```python
import asyncio
import time

async def fetch(name, sec):
    await asyncio.sleep(sec)
    return name

async def main():
    start = time.time()
    results = await asyncio.gather(fetch("a", 2), fetch("b", 1))
    print(results, round(time.time() - start))

asyncio.run(main())
```

<!-- output -->
```text
['a', 'b'] 2
```
<!-- /output -->

兩個工作各等 2 秒、1 秒，一起跑總共 2 秒，不是 3 秒。結果的順序和傳進去的順序一樣，不是完成的順序。

**最常見的錯**：在 `async` 函式裡用 `time.sleep` 或同步的 HTTP 套件（例如 `requests`）。它們不會讓出控制權，整個程式卡住等，又變回一個一個跑：

```python
import asyncio
import time

async def fetch(name, sec):
    time.sleep(sec)
    return name

async def main():
    start = time.time()
    results = await asyncio.gather(fetch("a", 2), fetch("b", 1))
    print(results, round(time.time() - start))

asyncio.run(main())
```

<!-- output -->
```text
['a', 'b'] 3
```
<!-- /output -->

在 `async` 函式裡要用支援 async 的寫法，例如 `await asyncio.sleep()`、支援 async 的 HTTP 套件（例如 `httpx`）。

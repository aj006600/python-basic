# 第 7 章 觀念口答題【常考】

> **一句話重點**：面試官說「請你說明 X」時，照「**一句定義 → 為什麼 / 差在哪 → 一個例子**」回答；這章每個考點都準備好這三句。面試官常常接著出一段小程式問「那這樣會印出什麼」，所以每個觀念都附上最小範例，用小程式證明你不是背的。可變 vs 不可變、淺複製 vs 深複製、`is` vs `==` 也常被問，在[第 1 章](01-variables-and-objects.md)。

---

## 7.1 list vs tuple【常考】

<details>
<summary>觀念說明</summary>

白話：兩個都是「有順序的一排東西」，差別只在**能不能改**。能改的叫 list，不能改的叫 tuple。

| | list | tuple |
|---|---|---|
| 寫法 | `[1, 2, 3]` | `(1, 2, 3)` |
| 可變嗎 | ✅ 可以增刪改 | ❌ 建立後不能改 |
| 能當 dict 的 key / 放進 set | ❌ | ✅（裡面也都是不可變的才行） |
| 方法 | `append`、`sort`、`pop`… 很多 | 只有 `count`、`index` |
| 記憶體 | 比較大（要預留空間給之後的 append） | 比較小 |
| 典型用途 | 數量會變的同類資料：使用者清單、訊息紀錄 | 結構固定的一筆資料：座標 `(x, y)`、函式回傳多個值 |

```python
import sys

print(sys.getsizeof([1, 2, 3]))
print(sys.getsizeof((1, 2, 3)))

point = (3, 4)
places = {point: "home"}
print(places[(3, 4)])
```

<!-- output -->
```text
88
64
home
```
<!-- /output -->

（`sys.getsizeof` 的數字是 64 位元 CPython 3.13 的結果，其他版本可能略有不同；重點是 tuple 比較小。）

tuple 的細節（單元素要加逗號、tuple 裡放 list、為什麼可變的東西不能當 key）在[第 3 章](03-tuple-set-dict-str.md)。

</details>

**口答**：list 和 tuple 差在哪？什麼時候用 tuple？

<details>
<summary>20 秒口答與追問</summary>

list 和 tuple 都是有順序的序列，差別在 list 可變、tuple 不可變。因為不可變，tuple 可以當 dict 的 key，也比較省記憶體，適合表示結構固定的資料。例如座標或函式一次回傳多個值用 tuple，數量會增減的資料用 list。

- 追問：想要有欄位名稱的 tuple？→ `collections.namedtuple`，或 `@dataclass(frozen=True)`。

</details>

---

## 7.2 list vs set 的查找速度【常考】

<details>
<summary>觀念說明</summary>

白話：在 list 裡找東西要**從頭一個一個比**；在 set 裡找東西是**先算出它該放在哪一格，直接去那格看**。

```text
x in list：  [ 7, 3, 9, 1, 5 ]     從第一個開始比，最壞要比 n 次 → O(n)
               ↑  ↑  ↑  ↑  ↑

x in set：   hash(5) ──► 算出位置 ──► 直接看那一格      平均 1 次 → O(1)
```

hash 是把物件算成一個整數的函式，同樣的值一定算出同樣的 hash。set 和 dict 都用 hash 決定元素放在哪裡，所以：

- 查找、加入、刪除平均都是 **O(1)**（`x in set`、`key in dict`）。
- 元素必須是 **hashable** 的（不可變的 `int`、`str`、`tuple` 可以，`list`、`dict` 不行）。
- 不保留重複值，也**不保證順序**。

不計時也能證明：自己做一個會「數比較次數」的類別，看 `in` 實際比了幾次。

```python
class Item:
    compares = 0

    def __init__(self, v):
        self.v = v

    def __eq__(self, other):
        Item.compares += 1
        return self.v == other.v

    def __hash__(self):
        return hash(self.v)

items = [Item(i) for i in range(1000)]
target = Item(999)

Item.compares = 0
print(target in items, Item.compares)

lookup = set(items)
Item.compares = 0
print(target in lookup, Item.compares)
```

<!-- output -->
```text
True 1000
True 1
```
<!-- /output -->

list 比了 1000 次才找到最後一個；set 先用 hash 定位，只比了 1 次。

| 操作 | list | set / dict |
|---|---|---|
| `x in ...` | O(n) | 平均 O(1) |
| 依索引取值 `a[i]` | O(1) | 不支援（set）/ 用 key 取（dict） |
| 保留順序、允許重複 | ✅ | ❌（dict 保留插入順序，但 key 不重複） |

**實務判斷**：只查一次，直接 `in list` 就好（轉成 set 本身就要 O(n)）；要**反覆查很多次**，先轉成 set 一次，之後每次都是 O(1)。

</details>

**口答**：查一個值在不在裡面，list 和 set 誰比較快？為什麼？

<details>
<summary>20 秒口答與追問</summary>

在 list 裡用 in 查找要從頭一個一個比，是 O(n)；set 是先算元素的 hash，直接找到位置，平均 O(1)。代價是 set 的元素必須能算 hash，也不保留順序和重複值。例如要反覆檢查某個 id 有沒有出現過，我會先轉成 set。

- 追問：最壞情況呢？→ 很多元素的 hash 撞在一起時，要在衝突的元素間一個一個比，最壞會退化成 O(n)，但實務上很少見。

</details>

---

## 7.3 iterator 與 iterable【常考】

<details>
<summary>觀念說明</summary>

白話：**iterable** 是「可以被 for 走一遍的東西」，像 list、字串；**iterator** 是「拿著書籤、記得走到哪裡的東西」，每次 `next()` 給你下一個，走完就丟出 `StopIteration`。

| | iterable（可迭代物件） | iterator（迭代器） |
|---|---|---|
| 例子 | `list`、`tuple`、`str`、`dict`、`set`、`range` | `iter(list)` 的結果、generator、檔案物件、`zip` / `map` / `enumerate` 的結果 |
| 必要方法 | `__iter__`（回傳一個 iterator） | `__iter__`（回傳自己）+ `__next__` |
| 能 `next()` 嗎 | ❌（題 3） | ✅ |
| 能走幾次 | 每次 for 都從頭開始 | **一次**，走完就空了（題 2） |

`iter()` 把 iterable 變成 iterator，`next()` 一次取一個，iterator 會記得走到哪裡（題 1）。`next(it, 預設值)` 走完時回傳預設值；不給預設值就會丟出 `StopIteration`（題 4）。

**for 迴圈底層就是這樣做的**：先 `iter()`，再一直 `next()`，接到 `StopIteration` 就結束。

```python
nums = [10, 20]
it = iter(nums)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
```

<!-- output -->
```text
10
20
```
<!-- /output -->

</details>

**題 1**（猜輸出）iterator 會記得位置

```python
it = iter([1, 2, 3])
print(next(it))
print(list(it))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1
[2, 3]
```
<!-- /output -->

`next` 已經取走 1，iterator 記得走到哪裡，`list(it)` 只拿到剩下的。

</details>

**題 2**（猜輸出）iterable 和 iterator 能走幾次

```python
r = range(2)
print(list(r), list(r))
z = zip([1, 2], "ab")
print(list(z), list(z))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[0, 1] [0, 1]
[(1, 'a'), (2, 'b')] []
```
<!-- /output -->

`range` 是 iterable，每次都重新開始；`zip` 的結果是 iterator，第二次已經空了（`map`、`filter`、`enumerate` 也一樣）。

</details>

**題 3**（A 和 B 哪個會報錯）對誰可以 `next()`

A

<!-- verify: error TypeError -->

```python
nums = [1, 2]
print(next(nums))
```

B

```python
nums = [1, 2]
print(next(iter(nums)))
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：list 是 iterable，不是 iterator，沒有 `__next__`。要先用 `iter()` 拿到 iterator 才能 `next()`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(next(nums))
          ~~~~^^^^^^
TypeError: 'list' object is not an iterator
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
1
```
<!-- /output -->

</details>

**題 4**（A 和 B 哪個會報錯）iterator 走完之後

A

```python
it = iter([1])
next(it)
print(next(it, None))
```

B

<!-- verify: error StopIteration -->

```python
it = iter([1])
next(it)
print(next(it))
```

<details>
<summary>答案</summary>

**B 報錯，`StopIteration`**：iterator 已經走完了，`next()` 沒有給預設值就丟出 `StopIteration`。A 給了預設值 `None`，走完時回傳它。

A 的輸出：

<!-- output -->
```text
None
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(next(it))
          ~~~~^^^^
StopIteration
```
<!-- /output -->

</details>

**口答**：iterable 和 iterator 差在哪？

<details>
<summary>20 秒口答與追問</summary>

iterable 是能被 for 走的東西；iterator 是記得位置的物件，每次 next 取一個，走完丟出 StopIteration。for 迴圈底層就是先 iter 再一直 next。所以 list 能重走，iterator 只能走一次。

- 追問：自己要怎麼寫一個 iterator？→ 寫一個類別，`__iter__` 回傳 `self`，`__next__` 回傳下一個值、沒有了就 `raise StopIteration`。但大多數時候用 generator 寫比較簡單。

</details>

---

## 7.4 generator 與 `yield`【常考】

<details>
<summary>觀念說明</summary>

白話：函式裡只要有 `yield`，它就變成 **generator function**。呼叫它**不會馬上執行**，而是拿到一個 generator（一種 iterator）；每次 `next()` 才往下跑到下一個 `yield`，把值交出來後**暫停**，區域變數都保留著。

題 5 的 for 迴圈每一圈都在呼叫 `next(g)`：

```text
g = gen()     函式本體一行都還沒跑，所以 C 先印
next(g)       跑到第一個 yield：印 A，交出 1，暫停
next(g)       從暫停處繼續：印 B，交出 2，暫停
next(g)       繼續跑：印 end，函式結束 → 沒有更多值，for 結束
list(g)       已經走完，list 是空的
```

| | `return` | `yield` |
|---|---|---|
| 呼叫函式得到 | 回傳值 | generator 物件（本體還沒開始跑） |
| 執行到這行 | 函式結束 | 交出一個值，暫停 |
| 能交出幾次 | 一次 | 很多次 |
| 區域變數 | 函式結束就消失 | 暫停期間保留 |

**惰性**（lazy）的好處：要一個才算一個，所以可以表示無限長的序列、可以一行一行讀超大檔案、分批讀資料庫，記憶體只放得下「目前這一個」。串流輸出模型的 token 也是同一個概念。

```python
def naturals():
    n = 0
    while True:
        yield n
        n += 1

for n in naturals():
    if n == 3:
        break
    print(n)
```

<!-- output -->
```text
0
1
2
```
<!-- /output -->

</details>

**題 5**（猜輸出）generator function 的執行時機

```python
def gen():
    print("A")
    yield 1
    print("B")
    yield 2
    print("end")

g = gen()
print("C")
for x in g:
    print(x)
print(list(g))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
C
A
1
B
2
end
[]
```
<!-- /output -->

`gen()` 只建立 generator，本體還沒跑，所以先印 C。for 每要一個值，本體就跑到下一個 `yield` 暫停；最後一次要值時跑完 `print("end")`、函式結束，for 也跟著結束。generator 已經走完，`list(g)` 是空的。

</details>

**口答**：generator 和 yield 是什麼？

<details>
<summary>20 秒口答與追問</summary>

有 yield 的函式呼叫後不會馬上執行，而是回傳一個 generator。每次要下一個值才跑到下一個 yield 暫停，並保留區域變數，所以是惰性的、很省記憶體。例如逐行讀大檔案，或串流輸出模型的 token。

</details>

---

## 7.5 list comprehension vs generator expression【常考】

<details>
<summary>觀念說明</summary>

只差在括號，行為完全不同：

| | list comprehension `[x * 2 for x in nums]` | generator expression `(x * 2 for x in nums)` |
|---|---|---|
| 什麼時候算 | **立刻**全部算完 | **用到才算**（惰性） |
| 記憶體 | 存下所有元素 | 只存「目前算到哪」，大小固定 |
| 能索引、`len()` 嗎 | ✅ | ❌（題 7） |
| 能走幾次 | 很多次 | **一次**（題 8） |
| 適合 | 結果要重複用、要索引 | 資料很大、只走一次（例如直接丟給 `sum`、`max`） |

```python
import sys

nums_list = [x for x in range(10000)]
nums_gen = (x for x in range(10000))
print(sys.getsizeof(nums_list))
print(sys.getsizeof(nums_gen))
print(sum(nums_gen))
```

<!-- output -->
```text
85176
192
49995000
```
<!-- /output -->

list 用了 8 萬多 bytes（而且這還只算了指標，不含 1 萬個 int 本身），generator 不管多少筆都是兩百 bytes 左右。

只有一個參數時，generator expression 可以省略外面的括號：`sum(x * x for x in nums)`。

</details>

**題 6**（猜輸出）中括號 vs 小括號

```python
a = [x * 2 for x in range(3)]
b = (x * 2 for x in range(3))
print(a)
print(b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[0, 2, 4]
<generator object <genexpr> at 0x10104b510>
```
<!-- /output -->

`b` 是 generator 物件，還沒算任何值，印出來只看得到它是什麼（`0x...` 位址每次不同）。要看內容得用 `list(b)` 或 for 走一遍。

</details>

**題 7**（A 和 B 哪個會報錯）generator 能不能索引

A

<!-- verify: error TypeError -->

```python
g = (x * x for x in range(3))
print(g[0])
```

B

```python
g = [x * x for x in range(3)]
print(g[0])
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：generator 是用到才算的，沒有「第 0 個」可以直接拿，也不能 `len()`。要索引就用 list。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(g[0])
          ~^^^
TypeError: 'generator' object is not subscriptable
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
0
```
<!-- /output -->

</details>

**題 8**（A 和 B 哪個會報錯）generator 走第二次

A

```python
g = (x * 2 for x in [1, 2, 3])
print(sum(g))
print(sum(g))
```

B

<!-- verify: error ValueError -->

```python
scores = (s for s in [70, 90, 80])
print(max(scores))
print(min(scores))
```

<details>
<summary>答案</summary>

**B 報錯，`ValueError`**：generator 是 iterator，只能走一次。`max` 已經把它走完，`min` 拿到的是空的。A 不會報錯：第二次 `sum` 走的也是空的 generator，空的加總是 0，所以更難發現。要用很多次就存成 list：`scores = [s for s in ...]`。

A 的輸出：

<!-- output -->
```text
12
0
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
90
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(min(scores))
          ~~~^^^^^^^^
ValueError: min() iterable argument is empty
```
<!-- /output -->

</details>

**口答**：list comprehension 和 generator expression 差在哪？

<details>
<summary>20 秒口答與追問</summary>

list comprehension 用中括號，立刻算出所有元素放進記憶體；generator expression 用小括號，用到才一個一個算。所以資料很大、只走一次時用 generator 比較省記憶體。但要索引、算長度或重複使用，就要用 list。

</details>

---

## 7.6 decorator【常考】

<details>
<summary>觀念說明</summary>

白話：decorator 是「**接收一個函式、回傳一個新函式**」的函式。用它把共通的功能（log、計時、重試、快取、權限檢查）包在原函式外面，不用改原函式的程式。

`@log` 只是語法糖：

```text
@log
def add(a, b):        等於        def add(a, b): ...
    ...                           add = log(add)
```

```python
import functools

def log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"call {func.__name__}{args}")
        return func(*args, **kwargs)
    return wrapper

@log
def add(a, b):
    return a + b

print(add(1, 2))
print(add.__name__)
```

<!-- output -->
```text
call add(1, 2)
3
add
```
<!-- /output -->

三個要點：

| 要點 | 說明 |
|---|---|
| `wrapper(*args, **kwargs)` | 不管原函式有幾個參數都能原封不動傳過去（`*args` / `**kwargs` 見[第 5 章](05-control-flow-and-functions.md)） |
| `return func(...)` | 一定要把原函式的回傳值傳回去，忘了寫，呼叫結果會變成 `None` |
| `@functools.wraps(func)` | 把原函式的 `__name__`、docstring 複製到 wrapper 上；不加的話 `add.__name__` 會變成 `'wrapper'`，除錯和 log 都會看錯（題 12） |

decorator 在**定義函式的那一刻**就執行了（`add = log(add)` 在 `def` 時發生，題 9），wrapper 才是每次呼叫時執行。多個 decorator 疊起來時，`@a @b def f` 等於 `f = a(b(f))`，呼叫時由外到內：先跑 `a` 的 wrapper，再跑 `b` 的（題 10）。decorator 本身忘了 `return wrapper`，函式會變成 `None`（題 11）。

**帶參數的 decorator【加分】**：`@repeat(times=2)` 要先呼叫 `repeat(times=2)` 拿到真正的 decorator，所以多包一層：

```python
import functools

def repeat(times):
    def deco(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return deco

@repeat(times=2)
def hi():
    print("hi")

hi()
```

<!-- output -->
```text
hi
hi
```
<!-- /output -->

標準函式庫常見的 decorator：`@functools.lru_cache`（快取）、`@property`、`@staticmethod`、`@classmethod`、`@contextlib.contextmanager`；框架裡的 `@app.get("/")`（FastAPI）也是。[第 8 章](08-python-for-ai-engineers.md)提到的 `tenacity` 套件，`@retry(stop=..., wait=...)` 就是帶參數 decorator 的實際用途。

</details>

**題 9**（猜輸出）decorator 什麼時候執行

```python
def deco(func):
    print("decorating", func.__name__)
    return func

@deco
def hello():
    print("hello")

print("start")
hello()
```

<details>
<summary>答案</summary>

<!-- output -->
```text
decorating hello
start
hello
```
<!-- /output -->

`@deco` 等於 `hello = deco(hello)`，在 `def` 執行的那一刻就跑了，比 `print("start")` 還早。

</details>

**題 10**（猜輸出）疊兩個 decorator

```python
def a(func):
    def wrapper():
        print("a")
        func()
    return wrapper

def b(func):
    def wrapper():
        print("b")
        func()
    return wrapper

@a
@b
def hi():
    print("hi")

hi()
```

<details>
<summary>答案</summary>

<!-- output -->
```text
a
b
hi
```
<!-- /output -->

`@a @b` 等於 `hi = a(b(hi))`：靠近函式的 `b` 先包，`a` 包在最外面。呼叫時從最外層開始：先 `a` 的 wrapper，再 `b` 的 wrapper，最後原函式。

</details>

**題 11**（A 和 B 哪個會報錯）decorator 忘了 `return wrapper`

A

<!-- verify: error TypeError -->

```python
def log(func):
    def wrapper(*args):
        print("call")
        return func(*args)

@log
def add(a, b):
    return a + b

print(add(1, 2))
```

B

```python
def log(func):
    def wrapper(*args):
        print("call")
        return func(*args)
    return wrapper

@log
def add(a, b):
    return a + b

print(add(1, 2))
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError: 'NoneType' object is not callable`**：`log` 沒有 `return`，回傳 `None`，所以 `add = log(add)` 之後 `add` 變成 `None`，呼叫 `None` 就報錯。注意錯誤指向的是**呼叫** `add(1, 2)` 那行，真正寫錯的是 decorator 少了 `return wrapper`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 10, in <module>
    print(add(1, 2))
          ~~~^^^^^^
TypeError: 'NoneType' object is not callable
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
call
3
```
<!-- /output -->

</details>

**題 12**（猜輸出）decorator 沒加 `functools.wraps`

```python
def log(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@log
def add(a, b):
    """Add two numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
wrapper
None
```
<!-- /output -->

`add` 現在其實是 `wrapper`，名字和 docstring 都是 wrapper 的。log、錯誤訊息、文件工具都會看錯。在 `wrapper` 上加 `@functools.wraps(func)` 就會把原函式的資訊複製過去。

</details>

**口答**：decorator 是什麼？

<details>
<summary>20 秒口答與追問</summary>

decorator 是接收函式、回傳新函式的函式，能在不改原程式的情況下加功能，像 log、重試、快取。在函式上加 at 符號，等於把函式丟進 decorator 再重新賦值。我會在 wrapper 加上 wraps，保留原函式的名字。

</details>

---

## 7.7 `with` 與 context manager【常考】

<details>
<summary>觀念說明</summary>

白話：`with` 保證「**進去時準備，出來時一定收拾**」，就算中間出錯也會收拾。開檔、鎖、資料庫連線、HTTP session 都用它；資料庫交易、暫時切換設定、計時這類需要成對收拾的事也是。

```python
with open("notes.txt", "w") as f:
    f.write("hello")
print(f.closed)
```

<!-- output -->
```text
True
```
<!-- /output -->

原理：`with X() as v:` 進入時呼叫 `X().__enter__()`，回傳值給 `v`；離開時（不管正常結束還是出例外）呼叫 `__exit__()`。出了例外，`__exit__` 還是會先執行，例外才往外丟（題 13）。

`__exit__` 的三個參數是例外的型別、例外物件、traceback（沒出錯時三個都是 `None`）；回傳 `True` 會**吞掉**例外（題 14），回傳 `False` 或 `None` 讓例外繼續往外丟。

用 `contextlib.contextmanager` 寫比較短：`yield` 之前是 `__enter__`，`yield` 之後是 `__exit__`。**清理的程式要放在 `finally`**，不然出例外時不會執行（題 15）：

```python
from contextlib import contextmanager

@contextmanager
def opened(name):
    print("open", name)
    try:
        yield name
    finally:
        print("close", name)

with opened("db") as conn:
    print("use", conn)
```

<!-- output -->
```text
open db
use db
close db
```
<!-- /output -->

</details>

**題 13**（猜輸出）`with` 裡出了例外

```python
class Res:
    def __enter__(self):
        print("enter")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("exit", exc_type.__name__)
        return False

try:
    with Res():
        print("inside")
        raise ValueError("boom")
        print("never")
except ValueError as e:
    print("caught", e)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
enter
inside
exit ValueError
caught boom
```
<!-- /output -->

例外發生後，`raise` 下一行不會執行；離開 `with` 時先呼叫 `__exit__`（收到例外的型別），回傳 `False` 讓例外繼續往外丟，被外層的 `except` 接住。

</details>

**題 14**（猜輸出）`__exit__` 回傳 `True`

```python
class Quiet:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        print("exit:", exc_type.__name__)
        return True

with Quiet():
    1 / 0
print("after")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
exit: ZeroDivisionError
after
```
<!-- /output -->

`__exit__` 回傳 `True` 代表「例外我處理掉了」，例外被吞掉，程式繼續往下跑到 `after`。這很少是你想要的，除非真的要忽略某種錯誤（標準函式庫的 `contextlib.suppress` 就是這樣做的）。

</details>

**題 15**（猜輸出）`@contextmanager` 的清理沒放在 `finally`

```python
from contextlib import contextmanager

@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")

try:
    with tag("p"):
        raise ValueError
except ValueError:
    print("caught")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
<p>
caught
```
<!-- /output -->

結尾的 `</p>` 沒有印出來。`with` 裡出了例外時，例外會在 `yield` 那一行被丟回 generator，`yield` 後面的程式就不會執行。清理的程式（關連線、釋放鎖）要放在 `try: yield ... finally: 清理`。

</details>

**口答**：with 和 context manager 是做什麼的？

<details>
<summary>20 秒口答與追問</summary>

with 搭配 context manager，保證進入時準備、離開時清理，出例外也一定會清理。原理是進入時呼叫 dunder enter，離開時呼叫 dunder exit。例如用 with 開檔案，區塊結束就自動關檔，不用自己寫 try finally。

- 追問：不用 `with`，自己寫 `f = open(...)`、最後 `f.close()` 有什麼問題？→ 中間如果報錯，`close()` 不會執行；要寫 `try: ... finally: f.close()` 才安全。`with` 就是把這個樣板包起來。
- 追問：一次開兩個檔案？→ `with open(a) as f1, open(b) as f2:`。

</details>

---

## 7.8 class 基礎：`__init__`、`self`【常考】

<details>
<summary>觀念說明</summary>

| 名詞 | 白話 |
|---|---|
| class | 設計圖 |
| 實例（instance） | 照設計圖做出來的一個個物件 |
| `__init__` | 物件做好之後**設定初始屬性**的方法，`Dog("Lucky")` 時自動呼叫 |
| `self` | 「這個物件自己」。用物件呼叫方法時，Python 自動把物件當第一個參數傳進去 |

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name}: woof"

d = Dog("Lucky")
print(d.bark())
print(Dog.bark(d))
```

<!-- output -->
```text
Lucky: woof
Lucky: woof
```
<!-- /output -->

`d.bark()` 其實就是 `Dog.bark(d)`，所以定義方法時一定要寫 `self`，忘了寫就會出現「多給了一個參數」的 `TypeError`（題 16）。

**`__repr__`【加分】**：沒定義 `__repr__` 時，印出物件只會看到類別名稱和記憶體位址；定義了就能印出好讀的內容，除錯和 log 很有用：

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Point2(Point):
    def __repr__(self):
        return f"Point2({self.x}, {self.y})"

print(Point(1, 2))
print(Point2(1, 2))
print([Point2(0, 0)])
```

<!-- output -->
```text
<__main__.Point object at 0x1048b4e10>
Point2(1, 2)
[Point2(0, 0)]
```
<!-- /output -->

（位址每次執行都不同。）`__str__` 是給使用者看的（`print`、`str()` 優先用它），`__repr__` 是給開發者看的；只寫一個的話寫 `__repr__`，`print` 找不到 `__str__` 時會用它。

</details>

**題 16**（A 和 B 哪個會報錯）方法忘了寫 `self`

A

<!-- verify: error TypeError -->

```python
class Dog:
    def bark():
        return "woof"

print(Dog().bark())
```

B

```python
class Dog:
    def bark(self):
        return "woof"

print(Dog().bark())
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：`Dog().bark()` 等於 `Dog.bark(物件)`，Python 自動傳了一個參數進去，但 `bark` 定義成不收任何參數。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print(Dog().bark())
          ~~~~~~~~~~^^
TypeError: Dog.bark() takes 0 positional arguments but 1 was given
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
woof
```
<!-- /output -->

</details>

**口答**：dunder init 和 self 是什麼？

<details>
<summary>20 秒口答與追問</summary>

dunder init 是物件建立之後用來設定初始屬性的方法，self 代表這個物件自己。用物件呼叫方法時，Python 會自動把物件本身當成第一個參數 self 傳進去。所以定義方法時一定要寫 self，忘了寫會出現參數數量不對的 TypeError。

- 追問：`__init__` 是建構子嗎？→ 嚴格說不是。物件是 `__new__` 建立的，`__init__` 是建立之後負責設定初始屬性。日常講「建構子」大家也懂，但能講出這個區別會加分。

</details>

---

## 7.9 類別變數 vs 實例變數【常考】

<details>
<summary>觀念說明</summary>

| | 類別變數 | 實例變數 |
|---|---|---|
| 定義在哪 | `class` 底下直接寫 | `__init__`（或方法）裡用 `self.xxx = ...` |
| 屬於誰 | 類別，**所有實例共用一份** | 每個實例各自一份 |
| 適合放 | 常數、所有實例共用的設定 | 每個物件自己的狀態 |

**查屬性的順序**：`obj.attr` 先找實例自己有沒有，沒有才往類別找。**賦值** `obj.attr = ...` 則永遠寫到實例自己身上。題 17 執行完：

```text
Dog（類別） ──► sound = "wan"
a（實例）   ──► sound = "bark"    ← 自己有 sound，蓋過類別的
b（實例）   ──► （空的）          ← 自己沒有 sound，往類別找到 "wan"
```

**共用可變類別屬性的陷阱**：類別變數放 list，所有實例拿到的是**同一個 list**，`append` 是改物件，不會觸發「寫到實例自己身上」。題 18 執行完：

```text
Cart（類別） ──► items ──► Ⓛ ['apple']
a（實例）    ──► 自己沒有 items → 往類別找 → Ⓛ
b（實例）    ──► 自己沒有 items → 往類別找 → Ⓛ      ← 同一個 list
```

改法：每個實例自己的可變狀態，一律在 `__init__` 裡建立：

```python
class Cart:
    def __init__(self):
        self.items = []

    def add(self, x):
        self.items.append(x)

a = Cart()
b = Cart()
a.add("apple")
print(b.items)
```

<!-- output -->
```text
[]
```
<!-- /output -->

這和[第 5 章](05-control-flow-and-functions.md)的「可變預設參數」是同一個病：**可變物件只建立一次，被大家共用**。

</details>

**題 17**（猜輸出）類別變數 vs 實例變數

```python
class Dog:
    sound = "woof"

a = Dog()
b = Dog()
Dog.sound = "wan"
a.sound = "bark"
print(a.sound, b.sound, Dog.sound)
print(a.__dict__)
print(b.__dict__)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
bark wan wan
{'sound': 'bark'}
{}
```
<!-- /output -->

`Dog.sound = "wan"` 改的是類別變數，`b` 自己沒有 `sound`（`b.__dict__` 是空的），往類別找到 `"wan"`；`a.sound = "bark"` 是在 `a` 身上新增實例變數，只影響 `a`。

</details>

**題 18**（猜輸出）類別變數放 list

```python
class Cart:
    items = []

    def add(self, x):
        self.items.append(x)

a = Cart()
b = Cart()
a.add("apple")
print(b.items)
print(a.items is b.items)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
['apple']
True
```
<!-- /output -->

類別變數只在定義 class 時建立**一次**，所有實例共用。`a`、`b` 自己都沒有 `items`，往類別找到的是同一個 list，`append` 改的就是它。每個物件自己的狀態要在 `__init__` 裡用 `self.items = []` 建立。

</details>

**題 19**（猜輸出）`self.count += 1` 碰上類別變數

```python
class Counter:
    count = 0

    def hit(self):
        self.count += 1

a = Counter()
b = Counter()
a.hit()
a.hit()
b.hit()
print(a.count, b.count, Counter.count)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
2 1 0
```
<!-- /output -->

`self.count += 1` 等於 `self.count = self.count + 1`：右邊**讀**的時候實例沒有 `count`，讀到類別的 0；左邊**寫**的時候寫到實例自己身上。所以 `a`、`b` 各自有一份計數，類別變數一直是 0。要做全部實例共用的計數器，寫 `Counter.count += 1`。

</details>

**題 20**（A 和 B 哪個會報錯）從類別取實例變數

A

```python
class Dog:
    species = "canine"

    def __init__(self, name):
        self.name = name

print(Dog.species)
```

B

<!-- verify: error AttributeError -->

```python
class Dog:
    species = "canine"

    def __init__(self, name):
        self.name = name

print(Dog.name)
```

<details>
<summary>答案</summary>

**B 報錯，`AttributeError`**：`name` 是實例變數，要等 `Dog("...")` 建立物件、執行 `__init__` 之後，才存在於**那個物件**上，類別本身沒有。`species` 是類別變數，從類別直接取得到。

A 的輸出：

<!-- output -->
```text
canine
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    print(Dog.name)
          ^^^^^^^^
AttributeError: type object 'Dog' has no attribute 'name'
```
<!-- /output -->

</details>

**口答**：類別變數和實例變數差在哪？

<details>
<summary>20 秒口答與追問</summary>

類別變數寫在 class 底下，所有實例共用一份；實例變數在 dunder init 裡用 self 設定，每個物件各一份。讀屬性時先找實例，找不到才找類別。所以 list 這種可變的東西放在類別變數會被所有物件共用，應該放進 dunder init。

- 追問：classmethod 和 staticmethod 差在哪？→ 差在第一個參數。一般方法收 `self`（這個物件）；classmethod 收 `cls`（這個類別），拿得到類別變數，常用來寫 `from_dict` 這種另一種建立物件的方式；staticmethod 什麼都不收，只是放在 class 裡的普通函式。

</details>

---

## 7.10 繼承與 `super()`【常考】

<details>
<summary>觀念說明</summary>

`class Dog(Animal)`：`Dog` 繼承 `Animal`，自動擁有 `Animal` 的屬性和方法，不用重寫。

**找方法的順序**：和 7.9 查屬性一樣，先找物件自己，再找它的類別，再一層一層往父類別找（`p` → `Puppy` → `Dog` → `Animal` → `object`），找到就停。

**覆寫**：子類別定義同名方法，就會蓋掉父類別的。`__init__` 也一樣：子類別寫了自己的 `__init__`，父類別的 `__init__` 就**不會自動執行**，父類別在裡面設定的屬性也就不存在（題 21）。

**`super()`**：在子類別裡呼叫父類別的版本。最常見的寫法是子類別 `__init__` 第一行先 `super().__init__(...)`，把父類別的初始化做完，再設定自己的屬性。

`isinstance(x, A)` 會把子類別也算進去，`type(x) == A` 只認剛好那一個類別（題 22）。判斷型別一般用 `isinstance`。

</details>

**題 21**（Debug）子類別的 `__init__`

<!-- verify: error AttributeError -->

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def intro(self):
        return f"I am {self.name}"

class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed

d = Dog("Lucky", "shiba")
print(d.intro())
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 13, in <module>
    print(d.intro())
          ~~~~~~~^^
  File "main.py", line 6, in intro
    return f"I am {self.name}"
                   ^^^^^^^^^
AttributeError: 'Dog' object has no attribute 'name'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`AttributeError`，`Dog` 的物件沒有 `name` 屬性。
2. **哪一行**：第 6 行，`intro` 裡讀 `self.name`。但這行沒寫錯，問題在物件建立的時候（[6.2](06-errors-and-debugging.md#62-報錯的那一行不一定是寫錯的那一行必考)）。
3. **真正原因**：`Dog` 寫了自己的 `__init__`，蓋掉了 `Animal` 的，`self.name = name` 從來沒有執行。
4. **怎麼改**：在 `Dog.__init__` 第一行呼叫 `super().__init__(name)`：

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def intro(self):
        return f"I am {self.name}"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

d = Dog("Lucky", "shiba")
print(d.intro())
```

<!-- output -->
```text
I am Lucky
```
<!-- /output -->

</details>

**題 22**（猜輸出）`super()` 與 `isinstance`

```python
class Animal:
    def __init__(self, name):
        print("Animal init")
        self.name = name

class Dog(Animal):
    def __init__(self, name):
        print("Dog init start")
        super().__init__(name)
        print("Dog init end")

class Puppy(Dog):
    pass

p = Puppy("Lucky")
print(p.name)
print(isinstance(p, Animal), type(p) == Dog)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
Dog init start
Animal init
Dog init end
Lucky
True False
```
<!-- /output -->

`Puppy` 沒有自己的 `__init__`，往上找到 `Dog` 的。`super().__init__(name)` 跳去執行 `Animal` 的 `__init__`，做完再回到 `Dog` 印出 `Dog init end`。`p` 是 `Puppy`，`Puppy` 的祖先有 `Animal`，所以 `isinstance` 是 `True`；`type(p)` 是 `Puppy`，不等於 `Dog`。

</details>

**口答**：繼承是什麼？`super()` 用在哪裡？

<details>
<summary>20 秒口答與追問</summary>

繼承讓子類別直接擁有父類別的屬性和方法，找方法時從物件的類別開始往父類別找。子類別定義同名方法就會覆寫父類別的，想用回父類別的版本就呼叫 super。最常見的是子類別自己寫了 dunder init，父類別的就不會執行，所以要先呼叫 super 的 dunder init，不然父類別設定的屬性會不存在。

- 追問：什麼時候該用繼承？→ 子類別真的「是一種」父類別時才用，例如 Dog 是一種 Animal。只是想重用某些功能，通常改用組合：把另一個物件當成屬性放進來（例如 `self.client = HttpClient()`），之後要換掉也容易。

</details>

---

## 7.11 多態：覆寫與鴨子型別【常考】

<details>
<summary>觀念說明</summary>

多態：**同一個呼叫，在不同物件上做不同的事**。呼叫的人不用管物件是哪一種，直接呼叫就好。Python 有兩種做法：

1. **覆寫**（7.10）：子類別各自覆寫同名方法。容易猜錯的是：父類別的方法裡寫 `self.speak()`，找 `speak` 時是從**物件的類別**開始找，不是從寫這行的父類別開始，所以跑的是子類別的版本（題 23）。
2. **鴨子型別**：「走起來像鴨子、叫起來像鴨子，就當牠是鴨子」。Python 不檢查物件是什麼型別、繼承誰，**執行到那一行時**才看它有沒有這個方法，沒有就報 `AttributeError`（題 24）。`for` 迴圈就是例子：不管是 list、字串還是檔案，只要能迭代就能走（7.3）。

</details>

**題 23**（猜輸出）父類別的方法裡呼叫 `self.speak()`

```python
class Animal:
    def speak(self):
        return "..."

    def intro(self):
        return "I say " + self.speak()

class Dog(Animal):
    def speak(self):
        return "woof"

class Cat(Animal):
    pass

for a in [Animal(), Dog(), Cat()]:
    print(a.intro())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
I say ...
I say woof
I say ...
```
<!-- /output -->

`intro` 只寫在 `Animal` 裡，但 `self` 是哪個物件，就從那個物件的類別開始找 `speak`：`Dog` 有自己的 `speak`，所以印出 `woof`；`Cat` 沒有，往上找到 `Animal` 的。

</details>

**題 24**（A 和 B 哪個會報錯）沒有共同的父類別

A

```python
class Duck:
    def speak(self):
        return "quack"

class Robot:
    def speak(self):
        return "beep"

def talk(x):
    return x.speak()

print(talk(Duck()), talk(Robot()))
```

B

<!-- verify: error AttributeError -->

```python
class Duck:
    def speak(self):
        return "quack"

class Robot:
    def say(self):
        return "beep"

def talk(x):
    return x.speak()

print(talk(Duck()), talk(Robot()))
```

<details>
<summary>答案</summary>

**B 報錯，`AttributeError`**：`talk` 只要求傳進來的物件有 `speak` 方法。A 的 `Duck` 和 `Robot` 沒有繼承同一個父類別，但都有 `speak`，就能用；B 的 `Robot` 只有 `say`，執行到 `x.speak()` 才報錯。

A 的輸出：

<!-- output -->
```text
quack beep
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 12, in <module>
    print(talk(Duck()), talk(Robot()))
                        ~~~~^^^^^^^^^
  File "main.py", line 10, in talk
    return x.speak()
           ^^^^^^^
AttributeError: 'Robot' object has no attribute 'speak'
```
<!-- /output -->

</details>

**口答**：什麼是多態？Python 怎麼做？

<details>
<summary>20 秒口答與追問</summary>

多態是同一個呼叫，在不同物件上做不同的事，呼叫的人不用管物件是哪一種。Python 有兩種做法：一是子類別覆寫父類別的方法；二是鴨子型別，不看型別也不看繼承誰，只要有這個方法就能用。像 for 迴圈不管是 list、字串還是檔案，只要能迭代就能走。

- 追問：想強制子類別一定要實作某個方法？→ 父類別繼承 `abc` 模組的 `ABC`，方法加上 `@abstractmethod`。子類別沒實作，**建立物件時**就報 `TypeError`，不用等到呼叫才出錯。這就是物件導向說的「抽象」。
- 追問：Python 有多載（overloading）嗎？→ 沒有。同名函式後定義的會直接蓋掉前面的；要接受不同的參數，用預設參數或 `*args`。

</details>

---

## 7.12 封裝：`_x`、`__x` 與 `@property`【常考】

<details>
<summary>觀念說明</summary>

封裝：把資料和操作它的方法包在一起，外面透過方法使用，不直接改內部的資料。Python **沒有真正的 private**，靠命名慣例：

| 寫法 | 意思 | 從外面拿得到嗎 |
|---|---|---|
| `self.x` | 公開 | ✅ |
| `self._x` | 慣例：內部用，請別人不要直接碰 | ✅，只是約定 |
| `self.__x` | 名稱被改寫成 `_類別名__x`，避免和子類別的同名屬性互相蓋掉 | 用 `obj.__x` 拿不到（題 25），用改過的名字拿得到 |

```python
class Account:
    def __init__(self):
        self.__balance = 100

a = Account()
print(a.__dict__)
print(a._Account__balance)
```

<!-- output -->
```text
{'_Account__balance': 100}
100
```
<!-- /output -->

**`@property`**：讓方法用起來像屬性。讀 `obj.area` 不用加括號，其實每次都在呼叫方法、重新計算（題 26）。只寫 `@property` 是唯讀的；要能賦值，再寫一個 `@area.setter` 方法，賦值時會呼叫它，可以在裡面檢查值合不合法。好處是一開始用普通屬性就好，之後需要檢查時再改成 property，呼叫端的程式不用改。

</details>

**題 25**（A 和 B 哪個會報錯）`_x` vs `__x`

A

```python
class Account:
    def __init__(self):
        self._balance = 100

a = Account()
print(a._balance)
```

B

<!-- verify: error AttributeError -->

```python
class Account:
    def __init__(self):
        self.__balance = 100

a = Account()
print(a.__balance)
```

<details>
<summary>答案</summary>

**B 報錯，`AttributeError`**：`self.__balance` 在 class 裡會被改名成 `_Account__balance`，物件上根本沒有叫 `__balance` 的屬性。A 的單底線只是慣例，Python 不會擋。

A 的輸出：

<!-- output -->
```text
100
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print(a.__balance)
          ^^^^^^^^^^^
AttributeError: 'Account' object has no attribute '__balance'
```
<!-- /output -->

</details>

**題 26**（猜輸出）`@property` 沒寫 setter

<!-- verify: error AttributeError -->

```python
class Rect:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    @property
    def area(self):
        return self.w * self.h

r = Rect(2, 3)
print(r.area)
r.w = 10
print(r.area)
r.area = 100
```

<details>
<summary>答案</summary>

<!-- output -->
```text
6
30
Traceback (most recent call last):
  File "main.py", line 14, in <module>
    r.area = 100
    ^^^^^^
AttributeError: property 'area' of 'Rect' object has no setter
```
<!-- /output -->

`r.area` 每次讀都會呼叫一次方法，所以 `w` 改成 10 之後重新算出 30。`area` 只有 `@property`、沒有 setter，是唯讀的，賦值就報 `AttributeError`。

</details>

**口答**：Python 有 private 嗎？怎麼做封裝？

<details>
<summary>20 秒口答與追問</summary>

Python 沒有真正的 private。單底線開頭是慣例，代表內部用、請別人不要直接碰；雙底線開頭會被改名成底線加類別名稱，用原本的名字拿不到，但改過的名字還是拿得到，主要用來避免和子類別撞名。要控制屬性怎麼讀寫，就用 property，賦值時在 setter 裡檢查。

- 追問：為什麼不做真正的 private？→ Python 的設計哲學是「大家都是成年人」：用命名告訴你這是內部的，但不強制擋住，除錯或寫測試時還是拿得到。

</details>

---

## 7.13 GIL 與 threading / multiprocessing / asyncio【常考】

<details>
<summary>觀念說明</summary>

**GIL**（Global Interpreter Lock）：CPython 的全域鎖，**同一時間只有一個 thread 能執行 Python bytecode**。但 thread 在等 I/O（網路、檔案、`sleep`）時會放開 GIL，讓別的 thread 跑。

所以先分清楚任務是哪一種：

| 任務類型 | 時間花在哪 | 例子 |
|---|---|---|
| **I/O-bound** | 等待外部回應 | 呼叫模型 API、爬網頁、讀寫資料庫 |
| **CPU-bound** | 自己在算 | 大量數值運算、圖片處理、純 Python 的迴圈計算 |

| | threading | multiprocessing | asyncio |
|---|---|---|---|
| 並行單位 | 同一個 process 裡的多個 thread | 多個 process | 單一 thread 裡的多個 coroutine |
| 受 GIL 限制 | 是：CPU-bound 不會變快 | 否：每個 process 有自己的 GIL | 只有一個 thread，不涉及 |
| 誰決定切換 | 作業系統（隨時可能切） | 作業系統 | 程式自己：遇到 `await` 才讓出 |
| 適合 | I/O-bound，且用的是同步函式庫（如 `requests`） | **CPU-bound** | **大量 I/O 並行**（上百上千個 API 呼叫） |
| 成本與注意 | 共享記憶體，要小心 race condition（用 `Lock`） | 啟動慢、資料要 pickle 傳來傳去、不共享記憶體 | 不能呼叫會卡住的同步函式（`time.sleep`、`requests`），整個 loop 會停住 |

純 Python 的計算開再多 thread 也差不多一樣慢（還多了切換成本）。CPU-bound 要用 multiprocessing，或交給計算時會放開 GIL 的 C 擴充（例如 NumPy）。

標準函式庫的 `concurrent.futures` 讓兩種 pool 用法一樣，`map` 的結果順序和輸入順序相同：

```python
from concurrent.futures import ThreadPoolExecutor

def square(x):
    return x * x

with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(square, [1, 2, 3])))
```

<!-- output -->
```text
[1, 4, 9]
```
<!-- /output -->

```python
from concurrent.futures import ProcessPoolExecutor

def square(x):
    return x * x

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(square, [1, 2, 3])))
```

<!-- output -->
```text
[1, 4, 9]
```
<!-- /output -->

用 process 時要有 `if __name__ == "__main__":`：macOS 和 Windows 預設用 spawn 啟動子 process，子 process 會重新 import 主程式；沒有這層保護，子 process 一 import 又去建立 pool，Python 會直接報 `RuntimeError`。

asyncio 的用法（`async def`、`await`、`asyncio.gather` 並行呼叫模型 API）在[第 8 章](08-python-for-ai-engineers.md)。

**【加分】** Python 3.13 起有可以關掉 GIL 的 free-threaded 版本（另外安裝的 `python3.13t`；3.13 是實驗性質，3.14 起正式支援），但還不是預設的版本：一般安裝的 Python 預設還是有 GIL。

</details>

**口答**：GIL 是什麼？threading、multiprocessing、asyncio 各適合什麼？

<details>
<summary>20 秒口答與追問</summary>

GIL 是 CPython 的全域鎖，同時只有一個 thread 能執行 bytecode。所以計算密集的工作用 threading 不會快，要用 multiprocessing；等 I/O 時會放開 GIL，所以大量呼叫模型 API 我會用 asyncio。

- 追問：有 GIL 為什麼還需要 `Lock`？→ GIL 只保證一次執行一條 bytecode；`count += 1` 是好幾條 bytecode（讀、加、寫），中間可能被切換，還是會 race condition。
- 追問：asyncio 和 threading 差在哪？→ asyncio 是單一 thread，在 `await` 的地方主動切換，成本低、能同時開上千個任務，但整條路都要用 async 的函式庫；threading 由作業系統切換，可以直接用同步的函式庫，但要注意 race condition。
- 追問：要同時呼叫 100 次 LLM API，你用哪個？→ asyncio 搭配 async 的 client（例如 `httpx.AsyncClient` 或官方 SDK 的 async 版本），用 `asyncio.Semaphore` 限制同時請求數，避免撞到 rate limit。手上只有同步 SDK 時，用 `ThreadPoolExecutor` 也可以。

</details>

---

## 7.14 型別提示（type hints）【常考】

<details>
<summary>觀念說明</summary>

白話：型別提示是**寫給人和工具看的註解**，Python 執行時**完全不檢查**：標了 `int` 卻傳字串，照樣執行（題 27）。型別提示只是存在 `__annotations__` 裡的資料，要靠工具去讀：

| 誰會用到型別提示 | 做什麼 |
|---|---|
| mypy、pyright | **執行前**做靜態檢查，`double("ab")` 會被標成錯誤 |
| IDE（VS Code、PyCharm） | 自動補全、跳到定義、提示錯誤 |
| Pydantic、FastAPI | **執行時**讀型別提示來驗證和轉換資料（[第 8 章](08-python-for-ai-engineers.md)） |

常見寫法（Python 3.10+）：

| 寫法 | 意思 |
|---|---|
| `list[int]` | 元素是 int 的 list |
| `dict[str, float]` | key 是 str、value 是 float 的 dict |
| `tuple[int, str]` | 第一個是 int、第二個是 str 的 tuple |
| `int \| None` | int 或 None（舊寫法 `Optional[int]`） |

</details>

**題 27**（猜輸出）型別提示不會被檢查

```python
def double(n: int) -> int:
    return n * 2

x: int = "hello"
print(x)
print(double("ab"))
print(double([1]))
print(double.__annotations__)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
hello
abab
[1, 1]
{'n': <class 'int'>, 'return': <class 'int'>}
```
<!-- /output -->

型別提示執行時不檢查：`x` 標了 `int` 照樣存字串；字串和 list 的 `* 2` 都合法，是「重複兩次」。型別提示只是存在 `__annotations__` 裡的資料。

</details>

**口答**：型別提示有什麼用？Python 執行時會檢查嗎？

<details>
<summary>20 秒口答與追問</summary>

型別提示是在變數和參數旁邊標註預期的型別，但 Python 執行時不會檢查，標了 int 傳字串也照樣執行。它的價值在可讀性、IDE 補全，以及讓 mypy 這類工具在執行前抓錯。Pydantic 和 FastAPI 也會讀型別提示，在執行時驗證資料。

- 追問：那執行時要驗證資料怎麼辦？→ 用 Pydantic 這類會讀型別提示、在執行時驗證的函式庫，或自己用 `isinstance` 檢查。
- 追問：`Optional[int]` 是什麼意思？→ 可以是 `int` 或 `None`，Python 3.10 之後也可以寫成 `int | None`。它不代表「參數可以不傳」，可不可以不傳要看有沒有預設值。

</details>

---

## 7.15 虛擬環境【常考】

<details>
<summary>觀念說明</summary>

白話：每個專案自己一個**獨立的 Python 套件安裝目錄**。A 專案用 `pydantic` 1 版、B 專案用 2 版也不會打架，也不會弄亂系統的 Python。

```bash
python3 -m venv .venv             # 建立虛擬環境（.venv 資料夾）
source .venv/bin/activate         # 啟用（Windows：.venv\Scripts\activate）
pip install requests              # 裝進 .venv，不影響其他專案
pip freeze > requirements.txt     # 記下目前裝了哪些套件和版本
pip install -r requirements.txt   # 別人照著裝出一樣的環境
deactivate                        # 離開
```

用 uv（比 pip 快很多的套件管理工具）：

```bash
uv venv                           # 建立 .venv
uv pip install requests           # pip 相容的用法
uv add requests                   # 專案模式：寫進 pyproject.toml，並更新 uv.lock
uv run main.py                    # 用專案的環境執行
```

確認目前是不是在虛擬環境裡：

```bash
python -c "import sys; print(sys.prefix != sys.base_prefix)"   # True 代表在虛擬環境裡
```

| 檔案 | 內容 |
|---|---|
| `requirements.txt` | 要裝哪些套件（可以釘版本，例如 `pydantic==2.9.2`） |
| `pyproject.toml` | 專案設定和直接依賴（現代標準） |
| `uv.lock` / `poetry.lock` | 所有套件（含間接依賴）的確切版本，讓每台機器裝出完全一樣的環境 |

`.venv` 不要 commit 進 git，commit 的是 `requirements.txt` 或 `pyproject.toml` + lock 檔。

</details>

**口答**：為什麼要用虛擬環境？

<details>
<summary>20 秒口答與追問</summary>

虛擬環境是讓每個專案有自己一份獨立的 Python 套件。這樣不同專案可以用不同版本的套件，不會互相衝突，也不會弄亂系統的 Python。我會用 venv 或 uv 建環境，再把依賴寫進 requirements 或 lock 檔，讓別人能裝出一樣的環境。

- 追問：venv、conda、uv 差在哪？→ venv 是標準函式庫內建，只管 Python 套件；conda 還能裝非 Python 的套件（例如 CUDA 相關）；uv 是 Rust 寫的套件管理工具，速度很快，同時處理虛擬環境、依賴和 lock 檔。
- 追問：為什麼不要 `sudo pip install`？→ 會裝進系統的 Python，可能弄壞作業系統本身依賴的套件，也會讓不同專案的版本互相衝突。

</details>

# 第 6 章 函式

> 沒有 `return` 就回傳 `None`；預設參數只建立一次；函式裡被賦值的名字就是區域變數；decorator 是把函式包一層的函式。參數傳進函式後「改物件看得到、換貼看不到」，見[第 1 章](01-variables-and-objects.md#14-函式參數也是貼名字)。

## 6.1 `return` 與 `None`

函式沒有執行到 `return`，就回傳 `None`。`print` 只是印出來，呼叫的人拿不到值；有些分支沒寫 `return` 也一樣：

```python
def add(a, b):
    print(a + b)

def sign(n):
    if n > 0:
        return "positive"

result = add(1, 2)
print(result)
print(sign(-1))
```

<!-- output -->
```text
3
None
None
```
<!-- /output -->

`return a, b` 回傳的其實是**一個 tuple**，所以可以直接解包：

```python
def min_max(nums):
    return min(nums), max(nums)

print(min_max([3, 1, 2]))
lo, hi = min_max([3, 1, 2])
print(lo, hi)
```

<!-- output -->
```text
(1, 3)
1 3
```
<!-- /output -->

## 6.2 預設參數只建立一次

預設值在 `def` 執行的那一刻算一次，之後每次呼叫都共用同一個物件。預設值如果是 list 或 dict，內容就會一直累積：

```python
def add(x, items=[]):
    items.append(x)
    return items

print(add(1))
print(add(2))
```

<!-- output -->
```text
[1]
[1, 2]
```
<!-- /output -->

改法：預設值用 `None`，在函式裡再建立新的 list：

```python
def add(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items

print(add(1))
print(add(2))
```

<!-- output -->
```text
[1]
[2]
```
<!-- /output -->

## 6.3 `*args` / `**kwargs`

定義函式時，`*args` 把多出來的位置參數收成 **tuple**，`**kwargs` 把多出來的關鍵字參數收成 **dict**。呼叫函式時反過來，`*` 和 `**` 把 list、dict 展開傳進去：

```python
def f(*args, **kwargs):
    print(args, kwargs)

f(1, 2, a=3)

nums = [1, 2]
opts = {"a": 3}
f(*nums, **opts)
```

<!-- output -->
```text
(1, 2) {'a': 3}
(1, 2) {'a': 3}
```
<!-- /output -->

最常見的用途是把參數原封不動轉傳給另一個函式：`return func(*args, **kwargs)`。

## 6.4 作用域與 `UnboundLocalError`

找變數的順序是 **LEGB**：區域（Local）→ 外層函式（Enclosing）→ 全域（Global）→ 內建（Built-in）。

關鍵規則：函式裡**只要有對某個名字賦值**，這個名字在整個函式裡都是區域變數。所以「先讀全域的值、再賦值」會報錯：

<!-- verify: error UnboundLocalError -->

```python
count = 0

def hit():
    count += 1

hit()
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    hit()
    ~~~^^
  File "main.py", line 4, in hit
    count += 1
    ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
<!-- /output -->

`count += 1` 就是對 `count` 賦值，所以 `count` 是區域變數，但讀它的時候還沒有值。要改全域的 `count`，在函式開頭寫 `global count`。

只讀不賦值就不會報錯；`append` 全域的 list 也不用 `global`，因為那是改物件，不是賦值。

## 6.5 `lambda`

`lambda 參數: 運算式` 是只有一行的匿名函式，回傳那個運算式的值，不用寫 `return`。最常用在 `sorted`、`max` 的 `key=`：

```python
words = ["banana", "kiwi", "apple"]
print(sorted(words, key=lambda w: len(w)))

pairs = [("amy", 90), ("bob", 95)]
print(max(pairs, key=lambda p: p[1]))
```

<!-- output -->
```text
['kiwi', 'apple', 'banana']
('bob', 95)
```
<!-- /output -->

`lambda` 只能寫一個運算式，邏輯複雜就改用 `def`。

## 6.6 decorator

decorator 是**接收一個函式、回傳一個新函式**的函式，用來在不改原函式的情況下，在它前後多做一些事。寫在 `def` 上面的 `@log`，等於定義完之後執行 `add = log(add)`：

```python
def log(func):
    def wrapper(*args, **kwargs):
        print("call", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@log
def add(a, b):
    return a + b

print(add(1, 2))
```

<!-- output -->
```text
call add
3
```
<!-- /output -->

之後呼叫 `add(1, 2)`，實際執行的是 `wrapper(1, 2)`。`wrapper` 用 `*args, **kwargs` 把參數原封不動轉傳給原函式，而且要 `return` 原函式的結果；少了這個 `return`，`add(1, 2)` 就會變成 `None`。

常見的用途：記錄 log、計時、重試、快取（`functools.lru_cache`）、檢查權限。

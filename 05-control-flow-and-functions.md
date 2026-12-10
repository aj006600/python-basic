# 第 5 章 流程控制與函式【必考】

> **一句話重點**：`range` **含頭不含尾**；沒有 `return` 的函式回傳 **`None`**；預設參數在 `def` 那一刻**只建立一次**；函式裡只要對某個名字**賦值**，它在整個函式裡就是**區域變數**。

這章的猜輸出題，大多卡在四個地方：

1. `range` 的最後一個數字到底有沒有包含？
2. 函式是 `print` 出來，還是 `return` 回去？
3. 預設參數是不是每次呼叫都重新建立？
4. 這個名字在函式裡是區域變數還是全域變數？

| 考點 | 優先級 |
|---|---|
| `for` / `while` | 【必考】 |
| `range` 的邊界 | 【必考】 |
| `break` / `continue` | 【必考】 |
| `enumerate` / `zip` | 【必考】 |
| `print` vs `return`（沒有 `return` 回傳 `None`） | 【必考】 |
| 預設參數與可變預設參數陷阱 | 【必考】 |
| `*args` / `**kwargs` | 【必考】 |
| 變數作用域（LEGB）與 `UnboundLocalError` | 【必考】 |
| `lambda` | 【必考】 |
| `for-else` | 【加分】 |
| 閉包的延遲綁定 | 【加分】 |

---

## 觀念說明與最小範例

### 1. `for` / `while`【必考】

| | 什麼時候用 | 怎麼結束 |
|---|---|---|
| `for x in 可迭代物件:` | 知道要走過「哪些東西」：list、字串、`range`、dict… | 東西走完、或遇到 `break` |
| `while 條件:` | 不知道要跑幾次，只知道「什麼時候停」 | 條件變成假、或遇到 `break` |

```python
for ch in "abc":
    print(ch)

n = 3
while n > 0:
    print(n)
    n -= 1
print("done", n)
```

<!-- output -->
```text
a
b
c
3
2
1
done 0
```
<!-- /output -->

`for` 每一圈都會**重新從可迭代物件拿下一個值**，貼到迴圈變數上。所以在迴圈裡改迴圈變數，不會影響下一圈拿到什麼；迴圈結束後，變數還留著最後一圈的值：

```python
for i in range(3):
    print(i)
    i = 100
print("after:", i)
```

<!-- output -->
```text
0
1
2
after: 100
```
<!-- /output -->

```text
第 1 圈：range 給 0 → i = 0 → print 0 → i 改貼到 100
第 2 圈：range 給 1 → i = 1（剛才的 100 被蓋掉）
第 3 圈：range 給 2 → i = 2 → print 2 → i = 100
迴圈結束：i 停在最後一次賦值的 100
```

### 2. `range` 的邊界【必考】

`range(start, stop, step)`：從 `start` 開始，每次加 `step`，**碰到 `stop` 之前就停**（含頭不含尾）。

```python
print(list(range(5)))
print(list(range(2, 5)))
print(list(range(0, 10, 3)))
print(list(range(5, 0, -1)))
print(list(range(5, 0)))
print(len(range(1, 10, 2)))
```

<!-- output -->
```text
[0, 1, 2, 3, 4]
[2, 3, 4]
[0, 3, 6, 9]
[5, 4, 3, 2, 1]
[]
5
```
<!-- /output -->

| 寫法 | 結果 | 重點 |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | 只給一個數字時是 `stop`，從 0 開始，共 5 個 |
| `range(2, 5)` | 2, 3, 4 | 不含 5，個數是 `stop - start` |
| `range(0, 10, 3)` | 0, 3, 6, 9 | 9 再加 3 就超過 10 了 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 | 倒數要給**負的 step**，而且**不含 0** |
| `range(5, 0)` | 空的 | step 預設是 +1，從 5 往上加永遠碰不到 0 之前的數 → 一圈都不跑 |

口訣：**含頭不含尾；倒著數要給負 step，尾巴一樣不含。** `range(1, n + 1)` 才是 1 到 n。

`range` 不是 list，是一個「需要時才算」的物件，`len` 和 `in` 都很快，也幾乎不佔記憶體。要看內容才用 `list()` 包起來。參數只能是整數，給小數會 `TypeError`（見 A/B 題 1）。

### 3. `break` / `continue`【必考】

| 關鍵字 | 作用 |
|---|---|
| `break` | 直接**離開整個迴圈**（只離開最內層那一個） |
| `continue` | **跳過這一圈剩下的部分**，直接進下一圈 |

```python
for i in range(5):
    if i == 1:
        continue
    if i == 3:
        break
    print(i)
```

<!-- output -->
```text
0
2
```
<!-- /output -->

```text
i = 0 → 印 0
i = 1 → continue，跳過 print
i = 2 → 印 2
i = 3 → break，整個迴圈結束（4 不會跑到）
```

巢狀迴圈裡的 `break` 只跳出**它所在的那一層**：

```python
for i in range(2):
    for j in range(3):
        if j == 1:
            break
        print(i, j)
```

<!-- output -->
```text
0 0
1 0
```
<!-- /output -->

### 4. `enumerate` / `zip`【必考】

| 函式 | 做什麼 | 每一圈拿到 |
|---|---|---|
| `enumerate(seq, start=0)` | 一邊走、一邊編號 | `(編號, 元素)` |
| `zip(a, b, ...)` | 好幾個序列「拉鍊式」對齊一起走 | `(a 的元素, b 的元素, ...)`，**以最短的為準** |

```python
names = ["Amy", "Bob", "Cat"]
for i, name in enumerate(names):
    print(i, name)
for i, name in enumerate(names, start=1):
    print(i, name)
```

<!-- output -->
```text
0 Amy
1 Bob
2 Cat
1 Amy
2 Bob
3 Cat
```
<!-- /output -->

`zip` 長度不一樣時，**多出來的直接丟掉，不會報錯**：

```python
nums = [1, 2, 3]
chars = ["x", "y"]
print(list(zip(nums, chars)))
print(dict(zip(chars, nums)))
```

<!-- output -->
```text
[(1, 'x'), (2, 'y')]
{'x': 1, 'y': 2}
```
<!-- /output -->

```text
nums  :    1         2        3    ← 3 沒有對象，被丟掉
chars :   'x'       'y'
zip   : (1, 'x')  (2, 'y')
```

想要長度不同時直接報錯，Python 3.10 起可以寫 `zip(a, b, strict=True)`（見常見陷阱 5）。

### 5. `print` vs `return`【必考】

| | `print(x)` | `return x` |
|---|---|---|
| 做什麼 | 把東西**顯示在螢幕上** | 把值**交回給呼叫的人**，並結束函式 |
| 呼叫端拿得到嗎 | 拿不到 | 拿得到，可以存進變數、拿去計算 |
| 函式本身回傳什麼 | 跟 `print` 無關 | `x` |

**函式沒有寫 `return`（或只寫 `return`），就會回傳 `None`。**

```python
def add(a, b):
    print(a + b)

result = add(1, 2)
print(result)
```

<!-- output -->
```text
3
None
```
<!-- /output -->

```text
add(1, 2) 執行 → 函式裡的 print 印出 3 → 函式結束，沒有 return → 回傳 None
result = None → print(result) 印出 None
```

所以 `print(add(1, 2))` 會印**兩行**：先是函式裡的 `3`，再是外面印的 `None`：

```python
def add(a, b):
    print(a + b)

print(add(1, 2))
```

<!-- output -->
```text
3
None
```
<!-- /output -->

`return` 會**立刻結束函式**，後面的程式不會執行；`return` 多個值時，其實是回傳一個 tuple：

```python
def min_max(nums):
    return min(nums), max(nums)
    print("never")

r = min_max([3, 1, 2])
print(r, type(r))
lo, hi = min_max([3, 1, 2])
print(lo, hi)
```

<!-- output -->
```text
(1, 3) <class 'tuple'>
1 3
```
<!-- /output -->

### 6. 預設參數與可變預設參數陷阱【必考】

**預設值在 `def` 那一行執行時就算好、只建立一次**，之後每次呼叫沒傳這個參數，用的都是**同一個物件**。預設值是不可變的（數字、字串、`None`）沒差；是 list、dict 這種可變物件，就會在呼叫之間累積：

```python
def add(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add(1))
print(add(2))
print(add.__defaults__)
```

<!-- output -->
```text
[1]
[1, 2]
([1, 2],)
```
<!-- /output -->

```text
def 執行時：  add.__defaults__ ──► ( Ⓑ, )      Ⓑ = []，只建立這一次

add(1)：      bucket ──► Ⓑ → append(1) → Ⓑ = [1]
add(2)：      bucket ──► Ⓑ → append(2) → Ⓑ = [1, 2]   ← 同一個 Ⓑ，上次的 1 還在
```

正確寫法：**用 `None` 當預設值，在函式裡面才建立新的 list**，每次呼叫都是新的：

```python
def add(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(add(1))
print(add(2))
```

<!-- output -->
```text
[1]
[2]
```
<!-- /output -->

「在 `def` 時就算好」也代表：預設值用到的變數，之後再改也沒用：

```python
n = 1
def f(x=n):
    return x

n = 2
print(f())
```

<!-- output -->
```text
1
```
<!-- /output -->

另一條規則：**有預設值的參數要放在沒有預設值的後面**，`def f(a=1, b):` 是 `SyntaxError`（見 A/B 題 3）。

### 7. `*args` / `**kwargs`【必考】

| 寫在哪 | `*` | `**` |
|---|---|---|
| **定義函式時** `def f(*args, **kwargs)` | 把多出來的**位置參數**收集成 **tuple** | 把多出來的**關鍵字參數**收集成 **dict** |
| **呼叫函式時** `f(*nums, **opts)` | 把 list / tuple **展開**成位置參數 | 把 dict **展開**成關鍵字參數 |

`args`、`kwargs` 只是慣用名稱，重點是 `*` 和 `**`。

```python
def f(a, *args, **kwargs):
    print(a, args, kwargs)

f(1)
f(1, 2, 3, x=4, y=5)
```

<!-- output -->
```text
1 () {}
1 (2, 3) {'x': 4, 'y': 5}
```
<!-- /output -->

呼叫時展開：

```python
def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
opts = {"a": 10, "b": 20, "c": 30}
print(add(*nums))
print(add(**opts))
```

<!-- output -->
```text
6
60
```
<!-- /output -->

參數的排列順序：

```text
def f(a, b=2, *args, c, **kwargs)
      ─  ───  ─────  ─  ────────
      │   │     │    │     └─ 其他關鍵字參數 → dict
      │   │     │    └─ *args 後面的參數只能用關鍵字傳（keyword-only）
      │   │     └─ 其他位置參數 → tuple
      │   └─ 有預設值的位置參數
      └─ 一般位置參數
```

最常見的實際用途：寫 wrapper 或 decorator 時，把參數**原封不動轉傳**給另一個函式：`return func(*args, **kwargs)`（第 7 章）。

### 8. 變數作用域（LEGB）與 `UnboundLocalError`【必考】

Python 找一個名字時，依序找四層，找到就停：

| 順序 | 層 | 是什麼 |
|---|---|---|
| L | Local | 目前這個函式裡的變數 |
| E | Enclosing | 外層函式的變數（函式裡再定義函式時） |
| G | Global | 這個檔案（模組）最外層的變數 |
| B | Built-in | 內建的名字：`print`、`len`、`sum`、`list`… |

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        print(x)
    inner()

outer()
print(x)
```

<!-- output -->
```text
enclosing
global
```
<!-- /output -->

**讀**外層的變數沒問題。關鍵規則：**函式裡只要對某個名字賦值（`=`、`+=`、`for x in`…），這個名字在整個函式裡就是區域變數**，這是在執行之前（編譯時）就決定好的。所以 `count += 1` 會先去讀「區域的 `count`」，但它還沒有值：

<!-- verify: error UnboundLocalError -->

```python
count = 0

def inc():
    count += 1

inc()
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    inc()
    ~~~^^
  File "main.py", line 4, in inc
    count += 1
    ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
<!-- /output -->

```text
編譯 inc 時：看到 count += 1 是賦值 → count 是 inc 的區域變數
執行 count += 1：要先讀區域的 count → 還沒有值 → UnboundLocalError
（全域的 count = 0 根本不會被找）
```

三種改法：

| 寫法 | 意思 | 什麼時候用 |
|---|---|---|
| 參數傳進來、`return` 回去 | `count = inc(count)` | **首選**，函式不依賴外面的狀態 |
| `global count` | 宣告這個名字指的是全域變數 | 真的要改全域狀態時（盡量少用） |
| `nonlocal count` | 宣告這個名字指的是外層函式的變數 | 閉包裡要改外層函式的變數 |

```python
count = 0

def inc():
    global count
    count += 1

inc()
inc()
print(count)
```

<!-- output -->
```text
2
```
<!-- /output -->

`nonlocal` 的例子：做一個計數器，每次呼叫加一：

```python
def counter():
    n = 0
    def inc():
        nonlocal n
        n += 1
        return n
    return inc

c = counter()
print(c(), c(), c())
```

<!-- output -->
```text
1 2 3
```
<!-- /output -->

**改物件不算賦值**：對全域的 list 呼叫 `append` 不需要 `global`，因為沒有對名字賦值；但 `items += [1]` 是賦值，會 `UnboundLocalError`（見 A/B 題 2）。

### 9. `lambda`【必考】

`lambda 參數: 運算式` 是**只有一個運算式**的匿名函式，結果自動回傳。最常見的用途是當 `sorted`、`max`、`min` 的 `key`，告訴它「拿什麼來比」：

```python
words = ["banana", "kiwi", "apple"]
print(sorted(words, key=lambda w: len(w)))
print(sorted(words, key=len))

pairs = [("a", 3), ("b", 1), ("c", 2)]
print(sorted(pairs, key=lambda p: p[1]))
print(max(pairs, key=lambda p: p[1]))
```

<!-- output -->
```text
['kiwi', 'apple', 'banana']
['kiwi', 'apple', 'banana']
[('b', 1), ('c', 2), ('a', 3)]
('a', 3)
```
<!-- /output -->

多個條件就回傳 tuple；數字要由大到小可以加負號：

```python
scores = [("amy", 90), ("bob", 85), ("cat", 90)]
print(sorted(scores, key=lambda s: (-s[1], s[0])))
```

<!-- output -->
```text
[('amy', 90), ('cat', 90), ('bob', 85)]
```
<!-- /output -->

`lambda` 裡不能寫賦值、`if` 陳述式、多行邏輯（可以用 `a if 條件 else b` 這種運算式）。邏輯一複雜就改用 `def`，比較好讀也好 debug。

### 10. `for-else`【加分】

`for` 後面的 `else`：**迴圈正常跑完（沒有被 `break`）才執行**。常用在「找東西，找不到才做某件事」：

```python
for n in [1, 3, 5]:
    if n % 2 == 0:
        print("found", n)
        break
else:
    print("no even number")
```

<!-- output -->
```text
no even number
```
<!-- /output -->

把 `else` 想成「沒有 break 的話」。`while` 也有一樣的 `else`。

### 11. 閉包的延遲綁定【加分】

在迴圈裡建立的 `lambda`，記住的是**變數 `i` 本身**，不是當下的值；等到**呼叫時**才去查 `i`，那時迴圈早就跑完，`i` 是最後一個值：

```python
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])

funcs = [lambda i=i: i for i in range(3)]
print([f() for f in funcs])
```

<!-- output -->
```text
[2, 2, 2]
[0, 1, 2]
```
<!-- /output -->

修正方法是用預設參數 `i=i`：預設值在建立函式時就算好（第 6 節），等於把當下的值存起來。

---

## 猜輸出練習

先自己猜，寫下答案再打開。由易到難，每題只測一個觀念。

**題 1.** `range` 的 step

```python
print(list(range(2, 8, 2)))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[2, 4, 6]
```
<!-- /output -->

從 2 開始每次加 2：2、4、6；下一個是 8，不含尾，所以停。

</details>

**題 2.** 倒數的 `range`

```python
for i in range(5, 0, -2):
    print(i)
print(list(range(3, 1)))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
5
3
1
[]
```
<!-- /output -->

5、3、1，下一個是 -1，已經越過 0 了。`range(3, 1)` 的 step 預設 +1，往上加碰不到 1，所以是空的。

</details>

**題 3.** `break` 和 `continue`

```python
for i in range(6):
    if i % 2 == 0:
        continue
    if i > 3:
        break
    print(i)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1
3
```
<!-- /output -->

偶數都被 `continue` 跳過；1、3 印出；到 5 時 `i > 3` 成立，`break`。

</details>

**題 4.** `enumerate` 的 `start`

```python
for i, ch in enumerate("abc", start=1):
    print(i, ch)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1 a
2 b
3 c
```
<!-- /output -->

`start=1` 只改「編號從幾開始」，元素還是從第一個開始走。

</details>

**題 5.** `zip` 長度不同

```python
for a, b in zip("abc", [1, 2]):
    print(a, b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
a 1
b 2
```
<!-- /output -->

`zip` 以最短的為準，`"c"` 沒有對象就被丟掉，不會報錯。

</details>

**題 6.** `print` 不是 `return`

```python
def greet():
    print("hi")

x = greet()
print(x)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
hi
None
```
<!-- /output -->

呼叫 `greet()` 時印出 `hi`；函式沒有 `return`，所以 `x` 是 `None`。

</details>

**題 7.** 有些路徑沒有 `return`

```python
def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"

print(sign(5))
print(sign(0))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
positive
None
```
<!-- /output -->

`n = 0` 時兩個條件都不成立，函式走到最後都沒碰到 `return`，回傳 `None`。

</details>

**題 8.** 在迴圈裡改迴圈變數

```python
for i in range(3):
    i = i * 10
    print(i)
print(i)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0
10
20
20
```
<!-- /output -->

每一圈 `i` 都會被 `range` 的下一個值重新賦值，所以照樣跑 0、1、2 三圈，各印出 ×10 的結果。迴圈結束後 `i` 留著最後一次賦值的 20。

</details>

**題 9.** 區域變數蓋住全域變數

```python
x = 10

def f():
    x = 20
    return x

print(f(), x)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
20 10
```
<!-- /output -->

函式裡的 `x = 20` 建立的是區域變數，全域的 `x` 沒被動到。

</details>

**題 10.** `*args` 和 `**kwargs` 收到什麼

```python
def f(a, *args, **kwargs):
    print(a, args, kwargs)

f(1, 2, 3, x=4)
f(1)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1 (2, 3) {'x': 4}
1 () {}
```
<!-- /output -->

`a` 拿第一個；多出來的位置參數收成 tuple，關鍵字參數收成 dict。沒有多出來的，就是空 tuple `()` 和空 dict `{}`，不是 `None`。

</details>

**題 11.** 預設值什麼時候算

```python
n = 1

def f(x=n):
    return x

n = 2
print(f())
print(f(n))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1
2
```
<!-- /output -->

預設值在 `def` 執行時就算好，那時 `n` 是 1，之後改 `n` 不影響。`f(n)` 是自己傳進去，當下 `n` 是 2。

</details>

**題 12.** 多條件排序

```python
words = ["bb", "a", "ccc", "dd"]
print(sorted(words, key=lambda w: (-len(w), w)))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
['ccc', 'bb', 'dd', 'a']
```
<!-- /output -->

先比 `-len(w)`（越長越前面），長度一樣再比字串本身（字母順序）。`bb` 和 `dd` 一樣長，`bb` 在前。

</details>

**題 13.** 可變預設參數，中間穿插一次自己傳

```python
def add(x, items=[]):
    items.append(x)
    return items

a = add(1)
b = add(2, [])
c = add(3)
print(a, b, c)
print(a is c)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 3] [2] [1, 3]
True
```
<!-- /output -->

`add(1)` 和 `add(3)` 用的都是那個預設 list，所以 `a` 和 `c` 是**同一個物件** `[1, 3]`（印 `a` 時它已經被 `add(3)` 加了 3）。`add(2, [])` 自己傳了新 list，跟預設的無關。

</details>

**題 14.** 先讀、後賦值

<!-- verify: error UnboundLocalError -->

```python
x = 1

def f():
    print(x)
    x = 2

f()
```

<details>
<summary>答案</summary>

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    f()
    ~^^
  File "main.py", line 4, in f
    print(x)
          ^
UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
```
<!-- /output -->

很多人猜「印出 1」。但 `f` 裡有 `x = 2`，所以 `x` 在**整個** `f` 裡都是區域變數，包括賦值之前的那一行 `print(x)`。執行到 `print(x)` 時區域的 `x` 還沒有值 → `UnboundLocalError`。

</details>

**題 15.** `for-else`【加分】

```python
for n in [2, 4, 5, 6]:
    if n % 2 == 1:
        print("odd:", n)
        break
else:
    print("all even")

for n in [2, 4]:
    if n % 2 == 1:
        break
else:
    print("all even")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
odd: 5
all even
```
<!-- /output -->

第一個迴圈遇到 5 就 `break`，`else` 不執行；第二個迴圈正常跑完，`else` 執行。

</details>

**題 16.** 迴圈裡建立的 `lambda`【加分】

```python
funcs = []
for i in range(3):
    funcs.append(lambda x: x + i)
print([f(10) for f in funcs])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[12, 12, 12]
```
<!-- /output -->

三個 `lambda` 都是在**呼叫時**才去查 `i`，那時迴圈已經結束，`i` 是 2，所以全部都是 `10 + 2`。要每個記住自己的 `i`，寫 `lambda x, i=i: x + i`。

</details>

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** `range` 的參數

A

<!-- verify: error TypeError -->

```python
print(list(range(0, 1, 0.5)))
```

B

```python
print(list(range(0, 10, 5)))
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：`range` 只接受整數，`0.5` 不行。B 從 0 開始每次加 5，10 不含。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(list(range(0, 1, 0.5)))
               ~~~~~^^^^^^^^^^^
TypeError: 'float' object cannot be interpreted as an integer
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
[0, 5]
```
<!-- /output -->

</details>

**題 2.** 在函式裡改全域的 list

A

```python
items = []

def add():
    items.append(1)

add()
print(items)
```

B

<!-- verify: error UnboundLocalError -->

```python
items = []

def add():
    items += [1]

add()
print(items)
```

<details>
<summary>答案</summary>

**B 報錯，`UnboundLocalError`**：`items += [1]` 是對名字 `items` 賦值，所以 `items` 變成 `add` 的區域變數，要先讀它時還沒有值。A 只是呼叫方法改物件，沒有賦值，`items` 照 LEGB 找到全域的 list。

A 的輸出：

<!-- output -->
```text
[1]
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    add()
    ~~~^^
  File "main.py", line 4, in add
    items += [1]
    ^^^^^
UnboundLocalError: cannot access local variable 'items' where it is not associated with a value
```
<!-- /output -->

</details>

**題 3.** 預設參數的位置

A

```python
def f(a, b=1):
    return a + b

print(f(5))
```

B

<!-- verify: error SyntaxError -->

```python
def f(a=1, b):
    return a + b

print(f(5))
```

<details>
<summary>答案</summary>

**B 報錯，`SyntaxError`**：沒有預設值的參數不能放在有預設值的後面，不然 `f(5)` 不知道 5 要給誰。這是語法錯誤，程式一行都不會執行。A 的 `b` 用預設值 1。

A 的輸出：

<!-- output -->
```text
6
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
  File "main.py", line 1
    def f(a=1, b):
               ^
SyntaxError: parameter without a default follows parameter with a default
```
<!-- /output -->

</details>

**題 4.** 用內建函式的名字當變數

A

```python
total = 0
for n in [1, 2, 3]:
    total += n
print(total, sum([1, 2, 3]))
```

B

<!-- verify: error TypeError -->

```python
sum = 0
for n in [1, 2, 3]:
    sum += n
print(sum, sum([1, 2, 3]))
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError: 'int' object is not callable`**：`sum = 0` 在全域建了一個叫 `sum` 的變數，照 LEGB 會比內建的 `sum` 先被找到。之後的 `sum(...)` 等於在呼叫整數 `6`。A 用 `total` 當變數名，沒有蓋掉內建函式。

A 的輸出：

<!-- output -->
```text
6 6
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(sum, sum([1, 2, 3]))
               ~~~^^^^^^^^^^^
TypeError: 'int' object is not callable
```
<!-- /output -->

</details>

**題 5.** 用 `*` 展開時的個數

A

```python
def add(a, b):
    return a + b

print(add(*[1, 2]))
```

B

<!-- verify: error TypeError -->

```python
def add(a, b):
    return a + b

print(add(*[1, 2, 3]))
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：`*[1, 2, 3]` 展開成三個位置參數，`add` 只收兩個。A 展開成 `add(1, 2)`。

A 的輸出：

<!-- output -->
```text
3
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(add(*[1, 2, 3]))
          ~~~^^^^^^^^^^^^
TypeError: add() takes 2 positional arguments but 3 were given
```
<!-- /output -->

</details>

**題 6.** 接收多個回傳值

A

```python
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([3, 1, 2])
print(lo, hi)
```

B

<!-- verify: error ValueError -->

```python
def min_max(nums):
    return min(nums), max(nums)

lo, hi, mid = min_max([3, 1, 2])
print(lo, hi, mid)
```

<details>
<summary>答案</summary>

**B 報錯，`ValueError`**：`return min(nums), max(nums)` 回傳的是兩個元素的 tuple，拆成三個變數個數不合。A 剛好拆成兩個。

A 的輸出：

<!-- output -->
```text
1 3
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    lo, hi, mid = min_max([3, 1, 2])
    ^^^^^^^^^^^
ValueError: not enough values to unpack (expected 3, got 2)
```
<!-- /output -->

</details>

**題 7.** 迴圈結束後的迴圈變數

A

<!-- verify: error NameError -->

```python
for i in range(0):
    pass
print(i)
```

B

```python
for i in range(1):
    pass
print(i)
```

<details>
<summary>答案</summary>

**A 報錯，`NameError`**：`range(0)` 是空的，迴圈一圈都沒跑，`i` 從來沒被賦值過。B 跑了一圈，`i` 留著 0。錯誤訊息最後的 `Did you mean: 'id'?` 是 Python 3.10 起的拼字建議，找一個名字相近的內建函式給你參考，跟這題的原因無關。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(i)
          ^
NameError: name 'i' is not defined. Did you mean: 'id'?
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
0
```
<!-- /output -->

</details>

---

## 常見陷阱

### 陷阱 1：以為 `range(1, 5)` 包含 5

❌ 直覺：「`range(1, 5)` 是 1 到 5，加起來是 15。」

```python
print(sum(range(1, 5)))
print(sum(range(1, 5 + 1)))
```

<!-- output -->
```text
10
15
```
<!-- /output -->

**為什麼錯**：`range` 含頭不含尾，`range(1, 5)` 是 1、2、3、4。要包含 n 就寫 `range(1, n + 1)`。

### 陷阱 2：以為函式「印出來」就等於「回傳」

❌ 直覺：「`show` 印出了 3，所以 `show(1, 2) + 1` 是 4。」

<!-- verify: error TypeError -->

```python
def show(a, b):
    print(a + b)

total = show(1, 2) + 1
```

<!-- output -->
```text
3
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    total = show(1, 2) + 1
            ~~~~~~~~~~~^~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```
<!-- /output -->

**為什麼錯**：第一行的 `3` 是函式裡 `print` 印的；但 `print` 只是顯示，函式沒有 `return` 就回傳 `None`，`None + 1` 是 `TypeError`。要拿值去用，函式裡要寫 `return a + b`。錯誤訊息裡看到 `NoneType`，第一個要懷疑的就是「哪個函式忘了 `return`」。

### 陷阱 3：可變預設參數在呼叫之間累積

❌ 直覺：「每次呼叫 `log` 都會拿到一個新的空 list。」

```python
def log(msg, history=[]):
    history.append(msg)
    return history

print(log("start"))
print(log("stop"))
```

<!-- output -->
```text
['start']
['start', 'stop']
```
<!-- /output -->

**為什麼錯**：預設值在 `def` 時只建立一次，每次沒傳 `history` 都是同一個 list。改成 `history=None`，在函式裡 `if history is None: history = []`。

### 陷阱 4：在函式裡直接改全域計數器

❌ 直覺：「全域有 `count = 0`，函式裡 `count += 1` 就會把它加一。」

<!-- verify: error UnboundLocalError -->

```python
count = 0

def visit():
    count += 1
    return count

visit()
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    visit()
    ~~~~~^^
  File "main.py", line 4, in visit
    count += 1
    ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
<!-- /output -->

**為什麼錯**：函式裡對 `count` 賦值，它就變成區域變數，`+=` 要先讀它時還沒有值。最好的改法是不要依賴全域變數，改成傳進來、傳回去：

```python
def visit(count):
    return count + 1

count = 0
count = visit(count)
count = visit(count)
print(count)
```

<!-- output -->
```text
2
```
<!-- /output -->

### 陷阱 5：以為 `zip` 長度不同會報錯

❌ 直覺：「兩個 list 長度不一樣，`zip` 會報錯提醒我。」

```python
questions = ["Q1", "Q2", "Q3"]
answers = ["A1", "A2"]
print(dict(zip(questions, answers)))
```

<!-- output -->
```text
{'Q1': 'A1', 'Q2': 'A2'}
```
<!-- /output -->

**為什麼錯**：`zip` 以最短的為準，多出來的**安靜地丟掉**，資料少了也不知道。資料應該等長時，加上 `strict=True`（Python 3.10+），長度不同就直接報錯：

<!-- verify: error ValueError -->

```python
questions = ["Q1", "Q2", "Q3"]
answers = ["A1", "A2"]
print(dict(zip(questions, answers, strict=True)))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(dict(zip(questions, answers, strict=True)))
          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zip() argument 2 is shorter than argument 1
```
<!-- /output -->

### 陷阱 6：`while` 搭 `continue`，忘了先更新計數器

❌ 直覺：「跳過 3，印出 0 到 4 的其他數字。」

<!-- verify: skip 無窮迴圈 -->

```python
i = 0
while i < 5:
    if i == 3:
        continue
    print(i)
    i += 1
```

**為什麼錯**：`i` 等於 3 時 `continue` 直接回到條件判斷，`i += 1` 永遠跑不到，`i` 一直是 3 → **無窮迴圈**（印出 0、1、2 之後就卡住）。`while` 裡用 `continue` 前要先更新計數器，或乾脆改用 `for i in range(5)`：

```python
for i in range(5):
    if i == 3:
        continue
    print(i)
```

<!-- output -->
```text
0
1
2
4
```
<!-- /output -->

---

## 面試追問鏈

**Q1：`range(a, b, step)` 的邊界怎麼算？**

答：從 `a` 開始，每次加 `step`，碰到 `b` 之前就停，含頭不含尾。只給一個參數時是 `range(0, b)`。

- 追問：`range(5, 0)` 是什麼？→ 空的。step 預設是 +1，從 5 往上加不可能接近 0。倒數要寫 `range(5, 0, -1)`，結果是 5 到 1，一樣不含 0。
- 追問：`range` 回傳的是 list 嗎？→ 不是，是 `range` 物件。它不會真的把每個數字存起來，只記得 start、stop、step，所以省記憶體，`len` 和 `in` 也是直接算出來的。要看內容用 `list(range(...))`。
- 追問：`range` 可以用小數嗎？→ 不行，會 `TypeError`。要小數間隔可以用整數 range 再除，例如 `[i / 10 for i in range(5)]`。

**Q2：`break` 和 `continue` 差在哪？**

答：`break` 直接離開整個迴圈，`continue` 只跳過這一圈剩下的程式、進下一圈。

- 追問：巢狀迴圈裡 `break` 會跳出幾層？→ 只跳出它所在的最內層。要一次跳出多層，可以把迴圈包成函式用 `return`，或用一個旗標變數讓外層也 `break`。
- 追問：`for` 後面接 `else` 是什麼意思？→ 迴圈正常跑完、沒有被 `break` 才會執行 `else`，常用在「找不到」的處理。
- 追問：`while` 裡用 `continue` 要注意什麼？→ 計數器要在 `continue` 之前更新，不然會無窮迴圈。

**Q3：`enumerate` 和 `zip` 各做什麼？**

答：`enumerate` 一邊走一邊給編號，每圈拿到 `(編號, 元素)`；`zip` 把好幾個序列對齊一起走，每圈拿到一個 tuple。

- 追問：`zip` 的兩個 list 長度不同會怎樣？→ 以最短的為準，多的直接丟掉、不報錯。要長度不同就報錯，用 `zip(..., strict=True)`。
- 追問：怎麼把兩個 list 合成 dict？→ `dict(zip(keys, values))`。
- 追問：為什麼不用 `for i in range(len(nums))`？→ 可以跑，但 `enumerate` 同時拿到索引和元素，比較好讀，也不容易寫錯索引。

**Q4：`print` 和 `return` 差在哪？**

答：`print` 只是把東西顯示在螢幕上；`return` 是把值交回給呼叫的人，並且結束函式。沒有 `return` 的函式會回傳 `None`。

- 追問：`print(f())`，而 `f` 裡面只有 `print("hi")`，會印出什麼？→ 兩行：先是函式裡印的 `hi`，再是外面印的 `None`（`f()` 的回傳值）。
- 追問：`return a, b` 回傳的是什麼？→ 一個 tuple `(a, b)`，呼叫端可以用 `x, y = f()` 拆開。
- 追問：看到 `'NoneType' object is not subscriptable` 或 `unsupported operand type(s) for +: 'NoneType' and 'int'`，第一個想到什麼？→ 某個函式忘了 `return`，或是用了 `sort()`、`append()` 這種回傳 `None` 的方法的結果（第 6 章）。

**Q5：為什麼不要用 list 當預設參數？**

答：預設值在 `def` 執行時就建立好、只建立一次，之後每次呼叫沒傳這個參數，用的都是同一個 list，前一次呼叫加進去的東西會留到下一次。

- 追問：正確寫法？→ 預設值寫 `None`，函式裡 `if x is None: x = []`，這樣每次呼叫才會建立新的 list。
- 追問：為什麼 Python 要這樣設計？→ 預設值是 `def` 這行陳述式執行時算出來，存在函式物件的 `__defaults__` 裡，函式只定義一次，預設值也就只有一份。
- 追問：預設值是 `0` 或字串也會有問題嗎？→ 不會。它們不可變，函式裡任何「修改」都是產生新物件，不會改到預設值本身。

**Q6：`*args` 和 `**kwargs` 是什麼？**

答：定義函式時，`*args` 把多出來的位置參數收集成 tuple，`**kwargs` 把多出來的關鍵字參數收集成 dict。呼叫函式時，`*` 和 `**` 則是反過來把 list 和 dict 展開成參數。

- 追問：`args` 和 `kwargs` 是什麼型別？→ `args` 是 tuple，`kwargs` 是 dict；沒有多出來的參數時分別是 `()` 和 `{}`。
- 追問：參數的排列順序規則？→ 一般參數、有預設值的參數、`*args`、keyword-only 參數、`**kwargs`。`*args` 後面的參數只能用關鍵字傳。
- 追問：實際上什麼時候會用到？→ 寫 decorator 或 wrapper 時，要把任何參數原封不動轉傳給被包的函式：`func(*args, **kwargs)`。

**Q7：Python 怎麼決定一個名字是哪裡的變數？什麼是 `UnboundLocalError`？**

答：照 LEGB 的順序找：Local、Enclosing、Global、Built-in。函式裡只要對某個名字賦值，它在整個函式裡都是區域變數；如果在賦值之前就去讀它，就是 `UnboundLocalError`。

- 追問：為什麼 `print(x)` 寫在 `x = 2` 的前面也會報錯？→ 一個名字是不是區域變數，是在函式編譯時看整個函式本體決定的，跟哪一行先執行無關。
- 追問：`global` 和 `nonlocal` 差在哪？→ `global` 指向模組最外層的變數；`nonlocal` 指向外層函式的變數，用在閉包裡。
- 追問：為什麼在函式裡 `items.append(1)` 不用 `global`？→ 那是改物件，不是對名字賦值，所以 `items` 不會變成區域變數，照 LEGB 讀到全域的 list。但 `items += [1]` 是賦值，就會報錯。

**Q8：`lambda` 是什麼？什麼時候用？**

答：只有一個運算式的匿名函式，運算式的結果自動回傳。最常用在 `sorted`、`max`、`min` 的 `key` 參數。

- 追問：`lambda` 有什麼限制？→ 只能有一個運算式，不能寫賦值、`for`、多行邏輯。複雜一點就用 `def`，有名字也比較好 debug。
- 追問：要依分數高到低、同分再依名字排序怎麼寫？→ `sorted(data, key=lambda x: (-x[1], x[0]))`，回傳 tuple 就會依序比較。
- 追問：在迴圈裡建立 `lambda`，為什麼全部拿到最後一個值？→ 閉包記住的是變數，不是當下的值，呼叫時才去查，那時迴圈已經結束。用預設參數 `lambda i=i: ...` 把當下的值存起來。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：for 和 while 什麼時候用哪一個？

for 是走過一個可迭代物件裡的每個東西，while 是條件成立就一直重複。差在 for 適合知道要走過哪些東西，while 適合只知道什麼時候停的情況。例如走過一個 list 用 for，一直重試直到成功用 while。

面試官：range 的邊界怎麼算？

range 的規則是含頭不含尾，從起點開始每次加 step，碰到終點之前就停。所以 range 一到五只有一二三四，要包含 n 要寫 n 加一。倒數要給負的 step，而且 range 五到零沒給 step 會是空的。

面試官：break 和 continue 差在哪？

break 是直接離開整個迴圈，continue 是跳過這一圈剩下的部分、進到下一圈。要注意巢狀迴圈裡的 break 只會跳出最內層。另外在 while 裡用 continue，計數器要先更新，不然會變成無窮迴圈。

面試官：enumerate 和 zip 怎麼用？要注意什麼？

enumerate 讓我一邊走一邊拿到編號，可以用 start 指定從幾開始；zip 把好幾個序列對齊一起走。要注意 zip 以最短的為準，多出來的會安靜地被丟掉。所以資料應該等長的時候，我會加 strict 等於 True 讓它直接報錯。

面試官：print 和 return 差在哪？

print 只是把東西顯示在螢幕上，return 才是把值交回給呼叫的人並結束函式。沒有寫 return 的函式會回傳 None。所以 print 一個只會 print 的函式，會印出兩行，第二行是 None。

面試官：為什麼預設參數不能用空 list？

預設參數的值在 def 執行時就建立好，而且只建立一次。所以如果預設值是 list，每次沒傳這個參數的呼叫都會共用同一個 list，資料會一直累積。正確寫法是預設值給 None，在函式裡面才建立新的 list。

面試官：星號 args 和兩個星號 kwargs 是什麼？

星號 args 會把多出來的位置參數收集成 tuple，兩個星號 kwargs 會把多出來的關鍵字參數收集成 dict。呼叫函式時反過來，星號是把 list 或 dict 展開成參數。最常見的用途是寫 decorator 時，把參數原封不動轉傳給原本的函式。

面試官：Python 怎麼找變數？為什麼會出現 UnboundLocalError？

Python 找變數照 LEGB 的順序，區域、外層函式、全域、內建。函式裡只要對某個名字賦值，它在整個函式都是區域變數，賦值前去讀就會 UnboundLocalError。例如在函式裡對全域的 count 加等於一就會報錯，最好改成傳進來再 return。

面試官：lambda 是什麼？通常用在哪裡？

lambda 是只有一個運算式的匿名函式，結果會自動回傳。它最常拿來當 sorted、max、min 的 key，告訴它要比什麼。例如依分數由高到低排序，key 就寫 lambda 取負的分數；邏輯一複雜我就改用 def。

面試官：for 迴圈後面的 else 什麼時候會執行？

for 後面的 else 是在迴圈正常跑完、沒有被 break 的時候才執行。所以它很適合用在找東西，找不到才做某件事。例如在 list 裡找偶數，找到就 break，else 裡寫沒找到的處理。

面試官：迴圈裡建立的 lambda，為什麼呼叫時都拿到最後一個值？

閉包的延遲綁定是指，迴圈裡建立的 lambda 記住的是變數本身，等到呼叫時才去查值。所以迴圈結束後再呼叫，每個 lambda 都拿到最後一個值。修正方法是用預設參數 i 等於 i，在建立時就把當下的值存起來。

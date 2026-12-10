# 第 1 章 變數與物件模型【必考】

> **一句話重點**：Python 的變數是**貼在物件上的名字**，`=` 只是把名字貼到某個物件上，**不會複製**；所以兩個名字指到同一個可變物件時，從其中一個名字去改，另一個名字也看得到。

這章是後面所有「猜輸出」題的根。看到一段程式，先問自己兩件事：

1. 這一行是在**改物件**，還是在**把名字貼到另一個物件**？
2. 這個物件是**可變**的，還是**不可變**的？

| 考點 | 優先級 |
|---|---|
| 變數是名字，賦值不是複製 | 【必考】 |
| 可變與不可變型別 | 【必考】 |
| `==` 與 `is` | 【必考】 |
| 淺複製：`copy()`、`[:]`、`list()` | 【必考】 |
| 深複製：`deepcopy` | 【必考】 |
| 函式參數傳遞：在函式裡修改 vs 重新賦值 | 【必考】 |
| `a += [x]` vs `a = a + [x]` | 【必考】 |
| `[[0] * 3] * 3` 的陷阱 | 【必考】 |
| 小整數快取與 `is` | 【加分】 |

本章的圖都用同一套畫法：

```text
名字 ──► 物件          箭頭 = 這個名字現在指向哪個物件
Ⓐ、Ⓑ、Ⓧ              圈起來的字母 = 一個具體的物件，同一個字母就是同一個物件
```

---

## 觀念說明與最小範例

### 1. 變數是名字，賦值不是複製【必考】

白話：物件住在記憶體裡，變數只是貼在物件上的**便利貼**。`b = a` 的意思是「把 `b` 這張便利貼，貼到 `a` 現在貼著的那個物件上」，物件還是只有一個。

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(b)
print(a is b)
```

<!-- output -->
```text
[1, 2, 3, 4]
[1, 2, 3, 4]
True
```
<!-- /output -->

```text
a ──┐
    ├──► Ⓐ [1, 2, 3, 4]
b ──┘
```

`b.append(4)` 改的是 Ⓐ 這個物件，`a` 也貼在 Ⓐ 上，所以 `a` 看到的也變了。

如果是 `b = 新東西`，就只是把 `b` 這張便利貼撕下來，貼到新物件上，`a` 不受影響：

```python
a = [1, 2, 3]
b = a
b = [9, 9]
print(a)
print(b)
```

<!-- output -->
```text
[1, 2, 3]
[9, 9]
```
<!-- /output -->

```text
b = a 之後：                 b = [9, 9] 之後：

a ──┐                        a ──► Ⓐ [1, 2, 3]
    ├──► Ⓐ [1, 2, 3]
b ──┘                        b ──► Ⓑ [9, 9]
```

**判斷規則**：看寫法就知道是哪一種。

| 寫法 | 在做什麼 | 其他指向同一物件的名字會受影響嗎 |
|---|---|---|
| `b.append(4)`、`b[0] = 9`、`b.sort()`、`del b[0]` | **改物件**（mutation） | 會 |
| `b = [9, 9]`、`b = b + [4]`、`b = sorted(b)` | **名字改貼到別的物件**（rebinding） | 不會 |

口訣：**`名字 = ...` 是換貼；`名字.方法()`、`名字[i] = ...` 是改物件。**

`id(x)` 回傳物件的身分編號，兩個名字的 `id` 相同就是同一個物件，`a is b` 就是在比 `id(a) == id(b)`：

```python
a = [1, 2]
b = a
c = [1, 2]
print(id(a) == id(b))
print(id(a) == id(c))
```

<!-- output -->
```text
True
False
```
<!-- /output -->

`del` 刪掉的是**名字**，不是物件。只要還有別的名字貼著，物件就還在：

```python
a = [1, 2]
b = a
del a
print(b)
```

<!-- output -->
```text
[1, 2]
```
<!-- /output -->

### 2. 可變與不可變型別【必考】

| | 型別 | 「修改」時實際發生什麼 |
|---|---|---|
| **不可變**（immutable） | `int`、`float`、`bool`、`str`、`tuple`、`frozenset`、`None` | 物件本身改不了，只能**產生新物件**，再把名字貼過去 |
| **可變**（mutable） | `list`、`dict`、`set`、自己寫的 class 的物件 | 可以**原地修改**，物件還是同一個 |

不可變型別的 `+=` 一定會產生新物件，所以另一個名字不受影響：

```python
x = 10
y = x
x += 1
print(x, y)

s = "hi"
t = s
s += "!"
print(s, t)
```

<!-- output -->
```text
11 10
hi! hi
```
<!-- /output -->

```text
x += 1 之前：                x += 1 之後：

x ──┐                        x ──► Ⓑ 11      ← 新物件
    ├──► Ⓐ 10
y ──┘                        y ──► Ⓐ 10
```

用 `id` 驗證：`int` 的 `+=` 換了物件，`list` 的 `+=` 還是同一個物件：

```python
n = 10
before = id(n)
n += 1
print(id(n) == before)

nums = [1]
before = id(nums)
nums += [2]
print(id(nums) == before)
```

<!-- output -->
```text
False
True
```
<!-- /output -->

不可變也代表「不能用索引改內容」：

<!-- verify: error TypeError -->

```python
s = "hello"
s[0] = "H"
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    s[0] = "H"
    ~^^^
TypeError: 'str' object does not support item assignment
```
<!-- /output -->

`tuple` 的「不可變」是指**裝的是哪幾個物件**不能換，但如果裡面裝的是 list，那個 list 自己還是可以改（第 3 章細講）：

```python
t = ([1, 2], 3)
t[0].append(99)
print(t)
```

<!-- output -->
```text
([1, 2, 99], 3)
```
<!-- /output -->

```text
t ──► ( Ⓧ, 3 )        tuple 裡的兩個位置永遠指向 Ⓧ 和 3
Ⓧ = [1, 2, 99]         但 Ⓧ 是 list，可以原地改
```

### 3. `==` 與 `is`【必考】

| | 比什麼 | 白話 |
|---|---|---|
| `a == b` | **值**相不相等（呼叫 `__eq__`） | 長得一樣嗎？ |
| `a is b` | 是不是**同一個物件**（`id` 相同） | 是同一個東西嗎？ |

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b)
print(a is b)
print(a is c)
```

<!-- output -->
```text
True
False
True
```
<!-- /output -->

```text
a ──┐
    ├──► Ⓐ [1, 2]
c ──┘
b ──────► Ⓑ [1, 2]      值一樣（a == b），但不是同一個物件（a is not b）
```

**什麼時候用 `is`**：幾乎只有和 `None` 比較時，`if x is None:`。`None` 全程式只有一個，用 `is` 最快也最準。比較數字、字串、list 一律用 `==`。

### 4. 小整數快取與 `is`【加分】

CPython 預先建好 -5 到 256 的整數物件重複使用，所以這個範圍的整數用 `is` 比較常常是 `True`；範圍外就不一定。這是**實作細節**，不能依賴：

```python
a = 256
b = int("256")
print(a is b)

x = int("257")
y = int("257")
print(x is y)
print(x == y)
```

<!-- output -->
```text
True
False
True
```
<!-- /output -->

同一個檔案裡直接寫兩次 `257` 的字面值，編譯器可能讓它們共用同一個物件而得到 `True`，在互動模式（REPL）分兩行輸入又可能是 `False`。結論只有一個：**比較值用 `==`**。Python 3.8 起，拿 `is` 去比字面值還會直接給你警告：

```python
x = 1000
print(x is 1000)
```

<!-- output -->
```text
main.py:2: SyntaxWarning: "is" with 'int' literal. Did you mean "=="?
  print(x is 1000)
True
```
<!-- /output -->

### 5. 淺複製：`copy()`、`[:]`、`list()`【必考】

這三種寫法都做「淺複製」（shallow copy）：**外層容器是新的，但裡面的元素還是原本那幾個物件**。

```python
a = [1, 2, 3]
b = a.copy()
c = a[:]
d = list(a)
b.append(4)
print(a)
print(a is b, a is c, a is d)
print(a == c)
```

<!-- output -->
```text
[1, 2, 3]
False False False
True
```
<!-- /output -->

元素是不可變的（數字、字串）時，淺複製就夠了。元素是 list 這類可變物件時，問題就來了：

```python
a = [[1, 2], [3, 4]]
b = a.copy()
b.append([5])
b[0].append(99)
print(a)
print(b)
print(a[0] is b[0])
```

<!-- output -->
```text
[[1, 2, 99], [3, 4]]
[[1, 2, 99], [3, 4], [5]]
True
```
<!-- /output -->

```text
a ──► ① [ Ⓧ, Ⓨ ]
b ──► ② [ Ⓧ, Ⓨ, Ⓩ ]       ② 是 copy() 新做的外層

Ⓧ = [1, 2, 99]   ← a[0] 和 b[0] 是同一個物件，b[0].append(99) 兩邊都看到
Ⓨ = [3, 4]       ← a[1] 和 b[1] 是同一個物件
Ⓩ = [5]          ← 只在 ② 裡，b.append([5]) 只改 ②
```

| 操作 | 改到哪個物件 | `a` 看得到嗎 |
|---|---|---|
| `b.append([5])` | 外層 ② | 看不到（外層是新的） |
| `b[0].append(99)` | 內層 Ⓧ | **看得到**（內層是共用的） |
| `b[1] = [0]` | 外層 ② 的第 1 格改指新物件 | 看不到 |

`dict.copy()`、`set.copy()`、`copy.copy(x)` 也都是淺複製。

### 6. 深複製：`deepcopy`【必考】

`copy.deepcopy` 會一路往下，把所有可變的內層物件都複製一份，兩邊完全獨立：

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0].append(99)
print(a)
print(b)
print(a[0] is b[0])
```

<!-- output -->
```text
[[1, 2], [3, 4]]
[[1, 2, 99], [3, 4]]
False
```
<!-- /output -->

```text
a ──► ① [ Ⓧ, Ⓨ ]        Ⓧ = [1, 2]        Ⓨ = [3, 4]
b ──► ② [ Ⓧ', Ⓨ' ]      Ⓧ' = [1, 2, 99]   Ⓨ' = [3, 4]     ← 全部是新物件
```

三種「複製」放在一起比：

| 寫法 | 外層是新物件？ | 內層是新物件？ | `b.append(...)` 影響 `a`？ | `b[0].append(...)` 影響 `a`？ |
|---|:---:|:---:|:---:|:---:|
| `b = a` | ❌ | ❌ | ✅ 會 | ✅ 會 |
| `b = a.copy()` / `a[:]` / `list(a)` | ✅ | ❌ | ❌ 不會 | ✅ 會 |
| `b = copy.deepcopy(a)` | ✅ | ✅ | ❌ 不會 | ❌ 不會 |

`deepcopy` 比較慢、比較耗記憶體（要走遍整個結構），所以只在「有巢狀的可變物件，而且兩邊要各改各的」時才用。

### 7. 函式參數傳遞：修改 vs 重新賦值【必考】

Python 傳參數時，是把**呼叫端的物件**交給函式裡的**參數名字**，等於多貼一張便利貼（官方說法是 call by object reference / call by sharing）。所以：

- 函式裡**改物件**（`append`、`lst[0] = ...`）→ 呼叫端看得到。
- 函式裡**把參數名字貼到新物件**（`lst = [...]`）→ 只影響函式裡的名字，呼叫端看不到。

```python
def add_item(lst):
    lst.append(4)

def replace(lst):
    lst = [9, 9]

nums = [1, 2, 3]
add_item(nums)
print(nums)
replace(nums)
print(nums)
```

<!-- output -->
```text
[1, 2, 3, 4]
[1, 2, 3, 4]
```
<!-- /output -->

```text
add_item 執行時：                    replace 執行 lst = [9, 9] 之後：

nums ──┐                             nums ──► Ⓐ [1, 2, 3, 4]
       ├──► Ⓐ [1, 2, 3, 4]
lst  ──┘   （append 改的是 Ⓐ）      lst  ──► Ⓑ [9, 9]    ← 函式結束就消失
```

傳不可變物件進去，函式裡怎麼「改」都只是換貼，外面一定不變。想讓外面拿到新值，就要 `return` 再接回來：

```python
def inc(n):
    n += 1
    return n

x = 5
inc(x)
print(x)
x = inc(x)
print(x)
```

<!-- output -->
```text
5
6
```
<!-- /output -->

真的想在函式裡「整個換掉」呼叫端 list 的內容，可以用切片賦值 `lst[:] = ...`，它是改物件，不是換貼：

```python
def reset(lst):
    lst[:] = [0]

nums = [1, 2, 3]
reset(nums)
print(nums)
```

<!-- output -->
```text
[0]
```
<!-- /output -->

### 8. `a += [x]` vs `a = a + [x]`【必考】

對 list 來說，這兩個寫法**結果的值一樣，但一個改物件、一個換貼**：

| 寫法 | 實際呼叫 | 在做什麼 | 其他指向原物件的名字 |
|---|---|---|---|
| `a += [x]` | `a.__iadd__([x])`，等於 `a.extend([x])` | **原地修改**，`a` 還是原本那個物件 | 看得到變化 |
| `a = a + [x]` | `a.__add__([x])` | 先做出**新 list**，再把 `a` 貼過去 | 看不到 |

```python
a = [1, 2]
b = a
a += [3]
print(a, b)

a = [1, 2]
b = a
a = a + [3]
print(a, b)
```

<!-- output -->
```text
[1, 2, 3] [1, 2, 3]
[1, 2, 3] [1, 2]
```
<!-- /output -->

```text
a += [3]：                        a = a + [3]：

a ──┐                             a ──► Ⓑ [1, 2, 3]   ← 新物件
    ├──► Ⓐ [1, 2, 3]
b ──┘                             b ──► Ⓐ [1, 2]
```

兩個延伸重點：

- **不可變型別**（`int`、`str`、`tuple`）沒有原地修改這回事，`+=` 和 `= ... +` 效果一樣，都是產生新物件。
- list 的 `+=` 和 `extend` 一樣**接受任何可迭代物件**，`a + ...` 卻要求兩邊都是 list。所以 `a += "hi"` 會把 `'h'`、`'i'` 拆開加進去，`a = a + "hi"` 會報 `TypeError`（見下面的 A/B 題）。

### 9. `[[0] * 3] * 3` 的陷阱【必考】

`*` 複製的是**參照**（便利貼），不是物件本身。外層的 `* 3` 把**同一個內層 list** 放了三次：

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)
print(grid[0] is grid[1])
```

<!-- output -->
```text
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
True
```
<!-- /output -->

```text
grid ──► [ Ⓡ, Ⓡ, Ⓡ ]
Ⓡ = [1, 0, 0]        ← 三個位置貼的都是同一個 list，改一個等於改全部
```

正確寫法：用 list comprehension，每一圈都**重新建立**一個內層 list：

```python
grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
print(grid)
print(grid[0] is grid[1])
```

<!-- output -->
```text
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
False
```
<!-- /output -->

```text
grid ──► [ Ⓡ1, Ⓡ2, Ⓡ3 ]
Ⓡ1 = [1, 0, 0]   Ⓡ2 = [0, 0, 0]   Ⓡ3 = [0, 0, 0]     ← 三個不同的物件
```

**那 `[0] * 3` 為什麼沒問題？** 它也是三格指向同一個 `0`，但 `0` 是不可變的。`row[0] = 1` 是把第 0 格**改貼**到 `1`，不是去改 `0` 這個物件，其他格不受影響。問題只出在「重複的是**可變**物件」。

同一個陷阱的其他樣子：

```python
rows = [[]] * 3
rows[0].append("x")
print(rows)

d = dict.fromkeys(["a", "b"], [])
d["a"].append(1)
print(d)
```

<!-- output -->
```text
[['x'], ['x'], ['x']]
{'a': [1], 'b': [1]}
```
<!-- /output -->

`dict.fromkeys(keys, [])` 讓每個 key 都指向同一個 list。要各自獨立，寫 `{k: [] for k in keys}`。

---

## 猜輸出練習

先自己猜，寫下答案再打開。由易到難，每題只測一個觀念。

**題 1.** 賦值不是複製

```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2, 3]
```
<!-- /output -->

`b = a` 讓兩個名字貼在同一個 list 上，`append` 改的是那個 list。

</details>

**題 2.** 換貼不影響別人

```python
a = [1, 2]
b = a
b = [3]
print(a, b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2] [3]
```
<!-- /output -->

`b = [3]` 是把 `b` 撕下來貼到新物件上，原本的 list 沒被改。

</details>

**題 3.** 不可變型別的 `+=`

```python
x = 5
y = x
x += 1
print(x, y)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
6 5
```
<!-- /output -->

`int` 不可變，`x += 1` 產生新物件 `6` 再把 `x` 貼過去，`y` 還貼在 `5` 上。

</details>

**題 4.** `==` 與 `is`

```python
a = [1, 2]
b = [1, 2]
print(a == b, a is b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
True False
```
<!-- /output -->

兩個 list 字面值各建立一個物件：值相同，但不是同一個。

</details>

**題 5.** 切片是複製

```python
a = [1, 2, 3]
b = a[:]
b[0] = 9
print(a)
print(b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2, 3]
[9, 2, 3]
```
<!-- /output -->

`a[:]` 做出新的外層 list，`b[0] = 9` 改的是新 list 的第 0 格。

</details>

**題 6.** 淺複製遇到巢狀

```python
a = [1, [2, 3]]
b = a.copy()
b[0] = 100
b[1].append(4)
print(a)
print(b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, [2, 3, 4]]
[100, [2, 3, 4]]
```
<!-- /output -->

`b[0] = 100` 改的是新外層的格子，`a` 不受影響；`b[1]` 和 `a[1]` 是同一個內層 list，`append` 兩邊都看得到。

</details>

**題 7.** 函式裡先改物件、再換貼

```python
def f(lst):
    lst.append(1)
    lst = [0]
    lst.append(2)

nums = []
f(nums)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1]
```
<!-- /output -->

第一個 `append` 改的是 `nums` 那個物件；`lst = [0]` 之後 `lst` 貼到新 list，後面的 `append(2)` 跟 `nums` 無關。

</details>

**題 8.** `+=` 和 `= +` 接連使用

```python
a = [1]
b = a
a += [2]
a = a + [3]
print(a)
print(b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2, 3]
[1, 2]
```
<!-- /output -->

`a += [2]` 原地修改，`b` 看得到；`a = a + [3]` 做出新 list，從這行開始 `a` 和 `b` 分開了。

</details>

**題 9.** 二維 list 的乘法

```python
grid = [[0] * 2] * 2
grid[1][0] = 5
print(grid)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[[5, 0], [5, 0]]
```
<!-- /output -->

外層的 `* 2` 讓兩列都是同一個 list，改第 1 列等於改第 0 列。

</details>

**題 10.** 淺複製 vs 深複製的 dict

```python
import copy

d = {"tags": ["a"]}
d2 = d.copy()
d3 = copy.deepcopy(d)
d["tags"].append("b")
print(d2["tags"])
print(d3["tags"])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
['a', 'b']
['a']
```
<!-- /output -->

`dict.copy()` 是淺複製，`d2["tags"]` 和 `d["tags"]` 是同一個 list；`deepcopy` 連 list 也複製了一份。

</details>

**題 11.** 不可變和可變的參數一起傳

```python
def f(n, lst):
    n += 1
    lst += [n]

x = 0
nums = []
f(x, nums)
f(x, nums)
print(x, nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0 [1, 1]
```
<!-- /output -->

`n += 1` 只讓函式裡的 `n` 換貼，外面的 `x` 一直是 0，所以兩次都是 `n = 1`。`lst += [n]` 是 list 的原地修改，外面的 `nums` 看得到，兩次各加一個 1。

</details>

**題 12.** 切片賦值 vs 重新賦值

```python
a = [1, 2, 3]
b = a
a[:] = [0]
print(b)
a = [7]
print(b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[0]
[0]
```
<!-- /output -->

`a[:] = [0]` 是把同一個物件的內容整個換掉，`b` 看得到；`a = [7]` 是 `a` 換貼，`b` 還在原物件上。

</details>

**題 13.** tuple 裡的 list 碰上 `+=`（經典難題）

```python
t = ([1], 2)
try:
    t[0] += [3]
except TypeError as e:
    print("TypeError:", e)
print(t)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
TypeError: 'tuple' object does not support item assignment
([1, 3], 2)
```
<!-- /output -->

**報錯了，但 list 還是被改了。** `t[0] += [3]` 拆成兩步：

1. `t[0].__iadd__([3])`：list 原地加上 3 → **成功**，list 變成 `[1, 3]`。
2. `t[0] = 結果`：把結果放回 tuple 的第 0 格 → tuple 不可變，**失敗**。

第 1 步已經改了物件，第 2 步才報錯。改用 `t[0].append(3)` 或 `t[0].extend([3])` 就不會報錯，因為沒有第 2 步。

</details>

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** tuple 能不能改

A

<!-- verify: error TypeError -->

```python
t = (1, 2)
t[0] = 9
print(t)
```

B

```python
t = (1, 2)
t = (9, 2)
print(t)
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：tuple 不可變，不能改其中一格。B 是讓 `t` 換貼到新的 tuple，完全合法。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    t[0] = 9
    ~^^^
TypeError: 'tuple' object does not support item assignment
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
(9, 2)
```
<!-- /output -->

</details>

**題 2.** `+=` 和 `+` 接受的型別不一樣

A

```python
a = [1]
a += "hi"
print(a)
```

B

<!-- verify: error TypeError -->

```python
a = [1]
a = a + "hi"
print(a)
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：`list + str` 不能相加。A 的 `+=` 等於 `extend`，接受任何可迭代物件，字串會被拆成一個一個字元。

A 的輸出：

<!-- output -->
```text
[1, 'h', 'i']
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    a = a + "hi"
        ~~^~~~~~
TypeError: can only concatenate list (not "str") to list
```
<!-- /output -->

</details>

**題 3.** 什麼能當 dict 的 key

A

```python
d = {(1, 2): "ok"}
print(d)
```

B

<!-- verify: error TypeError -->

```python
d = {[1, 2]: "ok"}
print(d)
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError: unhashable type: 'list'`**：dict 的 key 要能算 hash，可變的 list 不行；不可變的 tuple 可以。

A 的輸出：

<!-- output -->
```text
{(1, 2): 'ok'}
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    d = {[1, 2]: "ok"}
        ^^^^^^^^^^^^^^
TypeError: unhashable type: 'list'
```
<!-- /output -->

</details>

**題 4.** 字串的「修改」

A

<!-- verify: error TypeError -->

```python
s = "hello"
s[0] = "H"
print(s)
```

B

```python
s = "hello"
s = "H" + s[1:]
print(s)
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：字串不可變，不能改某一個字元。B 是用切片和 `+` 做出新字串，再讓 `s` 換貼。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    s[0] = "H"
    ~^^^
TypeError: 'str' object does not support item assignment
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Hello
```
<!-- /output -->

</details>

**題 5.** `del` 刪的是名字

A

```python
a = [1, 2]
b = a
del a
print(b)
```

B

<!-- verify: error NameError -->

```python
a = [1, 2]
b = a
del a
print(a)
```

<details>
<summary>答案</summary>

**B 報錯，`NameError`**：`del a` 把 `a` 這個名字刪掉了。但物件還在，因為 `b` 還貼著它，所以 A 正常印出。

A 的輸出：

<!-- output -->
```text
[1, 2]
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(a)
          ^
NameError: name 'a' is not defined
```
<!-- /output -->

</details>

**題 6.** 誰有 `copy()` 方法

A

<!-- verify: error AttributeError -->

```python
t = (1, 2)
u = t.copy()
print(u)
```

B

```python
t = (1, 2)
u = list(t)
print(u)
```

<details>
<summary>答案</summary>

**A 報錯，`AttributeError`**：tuple 沒有 `copy()` 方法。它不可變，複製一份沒有意義，直接 `u = t` 共用就好。B 用 `list(t)` 做出一個新的 list。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    u = t.copy()
        ^^^^^^
AttributeError: 'tuple' object has no attribute 'copy'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
[1, 2]
```
<!-- /output -->

</details>

---

## 常見陷阱

### 陷阱 1：以為 `b = a` 是複製一份

❌ 直覺：「`b = a` 之後改 `b`，`a` 不會變。」

```python
scores = [90, 80]
backup = scores
scores.append(70)
print(backup)
```

<!-- output -->
```text
[90, 80, 70]
```
<!-- /output -->

**為什麼錯**：`=` 從來不複製，`backup` 和 `scores` 是同一個 list。要備份就寫 `backup = scores.copy()`。

### 陷阱 2：以為 `copy()` 會複製到底

❌ 直覺：「用了 `copy()`，兩邊就完全獨立了。」

```python
config = {"models": ["gpt", "claude"]}
test = config.copy()
test["models"].append("llama")
print(config)
```

<!-- output -->
```text
{'models': ['gpt', 'claude', 'llama']}
```
<!-- /output -->

**為什麼錯**：`copy()` 只複製最外層，`test["models"]` 和 `config["models"]` 是同一個 list。巢狀結構要各改各的，用 `copy.deepcopy(config)`。

### 陷阱 3：以為在函式裡重新賦值會改到外面

❌ 直覺：「函式裡 `lst = []` 會把外面的 list 清空。」

```python
def clear(lst):
    lst = []

nums = [1, 2, 3]
clear(nums)
print(nums)
```

<!-- output -->
```text
[1, 2, 3]
```
<!-- /output -->

**為什麼錯**：`lst = []` 只是讓函式裡的 `lst` 換貼到新 list，外面的 `nums` 還在原本的物件上。要清空呼叫端的 list，寫 `lst.clear()` 或 `lst[:] = []`（改物件）。

### 陷阱 4：用 `[[0] * n] * m` 建二維 list

❌ 直覺：「`grid[0][0] = 1` 只改第一列。」

```python
grid = [[0] * 2] * 3
grid[0][0] = 1
print(grid)
```

<!-- output -->
```text
[[1, 0], [1, 0], [1, 0]]
```
<!-- /output -->

**為什麼錯**：外層的 `* 3` 複製的是參照，三列是同一個 list。用 `[[0] * 2 for _ in range(3)]`。

### 陷阱 5：用 `is` 比較數字或字串

❌ 直覺：「`is` 和 `==` 差不多，數字用 `is` 比也可以。」

```python
a = int("1000")
b = int("1000")
print(a == b)
print(a is b)
```

<!-- output -->
```text
True
False
```
<!-- /output -->

**為什麼錯**：`is` 比的是「同一個物件」。值相同的兩個整數不一定是同一個物件，結果取決於快取這種實作細節。比值一律用 `==`，`is` 只留給 `None`。

### 陷阱 6：以為 `a += [x]` 和 `a = a + [x]` 完全一樣

❌ 直覺：「兩個都是把 x 加到 a 後面，所以 `b` 的結果一樣。」

```python
a = [1]
b = a
a = a + [2]
print(b)

a = [1]
b = a
a += [2]
print(b)
```

<!-- output -->
```text
[1]
[1, 2]
```
<!-- /output -->

**為什麼錯**：對 list 來說，`+=` 原地修改（同一個物件），`a + [x]` 產生新物件再換貼。有別的名字也指著原物件時，結果就不同。

---

## 面試追問鏈

**Q1：Python 的變數是什麼？`b = a` 的時候發生了什麼事？**

答：變數是指向物件的名字，`b = a` 讓 `b` 指向 `a` 現在指向的那個物件，不會複製任何東西。

- 追問：那 `b = a` 之後改 `b`，`a` 會變嗎？→ 看「改」是哪一種。`b.append()`、`b[0] = ...` 是改物件，`a` 看得到；`b = 新東西` 是換貼，`a` 不受影響。
- 追問：怎麼確認兩個變數是不是同一個物件？→ `a is b`，或比 `id(a) == id(b)`。
- 追問：`del a` 之後物件會被刪掉嗎？→ 不一定。`del` 刪的是名字；物件要等到沒有任何名字或容器指向它（參照計數歸零）才會被回收。

**Q2：哪些型別是可變的、哪些是不可變的？差在哪？**

答：不可變的有 `int`、`float`、`bool`、`str`、`tuple`、`frozenset`、`None`；可變的有 `list`、`dict`、`set` 和一般自訂類別的物件。不可變物件建立後內容不能改，任何「修改」都是產生新物件。

- 追問：tuple 裡面放 list，這個 tuple 還算不可變嗎？→ tuple 本身不可變（每一格指向哪個物件不能換），但裡面的 list 可以原地修改。這種 tuple 也因此不能當 dict 的 key（算不出 hash）。
- 追問：為什麼 dict 的 key 必須是不可變的？→ dict 用 key 的 hash 決定存放位置。key 如果之後被改了，hash 跟著變，就再也找不到原本那筆資料。
- 追問：不可變有什麼好處？→ 可以安全地共用、可以當 dict key 和 set 元素、多執行緒下不用擔心被別人改。

**Q3：`==` 和 `is` 差在哪？**

答：`==` 比值是否相等，`is` 比是不是同一個物件。

- 追問：什麼時候該用 `is`？→ 和 `None` 比較：`if x is None`。其他比值的情況都用 `==`。
- 追問：為什麼 `a = 256; b = 256; a is b` 是 `True`，換成很大的數字就不一定？→ CPython 快取了 -5 到 256 的小整數，這是實作細節，不能拿來寫邏輯。
- 追問：`a == b` 為 `True` 時，`a is b` 一定是 `True` 嗎？反過來呢？→ 前者不一定（兩個值相同的 list）。反過來通常是，但 `float('nan')` 是例外：`x = float('nan')` 時 `x is x` 為 `True`，`x == x` 卻是 `False`。

**Q4：淺複製和深複製差在哪？**

答：淺複製只做出新的外層容器，裡面的元素還是原本的物件；深複製會遞迴地把所有可變的內層物件都複製一份。

- 追問：有哪些寫法是淺複製？→ `a.copy()`、`a[:]`、`list(a)`、`copy.copy(a)`；dict 的 `d.copy()`、`dict(d)`。
- 追問：什麼時候淺複製就夠了？→ 元素都是不可變的（數字、字串、tuple 裡也只有不可變物件），或內層物件本來就打算共用。
- 追問：`deepcopy` 有什麼代價？→ 比較慢、耗記憶體，要走遍整個結構；遇到循環參照時，它用一個 memo 字典記住已經複製過的物件，避免無限遞迴。

**Q5：Python 傳參數是 pass by value 還是 pass by reference？**

答：都不完全是，比較精確的說法是 pass by object reference（call by sharing）：參數名字指向呼叫端傳進來的同一個物件。所以在函式裡**改物件**呼叫端看得到，**重新賦值**呼叫端看不到。

- 追問：那函式要怎麼「改到」外面的 `int`？→ 做不到，`int` 不可變。要 `return` 新值，讓呼叫端自己接：`x = inc(x)`。
- 追問：為什麼函式裡 `lst = []` 沒效果，`lst.clear()` 有？→ 前者是讓區域變數 `lst` 換貼到新物件；後者是清空 `lst` 指向的那個物件，也就是呼叫端的 list。
- 追問：如果不希望函式改到呼叫端傳進來的 list 呢？→ 在函式開頭先複製：`lst = list(lst)`；或設計成回傳新 list，不改傳入的參數。

**Q6：`a += [x]` 和 `a = a + [x]` 一樣嗎？**

答：值一樣，但 list 的 `+=` 是原地修改（呼叫 `__iadd__`，像 `extend`），`a + [x]` 會產生新 list 再讓 `a` 換貼。有其他名字也指向原 list 時，結果就不同。

- 追問：如果 `a` 是 tuple 呢？→ tuple 不可變、沒有原地修改，`+=` 也會產生新 tuple，兩種寫法效果一樣。
- 追問：`t = ([1], 2)` 執行 `t[0] += [3]` 會怎樣？→ 會報 `TypeError`，但 list 已經被改成 `[1, 3]`：`+=` 先原地修改 list（成功），再把結果寫回 tuple（失敗）。
- 追問：`a += "hi"` 會怎樣？→ list 的 `+=` 接受任何可迭代物件，會變成加上 `'h'`、`'i'` 兩個元素；`a + "hi"` 則是 `TypeError`。

**Q7：`[[0] * 3] * 3` 有什麼問題？**

答：外層的 `* 3` 複製的是參照，三列都是同一個 list，改一格會三列一起變。

- 追問：那 `[0] * 3` 為什麼沒問題？→ 三格雖然也指向同一個 `0`，但 `int` 不可變，`row[0] = 1` 是讓那一格換貼到 `1`，不會影響其他格。
- 追問：正確寫法？→ `[[0] * 3 for _ in range(3)]`，每一圈都建立新的內層 list。
- 追問：還有哪裡會遇到同樣的問題？→ `[[]] * n`、`dict.fromkeys(keys, [])`，以及函式的可變預設參數（第 5 章）。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：Python 的變數是什麼？b 等於 a 的時候發生了什麼事？

Python 的變數是貼在物件上的名字，賦值只是把名字指向某個物件，不會複製。所以兩個名字指向同一個 list 時，從其中一個 append，另一個也看得到。但如果是把其中一個名字重新賦值到新的 list，另一個就不受影響。

面試官：可變和不可變型別差在哪？各舉幾個例子。

可變型別像 list、dict、set 可以原地修改，不可變型別像 int、str、tuple 建立後就不能改，任何修改都會產生新物件。差別在共用的時候，改可變物件會影響所有指向它的名字。例如 x 等於十、y 等於 x，x 加等於一之後，y 還是十。

面試官：雙等號和 is 差在哪？

雙等號比的是值相不相等，is 比的是是不是同一個物件。兩個內容一樣的 list 用雙等號是 True，用 is 是 False。所以比值一律用雙等號，is 只拿來判斷是不是 None。

面試官：為什麼兩個 256 用 is 比較是 True，數字大一點就不一定？

小整數快取是 CPython 的實作細節，負五到兩百五十六的整數會重複使用同一個物件。所以這個範圍內用 is 比較常常是 True，範圍外就不一定。這正是比較數字不能用 is 的原因，應該用雙等號。

面試官：什麼是淺複製？有哪些寫法？

淺複製只做出新的外層容器，裡面的元素還是同一批物件，像 copy 方法、切片冒號、list 建構子都是淺複製。所以巢狀 list 用淺複製後，改內層的 list 兩邊都會變。元素都是不可變的時候，淺複製就夠用了。

面試官：深複製是什麼？什麼時候才需要用？

深複製是用 copy 模組的 deepcopy，把所有可變的內層物件也遞迴複製一份，兩邊完全獨立。代價是比較慢也比較耗記憶體。所以我只在有巢狀可變結構、而且兩邊要各改各的時候才用。

面試官：Python 傳參數是傳值還是傳參照？

Python 傳參數是傳物件參考，參數名字指向呼叫端的同一個物件。所以在函式裡 append 呼叫端看得到，但把參數重新賦值成新 list，呼叫端看不到。如果要改外面的整數，只能 return 新的值再接回來。

面試官：對 list 來說，加等於和 a 等於 a 加 x 一樣嗎？

對 list 來說，加等於是原地修改，像 extend；a 等於 a 加 x 會產生新 list 再重新賦值。所以有另一個名字也指向原本的 list 時，用加等於它看得到變化，用加號就看不到。不可變型別像 tuple 和字串則兩種寫法一樣。

面試官：用中括號零乘三再乘三建二維 list，有什麼問題？

用中括號零乘三再乘三建二維 list，外層的乘法複製的是參照，三列其實是同一個 list。所以改一格，三列會一起變。正確寫法是用 list comprehension，每一圈都建立新的一列。

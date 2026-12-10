# 錯題本

> ⚠️ **目前的內容是示範**：還沒有你實際答錯的紀錄，所以先放 8 個面試最常答錯的題目，示範一頁式複習的寫法。「我當時的錯誤答案」是最常見的錯誤答法，不是你的真實紀錄。之後每次模擬或真實面試答錯，就照最下面的[模板](#新增一題的模板)加一頁，示範頁可以刪掉。

每一頁的順序：**原題 → 我當時的錯誤答案 → 正確答案（摺疊，先自己再答一次）→ 為什麼會這樣想錯 → 三題同類變化題**。

| # | 題目 | 類型 | 出處 |
|---:|---|---|---|
| 1 | [`x = nums.sort()` 拿到 None](#1-x--numssort-拿到-none) | Debug | [第 2 章](02-list.md)、[第 6 章](06-errors-and-debugging.md) |
| 2 | [可變預設參數](#2-可變預設參數) | 猜輸出 | [第 5 章](05-control-flow-and-functions.md) |
| 3 | [淺複製遇到巢狀 list](#3-淺複製遇到巢狀-list) | 猜輸出 | [第 1 章](01-variables-and-objects.md) |
| 4 | [`[[0] * 3] * 3`](#4-0--3--3) | 猜輸出 | [第 1 章](01-variables-and-objects.md) |
| 5 | [`and` / `or` 回傳什麼](#5-and--or-回傳什麼) | 猜輸出 | [第 4 章](04-types-and-operators.md) |
| 6 | [邊迭代邊刪除 list](#6-邊迭代邊刪除-list) | 猜輸出 | [第 2 章](02-list.md) |
| 7 | [函式裡 `count += 1`](#7-函式裡-count--1) | Debug | [第 5 章](05-control-flow-and-functions.md)、[第 6 章](06-errors-and-debugging.md) |
| 8 | [切片越界 vs 索引越界](#8-切片越界-vs-索引越界) | 哪個報錯 | [第 2 章](02-list.md) |

---

## 1. `x = nums.sort()` 拿到 None

**原題**（Debug）：這段程式為什麼報錯？要怎麼改？

<!-- verify: error TypeError -->

```python
nums = [3, 1, 2]
x = nums.sort()
print("最小值：", x[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print("最小值：", x[0])
                      ~^^^
TypeError: 'NoneType' object is not subscriptable
```
<!-- /output -->

**我當時的錯誤答案**（示範）：「第 3 行的 `x[0]` 寫錯了，`x` 是排好的 list，應該不會報錯……可能是 `sort()` 排序失敗。」

<details>
<summary>正確答案（先自己再答一次）</summary>

1. **什麼錯**：`TypeError`，`None` 不能取索引。
2. **哪一行**：第 3 行的 `x[0]`。
3. **真正的原因**：第 2 行。`sort()` 是**原地排序**，回傳 `None`，所以 `x` 是 `None`。`nums` 其實已經排好了。
4. **怎麼改**：

改法一：原地排序，之後直接用 `nums`。

```python
nums = [3, 1, 2]
nums.sort()
print("最小值：", nums[0])
```

<!-- output -->
```text
最小值： 1
```
<!-- /output -->

改法二：用 `sorted()` 拿到新的 list（原本的 `nums` 不變）。

```python
nums = [3, 1, 2]
x = sorted(nums)
print("最小值：", x[0], nums)
```

<!-- output -->
```text
最小值： 1 [3, 1, 2]
```
<!-- /output -->

只要最小值的話，`min(nums)` 最直接。

</details>

**為什麼會這樣想錯**：把「原地修改」和「回傳新物件」混在一起。其他語言常讓排序直接回傳結果（JavaScript 的 `arr.sort()` 會回傳陣列），所以直覺以為 Python 也一樣。規則：**list 會改自己的方法（`sort`、`append`、`reverse`、`extend`…）都回傳 `None`**。

**同類變化題**

**變化 1.**

```python
nums = [1, 2, 3]
r = nums.reverse()
print(r)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
None
[3, 2, 1]
```
<!-- /output -->

`reverse()` 原地反轉、回傳 `None`。要拿到新的反轉結果用 `nums[::-1]`。

</details>

**變化 2.**

```python
words = ["a"]
words = words.append("b")
print(words)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
None
```
<!-- /output -->

`append` 回傳 `None`，再把 `None` 指定回 `words`，原本的 list 就找不到了。

</details>

**變化 3.**（反方向：字串）

```python
s = " hi "
s.strip()
print(len(s))
s = s.strip()
print(len(s))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
4
2
```
<!-- /output -->

字串不可變，`strip()` **回傳新字串**、不改 `s`。沒有接回來就等於沒做。list 的方法「改自己、回傳 `None`」，str 的方法「不改自己、回傳新的」，兩邊剛好相反。

</details>

---

## 2. 可變預設參數

**原題**（猜輸出）

```python
def add(item, bag=[]):
    bag.append(item)
    return bag

print(add(1))
print(add(2))
```

**我當時的錯誤答案**（示範）：「`[1]` 和 `[2]`，每次呼叫沒傳 `bag` 都會拿到新的空 list。」

<details>
<summary>正確答案（先自己再答一次）</summary>

<!-- output -->
```text
[1]
[1, 2]
```
<!-- /output -->

預設值是在 **`def` 執行的那一刻建立一次**，存在函式物件上，之後每次沒傳 `bag` 都用**同一個 list**。第一次呼叫放進 1，第二次再放進 2。

正確寫法：用 `None` 當預設值，在函式裡才建立新的 list。

```python
def add(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag

print(add(1))
print(add(2))
```

<!-- output -->
```text
[1]
[2]
```
<!-- /output -->

</details>

**為什麼會這樣想錯**：以為預設值像「每次呼叫才計算的運算式」。實際上它只算一次，跟第 1 章的觀念一樣：所有沒傳 `bag` 的呼叫，`bag` 都貼在同一個物件上。不可變的預設值（`0`、`""`、`None`）不會有問題，因為沒辦法原地修改。

**同類變化題**

**變化 1.**

```python
def f(x, seen={}):
    seen[x] = True
    return len(seen)

print(f("a"), f("b"), f("a"))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1 2 2
```
<!-- /output -->

`seen` 是同一個 dict，累積了 `"a"`、`"b"` 兩個 key；第三次的 `"a"` 已經存在，長度還是 2。

</details>

**變化 2.**

```python
def add(item, bag=[]):
    bag.append(item)
    return bag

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

`b` 有自己傳 list，不受影響；`a` 和 `c` 都用預設的那個 list，所以是同一個物件，印出來都是 `[1, 3]`。

</details>

**變化 3.**

```python
def add(item, bag=[]):
    bag.append(item)
    return bag

add(1)
add(2)
print(add.__defaults__)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
([1, 2],)
```
<!-- /output -->

預設值存在函式的 `__defaults__` 裡，可以直接看到它被改成 `[1, 2]`。這也是面試時「證明預設值只建立一次」的好方法。

</details>

---

## 3. 淺複製遇到巢狀 list

**原題**（猜輸出）

```python
a = [[1, 2], [3, 4]]
b = a.copy()
b[0][0] = 99
print(a)
```

**我當時的錯誤答案**（示範）：「`[[1, 2], [3, 4]]`，`b` 是 `copy()` 出來的，改 `b` 不會影響 `a`。」

<details>
<summary>正確答案（先自己再答一次）</summary>

<!-- output -->
```text
[[99, 2], [3, 4]]
```
<!-- /output -->

`copy()` 是**淺複製**：外層 list 是新的，但裡面兩個內層 list 還是原本那兩個物件。`b[0][0] = 99` 改的是內層 list，`a[0]` 和 `b[0]` 是同一個，所以 `a` 也看得到。

```text
a ──► ① [ Ⓧ, Ⓨ ]
b ──► ② [ Ⓧ, Ⓨ ]      ② 是新的外層，Ⓧ、Ⓨ 是共用的

Ⓧ = [99, 2]
Ⓨ = [3, 4]
```

要完全獨立就用 `copy.deepcopy(a)`。

</details>

**為什麼會這樣想錯**：把「複製」想成「整個結構都複製」。淺複製只複製一層，判斷方法是問「我改的是外層的格子，還是內層的物件？」改外層的格子（`b[0] = ...`）不影響 `a`，改內層物件（`b[0][0] = ...`、`b[0].append(...)`）會影響。

**同類變化題**

**變化 1.**

```python
a = [[1], [2]]
b = a[:]
b[0] = [9]
print(a)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[[1], [2]]
```
<!-- /output -->

`b[0] = [9]` 是讓新外層的第 0 格改指新物件，沒有動到共用的內層 list。

</details>

**變化 2.**

```python
a = {"x": [1]}
b = dict(a)
b["x"].append(2)
print(a)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{'x': [1, 2]}
```
<!-- /output -->

`dict(a)` 也是淺複製，`b["x"]` 和 `a["x"]` 是同一個 list。

</details>

**變化 3.**

```python
import copy

a = [[1], [2]]
b = copy.deepcopy(a)
b[0].append(9)
print(a, b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[[1], [2]] [[1, 9], [2]]
```
<!-- /output -->

`deepcopy` 連內層 list 都複製了，兩邊完全獨立。

</details>

---

## 4. `[[0] * 3] * 3`

**原題**（猜輸出）

```python
board = [[0] * 3] * 3
board[1][1] = 5
print(board)
```

**我當時的錯誤答案**（示範）：「`[[0, 0, 0], [0, 5, 0], [0, 0, 0]]`，只有正中間變成 5。」

<details>
<summary>正確答案（先自己再答一次）</summary>

<!-- output -->
```text
[[0, 5, 0], [0, 5, 0], [0, 5, 0]]
```
<!-- /output -->

外層的 `* 3` 複製的是**參照**，三列都是同一個 list，改一格三列一起變。

```text
board ──► [ Ⓡ, Ⓡ, Ⓡ ]
Ⓡ = [0, 5, 0]
```

正確寫法：`board = [[0] * 3 for _ in range(3)]`，每一圈建立新的一列。

</details>

**為什麼會這樣想錯**：以為 `*` 會「複製出三個一樣的東西」。`*` 只是把同一個參照重複放三次。`[0] * 3` 沒問題是因為 `0` 不可變；重複的是**可變物件**（list、dict）時才出事。

**同類變化題**

**變化 1.**

```python
rows = [[]] * 2
rows[0].append(1)
print(rows)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[[1], [1]]
```
<!-- /output -->

兩個位置是同一個空 list。

</details>

**變化 2.**

```python
rows = [[] for _ in range(2)]
rows[0].append(1)
print(rows)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[[1], []]
```
<!-- /output -->

comprehension 每一圈都建立新的 list，兩列各自獨立。

</details>

**變化 3.**

```python
row = [0] * 3
row[0] = 7
print(row)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[7, 0, 0]
```
<!-- /output -->

這個沒有陷阱：`row[0] = 7` 是讓第 0 格改指 `7`，`0` 本身不可變，其他格不受影響。

</details>

---

## 5. `and` / `or` 回傳什麼

**原題**（猜輸出）

```python
print(0 or "default")
print(1 and 2)
print([] and "x")
```

**我當時的錯誤答案**（示範）：「`True`、`True`、`False`，`and` / `or` 會回傳布林值。」

<details>
<summary>正確答案（先自己再答一次）</summary>

<!-- output -->
```text
default
2
[]
```
<!-- /output -->

`and` / `or` 回傳的是**其中一個運算元本身**，不是 `True` / `False`：

| 運算 | 規則 | 例子 |
|---|---|---|
| `a or b` | `a` 是真值就回傳 `a`，否則回傳 `b` | `0 or "default"` → `"default"` |
| `a and b` | `a` 是假值就回傳 `a`，否則回傳 `b` | `1 and 2` → `2`；`[] and "x"` → `[]` |

</details>

**為什麼會這樣想錯**：在 `if` 裡用 `and` / `or` 時，結果只會被拿來判斷真假，所以沒注意到它回傳的其實是運算元。很多語言的邏輯運算子也會回傳布林值。

**同類變化題**

**變化 1.**

```python
print(None or 0)
print("" or [] or "x")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0
x
```
<!-- /output -->

全部都是假值時，`or` 回傳**最後一個**運算元；中間遇到第一個真值就停下來回傳它。

</details>

**變化 2.**

```python
count = 0
n = count or 10
print(n)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
10
```
<!-- /output -->

`x or 預設值` 的陷阱：`0` 是假值，就算使用者真的想設成 0，也會被換成 10。要區分「沒給」和「給了 0」，寫 `10 if count is None else count`。

</details>

**變化 3.**

```python
def check():
    print("called")
    return True

print(False and check())
print(True or check())
print(True and check())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
False
True
called
True
```
<!-- /output -->

短路：`False and ...` 和 `True or ...` 已經知道結果，右邊的 `check()` 根本不會執行。只有第三行需要看右邊，才印出 `called`。

</details>

---

## 6. 邊迭代邊刪除 list

**原題**（猜輸出）

```python
nums = [2, 4, 5, 6]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

**我當時的錯誤答案**（示範）：「`[5]`，偶數都被刪掉了。」

<details>
<summary>正確答案（先自己再答一次）</summary>

<!-- output -->
```text
[4, 5]
```
<!-- /output -->

`for` 迴圈其實是用**索引**一格一格往後走。刪掉一個元素後，後面的元素往前遞補，下一圈就跳過了一個：

| 第幾圈 | 索引 | 這圈拿到的 `n` | 動作 | 執行後的 `nums` |
|---:|---:|---:|---|---|
| 1 | 0 | 2 | 刪掉 2 | `[4, 5, 6]` |
| 2 | 1 | 5 | 奇數，不動（4 被跳過了） | `[4, 5, 6]` |
| 3 | 2 | 6 | 刪掉 6 | `[4, 5]` |
| 4 | 3 | — | 索引超過長度，結束 | `[4, 5]` |

正確寫法：建立新的 list，不要邊走邊刪。

```python
nums = [2, 4, 5, 6]
nums = [n for n in nums if n % 2 != 0]
print(nums)
```

<!-- output -->
```text
[5]
```
<!-- /output -->

</details>

**為什麼會這樣想錯**：以為 `for` 會「記住原本有哪些元素」。實際上它每圈都去讀「現在的 list 的下一個索引」。要邊走邊刪，就迭代複本（`for n in nums[:]`），或乾脆用 comprehension 建新 list。

**同類變化題**

**變化 1.**

```python
nums = [1, 1, 2]
for n in nums:
    if n == 1:
        nums.remove(n)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2]
```
<!-- /output -->

第 1 圈刪掉第一個 1，list 變成 `[1, 2]`；第 2 圈索引 1 拿到的是 2，第二個 1 被跳過了。

</details>

**變化 2.**

```python
nums = [1, 2, 3]
for n in nums[:]:
    nums.remove(n)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[]
```
<!-- /output -->

迭代的是複本 `nums[:]`，刪的是原本的 `nums`，兩者互不干擾，三個都刪掉了。

</details>

**變化 3.**

```python
d = {"a": 1, "b": 2, "c": 1}
for k in list(d):
    if d[k] == 1:
        del d[k]
print(d)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{'b': 2}
```
<!-- /output -->

dict 更嚴格：直接 `for k in d` 邊走邊刪會報 `RuntimeError: dictionary changed size during iteration`。迭代 `list(d)` 這個 key 的複本就沒問題。

</details>

---

## 7. 函式裡 `count += 1`

**原題**（Debug）：外面明明有 `count`，為什麼報錯？要怎麼改？

<!-- verify: error UnboundLocalError -->

```python
count = 0

def inc():
    count += 1
    return count

print(inc())
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    print(inc())
          ~~~^^
  File "main.py", line 4, in inc
    count += 1
    ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
<!-- /output -->

**我當時的錯誤答案**（示範）：「會印出 1。函式讀得到外面的變數，`count` 是 0，加 1 就是 1。」

<details>
<summary>正確答案（先自己再答一次）</summary>

1. **什麼錯**：`UnboundLocalError`，區域變數 `count` 在還沒有值的時候就被讀取。
2. **哪一行**：第 4 行 `count += 1`（由第 7 行呼叫 `inc()` 觸發）。
3. **真正的原因**：函式裡**只要有對 `count` 賦值**（`+=` 也算），Python 在編譯這個函式時就把 `count` 當成**區域變數**。`count += 1` 要先讀區域的 `count`，但它還沒有值。外面的 `count = 0` 根本沒被用到。
4. **怎麼改**：

改法一（推薦）：用參數傳進來、用 `return` 傳回去，不依賴外面的變數。

```python
def inc(count):
    return count + 1

count = 0
count = inc(count)
print(count)
```

<!-- output -->
```text
1
```
<!-- /output -->

改法二：用 `global` 宣告要改的是外面那個 `count`。

```python
count = 0

def inc():
    global count
    count += 1
    return count

print(inc())
```

<!-- output -->
```text
1
```
<!-- /output -->

`global` 能用，但會讓函式依賴全域狀態，比較難測試，面試時要能說出這個代價。巢狀函式要改外層函式的變數則用 `nonlocal`。

</details>

**為什麼會這樣想錯**：「函式讀得到外面的變數」只在**函式裡沒有對它賦值**時成立。Python 是在**編譯函式時**決定一個名字是區域還是全域，不是執行到那一行才決定。

**同類變化題**

**變化 1.**

```python
x = 10

def show():
    print(x)

show()
```

<details>
<summary>答案</summary>

<!-- output -->
```text
10
```
<!-- /output -->

函式裡只有讀、沒有賦值，`x` 就往外層找到全域的 10。

</details>

**變化 2.**

<!-- verify: error UnboundLocalError -->

```python
x = 10

def show():
    print(x)
    x = 5

show()
```

<details>
<summary>答案</summary>

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    show()
    ~~~~^^
  File "main.py", line 4, in show
    print(x)
          ^
UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
```
<!-- /output -->

賦值寫在 `print` **後面**也一樣：只要函式裡任何地方有 `x = ...`，整個函式的 `x` 都是區域變數。報錯在第 4 行，真正的原因是第 5 行。

</details>

**變化 3.**

```python
def outer():
    n = 0
    def inner():
        nonlocal n
        n += 1
        return n
    inner()
    return inner()

print(outer())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
2
```
<!-- /output -->

`nonlocal n` 讓 `inner` 改的是 `outer` 的 `n`，呼叫兩次就是 2。

</details>

---

## 8. 切片越界 vs 索引越界

**原題**（哪個報錯）

A

```python
nums = [1, 2, 3]
print(nums[1:10])
```

B

<!-- verify: error IndexError -->

```python
nums = [1, 2, 3]
print(nums[10])
```

**我當時的錯誤答案**（示範）：「兩個都會報 `IndexError`，因為 10 都超過長度了。」

<details>
<summary>正確答案（先自己再答一次）</summary>

**只有 B 報錯，`IndexError`**。A 的切片會自動截斷到合法範圍，印出 `[2, 3]`。

A 的輸出：

<!-- output -->
```text
[2, 3]
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(nums[10])
          ~~~~^^^^
IndexError: list index out of range
```
<!-- /output -->

</details>

**為什麼會這樣想錯**：把切片想成「一個一個用索引去取」。切片是「取出某個範圍」，範圍超出去就只取到有的部分，最差是空 list；取**單一元素**才要求索引一定存在。

**同類變化題**

**變化 1.**

```python
s = "abc"
print(repr(s[5:]))
print(repr(s[1:100]))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
''
'bc'
```
<!-- /output -->

字串切片規則一樣：起點超出範圍得到空字串，終點超出範圍就截斷。

</details>

**變化 2.**

```python
nums = [1, 2, 3]
print(nums[-4:])
print(nums[-3])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2, 3]
1
```
<!-- /output -->

負數起點超出範圍也會截斷到開頭；`nums[-3]` 剛好是第一個元素，`nums[-4]` 才會報錯。

</details>

**變化 3.**

<!-- verify: error IndexError -->

```python
nums = []
print(nums[:1])
print(nums[0])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[]
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(nums[0])
          ~~~~^^^
IndexError: list index out of range
```
<!-- /output -->

空 list 的切片得到 `[]`，取 `nums[0]` 才報錯。實務上取第一個元素前要先確認 list 不是空的：`nums[0] if nums else None`。

</details>

---

## 新增一題的模板

複製下面這段，填上你實際答錯的題目。程式區塊寫好後執行 `uv run --python 3.13 --no-project scripts/verify.py --update my-mistakes.md`，輸出會自動填進 `<!-- output -->` 區塊。

````markdown
## N. 題目名稱

**原題**（猜輸出 / 哪個報錯 / Debug）

```python
# 原本的程式
```

**我當時的錯誤答案**：「……」

<details>
<summary>正確答案（先自己再答一次）</summary>

<!-- output -->
<!-- /output -->

解釋：……

</details>

**為什麼會這樣想錯**：……

**同類變化題**

**變化 1.**

```python
# 變化題
```

<details>
<summary>答案</summary>

<!-- output -->
<!-- /output -->

解釋：……

</details>
````

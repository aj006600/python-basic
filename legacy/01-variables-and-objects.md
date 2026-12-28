# 第 1 章 變數與物件模型【必考】

> **一句話重點**：Python 的變數是**貼在物件上的名字**，`=` 只是把名字貼到某個物件上，**不會複製**；所以兩個名字指到同一個可變物件時，從其中一個名字去改，另一個也看得到。看到程式先問兩件事：這一行是在**改物件**，還是在**把名字貼到另一個物件**？這個物件是**可變**還是**不可變**？這是後面所有「猜輸出」題的根。

---

## 1.1 變數是名字，賦值不是複製【必考】

<details>
<summary>觀念說明</summary>

本章的圖都用同一套畫法：

```text
名字 ──► 物件          箭頭 = 這個名字現在指向哪個物件
Ⓐ、Ⓑ、Ⓧ              圈起來的字母 = 一個具體的物件，同一個字母就是同一個物件
```

白話：物件住在記憶體裡，變數只是貼在物件上的**便利貼**。`b = a` 的意思是「把 `b` 這張便利貼，貼到 `a` 現在貼著的那個物件上」，物件還是只有一個。題 1 的 `b.append(3)` 改的是 Ⓐ 這個物件，`a` 也貼在 Ⓐ 上，所以 `a` 看到的也變了：

```text
a ──┐
    ├──► Ⓐ [1, 2, 3]
b ──┘
```

如果是 `b = 新東西`（題 2），就只是把 `b` 這張便利貼撕下來，貼到新物件上，`a` 不受影響：

```text
b = a 之後：                 b = [3] 之後：

a ──┐                        a ──► Ⓐ [1, 2]
    ├──► Ⓐ [1, 2]
b ──┘                        b ──► Ⓑ [3]
```

**判斷規則**：看寫法就知道是哪一種。

| 寫法 | 在做什麼 | 其他指向同一物件的名字會受影響嗎 |
|---|---|---|
| `b.append(4)`、`b[0] = 9`、`b.sort()`、`del b[0]` | **改物件**（mutation） | 會 |
| `b = [9, 9]`、`b = b + [4]`、`b = sorted(b)` | **名字改貼到別的物件**（rebinding） | 不會 |

口訣：**`名字 = ...` 是換貼；`名字.方法()`、`名字[i] = ...` 是改物件。** 想要一份獨立的備份，要明確複製，例如 `backup = scores.copy()`（1.5）。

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

`del` 刪掉的是**名字**，不是物件。只要還有別的名字貼著，物件就還在（題 3）。

</details>

**題 1**（猜輸出）賦值不是複製

```python
a = [1, 2]
b = a
b.append(3)
print(a)
print(a is b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2, 3]
True
```
<!-- /output -->

`b = a` 讓兩個名字貼在同一個 list 上，`append` 改的是那個 list，所以 `a` 也看到 3；`a is b` 是 `True`，確實是同一個物件。

</details>

**題 2**（猜輸出）換貼不影響別人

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

**題 3**（A 和 B 哪個會報錯）`del` 刪的是名字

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

**口答**：Python 的變數是什麼？b 等於 a 的時候發生了什麼事？

<details>
<summary>20 秒口答與追問</summary>

Python 的變數是貼在物件上的名字，賦值只是把名字指向某個物件，不會複製。所以兩個名字指向同一個 list 時，從其中一個 append，另一個也看得到。但如果是把其中一個名字重新賦值到新的 list，另一個就不受影響。

- 追問：`del a` 之後物件會被刪掉嗎？→ 不一定。`del` 刪的是名字；物件要等到沒有任何名字或容器指向它（參照計數歸零）才會被回收。

</details>

---

## 1.2 可變與不可變型別【必考】

<details>
<summary>觀念說明</summary>

| | 型別 | 「修改」時實際發生什麼 |
|---|---|---|
| **不可變**（immutable） | `int`、`float`、`bool`、`str`、`tuple`、`frozenset`、`None` | 物件本身改不了，只能**產生新物件**，再把名字貼過去 |
| **可變**（mutable） | `list`、`dict`、`set`、自己寫的 class 的物件 | 可以**原地修改**，物件還是同一個 |

不可變型別的 `+=` 一定會產生新物件，所以另一個名字不受影響。題 4 的 `x`：

```text
x += 1 之前：                x += 1 之後：

x ──┐                        x ──► Ⓑ 6      ← 新物件
    ├──► Ⓐ 5
y ──┘                        y ──► Ⓐ 5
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

不可變也代表不能用索引改內容（題 5）。`tuple` 的「不可變」是指每一格**指向哪個物件**不能換，裡面如果裝的是 list，那個 list 自己還是可以改（[第 3 章](03-tuple-set-dict-str.md)細講）。

</details>

**題 4**（猜輸出）不可變型別的 `+=`

```python
x = 5
y = x
x += 1
print(x, y)

s = "hi"
t = s
s += "!"
print(s, t)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
6 5
hi! hi
```
<!-- /output -->

`int` 和 `str` 都不可變，`+=` 產生新物件再把 `x`（`s`）貼過去，`y`（`t`）還貼在原本的物件上。

</details>

**題 5**（A 和 B 哪個會報錯）字串的「修改」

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

**口答**：可變和不可變型別差在哪？各舉幾個例子。

<details>
<summary>20 秒口答與追問</summary>

可變型別像 list、dict、set 可以原地修改，不可變型別像 int、str、tuple 建立後就不能改，任何修改都會產生新物件。差別在共用的時候，改可變物件會影響所有指向它的名字。例如 x 等於十、y 等於 x，x 加等於一之後，y 還是十。

- 追問：不可變有什麼好處？→ 可以安全地共用、可以當 dict 的 key 和 set 的元素、多執行緒下不用擔心被別人改。

</details>

---

## 1.3 `==` 與 `is`【必考】

<details>
<summary>觀念說明</summary>

| | 比什麼 | 白話 |
|---|---|---|
| `a == b` | **值**相不相等（呼叫 `__eq__`） | 長得一樣嗎？ |
| `a is b` | 是不是**同一個物件**（`id` 相同） | 是同一個東西嗎？ |

題 6 的三個名字：

```text
a ──┐
    ├──► Ⓐ [1, 2]
c ──┘
b ──────► Ⓑ [1, 2]      值一樣（a == b），但不是同一個物件（a is not b）
```

**什麼時候用 `is`**：幾乎只有和 `None` 比較時，`if x is None:`。`None` 全程式只有一個，用 `is` 最快也最準。比較數字、字串、list 一律用 `==`。

</details>

**題 6**（猜輸出）`==` 與 `is`

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b)
print(a is c)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
True False
True
```
<!-- /output -->

兩個 list 字面值各建立一個物件：值相同，但不是同一個。`c = a` 讓 `c` 貼在 `a` 的物件上，所以 `a is c` 是 `True`。

</details>

**口答**：雙等號和 is 差在哪？

<details>
<summary>20 秒口答與追問</summary>

雙等號比的是值相不相等，is 比的是是不是同一個物件。兩個內容一樣的 list 用雙等號是 True，用 is 是 False。所以比值一律用雙等號，is 只拿來判斷是不是 None。

- 追問：`a == b` 為 `True` 時，`a is b` 一定是 `True` 嗎？反過來呢？→ 前者不一定（兩個值相同的 list）。反過來通常是，但 `float('nan')` 是例外：`x = float('nan')` 時 `x is x` 為 `True`，`x == x` 卻是 `False`。

</details>

---

## 1.4 小整數快取與 `is`【加分】

<details>
<summary>觀念說明</summary>

CPython 預先建好 -5 到 256 的整數物件重複使用，所以這個範圍的整數用 `is` 比較常常是 `True`；範圍外就不一定（題 7）。這是**實作細節**，不能依賴。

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

</details>

**題 7**（猜輸出）小整數快取

```python
a = 256
b = int("256")
print(a is b)

x = int("257")
y = int("257")
print(x is y)
print(x == y)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
True
False
True
```
<!-- /output -->

256 在快取範圍內，`int("256")` 拿到的就是快取裡那個物件；257 不在範圍內，兩次 `int("257")` 各建立一個物件。值相同（`==` 是 `True`），但不是同一個物件。

</details>

**口答**：為什麼兩個 256 用 is 比較是 True，數字大一點就不一定？

<details>
<summary>20 秒口答與追問</summary>

小整數快取是 CPython 的實作細節，負五到兩百五十六的整數會重複使用同一個物件。所以這個範圍內用 is 比較常常是 True，範圍外就不一定。這正是比較數字不能用 is 的原因，應該用雙等號。

</details>

---

## 1.5 淺複製：`copy()`、`[:]`、`list()`【必考】

<details>
<summary>觀念說明</summary>

`a.copy()`、`a[:]`、`list(a)` 三種寫法都做「淺複製」（shallow copy）：**外層容器是新的，但裡面的元素還是原本那幾個物件**。`dict.copy()`、`dict(d)`、`set.copy()`、`copy.copy(x)` 也都是淺複製。

元素是不可變的（數字、字串）時，淺複製就夠了（題 8）。元素是 list 這類可變物件時，問題就來了。題 9 執行完：

```text
a ──► ① [ 1, Ⓧ ]
b ──► ② [ 100, Ⓧ, 5 ]      ② 是 copy() 新做的外層

Ⓧ = [2, 3, 4]   ← a[1] 和 b[1] 是同一個物件，b[1].append(4) 兩邊都看到
```

| 題 9 的操作 | 改到哪個物件 | `a` 看得到嗎 |
|---|---|---|
| `b[0] = 100` | 外層 ② 的第 0 格改指新物件 | 看不到 |
| `b.append(5)` | 外層 ② | 看不到（外層是新的） |
| `b[1].append(4)` | 內層 Ⓧ | **看得到**（內層是共用的） |

</details>

**題 8**（猜輸出）切片是複製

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

**題 9**（猜輸出）淺複製遇到巢狀

```python
a = [1, [2, 3]]
b = a.copy()
b[0] = 100
b.append(5)
b[1].append(4)
print(a)
print(b)
print(a[1] is b[1])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, [2, 3, 4]]
[100, [2, 3, 4], 5]
True
```
<!-- /output -->

`b[0] = 100` 和 `b.append(5)` 改的是新的外層，`a` 不受影響；`b[1]` 和 `a[1]` 是同一個內層 list，`append(4)` 兩邊都看得到。

</details>

**題 10**（A 和 B 哪個會報錯）誰有 `copy()` 方法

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

**口答**：什麼是淺複製？有哪些寫法？

<details>
<summary>20 秒口答與追問</summary>

淺複製只做出新的外層容器，裡面的元素還是同一批物件，像 copy 方法、切片冒號、list 建構子都是淺複製。所以巢狀 list 用淺複製後，改內層的 list 兩邊都會變。元素都是不可變的時候，淺複製就夠用了。

</details>

---

## 1.6 深複製：`deepcopy`【必考】

<details>
<summary>觀念說明</summary>

`copy.deepcopy` 會一路往下，把所有可變的內層物件都複製一份，兩邊完全獨立。題 11 執行完：

```text
d  ──► { "tags": Ⓧ }
d2 ──► { "tags": Ⓧ }       ← d.copy()：新的 dict，但 value 還是同一個 list
d3 ──► { "tags": Ⓧ' }      ← deepcopy：連 list 也複製了一份

Ⓧ = ['a', 'b']    Ⓧ' = ['a']
```

三種「複製」放在一起比：

| 寫法 | 外層是新物件？ | 內層是新物件？ | `b.append(...)` 影響 `a`？ | `b[0].append(...)` 影響 `a`？ |
|---|:---:|:---:|:---:|:---:|
| `b = a` | ❌ | ❌ | ✅ 會 | ✅ 會 |
| `b = a.copy()` / `a[:]` / `list(a)` | ✅ | ❌ | ❌ 不會 | ✅ 會 |
| `b = copy.deepcopy(a)` | ✅ | ✅ | ❌ 不會 | ❌ 不會 |

`deepcopy` 比較慢、比較耗記憶體（要走遍整個結構），所以只在「有巢狀的可變物件，而且兩邊要各改各的」時才用。

</details>

**題 11**（猜輸出）淺複製 vs 深複製的 dict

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

**口答**：深複製是什麼？什麼時候才需要用？

<details>
<summary>20 秒口答與追問</summary>

深複製是用 copy 模組的 deepcopy，把所有可變的內層物件也遞迴複製一份，兩邊完全獨立。代價是比較慢也比較耗記憶體。所以我只在有巢狀可變結構、而且兩邊要各改各的時候才用。

- 追問：物件裡有循環參照（例如 list 裡放了自己）時，`deepcopy` 會無限遞迴嗎？→ 不會。它用一個 memo 字典記住已經複製過的物件，再遇到就直接拿那份複本。

</details>

---

## 1.7 函式參數傳遞：修改 vs 重新賦值【必考】

<details>
<summary>觀念說明</summary>

Python 傳參數時，是把**呼叫端的物件**交給函式裡的**參數名字**，等於多貼一張便利貼（官方說法是 call by object reference / call by sharing）。所以：

- 函式裡**改物件**（`append`、`lst[0] = ...`）→ 呼叫端看得到。
- 函式裡**把參數名字貼到新物件**（`lst = [...]`）→ 只影響函式裡的名字，呼叫端看不到。

題 12 的 `f(nums)`：

```text
lst.append(1) 時：                   lst = [0] 之後：

nums ──┐                             nums ──► Ⓐ [1]
       ├──► Ⓐ [1]
lst  ──┘   （append 改的是 Ⓐ）      lst  ──► Ⓑ [0, 2]    ← 函式結束就消失
```

傳不可變物件進去，函式裡怎麼「改」都只是換貼，外面一定不變（題 13 的 `x`）。想讓外面拿到新值，就要 `return` 再接回來：`x = inc(x)`。

要在函式裡清空或整個換掉呼叫端 list 的內容，寫 `lst.clear()` 或切片賦值 `lst[:] = [...]`，它們是改物件，不是換貼（題 14）；寫 `lst = []` 沒有效果。

</details>

**題 12**（猜輸出）函式裡先改物件、再換貼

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

**題 13**（猜輸出）不可變和可變的參數一起傳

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

**題 14**（猜輸出）切片賦值 vs 重新賦值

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

**口答**：Python 傳參數是傳值還是傳參照？

<details>
<summary>20 秒口答與追問</summary>

Python 傳參數是傳物件參考，參數名字指向呼叫端的同一個物件。所以在函式裡 append 呼叫端看得到，但把參數重新賦值成新 list，呼叫端看不到。如果要改外面的整數，只能 return 新的值再接回來。

- 追問：如果不希望函式改到呼叫端傳進來的 list 呢？→ 在函式開頭先複製：`lst = list(lst)`；或設計成回傳新 list，不改傳入的參數。

</details>

---

## 1.8 `a += [x]` vs `a = a + [x]`【必考】

<details>
<summary>觀念說明</summary>

對 list 來說，這兩個寫法**結果的值一樣，但一個改物件、一個換貼**：

| 寫法 | 實際呼叫 | 在做什麼 | 其他指向原物件的名字 |
|---|---|---|---|
| `a += [x]` | `a.__iadd__([x])`，等於 `a.extend([x])` | **原地修改**，`a` 還是原本那個物件 | 看得到變化 |
| `a = a + [x]` | `a.__add__([x])` | 先做出**新 list**，再把 `a` 貼過去 | 看不到 |

題 15 的兩步：

```text
a += [2] 之後：                   a = a + [3] 之後：

a ──┐                             a ──► Ⓑ [1, 2, 3]   ← 新物件
    ├──► Ⓐ [1, 2]
b ──┘                             b ──► Ⓐ [1, 2]
```

兩個延伸重點：

- **不可變型別**（`int`、`str`、`tuple`）沒有原地修改這回事，`+=` 和 `= ... +` 效果一樣，都是產生新物件。
- list 的 `+=` 和 `extend` 一樣**接受任何可迭代物件**，`a + ...` 卻要求兩邊都是 list（題 17）。

</details>

**題 15**（猜輸出）`+=` 和 `= +` 接連使用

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

**題 16**（猜輸出）tuple 裡的 list 碰上 `+=`（經典難題）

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

**題 17**（A 和 B 哪個會報錯）`+=` 和 `+` 接受的型別不一樣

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

**口答**：對 list 來說，加等於和 a 等於 a 加 x 一樣嗎？

<details>
<summary>20 秒口答與追問</summary>

對 list 來說，加等於是原地修改，像 extend；a 等於 a 加 x 會產生新 list 再重新賦值。所以有另一個名字也指向原本的 list 時，用加等於它看得到變化，用加號就看不到。不可變型別像 tuple 和字串則兩種寫法一樣。

</details>

---

## 1.9 `[[0] * 3] * 3` 的陷阱【必考】

<details>
<summary>觀念說明</summary>

`*` 複製的是**參照**（便利貼），不是物件本身。外層的乘法把**同一個內層 list** 放了好幾次。題 18 執行完：

```text
grid ──► [ Ⓡ, Ⓡ ]
Ⓡ = [5, 0]        ← 兩個位置貼的都是同一個 list，改一個等於改全部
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

`[[]] * 3` 和 `dict.fromkeys(keys, [])` 是同一個陷阱（題 19）。`dict.fromkeys` 要讓每個 key 各自獨立，寫 `{k: [] for k in keys}`。

</details>

**題 18**（猜輸出）二維 list 的乘法

```python
grid = [[0] * 2] * 2
grid[1][0] = 5
print(grid)
print(grid[0] is grid[1])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[[5, 0], [5, 0]]
True
```
<!-- /output -->

外層的 `* 2` 讓兩列都是同一個 list，改第 1 列等於改第 0 列。

</details>

**題 19**（猜輸出）同一個陷阱的其他樣子

```python
rows = [[]] * 3
rows[0].append("x")
print(rows)

d = dict.fromkeys(["a", "b"], [])
d["a"].append(1)
print(d)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[['x'], ['x'], ['x']]
{'a': [1], 'b': [1]}
```
<!-- /output -->

`[[]] * 3` 的三格是同一個空 list；`dict.fromkeys(keys, [])` 讓每個 key 都指向同一個 list。

</details>

**口答**：用中括號零乘三再乘三建二維 list，有什麼問題？

<details>
<summary>20 秒口答與追問</summary>

用中括號零乘三再乘三建二維 list，外層的乘法複製的是參照，三列其實是同一個 list。所以改一格，三列會一起變。正確寫法是用 list comprehension，每一圈都建立新的一列。

- 追問：還有哪裡會遇到同樣的問題？→ `[[]] * n`、`dict.fromkeys(keys, [])`（題 19），以及函式的可變預設參數（第 5 章）。

</details>

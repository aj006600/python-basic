# 第 4 章 型別與運算【必考】

> **一句話重點**：`/` 一定回傳 float、`//` 往負無窮取整；浮點數有誤差，不能用 `==` 比；`and` / `or` 回傳的是**運算元本身**而不是 `True` / `False`，而且會短路；轉型失敗是 `ValueError`，型別根本不能這樣用才是 `TypeError`。

看到運算題，先問自己：

1. 兩邊是什麼型別？結果會是 `int` 還是 `float`？
2. 有負數嗎？（`//` 和 `%` 的答案會跟直覺不同）
3. `and` / `or` 會停在哪一個運算元？那個運算元本身是什麼？

| 考點 | 優先級 |
|---|---|
| `/`、`//`、`%` | 【必考】 |
| 整數與浮點數 | 【必考】 |
| `0.1 + 0.2` 與浮點數比較 | 【必考】 |
| 真值與假值（truthy / falsy） | 【必考】 |
| `and` / `or` 的回傳值與短路 | 【必考】 |
| `None` | 【必考】 |
| 型別轉換與 `ValueError` | 【必考】 |
| `bool` 是 `int` 的子類別 | 【加分】 |

---

## 觀念說明與最小範例

### 1. `/`、`//`、`%`【必考】

| 運算子 | 名稱 | 結果 | 例子 |
|---|---|---|---|
| `/` | 真除法 | **一定是 float**，就算整除也一樣 | `6 / 2` → `3.0` |
| `//` | 地板除法（floor division） | 往**負無窮**取整；兩邊都是 int 才是 int | `7 // 2` → `3` |
| `%` | 取餘數（modulo） | 符號跟著**除數**（右邊那個） | `7 % 3` → `1` |

```python
print(7 / 2)
print(6 / 2)
print(7 // 2)
print(7 % 2)
print(7.0 // 2)
```

<!-- output -->
```text
3.5
3.0
3
1
3.0
```
<!-- /output -->

正數的時候都很直覺。負數才是考點：`//` 是**往負無窮（往左）取整**，不是「把小數點砍掉」：

```python
print(-7 // 2)
print(-7 % 2)
print(int(-7 / 2))
```

<!-- output -->
```text
-4
1
-3
```
<!-- /output -->

```text
           -4      -3.5      -3
  ─────────┼────────●─────────┼──────────►
           ▲                  ▲
   -7 // 2 往左取整 → -4      int(-3.5) 往 0 截斷 → -3
```

`//` 和 `%` 永遠滿足這個關係：**`a == (a // b) * b + (a % b)`**。所以 `-7 // 2` 是 `-4`，餘數就必須是 `-7 - (-4 × 2) = 1`。

`divmod(a, b)` 一次拿到兩個：

```python
print(divmod(17, 5))
print(divmod(-7, 2))
```

<!-- output -->
```text
(3, 2)
(-4, 1)
```
<!-- /output -->

### 2. 整數與浮點數【必考】

| | `int` | `float` |
|---|---|---|
| 範圍 | **沒有上限**，要多大有多大 | 約 ±1.8e308，有精度限制（約 15–17 位有效數字） |
| 精確嗎 | 精確 | 不一定（二進位表示不了大部分小數） |
| 混合運算 | `int` 和 `float` 運算 → 結果是 `float` | |

```python
print(2 ** 100)
print(1 + 2.0)
print(type(10 // 5.0))
print(1 == 1.0)
```

<!-- output -->
```text
1267650600228229401496703205376
3.0
<class 'float'>
True
```
<!-- /output -->

`1 == 1.0` 是 `True`：值相等就相等，不管型別。

### 3. `0.1 + 0.2` 與浮點數比較【必考】

電腦用二進位存小數，`0.1` 就像十進位的 `1/3` 一樣**寫不完**，只能存一個很接近的值。兩個誤差加在一起，就不剛好等於 `0.3`：

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

<!-- output -->
```text
0.30000000000000004
False
```
<!-- /output -->

`Decimal(0.1)` 可以看到 `0.1` 實際存的值：

```python
from decimal import Decimal

print(Decimal(0.1))
```

<!-- output -->
```text
0.1000000000000000055511151231257827021181583404541015625
```
<!-- /output -->

**比較浮點數**：不要用 `==`，用「夠接近就算相等」：

```python
import math

print(math.isclose(0.1 + 0.2, 0.3))
print(abs((0.1 + 0.2) - 0.3) < 1e-9)
```

<!-- output -->
```text
True
True
```
<!-- /output -->

| 需求 | 做法 |
|---|---|
| 比較兩個 float | `math.isclose(a, b)`，或 `abs(a - b) < 容許誤差` |
| 金額、需要精確小數 | `Decimal("0.1")`（**用字串建立**），或全部換成整數「分」來算 |
| 顯示幾位小數 | `round(x, 2)` 或 f-string `f"{x:.2f}"` |

```python
from decimal import Decimal

print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))
```

<!-- output -->
```text
0.3
True
```
<!-- /output -->

`round` 有兩個意外【加分】：`.5` 會取到**偶數**（銀行家捨入），而且 `round(2.675, 2)` 因為浮點誤差會得到 `2.67`：

```python
print(round(2.5), round(3.5))
print(round(2.675, 2))
```

<!-- output -->
```text
2 4
2.67
```
<!-- /output -->

### 4. 真值與假值（truthy / falsy）【必考】

`if x:`、`while x:`、`not x`、`bool(x)` 都會把 `x` 當成真或假來看。**假值（falsy）只有下面這些**，其他全部是真值（truthy）：

| 類別 | falsy 的值 |
|---|---|
| 常數 | `False`、`None` |
| 數字的零 | `0`、`0.0` |
| 空的容器 | `""`、`[]`、`()`、`{}`、`set()`、`range(0)` |

```python
print(bool(0), bool(0.0), bool(""), bool([]), bool({}), bool(set()), bool(None))
```

<!-- output -->
```text
False False False False False False False
```
<!-- /output -->

最常被考的是「看起來像假，其實是真」的值：

```python
print(bool("False"))
print(bool("0"))
print(bool(" "))
print(bool([0]))
print(bool([[]]))
```

<!-- output -->
```text
True
True
True
True
True
```
<!-- /output -->

| 值 | truthy？ | 為什麼 |
|---|:---:|---|
| `"False"`、`"0"` | ✅ | 非空字串，內容是什麼不重要 |
| `" "` | ✅ | 有一個空白字元，不是空字串 |
| `[0]`、`[[]]` | ✅ | list 裡有一個元素，不是空 list |

### 5. `and` / `or` 的回傳值與短路【必考】

`and` / `or` **回傳的是其中一個運算元本身**，不是 `True` / `False`。規則是「**算到能決定答案就停，回傳停下來的那一個**」：

| 運算 | 規則 | 例子 |
|---|---|---|
| `a or b` | `a` 是真 → 回傳 `a`（不看 `b`）；否則回傳 `b` | `0 or "x"` → `"x"`；`3 or "x"` → `3` |
| `a and b` | `a` 是假 → 回傳 `a`（不看 `b`）；否則回傳 `b` | `0 and "x"` → `0`；`3 and "x"` → `"x"` |

```python
print(3 or "x")
print(0 or "x")
print(3 and "x")
print(0 and "x")
print("" or None)
```

<!-- output -->
```text
3
x
x
0
None
```
<!-- /output -->

**短路**：右邊根本不會執行。所以右邊就算會報錯、有副作用，只要左邊已經能決定答案，就不會發生：

```python
def check():
    print("check called")
    return True

print(False and check())
print(True or check())
print(True and check())
```

<!-- output -->
```text
False
True
check called
True
```
<!-- /output -->

常見用法：`x or 預設值` 給預設值。但它把**所有 falsy 都當成「沒給」**，`0`、`""` 也會被換掉：

```python
name = ""
print(name or "anonymous")

count = 0
print(count or 10)
```

<!-- output -->
```text
anonymous
10
```
<!-- /output -->

`0` 是合法的值時，要寫 `count if count is not None else 10`（見陷阱 4）。

`not` 則一定回傳 `True` / `False`：

```python
print(not 0, not "hi", not None)
```

<!-- output -->
```text
True False True
```
<!-- /output -->

### 6. `None`【必考】

`None` 代表「沒有值」，型別是 `NoneType`，全程式只有一個 `None` 物件。

| 重點 | 說明 |
|---|---|
| 判斷用 `is` | `if x is None:`、`if x is not None:`（第 1 章：`None` 只有一個，用 `is` 最準） |
| 它是 falsy | `if not x:` 也會讓 `None` 進去，但 `0`、`""`、`[]` 也會，意思不一樣 |
| 函式沒有 `return` | 回傳 `None`（第 5 章細講） |
| 不能拿來運算 | `None + 1` 是 `TypeError` |

```python
def greet():
    print("hi")

result = greet()
print(result)
print(result is None)
```

<!-- output -->
```text
hi
None
True
```
<!-- /output -->

`if not x` 和 `if x is None` 的差別：

```python
for x in [None, 0, "", []]:
    print(repr(x), not x, x is None)
```

<!-- output -->
```text
None True True
0 True False
'' True False
[] True False
```
<!-- /output -->

### 7. 型別轉換與 `ValueError`【必考】

| 寫法 | 結果 | 重點 |
|---|---|---|
| `int("42")`、`int(" 42 ")` | `42` | 前後空白會自動去掉 |
| `int("3.5")` | ❌ `ValueError` | `int()` 只吃「整數長相」的字串 |
| `int(float("3.5"))` | `3` | 先轉 float 再轉 int |
| `int(3.9)`、`int(-3.9)` | `3`、`-3` | **往 0 截斷**，不是四捨五入 |
| `int("abc")` | ❌ `ValueError` | |
| `float("3.5")`、`float("1e3")` | `3.5`、`1000.0` | |
| `str(42)` | `"42"` | 數字接字串前要先轉 |
| `bool("False")` | `True` | 非空字串都是真 |

```python
print(int(" 42 "))
print(int(3.9), int(-3.9))
print(int(float("3.5")))
print(float("1e3"))
print(bool("False"))
```

<!-- output -->
```text
42
3 -3
3
1000.0
True
```
<!-- /output -->

轉不過去時：

<!-- verify: error ValueError -->

```python
print(int("3.5"))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(int("3.5"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '3.5'
```
<!-- /output -->

| 錯誤 | 什麼時候 | 例子 |
|---|---|---|
| `ValueError` | **型別對，但值不對**：函式願意收字串，只是這個字串轉不了 | `int("abc")` |
| `TypeError` | **型別根本不對**：這個運算不支援這種型別 | `"3" + 4`、`None + 1` |

使用者輸入、讀檔、解析模型輸出時，轉型要包 `try` / `except ValueError`：

```python
def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_int("12"))
print(to_int("twelve"))
```

<!-- output -->
```text
12
None
```
<!-- /output -->

`float("nan")`【加分】：NaN（not a number）跟任何值都不相等，**連自己也不相等**：

```python
x = float("nan")
print(x == x)
```

<!-- output -->
```text
False
```
<!-- /output -->

### 8. `bool` 是 `int` 的子類別【加分】

`True` 就是 `1`、`False` 就是 `0`，可以直接拿來算。常用在「數符合條件的有幾個」：

```python
print(True + True)
print(isinstance(True, int))
print(sum([x > 2 for x in [1, 3, 5]]))
```

<!-- output -->
```text
2
True
2
```
<!-- /output -->

---

## 猜輸出練習

先自己猜，寫下答案再打開。由易到難，每題只測一個觀念。

**題 1.** 三種除法

```python
print(7 / 2, 7 // 2, 7 % 2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3.5 3 1
```
<!-- /output -->

`/` 是真除法；`//` 取整數商；`%` 取餘數。

</details>

**題 2.** 整除的 `/`

```python
print(6 / 2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3.0
```
<!-- /output -->

`/` **一定**回傳 float，就算剛好整除。

</details>

**題 3.** int 和 float 混合

```python
print(1 + 2.0)
print(10 // 4.0)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3.0
2.0
```
<!-- /output -->

有一邊是 float，結果就是 float，`//` 也一樣：值是整數，型別還是 float。

</details>

**題 4.** 浮點數誤差

```python
print(0.1 + 0.2 == 0.3)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
False
```
<!-- /output -->

`0.1 + 0.2` 實際是 `0.30000000000000004`。比較浮點數要用 `math.isclose`。

</details>

**題 5.** 看起來像假的真值

```python
print(bool("False"), bool(""), bool([0]))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
True False True
```
<!-- /output -->

`"False"` 是非空字串；`""` 是空字串；`[0]` 是有一個元素的 list。只看「空不空」，不看內容。

</details>

**題 6.** `or` 回傳誰

```python
print(0 or "default")
print(5 or "default")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
default
5
```
<!-- /output -->

`or` 遇到第一個真值就回傳它；`0` 是假，所以回傳 `"default"`；`5` 是真，直接回傳 `5`。

</details>

**題 7.** `and` 回傳誰

```python
print(3 and 5)
print(0 and 5)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
5
0
```
<!-- /output -->

`and` 遇到第一個假值就回傳它；都是真就回傳最後一個。`3 and 5` 回傳 `5`，`0 and 5` 停在 `0`。

</details>

**題 8.** 沒有 `return` 的函式

```python
def add(a, b):
    total = a + b

print(add(1, 2))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
None
```
<!-- /output -->

函式沒有 `return`，呼叫結果就是 `None`。算出來的 `total` 只是區域變數，函式結束就不見了。

</details>

**題 9.** 負數的 `//` 和 `%`

```python
print(-7 // 2, -7 % 2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
-4 1
```
<!-- /output -->

`-3.5` 往負無窮取整是 `-4`；再由 `-7 == (-4) * 2 + 餘數` 得到餘數 `1`。

</details>

**題 10.** 截斷 vs 地板

```python
print(int(-3.9))
print(-39 // 10)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
-3
-4
```
<!-- /output -->

`int()` 往 0 截斷（砍掉小數）→ `-3`；`//` 往負無窮取整 → `-4`。正數時兩者一樣，負數時差 1。

</details>

**題 11.** `or` 串起來

```python
print(None or [] or "x" or "y")
print(1 and [] and 3)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
x
[]
```
<!-- /output -->

第一行：`None`、`[]` 都是假，停在第一個真值 `"x"`，後面的 `"y"` 不看。第二行：`1` 是真，繼續；`[]` 是假，停下來回傳 `[]`。

</details>

**題 12.** 短路時右邊不執行

```python
def check():
    print("check called")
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
check called
True
```
<!-- /output -->

前兩行左邊就決定答案了，`check()` 沒被呼叫；第三行 `True and ...` 要看右邊，所以先印出 `check called`，再印出回傳值 `True`。

</details>

**題 13.** `0` 被當成「沒給」

```python
def make_request(retries=None):
    retries = retries or 3
    return retries

print(make_request())
print(make_request(5))
print(make_request(0))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3
5
3
```
<!-- /output -->

`0 or 3` 回傳 `3`：使用者明確說「不要重試」，卻被換成 3 次。要區分「沒給」和「給了 0」，寫 `3 if retries is None else retries`。

</details>

**題 14.** `round` 的 .5

```python
print(round(0.5), round(1.5), round(2.5))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0 2 2
```
<!-- /output -->

Python 的 `round` 用銀行家捨入：剛好 `.5` 時取到**偶數**，所以 `0.5 → 0`、`1.5 → 2`、`2.5 → 2`。

</details>

**題 15.** `bool` 拿來加總

```python
scores = [55, 80, 92, 40]
print(sum(s >= 60 for s in scores))
print(True + True + True)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
2
3
```
<!-- /output -->

`bool` 是 `int` 的子類別，`True` 就是 1。`s >= 60` 成立兩次，加起來是 2。

</details>

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** 短路能不能擋住錯誤

A

```python
print(0 and 1 / 0)
```

B

<!-- verify: error ZeroDivisionError -->

```python
print(0 or 1 / 0)
```

<details>
<summary>答案</summary>

**B 報錯，`ZeroDivisionError`**：`0` 是假，`or` 要看右邊，於是執行了 `1 / 0`。A 的 `0 and ...` 左邊是假就決定答案了，右邊不執行，回傳 `0`。

A 的輸出：

<!-- output -->
```text
0
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(0 or 1 / 0)
               ~~^~~
ZeroDivisionError: division by zero
```
<!-- /output -->

</details>

**題 2.** 小數字串轉 int

A

<!-- verify: error ValueError -->

```python
print(int("3.5"))
```

B

```python
print(int(float("3.5")))
```

<details>
<summary>答案</summary>

**A 報錯，`ValueError`**：`int()` 只接受整數長相的字串。B 先轉成 float `3.5`，再用 `int()` 往 0 截斷成 `3`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(int("3.5"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '3.5'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
3
```
<!-- /output -->

</details>

**題 3.** 字串裡的空白

A

```python
print(int(" 42 "))
```

B

<!-- verify: error ValueError -->

```python
print(int("4 2"))
```

<details>
<summary>答案</summary>

**B 報錯，`ValueError`**：`int()` 會自動去掉**前後**空白，但中間有空白就不是合法的整數。A 印出 `42`。

A 的輸出：

<!-- output -->
```text
42
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(int("4 2"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '4 2'
```
<!-- /output -->

</details>

**題 4.** `None` 參與運算

A

<!-- verify: error TypeError -->

```python
x = None
print(x + 1)
```

B

```python
x = None
print((x or 0) + 1)
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：`None` 不支援 `+`。這是型別不對，所以是 `TypeError` 不是 `ValueError`。B 先用 `x or 0` 把 `None` 換成 `0`，印出 `1`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(x + 1)
          ~~^~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
1
```
<!-- /output -->

</details>

**題 5.** 除以零的 `//`

A

```python
print(7 // 0.5)
```

B

<!-- verify: error ZeroDivisionError -->

```python
print(7 // 0)
```

<details>
<summary>答案</summary>

**B 報錯，`ZeroDivisionError`**：除數是 0。A 的除數是 `0.5`，`7 / 0.5 = 14`，有 float 參與所以是 `14.0`。

A 的輸出：

<!-- output -->
```text
14.0
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(7 // 0)
          ~~^^~~
ZeroDivisionError: integer division or modulo by zero
```
<!-- /output -->

</details>

**題 6.** 科學記號字串

A

```python
print(float("1e3"))
```

B

<!-- verify: error ValueError -->

```python
print(int("1e3"))
```

<details>
<summary>答案</summary>

**B 報錯，`ValueError`**：`int()` 不認得科學記號。`float()` 認得，A 印出 `1000.0`。

A 的輸出：

<!-- output -->
```text
1000.0
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(int("1e3"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '1e3'
```
<!-- /output -->

</details>

---

## 常見陷阱

### 陷阱 1：以為 `/` 整除就會得到 int

❌ 直覺：「`len(nums) / 2` 是 2，可以拿來當索引。」

<!-- verify: error TypeError -->

```python
nums = [10, 20, 30, 40]
mid = len(nums) / 2
print(nums[mid])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(nums[mid])
          ~~~~^^^^^
TypeError: list indices must be integers or slices, not float
```
<!-- /output -->

**為什麼錯**：`/` 一定回傳 float，`4 / 2` 是 `2.0`，而 list 的索引只能是整數。要整數就用 `//`：`mid = len(nums) // 2`。

### 陷阱 2：以為 `-7 // 2` 是 `-3`

❌ 直覺：「`//` 就是把小數點砍掉，`-3.5` 變 `-3`。」

```python
print(-7 // 2)
print(int(-7 / 2))
```

<!-- output -->
```text
-4
-3
```
<!-- /output -->

**為什麼錯**：`//` 是往**負無窮**取整（floor），`-3.5` 的 floor 是 `-4`。「砍掉小數點」是 `int()` 的行為（往 0 截斷）。

### 陷阱 3：用 `==` 比浮點數

❌ 直覺：「`0.1 * 3` 就是 `0.3`。」

```python
total = 0.1 * 3
print(total == 0.3)
print(total)
```

<!-- output -->
```text
False
0.30000000000000004
```
<!-- /output -->

**為什麼錯**：`0.1` 在二進位存不精確，算出來差一點點。比較用 `math.isclose(total, 0.3)`；金額用 `Decimal("0.1")` 或整數「分」。

### 陷阱 4：用 `x or 預設值`，結果 `0` 被換掉

❌ 直覺：「`or` 只在 `None` 的時候用預設值。」

```python
def set_temperature(t=None):
    t = t or 0.7
    return t

print(set_temperature(0))
```

<!-- output -->
```text
0.7
```
<!-- /output -->

**為什麼錯**：`or` 看的是 truthy / falsy，`0`、`0.0`、`""`、`[]` 都是假，全都會被換成預設值。呼叫模型 API 時 `temperature=0` 是常見設定，這樣寫會被偷偷改成 `0.7`。要只處理 `None`：

```python
def set_temperature(t=None):
    if t is None:
        t = 0.7
    return t

print(set_temperature(0))
```

<!-- output -->
```text
0
```
<!-- /output -->

### 陷阱 5：以為字串 `"False"` 是假

❌ 直覺：「環境變數設成 `"False"`，`if` 就不會進去。」

```python
debug = "False"
if debug:
    print("debug mode on")
```

<!-- output -->
```text
debug mode on
```
<!-- /output -->

**為什麼錯**：環境變數、設定檔讀進來都是字串，非空字串都是真。要自己比對內容：`debug = value.lower() in ("1", "true", "yes")`。

### 陷阱 6：`if x == 1 or 2:`

❌ 直覺：「意思是 x 等於 1 或等於 2。」

```python
x = 5
if x == 1 or 2:
    print("matched")
```

<!-- output -->
```text
matched
```
<!-- /output -->

**為什麼錯**：這行被讀成 `(x == 1) or 2`。`x == 1` 是 `False`，`or` 就回傳 `2`，而 `2` 是真，所以**永遠成立**。要寫 `x == 1 or x == 2`，或 `x in (1, 2)`。

### 陷阱 7：以為 `int()` 會四捨五入

❌ 直覺：「`int(2.9)` 是 3。」

```python
print(int(2.9))
print(round(2.9))
```

<!-- output -->
```text
2
3
```
<!-- /output -->

**為什麼錯**：`int()` 直接把小數部分丟掉（往 0 截斷）。要四捨五入用 `round()`，但注意 `.5` 會取偶數。

---

## 面試追問鏈

**Q1：`/` 和 `//` 差在哪？**

答：`/` 是真除法，一定回傳 float；`//` 是地板除法，往負無窮取整，兩邊都是 int 時回傳 int。

- 追問：`-7 // 2` 是多少？→ `-4`。`-3.5` 往負無窮取整是 `-4`，不是 `-3`。
- 追問：`-7 % 2` 呢？→ `1`。Python 的 `%` 結果符號跟著除數，而且永遠滿足 `a == (a // b) * b + a % b`。
- 追問：`int(-3.5)` 和 `-7 // 2` 一樣嗎？→ 不一樣。`int()` 往 0 截斷得 `-3`，`//` 往負無窮得 `-4`。

**Q2：為什麼 `0.1 + 0.2 != 0.3`？**

答：float 用二進位的 IEEE 754 格式存，`0.1` 在二進位是無限循環小數，只能存一個近似值，誤差加起來就不剛好等於 `0.3`。

- 追問：那要怎麼比較兩個浮點數？→ `math.isclose(a, b)`，或判斷 `abs(a - b)` 小於一個容許誤差。
- 追問：處理金額要怎麼做？→ 用 `decimal.Decimal`，而且要從字串建立 `Decimal("0.1")`；或全部用整數的「分」來算。
- 追問：`round(2.5)` 是多少？→ `2`。Python 用銀行家捨入，`.5` 取到偶數。

**Q3：Python 裡哪些值是 falsy？**

答：`False`、`None`、數字的零（`0`、`0.0`），以及空的容器（`""`、`[]`、`()`、`{}`、`set()`、`range(0)`）。其他都是 truthy。

- 追問：`bool("False")`、`bool([0])` 是什麼？→ 都是 `True`。非空字串、非空 list 就是真，不看內容。
- 追問：`if lst:` 和 `if len(lst) > 0:` 哪個好？→ 效果一樣，`if lst:` 是比較 Pythonic 的寫法。
- 追問：`if not x:` 和 `if x is None:` 一樣嗎？→ 不一樣。`not x` 對 `0`、`""`、`[]` 也成立；只想處理「沒有值」時要用 `is None`。

**Q4：`and` / `or` 回傳什麼？什麼是短路？**

答：回傳其中一個運算元本身，不一定是 `True` / `False`。`or` 回傳第一個真值，都沒有就回傳最後一個；`and` 回傳第一個假值，都是真就回傳最後一個。短路是左邊已經決定結果時，右邊不會被執行。

- 追問：短路有什麼實際用途？→ 先檢查再使用，例如 `if user and user.is_active:`，`user` 是 `None` 時就不會去讀屬性而報錯。
- 追問：`x = value or "default"` 有什麼風險？→ `0`、`""`、`[]` 這些合法的值也會被換成預設值；只想處理 `None` 要寫 `value if value is not None else "default"`。
- 追問：`if x == 1 or 2:` 有什麼問題？→ 被解讀成 `(x == 1) or 2`，`2` 是真，所以永遠成立。要寫 `x in (1, 2)`。

**Q5：`None` 是什麼？怎麼判斷？**

答：`None` 代表沒有值，是 `NoneType` 唯一的物件。判斷用 `x is None`。

- 追問：為什麼用 `is` 不用 `==`？→ `None` 只有一個，`is` 直接比身分最快也最準；`==` 可能被自訂類別的 `__eq__` 改掉意思。
- 追問：什麼時候會「不小心」拿到 `None`？→ 函式忘了 `return`、`list.sort()` 這類原地修改的方法、`dict.get()` 找不到 key 的時候。
- 追問：`None`、`0`、`""` 有什麼不同？→ 三個都是 falsy，但意思不同：`None` 是沒有值，`0` 是數量為零，`""` 是空字串。

**Q6：`int("3.5")` 會怎樣？為什麼是 `ValueError` 不是 `TypeError`？**

答：會報 `ValueError`。`int()` 願意接受字串，型別沒錯，只是這個字串的內容不是合法的整數。`TypeError` 是型別本身不支援這個操作，例如 `"3" + 4`。

- 追問：那要怎麼把 `"3.5"` 轉成整數？→ `int(float("3.5"))` 得到 `3`；要四捨五入就 `round(float("3.5"))`。
- 追問：`int(3.9)` 是多少？→ `3`，往 0 截斷，不是四捨五入。
- 追問：使用者輸入不一定是數字，怎麼安全地轉？→ 用 `try` / `except ValueError` 包起來，失敗時回傳預設值或請使用者重新輸入。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：Python 的三種除法差在哪？負七雙斜線二是多少？

Python 有三種除法，斜線是真除法，一定回傳 float，雙斜線是地板除法，百分比是取餘數。雙斜線是往負無窮取整，不是把小數砍掉，所以負數的結果會跟直覺不同。例如負七雙斜線二是負四，負七取餘數二是一。

面試官：整數和浮點數有什麼不同？

Python 的整數沒有上限，可以算到很大的數字；浮點數則有精度限制。整數和浮點數一起運算，結果一定是浮點數。例如一加二點零是三點零，十雙斜線四點零也是二點零。

面試官：為什麼零點一加零點二不等於零點三？

零點一加零點二不等於零點三，因為浮點數是用二進位存的，零點一存不精確，誤差加起來就差一點點。所以比較浮點數我會用 math 的 isclose，不用雙等號。如果是金額，我會用字串建立 Decimal，或全部換成整數的分來算。

面試官：Python 裡哪些值會被當成假？

在 if 裡會被當成假的值只有幾種：False、None、數字零，還有空字串、空 list、空 dict 這些空容器，其他全部是真。重點是只看空不空，不看內容。所以字串 False 和裝了一個零的 list 都是真。

面試官：and 和 or 回傳的是什麼？什麼是短路？

and 和 or 回傳的是其中一個運算元本身，不一定是 True 或 False，而且會短路。or 回傳第一個真值，and 回傳第一個假值，結果確定了右邊就不執行。例如零 or 預設值會回傳預設值，但這也代表零會被當成沒給值。

面試官：None 是什麼？要怎麼判斷？

None 代表沒有值，整個程式只有一個 None 物件，所以判斷要用 is None。它和零、空字串一樣是假值，但意思不同，只想處理沒有值的情況就不能用 if not。最常不小心拿到 None 的情況，是函式忘了寫 return。

面試官：型別轉換失敗會怎樣？什麼時候是 ValueError、什麼時候是 TypeError？

型別轉換失敗時，如果是型別對但內容不對，會報 ValueError，例如 int 轉字串三點五或字串 abc。如果是型別根本不支援，像字串加數字，才是 TypeError。另外 int 轉浮點數是往零截斷，int 三點九是三，不是四捨五入。

面試官：True 加 True 是多少？為什麼？

bool 是 int 的子類別，True 就是一，False 就是零，可以直接拿來加總。這讓我們可以用 sum 加上條件判斷，算出符合條件的有幾個。例如分數列表裡及格的人數，就是把每個分數大於等於六十的結果加起來。

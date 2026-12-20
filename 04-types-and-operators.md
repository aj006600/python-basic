# 第 4 章 型別與運算【必考】

> **一句話重點**：`/` 一定回傳 float、`//` 往負無窮取整；浮點數有誤差，不能用 `==` 比；`and` / `or` 回傳的是**運算元本身**而不是 `True` / `False`，而且會短路；轉型失敗是 `ValueError`，型別根本不能這樣用才是 `TypeError`。看到運算題先問三件事：兩邊是什麼型別，結果會是 `int` 還是 `float`？有負數嗎（`//` 和 `%` 的答案會跟直覺不同）？`and` / `or` 會停在哪一個運算元，那個運算元本身是什麼？

---

## 4.1 `/`、`//`、`%`【必考】

<details>
<summary>觀念說明</summary>

| 運算子 | 名稱 | 結果 | 例子 |
|---|---|---|---|
| `/` | 真除法 | **一定是 float**，就算整除也一樣 | `6 / 2` → `3.0` |
| `//` | 地板除法（floor division） | 往**負無窮**取整；兩邊都是 int 才是 int | `7 // 2` → `3` |
| `%` | 取餘數（modulo） | 符號跟著**除數**（右邊那個） | `7 % 3` → `1` |

正數的時候都很直覺（題 1）。負數才是考點：`//` 是**往負無窮（往左）取整**，不是「把小數點砍掉」。題 2 的 `-7 // 2` 和 `int(-7 / 2)`：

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

`%` 實際常用在判斷奇偶（`n % 2`）和循環索引（`i % len(nums)`）。

</details>

**題 1**（猜輸出）三種除法

```python
print(7 / 2, 7 // 2, 7 % 2)
print(6 / 2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3.5 3 1
3.0
```
<!-- /output -->

`/` 是真除法，**一定**回傳 float，就算剛好整除；`//` 取整數商；`%` 取餘數。

</details>

**題 2**（猜輸出）負數的 `//`、`%` 和 `int()`

```python
print(-7 // 2, -7 % 2)
print(int(-7 / 2))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
-4 1
-3
```
<!-- /output -->

`-3.5` 往負無窮取整是 `-4`；再由 `-7 == (-4) * 2 + 餘數` 得到餘數 `1`。`int()` 往 0 截斷（砍掉小數）→ `-3`。正數時兩者一樣，負數時差 1。

</details>

**題 3**（A 和 B 哪個會報錯）`/` 的結果拿來當索引

A

<!-- verify: error TypeError -->

```python
nums = [10, 20, 30, 40]
mid = len(nums) / 2
print(nums[mid])
```

B

```python
nums = [10, 20, 30, 40]
mid = len(nums) // 2
print(nums[mid])
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：`/` 一定回傳 float，`4 / 2` 是 `2.0`，而 list 的索引只能是整數。要整數就用 `//`，B 的 `mid` 是 `2`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(nums[mid])
          ~~~~^^^^^
TypeError: list indices must be integers or slices, not float
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
30
```
<!-- /output -->

</details>

**題 4**（A 和 B 哪個會報錯）除以零的 `//`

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

**口答**：Python 的三種除法差在哪？負七雙斜線二是多少？

<details>
<summary>20 秒口答與追問</summary>

Python 有三種除法，斜線是真除法，一定回傳 float，雙斜線是地板除法，百分比是取餘數。雙斜線是往負無窮取整，不是把小數砍掉，所以負數的結果會跟直覺不同。例如負七雙斜線二是負四，負七取餘數二是一。

</details>

---

## 4.2 整數與浮點數【必考】

<details>
<summary>觀念說明</summary>

| | `int` | `float` |
|---|---|---|
| 範圍 | **沒有上限**，要多大有多大 | 約 ±1.8e308，有精度限制（約 15–17 位有效數字） |
| 精確嗎 | 精確 | 不一定（二進位表示不了大部分小數） |
| 混合運算 | `int` 和 `float` 運算 → 結果是 `float` | |

```python
print(2 ** 100)
```

<!-- output -->
```text
1267650600228229401496703205376
```
<!-- /output -->

</details>

**題 5**（猜輸出）int 和 float 混合

```python
print(1 + 2.0)
print(10 // 4.0)
print(1 == 1.0)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
3.0
2.0
True
```
<!-- /output -->

有一邊是 float，結果就是 float，`//` 也一樣：值是整數，型別還是 float。`1 == 1.0` 是 `True`：值相等就相等，不管型別。

</details>

**口答**：整數和浮點數有什麼不同？

<details>
<summary>20 秒口答與追問</summary>

Python 的整數沒有上限，可以算到很大的數字；浮點數則有精度限制。整數和浮點數一起運算，結果一定是浮點數。例如一加二點零是三點零，十雙斜線四點零也是二點零。

</details>

---

## 4.3 `0.1 + 0.2` 與浮點數比較【必考】

<details>
<summary>觀念說明</summary>

電腦用二進位（IEEE 754 格式）存小數，`0.1` 就像十進位的 `1/3` 一樣**寫不完**，只能存一個很接近的值。兩個誤差加在一起，就不剛好等於 `0.3`（題 6）。`Decimal(0.1)` 可以看到 `0.1` 實際存的值：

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

`round` 有兩個意外【加分】：`.5` 會取到**偶數**（銀行家捨入），而且 `round(2.675, 2)` 因為浮點誤差會得到 `2.67`（題 7）。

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

</details>

**題 6**（猜輸出）浮點數誤差

```python
print(0.1 + 0.2 == 0.3)
print(0.1 + 0.2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
False
0.30000000000000004
```
<!-- /output -->

`0.1 + 0.2` 實際是 `0.30000000000000004`。比較浮點數要用 `math.isclose`。

</details>

**題 7**（猜輸出）`round` 的 .5

```python
print(round(0.5), round(1.5), round(2.5))
print(round(2.675, 2))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0 2 2
2.67
```
<!-- /output -->

Python 的 `round` 用銀行家捨入：剛好 `.5` 時取到**偶數**，所以 `0.5 → 0`、`1.5 → 2`、`2.5 → 2`。`2.675` 在二進位存成比 2.675 小一點的值，所以捨成 `2.67`。

</details>

**口答**：為什麼零點一加零點二不等於零點三？

<details>
<summary>20 秒口答與追問</summary>

零點一加零點二不等於零點三，因為浮點數是用二進位存的，零點一存不精確，誤差加起來就差一點點。所以比較浮點數我會用 math 的 isclose，不用雙等號。如果是金額，我會用字串建立 Decimal，或全部換成整數的分來算。

</details>

---

## 4.4 真值與假值（truthy / falsy）【必考】

<details>
<summary>觀念說明</summary>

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

最常被考的是「看起來像假，其實是真」的值（題 8）：

| 值 | truthy？ | 為什麼 |
|---|:---:|---|
| `"False"`、`"0"` | ✅ | 非空字串，內容是什麼不重要 |
| `" "` | ✅ | 有一個空白字元，不是空字串 |
| `[0]`、`[[]]` | ✅ | list 裡有一個元素，不是空 list |

環境變數、設定檔讀進來都是字串，設成 `"False"` 也是真值，`if` 照樣會進去。要自己比對內容：`debug = value.lower() in ("1", "true", "yes")`。

</details>

**題 8**（猜輸出）看起來像假的真值

```python
print(bool("False"), bool(""), bool([0]))
print(bool("0"), bool(" "), bool([[]]))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
True False True
True True True
```
<!-- /output -->

`"False"`、`"0"`、`" "` 都是非空字串；`""` 是空字串；`[0]`、`[[]]` 是有一個元素的 list。只看「空不空」，不看內容。

</details>

**口答**：Python 裡哪些值會被當成假？

<details>
<summary>20 秒口答與追問</summary>

在 if 裡會被當成假的值只有幾種：False、None、數字零，還有空字串、空 list、空 dict 這些空容器，其他全部是真。重點是只看空不空，不看內容。所以字串 False 和裝了一個零的 list 都是真。

- 追問：`if lst:` 和 `if len(lst) > 0:` 哪個好？→ 效果一樣，`if lst:` 是比較 Pythonic 的寫法。

</details>

---

## 4.5 `and` / `or` 的回傳值與短路【必考】

<details>
<summary>觀念說明</summary>

`and` / `or` **回傳的是其中一個運算元本身**，不是 `True` / `False`。規則是「**算到能決定答案就停，回傳停下來的那一個**」：

| 運算 | 規則 | 例子 |
|---|---|---|
| `a or b` | `a` 是真 → 回傳 `a`（不看 `b`）；否則回傳 `b` | `0 or "x"` → `"x"`；`3 or "x"` → `3` |
| `a and b` | `a` 是假 → 回傳 `a`（不看 `b`）；否則回傳 `b` | `0 and "x"` → `0`；`3 and "x"` → `"x"` |

容易答錯的原因：很多語言的邏輯運算子回傳布林值，而在 `if` 裡結果只拿來判斷真假，所以沒注意到它回傳的其實是運算元。

**短路**：右邊根本不會執行。所以右邊就算會報錯、有副作用，只要左邊已經能決定答案，就不會發生（題 11、題 12）。

常見用法：`x or 預設值` 給預設值。但它把**所有 falsy 都當成「沒給」**，`0`、`""` 也會被換掉（題 13）。`0` 是合法的值時，要寫 `count if count is not None else 10`。

`and` / `or` 的優先順序比 `==` 低，`x == 1 or 2` 會被讀成 `(x == 1) or 2`（題 14）。

`not` 則一定回傳 `True` / `False`：

```python
print(not 0, not "hi", not None)
```

<!-- output -->
```text
True False True
```
<!-- /output -->

</details>

**題 9**（猜輸出）`and` / `or` 回傳誰

```python
print(0 or "default")
print(5 or "default")
print("" or None)
print(3 and 5)
print(0 and 5)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
default
5
None
5
0
```
<!-- /output -->

`or` 遇到第一個真值就回傳它，都是假就回傳最後一個：`0` 是假，所以回傳 `"default"`；`5` 是真，直接回傳 `5`；`""` 和 `None` 都是假，回傳 `None`。`and` 遇到第一個假值就回傳它，都是真就回傳最後一個：`3 and 5` 回傳 `5`，`0 and 5` 停在 `0`。

</details>

**題 10**（猜輸出）`or` 串起來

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

**題 11**（猜輸出）短路時右邊不執行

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

**題 12**（A 和 B 哪個會報錯）短路能不能擋住錯誤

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

**題 13**（猜輸出）`0` 被當成「沒給」

```python
def set_temperature(t=None):
    t = t or 0.7
    return t

print(set_temperature())
print(set_temperature(0.2))
print(set_temperature(0))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0.7
0.2
0.7
```
<!-- /output -->

`0 or 0.7` 回傳 `0.7`：`or` 看的是 truthy / falsy，`0`、`0.0`、`""`、`[]` 都是假，全都會被換成預設值。呼叫模型 API 時 `temperature=0` 是常見設定，這樣寫會被偷偷改成 `0.7`。要區分「沒給」和「給了 0」，只處理 `None`：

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

</details>

**題 14**（猜輸出）`if x == 1 or 2:`

```python
x = 5
if x == 1 or 2:
    print("matched")
print(x == 1 or 2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
matched
2
```
<!-- /output -->

這行被讀成 `(x == 1) or 2`。`x == 1` 是 `False`，`or` 就回傳 `2`，而 `2` 是真，所以**永遠成立**。要寫 `x == 1 or x == 2`，或 `x in (1, 2)`。

</details>

**口答**：and 和 or 回傳的是什麼？什麼是短路？

<details>
<summary>20 秒口答與追問</summary>

and 和 or 回傳的是其中一個運算元本身，不一定是 True 或 False，而且會短路。or 回傳第一個真值，and 回傳第一個假值，結果確定了右邊就不執行。例如零 or 預設值會回傳預設值，但這也代表零會被當成沒給值。

- 追問：短路有什麼實際用途？→ 先檢查再使用，例如 `if user and user.is_active:`，`user` 是 `None` 時就不會去讀屬性而報錯。

</details>

---

## 4.6 `None`【必考】

<details>
<summary>觀念說明</summary>

`None` 代表「沒有值」，型別是 `NoneType`，全程式只有一個 `None` 物件。

| 重點 | 說明 |
|---|---|
| 判斷用 `is` | `if x is None:`、`if x is not None:`（第 1 章：`None` 只有一個，用 `is` 最準） |
| 它是 falsy | `if not x:` 也會讓 `None` 進去，但 `0`、`""`、`[]` 也會，意思不一樣 |
| 函式沒有 `return` | 回傳 `None`（[第 5 章](05-control-flow-and-functions.md)細講） |
| 不能拿來運算 | `None + 1` 是 `TypeError`（題 15） |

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

</details>

**題 15**（A 和 B 哪個會報錯）`None` 參與運算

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

**口答**：None 是什麼？要怎麼判斷？

<details>
<summary>20 秒口答與追問</summary>

None 代表沒有值，整個程式只有一個 None 物件，所以判斷要用 is None。它和零、空字串一樣是假值，但意思不同，只想處理沒有值的情況就不能用 if not。最常不小心拿到 None 的情況，是函式忘了寫 return。

- 追問：為什麼用 `is` 不用 `==`？→ `None` 只有一個，`is` 直接比身分最快也最準；`==` 可能被自訂類別的 `__eq__` 改掉意思。

</details>

---

## 4.7 型別轉換與 `ValueError`【必考】

<details>
<summary>觀念說明</summary>

| 寫法 | 結果 | 重點 |
|---|---|---|
| `int("42")`、`int(" 42 ")` | `42` | 前後空白會自動去掉 |
| `int("3.5")` | ❌ `ValueError` | `int()` 只吃「整數長相」的字串 |
| `int(float("3.5"))` | `3` | 先轉 float 再轉 int |
| `int(3.9)`、`int(-3.9)` | `3`、`-3` | **往 0 截斷**，不是四捨五入（要四捨五入用 `round()`） |
| `int("abc")` | ❌ `ValueError` | |
| `float("3.5")`、`float("1e3")` | `3.5`、`1000.0` | |
| `str(42)` | `"42"` | 數字接字串前要先轉 |
| `bool("False")` | `True` | 非空字串都是真 |

```python
print(int(3.9), int(-3.9))
print(round(3.9))
```

<!-- output -->
```text
3 -3
4
```
<!-- /output -->

轉不過去時是 `ValueError`（題 16–18），和 `TypeError` 的差別：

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

</details>

**題 16**（A 和 B 哪個會報錯）小數字串轉 int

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

**題 17**（A 和 B 哪個會報錯）字串裡的空白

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

**題 18**（A 和 B 哪個會報錯）科學記號字串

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

**口答**：型別轉換失敗會怎樣？什麼時候是 ValueError、什麼時候是 TypeError？

<details>
<summary>20 秒口答與追問</summary>

型別轉換失敗時，如果是型別對但內容不對，會報 ValueError，例如 int 轉字串三點五或字串 abc。如果是型別根本不支援，像字串加數字，才是 TypeError。另外 int 轉浮點數是往零截斷，int 三點九是三，不是四捨五入。

</details>

---

## 4.8 `bool` 是 `int` 的子類別【加分】

<details>
<summary>觀念說明</summary>

`True` 就是 `1`、`False` 就是 `0`，可以直接拿來算。常用在「數符合條件的有幾個」（題 19）。

</details>

**題 19**（猜輸出）`bool` 拿來加總

```python
scores = [55, 80, 92, 40]
print(sum(s >= 60 for s in scores))
print(True + True + True)
print(isinstance(True, int))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
2
3
True
```
<!-- /output -->

`bool` 是 `int` 的子類別，`True` 就是 1。`s >= 60` 成立兩次，加起來是 2。

</details>

**口答**：True 加 True 是多少？為什麼？

<details>
<summary>20 秒口答與追問</summary>

bool 是 int 的子類別，True 就是一，False 就是零，可以直接拿來加總。這讓我們可以用 sum 加上條件判斷，算出符合條件的有幾個。例如分數列表裡及格的人數，就是把每個分數大於等於六十的結果加起來。

</details>

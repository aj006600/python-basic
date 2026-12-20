# Python 面試小抄

> 面試前 10 分鐘看這一頁。細節在各章，錯誤訊息是 Python 3.13 的真實輸出。

## 1. 看到程式先問兩件事

| 問題 | 判斷方式 |
|---|---|
| 這行是**改物件**，還是**換貼名字**？ | `名字 = ...` 是換貼（其他名字不受影響）；`名字.append()`、`名字[i] = ...`、list 的 `+=` 是改物件（所有指向它的名字都看得到） |
| 這個物件**可變**嗎？ | 可變：`list`、`dict`、`set`、自訂物件。不可變：`int`、`float`、`bool`、`str`、`tuple`、`None` |

| 複製方式 | 外層新的？ | 內層新的？ |
|---|:---:|:---:|
| `b = a` | ❌ | ❌ |
| `a.copy()`、`a[:]`、`list(a)` | ✅ | ❌（巢狀的內層還是共用） |
| `copy.deepcopy(a)` | ✅ | ✅ |

三個經典：`[[0] * 3] * 3` 三列是同一個 list → 用 `[[0] * 3 for _ in range(3)]`；預設參數 `def f(x=[])` 只建立一次 → 用 `x=None`；`==` 比值、`is` 比同一個物件（只用在 `is None`）。

## 2. 容器比較表

| | `list` | `tuple` | `set` | `dict` | `str` |
|---|---|---|---|---|---|
| 寫法 | `[1, 2]` | `(1, 2)`、單元素 `(1,)` | `{1, 2}`，空的是 `set()` | `{"a": 1}`，空的是 `{}` | `"ab"` |
| 有順序 | ✅ | ✅ | ❌ | ✅（插入順序，3.7+） | ✅ |
| 能改 | ✅ | ❌ | ✅（`add`、`remove`） | ✅（`d[k] = v`、`del d[k]`） | ❌（方法都回傳新字串） |
| 能重複 | ✅ | ✅ | ❌（自動去重） | key 不能，value 能 | ✅ |
| 怎麼取值 | 索引、切片 | 索引、切片、解包 | 不能索引，用 `in` 或迭代 | `d[key]`、`d.get(key)` | 索引、切片 |
| 能當 dict key / set 元素 | ❌ | ✅（裡面也都不可變時） | ❌（`frozenset` 可以） | ❌ | ✅ |
| `x in 容器` | O(n) | O(n) | **O(1)** | **O(1)**（查 key） | O(n)（查子字串） |

## 3. 原地修改、回傳 None 的方法

```python
nums = [3, 1, 2]
print(nums.sort(), nums.append(4), nums.reverse())
print(nums)
print(sorted([3, 1, 2]), nums.pop(), nums)
```

<!-- output -->
```text
None None None
[4, 3, 2, 1]
[1, 2, 3] 1 [4, 3, 2]
```
<!-- /output -->

| 型別 | 原地修改、回傳 `None` | 不修改原物件 | 原地修改，但有回傳值 |
|---|---|---|---|
| `list` | `append` `extend` `insert` `remove` `sort` `reverse` `clear` | `sorted(x)`、`reversed(x)`（iterator）、`x + y`、`x[:]`、`x.copy()` | `pop()` 回傳被移除的元素 |
| `dict` | `update` `clear` | `d.copy()`、`d.get(k)`、`d \| other` | `pop(k)` 回傳值、`setdefault(k, v)` 回傳值 |
| `set` | `add` `update` `remove` `discard` `clear` | `a \| b`、`a & b`、`a - b`、`a.union(b)` | `pop()` |
| `str` | 沒有（不可變） | `upper` `lower` `strip` `replace` `split` `join`… 全部回傳新字串 | |

**要記的錯**：`x = nums.sort()` → `x` 是 `None`；`s.upper()` 沒接回來 → `s` 沒變。

## 4. 切片規則

`a[start:stop:step]`：**含頭不含尾**；省略 `start` 從頭、省略 `stop` 到尾；負數從尾巴數；`step` 為負就倒著走。

```python
a = [0, 1, 2, 3, 4]
print(a[1:3], a[:2], a[-2:], a[::2])
print(a[::-1], a[4:1:-1], a[3:1], a[1:100])
```

<!-- output -->
```text
[1, 2] [0, 1] [3, 4] [0, 2, 4]
[4, 3, 2, 1, 0] [4, 3, 2] [] [1, 2, 3, 4]
```
<!-- /output -->

- **切片越界不報錯**（`a[1:100]` 自動截斷、`a[3:1]` 回傳 `[]`），**取單一元素越界報 `IndexError`**（`a[5]`）。
- 切片回傳**新的** list（淺複製）；`a[:] = [...]` 是原地換掉內容。
- 字串、tuple 切片一樣規則，回傳新字串、新 tuple。

## 5. Debug 答題四步驟

| 步驟 | 看哪裡 | 要講出來的話 |
|---|---|---|
| 1. 這是什麼錯 | traceback **最後一行**：錯誤類型 + 訊息 | 「這是 TypeError，意思是 None 不能取索引。」 |
| 2. 發生在哪一行 | 最後一個 `File "...", line N` 和 `^^^` | 「發生在第 3 行的 `x[0]`。」 |
| 3. 真正的原因在哪一行 | 往上追：**這個值是從哪裡來的？**必要時往上看呼叫過程 | 「`x` 是第 2 行 `nums.sort()` 的回傳值，`sort()` 原地排序、回傳 `None`。」 |
| 4. 怎麼改 | 至少兩種：修正來源、或改用別的寫法，並說明差別 | 「改成 `nums.sort()` 後直接用 `nums`，或用 `x = sorted(nums)`。」 |

**報錯的那一行不一定是寫錯的那一行**：看到 `None`、`KeyError`、`UnboundLocalError` 時，先往上找值是在哪裡產生的。

## 6. 常見錯誤對照表

| 錯誤 | 典型訊息（3.13） | 一句提醒 |
|---|---|---|
| `SyntaxError` | `expected ':'`、`invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | 程式還沒開始跑就失敗；看 `^` 指的位置和它的**上一行**，常是少冒號、括號沒關、少逗號、`if` 裡寫成 `=` |
| `IndentationError` | `expected an indented block after 'if' statement on line 1`、`unexpected indent` | 冒號後面要縮排、同一層要對齊；不要混用 tab 和空白 |
| `NameError` | `name 'cnt' is not defined. Did you mean: 'int'?` | 拼錯、還沒定義就用、在別的作用域定義、被 `del` 過、忘了 `import` |
| `TypeError`（字串加數字） | `can only concatenate str (not "int") to str` | 用 f-string 或 `str(n)`，Python 不會自動轉型 |
| `TypeError`（None 取索引） | `'NoneType' object is not subscriptable` | 往上找是誰回傳了 `None`：`sort()`、`append()`、忘了 `return` 的函式 |
| `TypeError`（不能呼叫） | `'int' object is not callable` | 變數名稱蓋掉了函式：`sum = 0`、`list = [...]`、`max = ...` |
| `TypeError`（少傳參數） | `f() missing 1 required positional argument: 'b'` | 對照函式定義的參數數量；用類別直接呼叫 method（`A.m()`）會變成少傳 `self` |
| `TypeError`（unhashable） | `unhashable type: 'list'` | dict 的 key、set 的元素要不可變：list 改成 tuple |
| `ValueError` | `invalid literal for int() with base 10: 'abc'`、`too many values to unpack (expected 2)` | 型別對但值不對；轉型前先檢查或 `try/except`，解包要數量一致 |
| `IndexError` | `list index out of range`、`pop from empty list` | 最大索引是 `len - 1`，注意空 list；切片不會報這個錯 |
| `KeyError` | `'b'` | key 不存在（打錯字、沒初始化、外部資料缺欄位）：用 `d.get(k, 預設)` 或先 `if k in d` |
| `AttributeError` | `'list' object has no attribute 'push'`、`'NoneType' object has no attribute 'append'` | 方法名稱拼錯、用了別的語言的方法名（`push` 是 JavaScript），或型別不對；`NoneType` 開頭就是往上找 `None` 從哪來 |
| `ZeroDivisionError` | `division by zero`（`//` 和 `%` 的訊息不同） | 除之前檢查分母，特別是空 list 算平均 |
| `UnboundLocalError` | `cannot access local variable 'count' where it is not associated with a value` | 函式裡只要有賦值（含 `+=`），那個名字就是區域變數；改用參數傳入 + `return`，或 `global` / `nonlocal` |
| `RecursionError` | `maximum recursion depth exceeded` | 檢查終止條件（base case）有沒有寫、會不會走到 |
| `ModuleNotFoundError` | `No module named 'reqeusts'` | 拼錯、沒安裝、或裝到別的環境：確認 venv 和 `python -m pip` |
| `FileNotFoundError` | `[Errno 2] No such file or directory: 'data.txt'` | 相對路徑是相對於「執行時的目錄」，不是程式檔所在的目錄 |
| `RuntimeError` | `dictionary changed size during iteration` | 迭代 dict 時不能增刪 key：迭代 `list(d)` 的複本，或用 comprehension 建新 dict |

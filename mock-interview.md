# 模擬面試題庫（40 題）

> 用法：先看題目、自己講出答案，再展開「參考解答」對照。猜輸出題先把輸出寫下來；Debug 題照「這是什麼錯 → 發生在哪一行 → 真正的原因在哪一行 → 怎麼改」的順序講。每題都包含**參考解答**（程式都用 Python 3.13 實際跑過）、**評分重點**（面試官在聽什麼）、**追問**、**20 秒口答**。

| 類型 | 題號 | 怎麼練 |
|---|---|---|
| [猜輸出](#猜輸出) | Q1–Q13 | 寫下完整輸出（包含換行），再說為什麼 |
| [哪個報錯](#哪個報錯) | Q14–Q21 | 說出哪個報錯、是哪一種錯、另一個印出什麼 |
| [Debug](#debug) | Q22–Q30 | 看錯誤訊息講出四步驟，至少給兩種改法 |
| [口答](#口答) | Q31–Q40 | 對著空氣講，控制在 20 秒，再對照 20 秒口答 |

模擬一面的方式：每種類型各抽 2–3 題，請朋友扮演主管，照「追問」一路問下去。

---

## 猜輸出

### Q1. 切片的邊界

**類型**：猜輸出 · **範圍**：[第 2 章 list](02-list.md)

**題目**：下面的程式會印出什麼？

```python
nums = [10, 20, 30, 40, 50]
print(nums[1:3])
print(nums[-2:])
print(nums[::2])
print(nums[3:100])
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
[20, 30]
[40, 50]
[10, 30, 50]
[40, 50]
```
<!-- /output -->

- `nums[1:3]`：含頭不含尾，拿索引 1、2。
- `nums[-2:]`：從倒數第 2 個拿到最後。
- `nums[::2]`：step 是 2，每隔一個拿一個。
- `nums[3:100]`：切片的結尾超過長度不會報錯，拿到最後為止。

**評分重點**

- 含頭不含尾講得出來。
- 知道切片越界**不會**報錯，只是拿到能拿的部分。

**追問**

- `nums[100]` 會怎樣？→ `IndexError: list index out of range`。取單一元素越界會報錯，切片不會。
- `nums[3:1]` 呢？→ `[]`。step 是正的時，起點在終點後面就是空的。
- `nums[::-1]` 是什麼？會改到 `nums` 嗎？→ 反轉後的**新** list，`nums` 不變。

**20 秒口答**

切片是含頭不含尾，所以一到三拿到索引一和二，也就是二十和三十。負二冒號是最後兩個，兩個冒號二是每隔一個拿一個。最後一個結尾超過長度，切片不會報錯，只拿到最後，這點和取單一元素越界會報 IndexError 不一樣。

</details>

### Q2. sort 的回傳值

**類型**：猜輸出 · **範圍**：[第 2 章 list](02-list.md)

**題目**：下面的程式會印出什麼？

```python
nums = [3, 1, 2]
result = nums.sort()
print(result)
print(nums)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
None
[1, 2, 3]
```
<!-- /output -->

`sort()` 是**原地**排序，直接改 `nums`，回傳 `None`。

**評分重點**

- 第一行是 `None`，不是排好的 list。
- 能說出「原地修改的方法回傳 `None`」這個通則。

**追問**

- 想拿到排好的新 list、又不動原本的呢？→ `sorted(nums)`。
- 還有哪些方法也是原地修改、回傳 `None`？→ list 的 `append`、`extend`、`insert`、`remove`、`reverse`、`clear`，dict 的 `update`，set 的 `add`。
- 要由大到小？→ `nums.sort(reverse=True)` 或 `sorted(nums, reverse=True)`。

**20 秒口答**

會先印 None，再印排好的一二三。因為 list 的 sort 是原地排序，直接改原本的 list，回傳值是 None。如果要拿到新的排序結果又不動原本的資料，我會用 sorted。

</details>

### Q3. dict 的 get

**類型**：猜輸出 · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：下面的程式會印出什麼？

```python
stock = {"apple": 3}
print(stock.get("banana"))
print(stock.get("banana", 0))
print(len(stock))
print(stock["apple"])
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
None
0
1
3
```
<!-- /output -->

`get` 找不到 key 時回傳 `None` 或你給的預設值，**不會報錯，也不會新增 key**，所以長度還是 1。

**評分重點**

- 知道 `get` 找不到回傳 `None`，不是報錯。
- 知道 `get` 不會把 key 加進 dict。

**追問**

- 改成 `stock["banana"]` 呢？→ `KeyError: 'banana'`。
- 想要「找不到就放一個預設值進去」？→ `stock.setdefault("banana", 0)`，或用 `collections.defaultdict`。
- 什麼時候該用中括號、什麼時候用 `get`？→ key 一定要存在（不存在代表 bug）用中括號，讓錯誤早點爆出來；key 本來就可能沒有，用 `get` 給預設值。

**20 秒口答**

前兩行分別印 None 和零，因為 get 找不到 key 時回傳 None 或我給的預設值，不會報錯。get 也不會新增 key，所以長度還是一。如果用中括號取一個不存在的 key，就會丟出 KeyError。

</details>

### Q4. 三種除法

**類型**：猜輸出 · **範圍**：[第 4 章 型別與運算](04-types-and-operators.md)

**題目**：下面的程式會印出什麼？

```python
print(7 / 2)
print(7 // 2)
print(-7 // 2)
print(7 % 3, -7 % 3)
print(6 / 2)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
3.5
3
-4
1 2
3.0
```
<!-- /output -->

| 運算 | 規則 |
|---|---|
| `/` | 一定回傳 `float`，所以 `6 / 2` 是 `3.0` |
| `//` | 向下取整（往負無限大），所以 `-7 // 2` 是 `-4`，不是 `-3` |
| `%` | 結果和除數同號，滿足 `a == (a // b) * b + a % b`，所以 `-7 % 3` 是 `2` |

**評分重點**

- `6 / 2` 是 `3.0` 不是 `3`。
- `-7 // 2` 答 `-4`，並說得出「向下取整」。

**追問**

- `int(-3.5)` 是多少？→ `-3`。`int()` 是往 0 截斷，和 `//` 的向下取整不同。
- `0.1 + 0.2 == 0.3` 呢？→ `False`，浮點數是二進位近似值；比較要用 `math.isclose`。
- `%` 實際用在哪？→ 判斷奇偶（`n % 2`）、循環索引（`i % len(nums)`）。

**20 秒口答**

單斜線一定回傳浮點數，所以六除以二是三點零。雙斜線是向下取整，往負無限大取，所以負七整除二是負四，不是負三。百分比取餘數的結果和除數同號，所以負七除以三的餘數是二。

</details>

### Q5. 字串方法回傳新字串

**類型**：猜輸出 · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：下面的程式會印出什麼？

```python
s = "  Hello  "
s.strip()
s.lower()
print(f"[{s}]")
t = s.strip().lower()
print(f"[{t}]")
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
[  Hello  ]
[hello]
```
<!-- /output -->

字串不可變，`strip()`、`lower()` 都是**回傳新字串**，原本的 `s` 不會變。第 2、3 行算出了新字串卻沒有接住，等於白做。

**評分重點**

- 第一行保留前後空白和大寫。
- 說得出「字串不可變，方法都回傳新字串」，對比 list 的 `sort()` 是原地修改。

**追問**

- 那 `s[0] = "h"` 可以嗎？→ 不行，`TypeError: 'str' object does not support item assignment`。
- `replace` 也一樣嗎？→ 一樣，要寫 `s = s.replace("a", "b")`。
- 迴圈裡一直 `s += x` 有什麼問題？→ 每次都產生新字串；大量串接用 `"".join(parts)`。

**20 秒口答**

第一行會印出原本的字串，前後空白和大寫都還在。因為字串不可變，strip 和 lower 都是回傳新的字串，沒有接住結果就等於沒做。第二行把結果指定給 t，才會得到去掉空白的小寫 hello。

</details>

### Q6. 單元素 tuple

**類型**：猜輸出 · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：下面的程式會印出什麼？

```python
a = (5)
b = (5,)
c = 5,
print(type(a).__name__, type(b).__name__, type(c).__name__)
print(b * 2)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
int tuple tuple
(5, 5)
```
<!-- /output -->

決定 tuple 的是**逗號**，不是括號。`(5)` 只是加了括號的整數 5；`5,` 沒有括號也是 tuple。

**評分重點**

- `a` 是 `int`。
- 說得出「逗號才是 tuple 的關鍵」。

**追問**

- 空 tuple 怎麼寫？→ `()` 或 `tuple()`。
- 函式 `return a, b` 回傳的是什麼？→ 一個 tuple，呼叫端可以 `x, y = f()` 解包。
- 什麼時候會不小心做出 tuple？→ 行尾多打一個逗號，例如 `x = 1,` 讓 `x` 變成 `(1,)`。

**20 秒口答**

a 是整數，b 和 c 是 tuple，因為決定 tuple 的是逗號不是括號。五加括號只是一般的運算式，要寫成五逗號才是單一元素的 tuple。所以 b 乘二會得到有兩個五的 tuple。

</details>

### Q7. and / or 的回傳值

**類型**：猜輸出 · **範圍**：[第 4 章 型別與運算](04-types-and-operators.md)

**題目**：下面的程式會印出什麼？

```python
print(0 or "default")
print(repr("" and "never"))
print([] or None)
print(3 and 5)
print(None or 0 or "last")
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
default
''
None
5
last
```
<!-- /output -->

`and`、`or` 回傳的是**其中一個運算元**，不一定是 `True` / `False`：

| 運算 | 回傳 |
|---|---|
| `x or y` | `x` 是真值就回傳 `x`，否則回傳 `y` |
| `x and y` | `x` 是假值就回傳 `x`，否則回傳 `y` |

`""` 是假值，`"" and ...` 直接回傳 `""`，後面不看（短路）。`None or 0 or "last"` 一路找第一個真值，都找不到就回傳最後一個。

**評分重點**

- 不是回答 `True` / `False`，而是回傳原本的值。
- 知道 `0`、`""`、`[]`、`None` 都是假值。

**追問**

- `x = count or 10`，`count` 是 0 時會怎樣？→ 變成 10。0 是合法值時要寫 `x = 10 if count is None else count`。
- 什麼是短路？→ `and` 遇到假值、`or` 遇到真值就停止，後面的運算式不會執行，例如 `user and user.name` 可以避免 `None` 報錯。
- 還有哪些假值？→ `False`、`0`、`0.0`、`""`、`[]`、`{}`、`set()`、`()`、`None`。

**20 秒口答**

and 和 or 回傳的是其中一個運算元，不是布林值。or 會回傳第一個真值，都不是就回傳最後一個；and 遇到第一個假值就回傳它。所以零 or default 是 default，三 and 五是五，空字串 and 任何東西都是空字串。

</details>

### Q8. range 的邊界和迴圈變數

**類型**：猜輸出 · **範圍**：[第 5 章 流程控制與函式](05-control-flow-and-functions.md)

**題目**：下面的程式會印出什麼？

```python
print(list(range(5)))
print(list(range(2, 8, 3)))
print(list(range(5, 0, -2)))
for i in range(3):
    pass
print(i)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
[0, 1, 2, 3, 4]
[2, 5]
[5, 3, 1]
2
```
<!-- /output -->

- `range(start, stop, step)` 和切片一樣含頭不含尾。
- `range(5, 0, -2)` 倒著走，`0` 不包含。
- `for` 迴圈不會建立新的作用域，迴圈結束後 `i` 還在，值是最後一圈的 2。

**評分重點**

- `range(2, 8, 3)` 不含 8。
- 知道迴圈結束後 `i` 還能用，而且是 2 不是 3。

**追問**

- `range(5, 0)` 是什麼？→ 空的，step 預設是 1，從 5 往上走不到 0。
- 如果 `range(0)`，最後的 `print(i)` 會怎樣？→ 迴圈一圈都沒跑，`i` 沒被賦值，報 `NameError`。
- `range(10**9)` 會吃很多記憶體嗎？→ 不會，`range` 只記住起點、終點、步長，需要時才算。

**20 秒口答**

range 和切片一樣含頭不含尾，所以零到四、二和五、倒著的五三一。step 是負數時是倒著走，終點一樣不包含。最後印出二，因為 Python 的 for 迴圈不會建立新的作用域，迴圈結束後 i 還在，值是最後一圈的二。

</details>

### Q9. 同一個 list 放兩次

**類型**：猜輸出 · **範圍**：[第 1 章 變數與物件模型](01-variables-and-objects.md)

**題目**：下面的程式會印出什麼？

```python
row = [0, 0]
grid = [row] * 2
grid[0][1] = 7
row.append(9)
print(grid)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
[[0, 7, 9], [0, 7, 9]]
```
<!-- /output -->

```text
row ──────────► Ⓡ [0, 7, 9]
grid ──► [ Ⓡ, Ⓡ ]          ← 兩格和 row 都是同一個 list
```

`[row] * 2` 把**同一個 list 的參照**放兩次。`grid[0][1] = 7` 和 `row.append(9)` 改的都是 Ⓡ。

**評分重點**

- 兩列都變成 `[0, 7, 9]`。
- 說得出 `*` 複製的是參照，不是物件。

**追問**

- 正確的寫法？→ `[row.copy() for _ in range(2)]`，或直接 `[[0, 0] for _ in range(2)]`。
- `grid[0] is row` 是什麼？→ `True`。
- `[0] * 2` 為什麼沒有這個問題？→ `0` 不可變，改某一格是讓那一格換指到新物件，不會影響別格。

**20 秒口答**

兩列都會印成零、七、九。因為乘以二複製的是參照，grid 的兩格和 row 指的是同一個 list，從任何一個名字去改，三個地方都看得到。要建立獨立的兩列，我會用 list comprehension 每一圈建立新的 list。

</details>

### Q10. 可變預設參數

**類型**：猜輸出 · **範圍**：[第 5 章 流程控制與函式](05-control-flow-and-functions.md)

**題目**：下面的程式會印出什麼？

```python
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags

a = add_tag("x")
b = add_tag("y")
c = add_tag("z", [])
print(a)
print(b is a)
print(c)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
['x', 'y']
True
['z']
```
<!-- /output -->

預設值在 `def` 執行的那一刻**只建立一次**，之後每次沒傳 `tags` 都共用同一個 list。所以 `a` 和 `b` 是同一個物件，裡面有 `x`、`y`。`c` 自己傳了新的 list，不受影響。

**評分重點**

- `a` 印出 `['x', 'y']`，不是 `['x']`。
- 說得出「預設值在定義函式時就建立，不是每次呼叫建立」。

**追問**

- 怎麼修？→ 預設值改成 `None`，函式裡 `if tags is None: tags = []`。
- 怎麼證明預設值被改了？→ 看 `add_tag.__defaults__`，會是 `(['x', 'y'],)`。
- 預設值是 `datetime.now()` 會怎樣？→ 一樣只算一次，每次呼叫都拿到定義函式那一刻的時間。

**20 秒口答**

a 會是 x 和 y，b is a 是 True，c 只有 z。因為預設參數在定義函式的時候只建立一次，之後沒傳參數的呼叫都共用同一個 list。修正方式是預設值用 None，在函式裡判斷是 None 再建立新的 list。

</details>

### Q11. try 裡的 return 和 finally

**類型**：猜輸出 · **範圍**：[第 6 章 讀錯誤訊息與 Debug](06-errors-and-debugging.md)

**題目**：下面的程式會印出什麼？

```python
def load():
    try:
        print("open")
        return "data"
    finally:
        print("close")

result = load()
print(result)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
open
close
data
```
<!-- /output -->

`finally` **一定會執行**，就算 `try` 裡已經 `return`。順序是：算出回傳值 `"data"` → 執行 `finally` 印出 `close` → 函式真正返回。

**評分重點**

- `close` 在 `data` 前面。
- 說得出 `finally` 不管成功、失敗、`return` 都會執行，常用來釋放資源。

**追問**

- 如果 `finally` 裡也寫 `return "other"` 呢？→ 會蓋掉 `try` 的回傳值，連例外都會被吞掉，所以不要在 `finally` 裡 `return`。
- `else` 區塊什麼時候執行？→ `try` 沒有發生例外時，在 `finally` 之前執行。
- 開檔案一定要寫 `try/finally` 嗎？→ 用 `with open(...) as f:` 更好，離開區塊會自動關閉。

**20 秒口答**

會依序印出 open、close、data。因為 finally 一定會執行，就算 try 裡已經 return，也會先跑完 finally 才離開函式。所以 finally 適合放關檔案這類清理工作，但不要在裡面 return，會蓋掉原本的結果。

</details>

### Q12. 邊迭代邊刪除

**類型**：猜輸出 · **範圍**：[第 2 章 list](02-list.md)

**題目**：想刪掉所有的 2，下面的程式會印出什麼？

```python
nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
[1, 2, 3]
```
<!-- /output -->

`for` 迴圈內部是用索引一格一格往後走：

| 第幾圈 | 索引 | 當時的 list | 拿到 | 動作 |
|---|---|---|---|---|
| 1 | 0 | `[1, 2, 2, 3]` | 1 | 不動 |
| 2 | 1 | `[1, 2, 2, 3]` | 2 | 刪掉第一個 2 → `[1, 2, 3]` |
| 3 | 2 | `[1, 2, 3]` | 3 | 不動 |

刪除讓後面的元素往前遞補，第二個 2 剛好被跳過。不會報錯，但結果是錯的。

**評分重點**

- 答出 `[1, 2, 3]`，而且能解釋為什麼跳過。
- 給得出正確寫法。

**追問**

- 怎麼改？→ 建新 list：`nums = [n for n in nums if n != 2]`；或迭代複本：`for n in nums[:]:`。
- 換成 dict 邊迭代邊刪 key 呢？→ 直接報 `RuntimeError: dictionary changed size during iteration`。
- 一定要原地刪？→ 倒著用索引刪：`for i in range(len(nums) - 1, -1, -1)`，或 `nums[:] = [...]`。

**20 秒口答**

會印出一、二、三，有一個二沒被刪掉。因為 for 迴圈是用索引往後走，刪掉一個元素後，後面的元素往前補，下一圈就跳過了。正確做法是用 list comprehension 建一個新的 list，或是迭代原本 list 的複本。

</details>

### Q13. lambda 的延遲綁定【加分】

**類型**：猜輸出 · **範圍**：[第 5 章 流程控制與函式](05-control-flow-and-functions.md)

**題目**：下面的程式會印出什麼？

```python
funcs = [lambda: i * 10 for i in range(3)]
print([f() for f in funcs])
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
[20, 20, 20]
```
<!-- /output -->

lambda 記住的是**變數 `i` 本身**，不是建立當下的值。等到呼叫 `f()` 時才去查 `i`，這時迴圈早就跑完，`i` 是 2，所以三個函式都算出 20。這叫閉包的延遲綁定（late binding）。

**評分重點**

- 答出三個 20，不是 `[0, 10, 20]`。
- 說得出「呼叫時才查變數的值」。

**追問**

- 怎麼改成 `[0, 10, 20]`？→ 用預設參數在建立時把值存起來：`lambda i=i: i * 10`；或 `functools.partial`。
- 一般的 `def` 函式也會這樣嗎？→ 會，這是閉包的行為，不是 lambda 特有。
- 實際會在哪裡踩到？→ 迴圈裡建立 callback、按鈕事件、或延後執行的任務。

**20 秒口答**

會印出三個二十。因為 lambda 是閉包，記住的是變數 i 本身，等到真正呼叫時才去查它的值，那時迴圈已經結束，i 是二。要在建立時就固定值，可以寫成 lambda i 等於 i 的預設參數，或用 functools 的 partial。

</details>

---

## 哪個報錯

每題 A、B 只有一個會報錯。要說出：**哪個報錯、是哪一種錯、另一個印出什麼**。

### Q14. 取元素 vs 切片

**類型**：哪個報錯 · **範圍**：[第 2 章 list](02-list.md)

**題目**：

A

<!-- verify: error IndexError -->

```python
nums = [1, 2, 3]
print(nums[3])
```

B

```python
nums = [1, 2, 3]
print(nums[1:5])
```

<details>
<summary>參考解答</summary>

**A 報錯，`IndexError`**：長度 3 的 list 最大索引是 2。B 是切片，結尾超過長度不會報錯，拿到最後為止。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(nums[3])
          ~~~~^^^
IndexError: list index out of range
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
[2, 3]
```
<!-- /output -->

**評分重點**

- 分得清「取單一元素」和「切片」對越界的處理不同。

**追問**

- `nums[-4]` 呢？→ 也是 `IndexError`，負索引最多到 `-3`。
- 要安全地取最後一個元素？→ 先確認 `if nums:` 再取 `nums[-1]`；空 list 取 `nums[-1]` 一樣報錯。

**20 秒口答**

A 會報 IndexError，因為長度三的 list 最大索引是二，取索引三就越界了。B 是切片，切片的結尾超過長度不會報錯，只會拿到最後，所以印出二和三。

</details>

### Q15. set 能不能用索引

**類型**：哪個報錯 · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：

A

<!-- verify: error TypeError -->

```python
ids = {10, 20, 30}
print(ids[0])
```

B

```python
ids = {10, 20, 30}
print(20 in ids, len(ids))
```

<details>
<summary>參考解答</summary>

**A 報錯，`TypeError: 'set' object is not subscriptable`**：set 沒有順序，所以沒有「第 0 個」。B 用 `in` 查有沒有、用 `len` 算個數，都可以。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(ids[0])
          ~~~^^^
TypeError: 'set' object is not subscriptable
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
True 3
```
<!-- /output -->

**評分重點**

- 說得出 set 無序、所以不能用索引。

**追問**

- 真的要拿 set 裡的「某一個」元素？→ `next(iter(ids))`，或轉成 list / 排序後再取：`sorted(ids)[0]`。
- `subscriptable` 是什麼意思？→ 能不能用中括號 `x[...]` 取值；set、int、`None` 都不行。

**20 秒口答**

A 會報 TypeError，說 set 不能用索引取值。因為 set 沒有順序，所以沒有第零個這種概念。B 只是用 in 查有沒有、用 len 算個數，會印出 True 和三。

</details>

### Q16. 字串接數字

**類型**：哪個報錯 · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：

A

<!-- verify: error TypeError -->

```python
age = 30
print("Age: " + age)
```

B

```python
age = 30
print(f"Age: {age}")
```

<details>
<summary>參考解答</summary>

**A 報錯，`TypeError`**：`str + int` 不能相加，Python 不會自動轉型。B 的 f-string 會自動把 `age` 轉成字串。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print("Age: " + age)
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Age: 30
```
<!-- /output -->

**評分重點**

- 錯誤類型答 `TypeError`（不是 `ValueError`）。
- 給得出改法：`str(age)` 或 f-string。

**追問**

- `"3" * 2` 會報錯嗎？→ 不會，是 `"33"`，字串乘整數是重複。
- `"3" + 2` 和 `int("3") + 2` 差在哪？→ 前者 `TypeError`，後者是 5。

**20 秒口答**

A 會報 TypeError，因為字串和整數不能直接用加號相加，Python 不會幫你自動轉型。B 用 f-string，大括號裡的值會自動轉成字串，所以印出 Age 冒號三十。要用加號的話，就要先用 str 把數字轉成字串。

</details>

### Q17. 字串轉整數

**類型**：哪個報錯 · **範圍**：[第 4 章 型別與運算](04-types-and-operators.md)

**題目**：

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
<summary>參考解答</summary>

**A 報錯，`ValueError`**：`int()` 只能轉「長得像整數」的字串，`"3.5"` 不行。B 先轉成 `float` 3.5，再用 `int()` 往 0 截斷成 3。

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

**評分重點**

- 錯誤類型答 `ValueError`：型別對（是字串），但**值**的內容不合法。
- 知道 `int(3.5)` 是截斷不是四捨五入。

**追問**

- `TypeError` 和 `ValueError` 怎麼分？→ 型別根本不對是 `TypeError`（例如 `int([1])`）；型別對但內容不合法是 `ValueError`（例如 `int("abc")`）。
- 使用者輸入不一定是數字，怎麼寫？→ `try: n = int(text)` 再 `except ValueError:` 處理。
- 要四捨五入？→ `round(3.5)` 是 4，但 `round(2.5)` 是 2（銀行家捨入）。

**20 秒口答**

A 會報 ValueError，因為 int 只能轉內容是整數的字串，三點五不行。這是型別對但值不合法，所以是 ValueError 不是 TypeError。B 先轉成浮點數再轉整數，int 會往零截斷，所以印出三。

</details>

### Q18. 少傳一個參數

**類型**：哪個報錯 · **範圍**：[第 5 章 流程控制與函式](05-control-flow-and-functions.md)

**題目**：

A

<!-- verify: error TypeError -->

```python
def greet(name, greeting):
    return f"{greeting}, {name}"

print(greet("Amy"))
```

B

```python
def greet(name, greeting="Hi"):
    return f"{greeting}, {name}"

print(greet("Amy"))
```

<details>
<summary>參考解答</summary>

**A 報錯，`TypeError`**：`greeting` 沒有預設值，呼叫時一定要傳。B 給了預設值 `"Hi"`，沒傳就用預設值。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(greet("Amy"))
          ~~~~~^^^^^^^
TypeError: greet() missing 1 required positional argument: 'greeting'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Hi, Amy
```
<!-- /output -->

**評分重點**

- 少傳參數是 `TypeError`，訊息會直接說缺了哪一個。

**追問**

- `def greet(greeting="Hi", name):` 可以嗎？→ 不行，`SyntaxError`：有預設值的參數要放在沒有預設值的後面。
- 傳太多參數呢？→ 也是 `TypeError`：`greet() takes ... positional arguments but ... were given`。

**20 秒口答**

A 會報 TypeError，訊息會說 greet 少了一個必要的位置參數 greeting。因為這個參數沒有預設值，呼叫時一定要傳。B 給了預設值 Hi，沒傳就用預設值，所以印出 Hi 逗號 Amy。

</details>

### Q19. 函式裡讀全域變數 vs 改全域變數

**類型**：哪個報錯 · **範圍**：[第 5 章 流程控制與函式](05-control-flow-and-functions.md)

**題目**：

A

<!-- verify: error UnboundLocalError -->

```python
count = 0

def inc():
    count += 1

inc()
print(count)
```

B

```python
count = 0

def show():
    print(count + 1)

show()
print(count)
```

<details>
<summary>參考解答</summary>

**A 報錯，`UnboundLocalError`**：函式裡只要有對 `count` **賦值**（`+=` 也算），Python 在編譯時就把 `count` 當成區域變數；執行 `count += 1` 要先讀 `count`，這時區域的 `count` 還沒有值。B 只有**讀**，找不到區域變數就往外找到全域的 0。

A 的輸出：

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

B 的輸出：

<!-- output -->
```text
1
0
```
<!-- /output -->

**評分重點**

- 錯誤類型答得出 `UnboundLocalError`（是 `NameError` 的子類別）。
- 說得出「有賦值就是區域變數，這是編譯時決定的」。

**追問**

- 怎麼改 A？→ 函式裡加 `global count`；更好的做法是傳參數進去、`return` 新值：`count = inc(count)`。
- 巢狀函式要改外層函式的變數？→ 用 `nonlocal`。
- 如果 `count` 是 list，函式裡 `count.append(1)` 會報錯嗎？→ 不會，那是改物件不是賦值，`count` 不會變成區域變數。

**20 秒口答**

A 會報 UnboundLocalError。因為函式裡只要對變數賦值，加等於也算，Python 就把它當成區域變數，但讀它的時候區域變數還沒有值。B 只有讀取，會往外找到全域的零，所以印出一和零。要改全域變數可以用 global，但我比較傾向傳參數再回傳。

</details>

### Q20. 邊迭代 dict 邊刪除

**類型**：哪個報錯 · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：想刪掉庫存是 0 的商品。

A

<!-- verify: error RuntimeError -->

```python
stock = {"a": 0, "b": 2, "c": 0}
for k in stock:
    if stock[k] == 0:
        del stock[k]
print(stock)
```

B

```python
stock = {"a": 0, "b": 2, "c": 0}
for k in list(stock):
    if stock[k] == 0:
        del stock[k]
print(stock)
```

<details>
<summary>參考解答</summary>

**A 報錯，`RuntimeError`**：迭代 dict 的過程中改變了它的大小。注意錯誤指向的是 `for` 那一行：`del` 本身成功了，是下一圈要拿下一個 key 時才發現 dict 被改過。B 先用 `list(stock)` 把 key 複製成一個 list，迭代的是複本，刪原本的 dict 就沒問題。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    for k in stock:
             ^^^^^
RuntimeError: dictionary changed size during iteration
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
{'b': 2}
```
<!-- /output -->

**評分重點**

- 錯誤類型和 list 不同：list 邊迭代邊刪不報錯但結果錯，dict 直接 `RuntimeError`。
- 給得出改法。

**追問**

- 還有什麼寫法？→ 建一個新的 dict：`stock = {k: v for k, v in stock.items() if v != 0}`。
- 迭代時**改 value** 會報錯嗎？→ 不會，`stock[k] = 1` 沒有改變大小；新增或刪除 key 才會。

**20 秒口答**

A 會報 RuntimeError，說 dictionary 在迭代過程中改變了大小。B 用 list 把 key 先複製一份，迭代的是複本，所以可以安全刪除，最後只剩 b。更常見的寫法是用 dict comprehension 直接建一個新的 dict。

</details>

### Q21. generator 能不能用索引

**類型**：哪個報錯 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：

A

<!-- verify: error TypeError -->

```python
gen = (x * x for x in range(4))
print(gen[1])
```

B

```python
gen = (x * x for x in range(4))
print(next(gen), next(gen))
print(list(gen))
```

<details>
<summary>參考解答</summary>

**A 報錯，`TypeError`**：generator 是「要一個才算一個」，沒有存下所有元素，不能用索引。B 用 `next()` 拿了前兩個（0、1），`list(gen)` 只拿到**剩下的**。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(gen[1])
          ~~~^^^
TypeError: 'generator' object is not subscriptable
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
0 1
[4, 9]
```
<!-- /output -->

**評分重點**

- 知道 generator 不能索引、不能 `len()`。
- 知道 generator 只能走一次，`list(gen)` 拿到的是還沒被取走的部分。

**追問**

- 再呼叫一次 `list(gen)` 呢？→ `[]`，已經用完了。
- 要用索引怎麼辦？→ 轉成 list：`list(gen)[1]`，代價是所有元素都要算出來放進記憶體。
- `next(gen)` 取到沒有元素時呢？→ `StopIteration`。

**20 秒口答**

A 會報 TypeError，因為 generator 是要一個才算一個，沒有把所有元素存起來，所以不能用索引。B 先用 next 拿到零和一，接著 list 只會拿到剩下的四和九。generator 只能走一次，用完再轉 list 就是空的。

</details>

---

## Debug

每題的錯誤訊息都是真實輸出。照四步驟回答：**這是什麼錯 → 發生在哪一行 → 真正的原因在哪一行 → 怎麼改**（至少兩種）。

### Q22. 加總價格

**類型**：Debug · **範圍**：[第 4 章 型別與運算](04-types-and-operators.md)

**題目**：價格從 CSV 讀進來，想算總和。

<!-- verify: error TypeError -->

```python
prices = ["120", "80", "45"]
total = 0
for p in prices:
    total += p
print(total)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    total += p
TypeError: unsupported operand type(s) for +=: 'int' and 'str'
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`TypeError`，`int` 和 `str` 不能用 `+=` 相加。
- **發生在哪一行**：第 4 行 `total += p`。
- **真正的原因**：從檔案讀進來的資料都是字串，`p` 是 `"120"` 不是 `120`。
- **怎麼改**：

改法一：相加前轉型。

```python
prices = ["120", "80", "45"]
total = 0
for p in prices:
    total += int(p)
print(total)
```

<!-- output -->
```text
245
```
<!-- /output -->

改法二：一次轉型再用 `sum`。

```python
prices = ["120", "80", "45"]
total = sum(int(p) for p in prices)
print(total)
```

<!-- output -->
```text
245
```
<!-- /output -->

**評分重點**

- 從訊息裡的 `'int' and 'str'` 看出是哪兩個型別撞在一起。
- 知道外部資料（檔案、API、使用者輸入）讀進來通常是字串。

**追問**

- 價格可能是 `"12.5"` 呢？→ 用 `float(p)`；金額要精確的話用 `decimal.Decimal(p)`。
- 有一筆是 `"N/A"` 會怎樣？→ `ValueError`；用 `try/except ValueError` 跳過或記錄那一筆。

**20 秒口答**

這是 TypeError，發生在 total 加等於 p 那一行，訊息說整數和字串不能相加。真正的原因是從 CSV 讀進來的價格都是字串。改法是相加前用 int 轉型，或者用 sum 搭配 generator 一次轉完再加總。

</details>

### Q23. 統計字數

**類型**：Debug · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：統計每個字出現幾次。

<!-- verify: error KeyError -->

```python
words = ["ai", "ml", "ai"]
counts = {}
for w in words:
    counts[w] += 1
print(counts)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    counts[w] += 1
    ~~~~~~^^^
KeyError: 'ai'
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`KeyError: 'ai'`，用中括號取了一個不存在的 key。
- **發生在哪一行**：第 4 行。
- **真正的原因**：`counts[w] += 1` 要先讀出 `counts[w]` 才能加 1，但第一次遇到 `"ai"` 時 dict 裡還沒有這個 key。
- **怎麼改**：

改法一：用 `get` 給預設值 0。

```python
words = ["ai", "ml", "ai"]
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)
```

<!-- output -->
```text
{'ai': 2, 'ml': 1}
```
<!-- /output -->

改法二：用 `collections.Counter`。

```python
from collections import Counter

words = ["ai", "ml", "ai"]
counts = Counter(words)
print(counts)
print(counts["ai"], counts["xx"])
```

<!-- output -->
```text
Counter({'ai': 2, 'ml': 1})
2 0
```
<!-- /output -->

改法三：用 `defaultdict(int)`，不存在的 key 自動從 0 開始。

```python
from collections import defaultdict

words = ["ai", "ml", "ai"]
counts = defaultdict(int)
for w in words:
    counts[w] += 1
print(dict(counts))
```

<!-- output -->
```text
{'ai': 2, 'ml': 1}
```
<!-- /output -->

**評分重點**

- 能解釋 `+=` 為什麼也會觸發 `KeyError`（先讀再寫）。
- 至少說出 `get` 和 `Counter` 兩種。

**追問**

- `Counter` 取不存在的 key 會報錯嗎？→ 不會，回傳 0（上面的 `counts["xx"]`）。
- 要找出現最多的前 2 個？→ `Counter(words).most_common(2)`。

**20 秒口答**

這是 KeyError，發生在 counts 中括號 w 加等於一那行。原因是加等於要先讀出原本的值，但第一次遇到這個字時 dict 裡還沒有這個 key。可以改用 get 給預設值零，或直接用 collections 的 Counter。

</details>

### Q24. 相鄰兩天的溫差

**類型**：Debug · **範圍**：[第 2 章 list](02-list.md)

**題目**：印出每天和前一天的溫差。前兩行有印出來，然後就報錯了。

<!-- verify: error IndexError -->

```python
temps = [20, 23, 19]
for i in range(len(temps)):
    print(temps[i + 1] - temps[i])
```

<!-- output -->
```text
3
-4
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(temps[i + 1] - temps[i])
          ~~~~~^^^^^^^
IndexError: list index out of range
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`IndexError: list index out of range`。
- **發生在哪一行**：第 3 行，`temps[i + 1]`。
- **真正的原因**：第 2 行的 `range(len(temps))` 跑到 `i = 2`（最後一個），這時 `i + 1` 是 3，超出範圍。差值只有 `n - 1` 個，迴圈卻跑了 `n` 圈（off-by-one）。
- **怎麼改**：

改法一：迴圈少跑一圈。

```python
temps = [20, 23, 19]
for i in range(len(temps) - 1):
    print(temps[i + 1] - temps[i])
```

<!-- output -->
```text
3
-4
```
<!-- /output -->

改法二：用 `zip` 把相鄰兩個配對，不碰索引。

```python
temps = [20, 23, 19]
for prev, curr in zip(temps, temps[1:]):
    print(curr - prev)
```

<!-- output -->
```text
3
-4
```
<!-- /output -->

**評分重點**

- 注意到錯誤前已經印出兩行，判斷是**最後一圈**出錯。
- 指出真正要改的是第 2 行的範圍，不是第 3 行。

**追問**

- `zip` 遇到長度不同的兩個 list？→ 以短的為準，多的部分直接丟掉（不報錯）；Python 3.10 起可用 `zip(..., strict=True)` 要求等長。
- Python 3.10 以後還有更直接的寫法嗎？→ `itertools.pairwise(temps)`。

**20 秒口答**

這是 IndexError，發生在取 i 加一的那一行。前兩圈都有印出來，代表是最後一圈出錯，i 是最後一個索引時 i 加一就超出範圍了。真正要改的是 range，改成長度減一；或者用 zip 把相鄰兩個元素配對，完全不用碰索引。

</details>

### Q25. max 不能呼叫

**類型**：Debug · **範圍**：[第 6 章 讀錯誤訊息與 Debug](06-errors-and-debugging.md)

**題目**：想印出最高分。

<!-- verify: error TypeError -->

```python
max = 100
scores = [70, 95, 88]
print(max(scores))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(max(scores))
          ~~~^^^^^^^^
TypeError: 'int' object is not callable
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`TypeError: 'int' object is not callable`，把一個整數當函式呼叫了。
- **發生在哪一行**：第 3 行 `max(scores)`。
- **真正的原因**：第 1 行 `max = 100` 用變數蓋掉了內建函式 `max`，第 3 行的 `max` 已經是 100。報錯的那一行不是寫錯的那一行。
- **怎麼改**：

改法一：變數換個名字（正解）。

```python
max_score = 100
scores = [70, 95, 88]
print(max(scores))
```

<!-- output -->
```text
95
```
<!-- /output -->

改法二：已經在 Jupyter / REPL 裡蓋掉了，先 `del` 掉自己的變數，讓 `max` 重新指回內建函式。

```python
max = 100
scores = [70, 95, 88]
del max
print(max(scores))
```

<!-- output -->
```text
95
```
<!-- /output -->

**評分重點**

- 看到 `'int' object is not callable` 會去找「誰把這個名字變成 int」，往上找到第 1 行。
- 知道 `list`、`dict`、`str`、`sum`、`id`、`input` 都是常被蓋掉的內建名稱。

**追問**

- 為什麼 `del max` 之後又能用了？→ 名字查找順序是 LEGB：區域、外層函式、全域、內建。刪掉全域的 `max`，就會找到內建的。
- 怎麼預防？→ 不要用內建函式的名字當變數；linter（例如 ruff 的 A 規則）可以抓出來。

**20 秒口答**

這是 TypeError，說整數不能被呼叫，發生在呼叫 max 的第三行。但真正的原因在第一行，把 max 指定成一百，蓋掉了內建函式。改法是變數換個名字；如果在 Jupyter 裡已經蓋掉了，可以先 del 掉這個變數，讓名字重新找到內建的 max。

</details>

### Q26. 拆解一行資料

**類型**：Debug · **範圍**：[第 2 章 list](02-list.md)

**題目**：把一行資料拆成名字和年齡。

<!-- verify: error ValueError -->

```python
line = "amy,28,taipei"
name, age = line.split(",")
print(name, age)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    name, age = line.split(",")
    ^^^^^^^^^
ValueError: too many values to unpack (expected 2)
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`ValueError: too many values to unpack`，解包時右邊的元素比左邊的名字多。
- **發生在哪一行**：第 2 行。
- **真正的原因**：`split(",")` 切出 3 個元素，左邊只有 2 個名字。
- **怎麼改**：

改法一：名字的數量和元素一致。

```python
line = "amy,28,taipei"
name, age, city = line.split(",")
print(name, age)
```

<!-- output -->
```text
amy 28
```
<!-- /output -->

改法二：用 `*` 收集多出來的部分。

```python
line = "amy,28,taipei"
name, age, *rest = line.split(",")
print(name, age, rest)
```

<!-- output -->
```text
amy 28 ['taipei']
```
<!-- /output -->

**評分重點**

- 從訊息的 `expected 2` 推回「右邊比 2 多」。
- 會用 `*rest` 這種星號解包。

**追問**

- 反過來，元素比名字少呢？→ 一樣是 `ValueError`，訊息是 `not enough values to unpack`。
- 真正的 CSV 欄位裡有逗號（例如 `"Taipei, TW"`）怎麼辦？→ 不要自己 `split`，用標準庫的 `csv` 模組。

**20 秒口答**

這是 ValueError，說要解包的值太多，發生在第二行。原因是 split 切出三個元素，左邊卻只有兩個名字。改法是左邊寫三個名字對齊，或者用星號 rest 把多出來的部分收成一個 list。

</details>

### Q27. 排名第一的分數

**類型**：Debug · **範圍**：[第 2 章 list](02-list.md)

**題目**：想印出最高分。

<!-- verify: error TypeError -->

```python
scores = [70, 95, 88]
ranked = scores.sort(reverse=True)
print("top:", ranked[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print("top:", ranked[0])
                  ~~~~~~^^^
TypeError: 'NoneType' object is not subscriptable
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`TypeError: 'NoneType' object is not subscriptable`，對 `None` 用了中括號。
- **發生在哪一行**：第 3 行 `ranked[0]`。
- **真正的原因**：第 2 行。`sort()` 是原地排序、回傳 `None`，所以 `ranked` 是 `None`。
- **怎麼改**：

改法一：用會回傳新 list 的 `sorted()`。

```python
scores = [70, 95, 88]
ranked = sorted(scores, reverse=True)
print("top:", ranked[0])
```

<!-- output -->
```text
top: 95
```
<!-- /output -->

改法二：先原地排序，再用原本的 list。

```python
scores = [70, 95, 88]
scores.sort(reverse=True)
print("top:", scores[0])
```

<!-- output -->
```text
top: 95
```
<!-- /output -->

改法三：只要最大值的話根本不用排序。

```python
scores = [70, 95, 88]
print("top:", max(scores))
```

<!-- output -->
```text
top: 95
```
<!-- /output -->

**評分重點**

- 看到 `NoneType` 會往上找「這個變數是從哪裡拿到 `None` 的」。
- 講得出「報錯的那一行不是寫錯的那一行」。
- 會提到只要最大值用 `max` 就好（`O(n)` 比排序的 `O(n log n)` 快）。

**追問**

- 還有哪些常見的寫法會不小心拿到 `None`？→ `x = lst.append(1)`、`x = lst.reverse()`、函式忘了寫 `return`。
- 要前 3 名呢？→ `sorted(scores, reverse=True)[:3]`，或 `heapq.nlargest(3, scores)`。

**20 秒口答**

這是 TypeError，說 NoneType 不能用索引，發生在第三行。但真正錯在第二行，sort 原地排序回傳 None，所以 ranked 是 None。改法是用 sorted 拿新的 list，或先 sort 再用原 list；只要最高分就用 max。

</details>

### Q28. 用 set 去除重複的座標

**類型**：Debug · **範圍**：[第 3 章 tuple、set、dict、str](03-tuple-set-dict-str.md)

**題目**：想知道有幾個不同的座標。

<!-- verify: error TypeError -->

```python
pairs = [[1, 2], [2, 3], [1, 2]]
unique = set(pairs)
print(len(unique))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    unique = set(pairs)
TypeError: unhashable type: 'list'
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`TypeError: unhashable type: 'list'`。
- **發生在哪一行**：第 2 行 `set(pairs)`。
- **真正的原因**：set 的元素要能算 hash，list 是可變的，不能放進 set。
- **怎麼改**：

改法一：每個座標轉成 tuple（不可變、可以 hash）。

```python
pairs = [[1, 2], [2, 3], [1, 2]]
unique = set(tuple(p) for p in pairs)
print(len(unique))
```

<!-- output -->
```text
2
```
<!-- /output -->

改法二：要保留原本的順序和 list 型別，就用迴圈手動去重。

```python
pairs = [[1, 2], [2, 3], [1, 2]]
unique = []
for p in pairs:
    if p not in unique:
        unique.append(p)
print(unique)
```

<!-- output -->
```text
[[1, 2], [2, 3]]
```
<!-- /output -->

**評分重點**

- 知道 `unhashable` 的意思，並連結到「可變的東西不能當 set 元素或 dict key」。
- 改法二要說出代價：`p not in unique` 是線性搜尋，整體 `O(n²)`；資料大時用改法一。

**追問**

- 為什麼可變的東西不能 hash？→ hash 決定存放位置；內容改了 hash 跟著變，就找不到原本的資料了。
- 改法一想保留順序？→ `list(dict.fromkeys(tuple(p) for p in pairs))`，dict 會保留插入順序。

**20 秒口答**

這是 TypeError，說 list 是 unhashable，發生在建立 set 那一行。原因是 set 的元素必須能算 hash，可變的 list 不行。改法是把座標轉成 tuple 再放進 set；要保留順序可以用迴圈去重，但資料多時比較慢。

</details>

### Q29. 找不到使用者

**類型**：Debug · **範圍**：[第 6 章 讀錯誤訊息與 Debug](06-errors-and-debugging.md)

**題目**：查詢使用者的 email。

<!-- verify: error AttributeError -->

```python
def find_user(users, name):
    for u in users:
        if u["name"] == name:
            return u

users = [{"name": "amy", "email": "amy@x.com"}]
user = find_user(users, "bob")
print(user.get("email"))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    print(user.get("email"))
          ^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'get'
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`AttributeError: 'NoneType' object has no attribute 'get'`，`user` 是 `None`。
- **發生在哪一行**：第 8 行。
- **真正的原因**：`find_user` 找不到時，迴圈跑完就結束了，函式沒有寫最後的 `return`，自動回傳 `None`。呼叫端沒有處理「找不到」的情況。
- **怎麼改**：

改法一：呼叫端先檢查 `None`。

```python
def find_user(users, name):
    for u in users:
        if u["name"] == name:
            return u
    return None

users = [{"name": "amy", "email": "amy@x.com"}]
user = find_user(users, "bob")
if user is None:
    print("user not found")
else:
    print(user.get("email"))
```

<!-- output -->
```text
user not found
```
<!-- /output -->

改法二：找不到就丟出清楚的例外，由呼叫端決定怎麼處理。

```python
def find_user(users, name):
    for u in users:
        if u["name"] == name:
            return u
    raise LookupError(f"user {name!r} not found")

users = [{"name": "amy", "email": "amy@x.com"}]
try:
    user = find_user(users, "bob")
    print(user["email"])
except LookupError as e:
    print("error:", e)
```

<!-- output -->
```text
error: user 'bob' not found
```
<!-- /output -->

**評分重點**

- 看到 `NoneType` 會追到「函式沒有 return 的路徑」。
- 改法一把隱含的 `return None` 寫出來，讓讀程式的人知道這是刻意的。
- 能說明兩種設計的取捨：回傳 `None` 要靠呼叫端記得檢查；丟例外則忘了處理會立刻爆出來。

**追問**

- 用型別提示怎麼表達「可能回傳 `None`」？→ `def find_user(...) -> dict | None:`，型別檢查工具（mypy、pyright）會提醒呼叫端要先檢查。
- 為什麼用 `is None` 不用 `== None`？→ `None` 只有一個物件，`is` 比身分最準也最快。

**20 秒口答**

這是 AttributeError，說 NoneType 沒有 get，代表 user 是 None。原因是 find_user 找不到時沒有 return，自動回傳 None，呼叫端也沒處理。改法是先判斷 is None，或讓函式找不到時丟出清楚的例外。

</details>

### Q30. 模型回傳的信心分數

**類型**：Debug · **範圍**：[第 8 章 AI 應用工程師會被延伸問的 Python](08-python-for-ai-engineers.md)

**題目**：模型回傳 JSON，信心分數大於 0.8 就自動通過。

<!-- verify: error TypeError -->

```python
import json

reply = '{"label": "spam", "confidence": "0.92"}'
data = json.loads(reply)
if data["confidence"] > 0.8:
    print("auto-approve:", data["label"])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    if data["confidence"] > 0.8:
       ^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: '>' not supported between instances of 'str' and 'float'
```
<!-- /output -->

<details>
<summary>參考解答</summary>

- **這是什麼錯**：`TypeError`，`str` 和 `float` 不能比大小。
- **發生在哪一行**：第 5 行的比較。
- **真正的原因**：模型輸出的 `confidence` 是字串 `"0.92"`（JSON 裡有引號），`json.loads` 照實解析成 `str`。JSON 解析成功不代表欄位的型別對。
- **怎麼改**：

改法一：使用前轉型。

```python
import json

reply = '{"label": "spam", "confidence": "0.92"}'
data = json.loads(reply)
if float(data["confidence"]) > 0.8:
    print("auto-approve:", data["label"])
```

<!-- output -->
```text
auto-approve: spam
```
<!-- /output -->

改法二：寫一個驗證函式，把「缺欄位、型別不對、JSON 壞掉」都收在一起處理，失敗就走人工審核。

```python
import json

def parse_reply(text):
    try:
        data = json.loads(text)
        return data["label"], float(data["confidence"])
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        print(f"invalid reply ({type(e).__name__}): {e}")
        return None

for reply in ['{"label": "spam", "confidence": "0.92"}',
              '{"label": "spam"}',
              'Sure! Here is the JSON:']:
    result = parse_reply(reply)
    if result is None:
        print("-> send to human review")
    elif result[1] > 0.8:
        print("auto-approve:", result[0])
```

<!-- output -->
```text
auto-approve: spam
invalid reply (KeyError): 'confidence'
-> send to human review
invalid reply (JSONDecodeError): Expecting value: line 1 column 1 (char 0)
-> send to human review
```
<!-- /output -->

**評分重點**

- 知道模型輸出不可信：要檢查**格式**（是不是合法 JSON）、**欄位**（有沒有）、**型別**（是不是數字）。
- 有失敗時的退路（重試、預設值、轉人工），而不是讓程式直接當掉。

**追問**

- 實務上怎麼做比較完整？→ 用 Pydantic 定義 schema 驗證，型別可以自動轉換、錯誤訊息清楚（第 8 章）；或用模型 API 的結構化輸出功能。
- 驗證失敗要不要重試？→ 可以把錯誤訊息附回 prompt 請模型修正，重試次數要設上限。
- 為什麼不直接 `except Exception`？→ 會把程式本身的 bug 一起吞掉；只抓預期會發生的那幾種錯。

**20 秒口答**

這是 TypeError，發生在比較信心分數那一行，字串不能和浮點數比大小。原因是模型把分數輸出成字串，json loads 照實解析成字串。改法是先轉成 float；更完整的是用驗證函式或 Pydantic 接住錯誤，失敗就重試或轉人工。

</details>

---

## 口答

### Q31. list 和 tuple 差在哪？

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：list 和 tuple 都能裝一串東西，差在哪？什麼時候用 tuple？

<details>
<summary>參考解答</summary>

| | list | tuple |
|---|---|---|
| 能不能改 | 可變 | 不可變 |
| 能不能當 dict key / set 元素 | 不行 | 可以（元素也要都能 hash） |
| 語意 | 同一類東西的集合，數量會變 | 固定結構的一筆資料，每個位置意義不同，例如 `(lat, lng)` |
| 效能 | 稍大 | 稍小、建立稍快（不是選擇的主因） |

```python
cache = {}
cache[(1, 2)] = "ok"
print(cache)
try:
    cache[[1, 2]] = "no"
except TypeError as e:
    print("TypeError:", e)
```

<!-- output -->
```text
{(1, 2): 'ok'}
TypeError: unhashable type: 'list'
```
<!-- /output -->

**評分重點**

- 不只說「一個能改一個不能改」，還要說出**用途**的差別和「能當 key」。

**追問**

- tuple 裡放 list，還能當 dict 的 key 嗎？→ 不行，裡面的 list 不能 hash。
- 函式回傳多個值用的是什麼？→ tuple：`return a, b`。
- 想要有欄位名稱的 tuple？→ `collections.namedtuple`，或 `@dataclass(frozen=True)`。

**20 秒口答**

list 可變，tuple 不可變，所以 tuple 可以當 dict 的 key 或放進 set，list 不行。用途上，list 放同一類、數量會變的東西，tuple 放固定結構的一筆資料。例如座標的經緯度，或函式一次回傳多個值，我會用 tuple。

</details>

### Q32. 查「在不在裡面」，list 和 set 誰快？

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：有一份 10 萬個被封鎖的使用者 id，每個請求都要檢查 id 在不在名單裡。用 list 還是 set？為什麼？

<details>
<summary>參考解答</summary>

用 set。`x in list` 要從頭一個一個比，`O(n)`；`x in set` 用 hash 直接算出位置，平均 `O(1)`。請求量大時差距非常明顯。

| | `x in list` | `x in set` / `x in dict` |
|---|---|---|
| 做法 | 從頭掃到尾 | 算 hash，直接找到位置 |
| 時間 | `O(n)` | 平均 `O(1)` |
| 代價 | — | 記憶體比較多、元素要能 hash、沒有順序 |

**評分重點**

- 講出 `O(n)` vs `O(1)`，以及背後是 hash table。
- 講得出 set 的代價，不是「set 永遠比較好」。

**追問**

- set 什麼情況會變慢？→ 很多元素的 hash 撞在一起時，最壞是 `O(n)`；一般資料很少遇到。
- 名單會一直變動，還適合 set 嗎？→ 適合，`add` / `discard` 也是平均 `O(1)`。
- 還要保留順序呢？→ 用 dict 的 key（Python 3.7 起保留插入順序），查找一樣是 `O(1)`。

**20 秒口答**

我會用 set。list 查找要從頭一個一個比，是 O n；set 底層是 hash table，用 hash 直接算出位置，平均是 O 一。代價是比較吃記憶體、沒有順序，元素也必須能 hash。像封鎖名單這種大量重複查詢的情況，一定是轉成 set。

</details>

### Q33. 淺複製和深複製

**類型**：口答 · **範圍**：[第 1 章 變數與物件模型](01-variables-and-objects.md)

**題目**：我要複製一份 agent 的設定拿來做實驗，改實驗那份時不能影響原本的設定。怎麼複製？

<details>
<summary>參考解答</summary>

設定裡有巢狀的 list / dict，要用 `copy.deepcopy`。`dict.copy()` 只複製外層，裡面的 list 還是共用的：

```python
import copy

base = {"name": "bot", "tools": ["search"]}
a = base.copy()
b = copy.deepcopy(base)
a["name"] = "bot-a"
a["tools"].append("calc")
print(base)
print(b)
```

<!-- output -->
```text
{'name': 'bot', 'tools': ['search', 'calc']}
{'name': 'bot', 'tools': ['search']}
```
<!-- /output -->

`a["name"] = ...` 改的是 `a` 這個新外層的格子，不影響 `base`；`a["tools"]` 和 `base["tools"]` 是同一個 list，`append` 兩邊都看到。`deepcopy` 的 `b` 完全不受影響。

**評分重點**

- 講得出淺複製「外層新、內層共用」。
- 會根據資料結構選擇：有巢狀可變物件 → 深複製。

**追問**

- 淺複製有哪些寫法？→ `d.copy()`、`dict(d)`、`copy.copy(d)`；list 是 `lst.copy()`、`lst[:]`、`list(lst)`。
- `deepcopy` 的代價？→ 要走遍整個結構，慢也耗記憶體；物件很大時考慮只複製會改的那部分。
- 什麼時候淺複製就夠？→ 值都是不可變的（數字、字串），或內層本來就打算共用。

**20 秒口答**

淺複製只做出新的外層，裡面的 list 或 dict 還是同一個物件；深複製會把內層也遞迴複製一份。所以設定裡有巢狀的 tools list，用 dict 的 copy 再 append，原本的設定也會被改。這種情況我會用 deepcopy。

</details>

### Q34. 可變預設參數

**類型**：口答 · **範圍**：[第 5 章 流程控制與函式](05-control-flow-and-functions.md)

**題目**：為什麼大家都說「不要用 list 當預設參數」？會發生什麼事？怎麼寫才對？

<details>
<summary>參考解答</summary>

預設值在 `def` 執行時**只建立一次**，存在函式物件上，之後每次沒傳參數的呼叫都共用它：

```python
def add_item(item, items=[]):
    items.append(item)
    return items

add_item("a")
add_item("b")
print(add_item.__defaults__)
```

<!-- output -->
```text
(['a', 'b'],)
```
<!-- /output -->

正確寫法：用 `None` 當預設值，在函式裡才建立新 list：

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("a"))
print(add_item("b"))
```

<!-- output -->
```text
['a']
['b']
```
<!-- /output -->

**評分重點**

- 講得出「定義時建立一次」這個根本原因，而不只是背「不要這樣寫」。
- 修正用 `if items is None`。

**追問**

- 為什麼不寫 `items = items or []`？→ 呼叫端傳進一個空 list、希望函式往裡面加東西時，空 list 是假值，會被換成新 list，呼叫端就拿不到結果。
- dataclass 的欄位要預設空 list 怎麼寫？→ `field(default_factory=list)`；直接寫 `= []` 會報 `ValueError`。
- class 屬性也有同樣的問題嗎？→ 有，在類別層級寫 `members = []`，所有實例共用（見 Q35）。

**20 秒口答**

因為預設參數在定義函式時只建立一次，之後每次沒傳參數的呼叫都共用同一個 list，資料會越積越多。例如呼叫兩次加 a 和加 b，第二次會拿到 a 和 b。正確寫法是預設值用 None，在函式裡判斷是 None 才建立新的 list。

</details>

### Q35. 類別變數和實例變數

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：這段程式建了兩個 Team，只把 amy 加進 A 隊，為什麼 B 隊也有 amy？

```python
class Team:
    members = []

    def __init__(self, name):
        self.name = name

    def add(self, person):
        self.members.append(person)

a = Team("A")
b = Team("B")
a.add("amy")
print(b.members)
print(a.members is b.members)
```

<details>
<summary>參考解答</summary>

<!-- output -->
```text
['amy']
True
```
<!-- /output -->

`members = []` 寫在類別層級，是**類別變數**，所有實例共用同一個 list。`self.members` 在實例上找不到 `members`，就往類別找到這個共用的 list，`append` 改的是它。`self.name` 是在 `__init__` 裡賦值的**實例變數**，每個實例各一份。

正確寫法：每個實例自己的資料放在 `__init__`：

```python
class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, person):
        self.members.append(person)

a = Team("A")
b = Team("B")
a.add("amy")
print(a.members, b.members)
```

<!-- output -->
```text
['amy'] []
```
<!-- /output -->

**評分重點**

- 分得清類別變數（類別上，共用）和實例變數（`self.x = ...`，各自一份）。
- 知道屬性查找順序：先找實例，找不到再找類別。

**追問**

- 那類別變數適合放什麼？→ 所有實例共用、不會被個別修改的東西，例如常數 `MAX_SIZE = 10`，或刻意共用的計數器 `Team.count += 1`。
- 類別變數是 int，`a.count = 5` 會改到 B 嗎？→ 不會。這是**賦值**，會在 `a` 身上建立一個同名的實例變數，遮住類別變數；只有 `append` 這種改物件的操作才會影響大家。
- `self` 是什麼？→ 呼叫方法時自動傳入的實例本身，`a.add("amy")` 等於 `Team.add(a, "amy")`。

**20 秒口答**

因為 members 寫在類別層級，是所有實例共用的類別變數。self 點 members 在實例上找不到，就往類別找到那個共用的 list，所以 append 兩隊都看得到。每個實例自己的資料，要在 init 裡用 self 賦值。

</details>

### Q36. generator 和 yield

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：什麼是 generator？`yield` 和 `return` 差在哪？什麼時候用？

<details>
<summary>參考解答</summary>

有 `yield` 的函式呼叫後不會馬上執行，而是回傳一個 generator。每次跟它要下一個值（`next()` 或 `for`），它才往下執行到下一個 `yield`，交出一個值後**暫停**，保留所有區域變數，下次從暫停的地方繼續。`return` 則是直接結束函式。

```python
def read_lines():
    print("start")
    yield "line 1"
    print("middle")
    yield "line 2"

gen = read_lines()
print("created")
print(next(gen))
print(next(gen))
print(list(gen))
```

<!-- output -->
```text
created
start
line 1
middle
line 2
[]
```
<!-- /output -->

注意 `start` 在 `created` **後面**才印出來：建立 generator 時函式還沒開始跑。

**評分重點**

- 講得出 lazy：要一個才算一個，記憶體只放目前這一個。
- 講得出用途：大檔案逐行處理、串流資料、無限序列、LLM 串流回應逐段產生。

**追問**

- generator 和 list comprehension 怎麼選？→ 資料大、只走一次就用 generator expression `(x for x in ...)`；要重複使用、要索引、要 `len` 就用 list。
- generator 可以走兩次嗎？→ 不行，走完就空了（上面最後的 `[]`），要重新呼叫函式建立新的。
- iterator 和 iterable 差在哪？→ iterable 是能被 `for` 走的東西（有 `__iter__`，例如 list）；iterator 是「正在走」的那個游標（有 `__next__`）。generator 是一種 iterator。

**20 秒口答**

generator 是有 yield 的函式，呼叫時不會馬上執行，每次跟它要值才跑到下一個 yield，交出值後暫停；return 則是直接結束函式。好處是要一個才算一個，很省記憶體，例如逐行處理大檔案，或逐段交出模型的串流回應。

</details>

### Q37. with 和 context manager

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：`with open(...) as f:` 的 `with` 在做什麼？為什麼比自己 `f.close()` 好？

<details>
<summary>參考解答</summary>

`with` 會在進入區塊時呼叫物件的 `__enter__`，離開區塊時**一定**呼叫 `__exit__`，就算區塊裡發生例外也一樣。檔案的 `__exit__` 會關檔，所以不會因為中途出錯而忘了關。

用 `contextlib.contextmanager` 自己寫一個看看流程：

```python
from contextlib import contextmanager

@contextmanager
def opened(name):
    print("open", name)
    try:
        yield name
    finally:
        print("close", name)

try:
    with opened("data.txt") as f:
        print("using", f)
        raise ValueError("bad row")
except ValueError as e:
    print("caught:", e)
```

<!-- output -->
```text
open data.txt
using data.txt
close data.txt
caught: bad row
```
<!-- /output -->

例外發生後，`close` 還是先印出來，例外才傳到外面被接住。

**評分重點**

- 講得出 `__enter__` / `__exit__`，以及「發生例外也會清理」。
- 舉得出檔案以外的例子：鎖（`threading.Lock`）、資料庫交易、暫時切換設定、計時。

**追問**

- 自己寫 `f = open(...)`、最後 `f.close()` 有什麼問題？→ 中間如果報錯，`close()` 不會執行；要寫 `try/finally` 才安全，`with` 就是幫你包好這件事。
- `__exit__` 回傳 `True` 會怎樣？→ 例外會被吞掉，不再往外傳；一般不要這樣做。
- 一次開兩個檔案？→ `with open(a) as f1, open(b) as f2:`。

**20 秒口答**

with 會在進入區塊時呼叫 enter，離開時一定呼叫 exit，就算中間發生例外也一樣。所以用 with 開檔案，不管有沒有出錯都會自動關檔，不用自己寫 try finally。除了檔案，鎖、資料庫交易、計時這類需要成對清理的資源，我都會用 with。

</details>

### Q38. decorator

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：什麼是 decorator？寫一個會印出呼叫紀錄的 decorator。

<details>
<summary>參考解答</summary>

decorator 是「接收一個函式、回傳一個新函式」的函式，用來在**不改原本程式碼**的情況下加上額外的行為。`@log_call` 寫在 `def add` 上面，等於 `add = log_call(add)`。

```python
import functools

def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_call
def add(a, b):
    return a + b

add(2, 3)
print(add.__name__)
```

<!-- output -->
```text
calling add(2, 3)
add returned 5
add
```
<!-- /output -->

**評分重點**

- 講得出 `@dec` 等於 `f = dec(f)`。
- `wrapper` 用 `*args, **kwargs` 把參數原封不動轉交。
- 知道 `functools.wraps` 的用途。

**追問**

- `functools.wraps` 做什麼？→ 把原函式的 `__name__`、`__doc__` 等資訊複製到 `wrapper` 上。沒有它，`add.__name__` 會變成 `wrapper`，除錯和文件都會亂。
- 要寫帶參數的 decorator，例如 `@retry(times=3)`？→ 多包一層：`retry(times)` 回傳真正的 decorator，decorator 再回傳 `wrapper`，總共三層函式。
- 實務上用在哪？→ 重試、快取（`functools.lru_cache`）、計時、記 log、權限檢查、FastAPI 的路由 `@app.get(...)`。

**20 秒口答**

decorator 是接收一個函式、回傳新函式的函式，不改原本的程式碼就能加上額外行為。在函式上面寫小老鼠 log call，等於把函式換成包裝過的版本。實務上我用它做重試、快取和記 log，並用 wraps 保留函式名稱。

</details>

### Q39. GIL 與並行的選擇

**類型**：口答 · **範圍**：[第 7 章 觀念口答題](07-concepts.md)

**題目**：Python 有 GIL，那 threading 還有用嗎？threading、multiprocessing、asyncio 各適合什麼？

<details>
<summary>參考解答</summary>

GIL（Global Interpreter Lock）讓 CPython 同一時間只有一個執行緒在執行 Python bytecode。但執行緒在**等待 I/O**（網路、檔案、`sleep`）時會釋放 GIL，所以：

| 工作類型 | 選擇 | 原因 |
|---|---|---|
| I/O-bound，數量不多，或要用同步的函式庫 | `threading` | 等待時釋放 GIL，其他執行緒可以跑 |
| I/O-bound，大量同時連線（例如並行呼叫模型 API） | `asyncio` | 單執行緒用 event loop 切換，開銷最小，可以同時等上千個請求 |
| CPU-bound（純 Python 的大量計算） | `multiprocessing` | 每個 process 有自己的 GIL，真的用到多核心 |

NumPy 這類 C 擴充在計算時會釋放 GIL，所以不受影響。Python 3.13 起另外提供可以關掉 GIL 的 free-threaded 版本（3.13 是實驗性質，3.14 起正式支援），但還不是預設的版本。

**評分重點**

- 先分 I/O-bound 和 CPU-bound，再選工具。
- 知道 GIL 不影響 I/O 等待。

**追問**

- 有 GIL 為什麼還需要 `Lock`？→ GIL 只保證一次執行一條 bytecode；`count += 1` 是好幾條 bytecode（讀、加、寫），中間可能被切換，還是會 race condition。
- multiprocessing 的代價？→ 啟動 process 比較慢、記憶體不共享，傳資料要 pickle 序列化。
- asyncio 裡呼叫 `time.sleep(1)` 或同步的 `requests` 會怎樣？→ 整個 event loop 被卡住，其他任務都不能跑；要用 `await asyncio.sleep()` 和支援 async 的函式庫（例如 `httpx`），或用 `asyncio.to_thread` 丟到執行緒。

**20 秒口答**

GIL 讓同一時間只有一個執行緒跑 Python 程式碼，但等 I/O 時會釋放。所以 CPU 密集的計算要用 multiprocessing 才吃得到多核心，等網路這種 I/O 密集的工作用 threading 或 asyncio，例如並行呼叫模型 API。

</details>

### Q40. 並行呼叫模型 API

**類型**：口答 · **範圍**：[第 8 章 AI 應用工程師會被延伸問的 Python](08-python-for-ai-engineers.md)

**題目**：要對 100 筆資料各呼叫一次模型 API，一個一個呼叫太慢。用 Python 怎麼並行？要注意什麼？

<details>
<summary>參考解答</summary>

用 `asyncio.gather` 同時發出請求，等待時間重疊，總時間接近最慢的那一個，而不是全部相加。下面用 `asyncio.sleep` 模擬 API 的等待時間：

```python
import asyncio

async def call_model(prompt, delay):
    await asyncio.sleep(delay)
    return f"answer to {prompt}"

async def main():
    results = await asyncio.gather(
        call_model("q1", 0.3),
        call_model("q2", 0.1),
        call_model("q3", 0.2),
    )
    print(results)

asyncio.run(main())
```

<!-- output -->
```text
['answer to q1', 'answer to q2', 'answer to q3']
```
<!-- /output -->

`q2` 最先完成，但 `gather` 回傳的順序和**傳入的順序**一樣。

實務上還要加上：

| 問題 | 做法 |
|---|---|
| API 有速率限制 | `asyncio.Semaphore(10)` 限制同時最多 10 個請求 |
| 某一個請求失敗 | `gather(..., return_exceptions=True)` 讓失敗變成結果的一部分，不會讓其他結果一起丟掉 |
| 暫時性錯誤（429、逾時） | 重試加指數退避（exponential backoff），並設最大次數 |
| 請求卡住 | `asyncio.wait_for(..., timeout=30)` 設逾時 |

**評分重點**

- 知道這是 I/O-bound，選 asyncio（或執行緒池），不是 multiprocessing。
- 主動提到速率限制和錯誤處理，不是只會 `gather`。

**追問**

- 為什麼 `call_model` 裡不能用 `time.sleep` 或同步的 `requests`？→ 會卡住整個 event loop，所有請求又變回一個一個來。
- `gather` 裡有一個丟例外，預設會怎樣？→ `await gather` 直接丟出第一個例外，其他任務繼續跑但你拿不到它們的結果；所以用 `return_exceptions=True` 或 `asyncio.TaskGroup` 處理。
- 不想改成 async，有更簡單的方法嗎？→ `concurrent.futures.ThreadPoolExecutor` 搭配同步的 SDK，`max_workers` 控制並行數量。

**20 秒口答**

呼叫 API 是 I/O 密集，我會用 asyncio 的 gather 同時發出請求，總時間接近最慢的那一個。實務上用 Semaphore 限制同時的請求數，避免撞到速率限制。每個請求設逾時，暫時性錯誤用指數退避重試，單一失敗不拖垮其他結果。

</details>

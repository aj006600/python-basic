# 第 3 章 tuple、set、dict、str【必考】

> **一句話重點**：tuple 是「不能改的 list」，set 是「只管有沒有、不管順序和重複」，dict 是「用 key 查 value」，str 是「不能改的字元序列，方法都回傳新字串」。面試的輸出題幾乎都在考兩件事：**能不能改**、**怎麼取值**。list 在[第 2 章](02-list.md)，物件模型（可變、不可變、`is`）在[第 1 章](01-variables-and-objects.md)。

---

## 3.1 tuple 不可變、單元素 tuple 的逗號【必考】

<details>
<summary>觀念說明</summary>

白話：tuple 建好之後，**每一格指向哪個物件就固定了**。可以用索引、切片讀，但不能 `append`、不能改某一格。適合表示內容固定的一組值，例如座標、函式回傳多個值（和 list 的比較見[第 7 章](07-concepts.md)）。

```python
t = (10, 20, 30)
print(t[0], t[-1], len(t))
print(t[1:])
```

<!-- output -->
```text
10 30 3
(20, 30)
```
<!-- /output -->

決定「這是不是 tuple」的是**逗號**，不是括號。括號只是一般的運算括號（題 1、題 2）：

| 寫法 | 得到什麼 | 型別 |
|---|---|---|
| `()`、`tuple()` | 空 tuple | `tuple` |
| `(1)` | `1`（括號只是運算括號） | `int` |
| `(1,)` | `(1,)` | `tuple` |
| `1, 2` | `(1, 2)`（沒括號也是 tuple） | `tuple` |

tuple 解包（`x, y = point`、`a, b = b, a`、`first, *rest = t`）在[第 2 章](02-list.md)。

</details>

**題 1**（猜輸出）單元素 tuple

```python
a = (5)
b = (5,)
c = 5,
print(type(a).__name__, type(b).__name__, type(c).__name__)
print(a * 2, b * 2, c)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
int tuple tuple
10 (5, 5) (5,)
```
<!-- /output -->

`(5)` 只是加了括號的整數 5，`5 * 2` 是 10；`(5,)` 才是 tuple，tuple 乘 2 是把元素重複兩次。`c = 5,` 沒有括號也是 tuple：行尾多打一個逗號（例如 `x = 1,`），就會不小心做出 tuple。

</details>

**題 2**（A 和 B 哪個會報錯）有括號不一定是 tuple

A

```python
t = ("only")
print(len(t), t[0])
```

B

<!-- verify: error TypeError -->

```python
t = (1)
print(len(t))
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：`(1)` 就是整數 1，整數沒有長度。A 沒報錯，但 `("only")` 也不是 tuple，而是字串 `"only"`，所以長度是 4、`t[0]` 是 `'o'`。單元素 tuple 一定要加逗號：`("only",)`、`(1,)`。

A 的輸出：

<!-- output -->
```text
4 o
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(len(t))
          ~~~^^^
TypeError: object of type 'int' has no len()
```
<!-- /output -->

</details>

**口答**：tuple 是什麼？只有一個元素的 tuple 怎麼寫？

<details>
<summary>20 秒口答與追問</summary>

tuple 是不可變的序列，建好之後不能新增、刪除或改某一格。決定它是不是 tuple 的是逗號，不是括號，所以只有一個元素時要寫一加逗號。例如括號裡只寫一，那只是整數一而已。

</details>

---

## 3.2 tuple 裡面放 list【必考】

<details>
<summary>觀念說明</summary>

tuple 不可變的是「**每一格指向誰**」，不是「格子裡的物件」。格子裡放的是 list，那個 list 照樣可以原地修改。題 3 的 A 執行完：

```text
t ──► ( Ⓧ, 2 )      兩格永遠指向 Ⓧ 和 2，換不掉
Ⓧ = [1, 3]          但 Ⓧ 是 list，可以 append
```

| 操作 | 結果 | 原因 |
|---|---|---|
| `t[0].append(3)` | 成功 | 改的是 list Ⓧ，不是 tuple |
| `t[0] = [1, 3]` | `TypeError` | 想讓 tuple 的第 0 格改指別的物件 |
| `t[0] += [3]` | **`TypeError`，但 list 已經被改了** | 先原地修改 list（成功），再寫回 tuple（失敗），見[第 1 章題 16](01-variables-and-objects.md#18-a--x-vs-a--a--x必考) |
| `hash(t)`、拿 `t` 當 dict key | `TypeError` | 裡面有不可 hash 的 list |

<!-- verify: error TypeError -->

```python
t = ([1], 2)
d = {t: "x"}
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    d = {t: "x"}
        ^^^^^^^^
TypeError: unhashable type: 'list'
```
<!-- /output -->

</details>

**題 3**（A 和 B 哪個會報錯）tuple 裡的 list：改內容 vs 換格子

A

```python
t = ([1], 2)
t[0].append(3)
print(t)
```

B

<!-- verify: error TypeError -->

```python
t = ([1], 2)
t[0] = [1, 3]
print(t)
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：B 想讓 tuple 的第 0 格改指一個新 list，tuple 不允許。A 改的是第 0 格那個 list 本身，合法。

A 的輸出：

<!-- output -->
```text
([1, 3], 2)
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    t[0] = [1, 3]
    ~^^^
TypeError: 'tuple' object does not support item assignment
```
<!-- /output -->

</details>

**口答**：tuple 裡面放 list，這個 tuple 還算不可變嗎？

<details>
<summary>20 秒口答與追問</summary>

tuple 不可變指的是每一格指向哪個物件不能換，但格子裡的 list 本身還是能改。所以對裡面的 list 做 append 會成功，把那一格換成新的 list 就會報 TypeError。這種 tuple 也不能當 dict 的 key。

</details>

---

## 3.3 set 無序不重複、集合運算【必考】

<details>
<summary>觀念說明</summary>

白話：set 只回答「**某個東西在不在裡面**」。重複的會自動合併，也不記得放進去的順序。`in` 查詢平均是 O(1)，比 list 的 O(n) 快得多（為什麼快見[第 7 章](07-concepts.md)）。

印 set 時看到的順序**不代表任何意義**：小整數剛好常常看起來像排好序，字串的順序甚至每次執行都可能不同。需要固定順序就用 `sorted(...)`；要去重又保留原本的順序，見題 4。

集合運算（題 5）：

| 運算子 | 方法 | 意思 | 題 5 的結果 |
|---|---|---|---|
| `a \| b` | `a.union(b)` | 聯集：在 a 或 b | `{1, 2, 3, 4}` |
| `a & b` | `a.intersection(b)` | 交集：同時在 a 和 b | `{3}` |
| `a - b` | `a.difference(b)` | 差集：在 a、不在 b | `{1, 2}` |
| `a ^ b` | `a.symmetric_difference(b)` | 對稱差：只在其中一邊 | `{1, 2, 4}` |

增刪元素（題 6）：

| 方法 | 作用 | 元素不存在時 |
|---|---|---|
| `s.add(x)` | 加入（已經有就什麼都不做） | — |
| `s.remove(x)` | 刪除 | **`KeyError`** |
| `s.discard(x)` | 刪除 | 安靜地什麼都不做 |

</details>

**題 4**（猜輸出）set 去重

```python
nums = [3, 1, 3, 2, 1]
s = set(nums)
print(len(nums), len(s))
print(2 in s, sorted(s))
print(list(dict.fromkeys(nums)))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
5 3
True [1, 2, 3]
[3, 1, 2]
```
<!-- /output -->

set 會把重複的值合併，只剩 1、2、3 三個；`in` 查有沒有，`sorted` 給出固定的順序。set 不記順序，`list(set(nums))` 的順序沒有保證；要去重又保留原本的順序，用 `list(dict.fromkeys(nums))`：dict 的 key 不重複，而且保留插入順序。

</details>

**題 5**（猜輸出）集合運算

```python
a = {1, 2, 3}
b = {3, 4}
print(a | b, a & b)
print(a - b, b - a)
print(a ^ b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{1, 2, 3, 4} {3}
{1, 2} {4}
{1, 2, 4}
```
<!-- /output -->

差集有方向性：`a - b` 是「在 a 不在 b」，`b - a` 是「在 b 不在 a」。`^` 是只在其中一邊的元素。

</details>

**題 6**（A 和 B 哪個會報錯）set 刪除不存在的元素

A

```python
s = {1, 2}
s.discard(3)
print(s)
```

B

<!-- verify: error KeyError -->

```python
s = {1, 2}
s.remove(3)
print(s)
```

<details>
<summary>答案</summary>

**B 報錯，`KeyError`**：`remove` 找不到元素會報錯（set 用的是和 dict key 一樣的機制，所以是 `KeyError`）。A 的 `discard` 找不到就安靜地什麼都不做。

A 的輸出：

<!-- output -->
```text
{1, 2}
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    s.remove(3)
    ~~~~~~~~^^^
KeyError: 3
```
<!-- /output -->

</details>

**口答**：set 有什麼特性？適合用在哪裡？

<details>
<summary>20 秒口答與追問</summary>

set 是無序而且不重複的集合，底層是 hash table，所以查某個值在不在平均是 O(1)。它很適合拿來去重，也支援聯集、交集、差集。例如兩個使用者清單取交集，就能找出共同的使用者。

</details>

---

## 3.4 set 不能用索引、不能放 list、`{}` 不是空 set【必考】

<details>
<summary>觀念說明</summary>

set 沒有順序，所以沒有「第 0 個」，用索引會報 `TypeError`（題 7）。

set 的元素和 dict 的 key 一樣要能算 hash，可變的 list 不行，會報 `TypeError: unhashable type: 'list'`（原因見 3.6）。要放「一組數字」就改用 tuple：`{(1, 2), (3,)}`。

`{}` 是**空 dict**，空 set 要寫 `set()`；`{1}` 這種有元素的大括號才是 set（題 8）。

</details>

**題 7**（A 和 B 哪個會報錯）set 能不能用索引

A

<!-- verify: error TypeError -->

```python
s = {10, 20}
print(s[0])
```

B

```python
s = {10, 20}
print(10 in s)
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：set 沒有順序，不支援索引（not subscriptable，意思是不能用中括號 `x[...]` 取值；set、int、`None` 都不行）。要知道某個值在不在，用 B 的 `in`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(s[0])
          ~^^^
TypeError: 'set' object is not subscriptable
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
True
```
<!-- /output -->

</details>

**題 8**（A 和 B 哪個會報錯）`{}` 是空 set 嗎

A

```python
s = set()
s.add(1)
print(s)
```

B

<!-- verify: error AttributeError -->

```python
s = {}
s.add(1)
print(s)
```

<details>
<summary>答案</summary>

**B 報錯，`AttributeError`**：`{}` 是空 **dict**（dict 比 set 早出現，佔用了這個寫法），dict 沒有 `add`。空 set 要寫 A 的 `set()`。

A 的輸出：

<!-- output -->
```text
{1}
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    s.add(1)
    ^^^^^
AttributeError: 'dict' object has no attribute 'add'
```
<!-- /output -->

</details>

**口答**：set 能用索引取值嗎？能放 list 嗎？

<details>
<summary>20 秒口答與追問</summary>

set 沒有順序，所以不能用索引取值，會報 not subscriptable。它的元素必須能 hash，所以不能放 list，要改用 tuple。另外空的大括號是空 dict，不是空 set，空 set 要寫 set 加括號。

- 追問：真的要拿 set 裡的「某一個」元素呢？→ `next(iter(s))`，或排序後再取：`sorted(s)[0]`。

</details>

---

## 3.5 `d[k]` vs `d.get(k)`、`KeyError`【必考】

<details>
<summary>觀念說明</summary>

| 寫法 | key 存在 | key 不存在 |
|---|---|---|
| `d[k]` | 回傳 value | **`KeyError`**（題 10） |
| `d.get(k)` | 回傳 value | `None` |
| `d.get(k, 預設值)` | 回傳 value | 預設值 |
| `k in d` | `True` | `False` |

`get` 只是查詢，**不會把 key 加進 dict**（題 9）。`d[k] += 1` 要先讀出 `d[k]`，key 不存在一樣報 `KeyError`；計數的寫法見 3.9。

怎麼選：**這個 key 一定要有**（缺了代表資料有問題）→ 用 `d[k]`，讓它早點報錯；全部用 `get` 會讓 `None` 一路流到後面，在別的地方才出錯，更難 debug。**可能沒有**而且有合理預設值 → 用 `d.get(k, 預設值)`。

注意 `in` 查的是 **key**，不是 value（題 11）。

</details>

**題 9**（猜輸出）`d[k]` 以外的取值方式

```python
d = {"a": 1}
print(d.get("b"), d.get("b", 0), d.get("a", 0))
print(len(d), "b" in d)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
None 0 1
1 False
```
<!-- /output -->

`get` 找不到 key 時回傳 `None` 或你給的預設值；找得到時預設值不會用到。`get` 也不會新增 key，所以長度還是 1。

</details>

**題 10**（A 和 B 哪個會報錯）取不存在的 key

A

<!-- verify: error KeyError -->

```python
d = {"a": 1}
print(d["b"])
```

B

```python
d = {"a": 1}
print(d.get("b"))
```

<details>
<summary>答案</summary>

**A 報錯，`KeyError`**：中括號取不存在的 key 會報錯，錯誤訊息就是那個 key。B 的 `get` 找不到時回傳 `None`。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(d["b"])
          ~^^^^^
KeyError: 'b'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
None
```
<!-- /output -->

</details>

**題 11**（猜輸出）`in` 查的是什麼

```python
d = {"a": 1, "b": 2}
print(1 in d, "a" in d, 1 in d.values())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
False True True
```
<!-- /output -->

對 dict 用 `in` 查的是 key。要查 value 得寫 `in d.values()`，而且那是 O(n)。

</details>

**口答**：dict 用中括號取值和用 get 差在哪？

<details>
<summary>20 秒口答與追問</summary>

dict 用中括號取值時，key 不存在會報 KeyError；用 get 則會回傳 None 或我給的預設值。差別在於一定要有的 key 我用中括號，讓錯誤早點出現；可能沒有的才用 get。例如讀設定檔的選填欄位，就用 get 給預設值。

</details>

---

## 3.6 哪些東西可以當 dict 的 key【必考】

<details>
<summary>觀念說明</summary>

key 必須是 **hashable**（能算出固定的 hash 值），實務上就是「不可變」的東西：

| 可以當 key | 不能當 key |
|---|---|
| `int`、`float`、`bool`、`str`、`None` | `list` |
| `tuple`（裡面也都要能 hash） | `dict` |
| `frozenset` | `set` |

為什麼 list 不行：dict 用 key 的 hash 決定資料放在哪一格。key 如果是 list，之後被 `append`，hash 跟著變，就再也找不到那筆資料了（題 12）。

同一個 key 重複出現時，不會報錯，而是後面的 value 覆蓋前面的（題 13）。【加分】`1`、`1.0`、`True` 彼此 `==` 而且 hash 相同，在 dict 裡算**同一個 key**（題 14）。

</details>

**題 12**（A 和 B 哪個會報錯）什麼能當 dict 的 key

A

```python
d = {}
d[1] = "int"
d["1"] = "str"
d[(1, 2)] = "tuple"
d[None] = "none"
print(d)
```

B

<!-- verify: error TypeError -->

```python
d = {}
d[[1, 2]] = "list"
print(d)
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：list 可變、不能算 hash，不能當 key；要用一組值當 key 就改成 tuple。A 的 `int`、`str`、`tuple`、`None` 都不可變，而且 `1` 和 `"1"` 是兩個不同的 key。

A 的輸出：

<!-- output -->
```text
{1: 'int', '1': 'str', (1, 2): 'tuple', None: 'none'}
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    d[[1, 2]] = "list"
    ~^^^^^^^^
TypeError: unhashable type: 'list'
```
<!-- /output -->

</details>

**題 13**（猜輸出）dict 字面值裡重複的 key

```python
d = {"a": 1, "b": 2, "a": 3}
print(d, len(d))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{'a': 3, 'b': 2} 2
```
<!-- /output -->

不會報錯。同一個 key 出現兩次，後面的 value 覆蓋前面的；位置維持 `"a"` 第一次出現的地方。

</details>

**題 14**（猜輸出）`1`、`True`、`1.0` 當 key（難）

```python
d = {1: "a", True: "b", 1.0: "c"}
print(d)
print(len(d))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{1: 'c'}
1
```
<!-- /output -->

`1 == True == 1.0`，而且三者的 hash 相同，dict 視為**同一個 key**。key 保留第一次放進去的 `1`，value 被後面一路覆蓋成 `"c"`。

</details>

**口答**：哪些東西可以當 dict 的 key？為什麼 list 不行？

<details>
<summary>20 秒口答與追問</summary>

dict 的 key 必須是 hashable，也就是不可變的東西，像數字、字串、裡面都能 hash 的 tuple。因為 dict 用 key 的 hash 決定存放位置，可變的 key 一改就找不到了。所以 list、dict、set 都不能當 key。

- 追問：自己寫的 class 的物件能當 key 嗎？→ 預設可以（用 `id` 算 hash）；如果自己定義了 `__eq__` 卻沒定義 `__hash__`，就會變成不能 hash。

</details>

---

## 3.7 遍歷 dict、邊遍歷邊修改的錯誤【必考】

<details>
<summary>觀念說明</summary>

直接 `for k in d` 拿到的是 key。Python 3.7 起，語言規格保證 dict **保留插入順序**：

```python
d = {"b": 2, "a": 1}
for k in d:
    print(k)
for v in d.values():
    print(v)
for k, v in d.items():
    print(k, v)
```

<!-- output -->
```text
b
a
2
1
b 2
a 1
```
<!-- /output -->

| 寫法 | 每圈拿到 |
|---|---|
| `for k in d` / `for k in d.keys()` | key |
| `for v in d.values()` | value |
| `for k, v in d.items()` | `(key, value)`，順便解包 |

**邊遍歷邊增刪 key** 會報 `RuntimeError`，因為 dict 的大小在迭代中途變了（題 15）。兩種正確改法：

| 改法 | 做法 |
|---|---|
| 對**複本**迭代 | `for k in list(d)`：迭代的是另一個 list，刪原本的 dict 不受影響（題 15 的 B） |
| 建一個**新 dict** | `d = {k: v for k, v in d.items() if v != 2}`：只留下要的，最常用、最不容易錯 |

只**改既有 key 的 value** 不會報錯（大小沒變），見題 16。

</details>

**題 15**（A 和 B 哪個會報錯）邊遍歷邊刪 key

A

<!-- verify: error RuntimeError -->

```python
d = {"a": 1, "b": 2, "c": 3}
for k in d:
    if d[k] == 2:
        del d[k]
print(d)
```

B

```python
d = {"a": 1, "b": 2, "c": 3}
for k in list(d):
    if d[k] == 2:
        del d[k]
print(d)
```

<details>
<summary>答案</summary>

**A 報錯，`RuntimeError`**：迭代 dict 的途中刪掉 key，dict 大小變了。B 迭代的是 `list(d)` 這份 key 的複本，刪原本的 dict 不影響迴圈。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    for k in d:
             ^
RuntimeError: dictionary changed size during iteration
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
{'a': 1, 'c': 3}
```
<!-- /output -->

</details>

**題 16**（猜輸出）邊遍歷邊改 value

```python
d = {"a": 1, "b": 2}
for k in d:
    d[k] *= 10
print(d)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{'a': 10, 'b': 20}
```
<!-- /output -->

**不會報錯。** 只改既有 key 的 value，dict 的大小沒變。會報 `RuntimeError` 的是迭代中**新增或刪除 key**。

</details>

**口答**：怎麼遍歷 dict？可以邊遍歷邊刪 key 嗎？

<details>
<summary>20 秒口答與追問</summary>

for 一個 dict 拿到的是 key，要連 value 一起拿就用 items。迭代途中增刪 key 會報 RuntimeError，因為大小變了，只改 value 沒問題。要刪東西時，我對 key 的複本迭代，或建一個新的 dict。

</details>

---

## 3.8 dict comprehension【常考】

<details>
<summary>觀念說明</summary>

和 list comprehension 一樣，只是用 `{key: value for ...}`：

```python
words = ["apple", "kiwi", "fig"]
print({w: len(w) for w in words})
print({n: n * n for n in range(5) if n % 2 == 0})
print({v: k for k, v in {"a": 1, "b": 2}.items()})
```

<!-- output -->
```text
{'apple': 5, 'kiwi': 4, 'fig': 3}
{0: 0, 2: 4, 4: 16}
{1: 'a', 2: 'b'}
```
<!-- /output -->

第三行是常見的「key 和 value 對調」。如果產生了重複的 key，**後面的覆蓋前面的**（題 17）。

</details>

**題 17**（猜輸出）dict comprehension 產生重複的 key

```python
words = ["hi", "ok", "yes"]
d = {len(w): w for w in words}
print(d)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{2: 'ok', 3: 'yes'}
```
<!-- /output -->

`"hi"` 和 `"ok"` 長度都是 2，`"ok"` 後到，覆蓋了 `"hi"`。

</details>

**口答**：dict comprehension 怎麼寫？

<details>
<summary>20 秒口答與追問</summary>

dict comprehension 是用大括號加上 key 冒號 value 再接 for，一行建出一個 dict。它比先建空 dict 再用迴圈塞值簡潔，也可以加 if 篩選。例如把單字對應到長度，或把 key 和 value 對調。

</details>

---

## 3.9 分組與計數：`setdefault`、`defaultdict`、`Counter`【加分】

<details>
<summary>觀念說明</summary>

兩個常見的「分組」「計數」寫法，點到為止。計數不能直接寫 `counts[w] += 1`，第一次遇到 `w` 時還沒有這個 key，會報 `KeyError`（3.5）：

```python
from collections import Counter, defaultdict

groups = {}
for name, team in [("Amy", "A"), ("Bob", "B"), ("Cat", "A")]:
    groups.setdefault(team, []).append(name)
print(groups)

words = ["ai", "ml", "ai"]
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)

counts = defaultdict(int)
for w in words:
    counts[w] += 1
print(dict(counts))

c = Counter("banana")
print(c["a"], c["z"])
print(c.most_common(1))
```

<!-- output -->
```text
{'A': ['Amy', 'Cat'], 'B': ['Bob']}
{'ai': 2, 'ml': 1}
{'ai': 2, 'ml': 1}
3 0
[('a', 3)]
```
<!-- /output -->

| 寫法 | 作用 |
|---|---|
| `d.setdefault(k, 預設值)` | key 不存在就先放入預設值，然後回傳 `d[k]` |
| `defaultdict(list)` | 和 `setdefault` 同目的，key 不存在時自動建立空 list |
| `d[k] = d.get(k, 0) + 1` | 計數最基本的寫法 |
| `defaultdict(int)` | key 不存在時自動從 0 開始，`+= 1` 不會 `KeyError` |
| `Counter(可迭代物件)` | 計數；查不存在的 key 回傳 0，不會 `KeyError`；`most_common(n)` 取前幾名 |

</details>

**口答**：要分組或計數的時候，你會怎麼寫？

<details>
<summary>20 秒口答與追問</summary>

setdefault 是 key 不存在時先放入預設值，再回傳那個值，很適合分組。Counter 是專門計數的 dict，查不存在的 key 會回傳零而不是報錯。例如計算每個字出現幾次，一行 Counter 就完成，還能用 most_common 取前幾名。

</details>

---

## 3.10 str 不可變、方法都回傳新字串【必考】

<details>
<summary>觀念說明</summary>

字串不可變，所以**所有字串方法都不會改原字串，而是回傳一個新字串**。沒有接回來，就等於白做（題 18）。這和 list 剛好相反：`nums.sort()` 會原地修改並回傳 `None`（第 2 章）。

字串也能用索引和切片（規則和 list 一樣，見第 2 章）。取單一字元越界會報 `IndexError`，切片越界不會：

```python
s = "python"
print(s[0], s[-1])
print(s[1:4])
print(s[::-1])
print(repr(s[10:]))
```

<!-- output -->
```text
p n
yth
nohtyp
''
```
<!-- /output -->

</details>

**題 18**（猜輸出）字串方法沒有接回來

```python
s = "hi"
s.upper()
s.replace("h", "H")
print(s)
s = s.upper()
print(s)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
hi
HI
```
<!-- /output -->

字串不可變，`upper()` 和 `replace()` 都回傳新字串，但沒有人接，`s` 還是原本的 `"hi"`。要寫成 `s = s.upper()` 接回來才會變。

</details>

**口答**：呼叫了字串的 upper，為什麼原本的字串沒變？

<details>
<summary>20 秒口答與追問</summary>

字串是不可變的，所以 upper、replace、strip 這些方法都不會改原字串，而是回傳一個新字串。這點和 list 的 sort 原地修改剛好相反。所以呼叫完一定要接回來，例如 s 等於 s 點 strip，不然什麼都沒變。

- 追問：迴圈裡一直 `s += 字串` 有什麼問題？→ 每次都產生新字串並複製舊內容，最壞是 O(n²)。大量串接應該先放進 list，最後 `"".join(parts)`。

</details>

---

## 3.11 `split` / `join` / `strip` / `replace`【必考】

<details>
<summary>觀念說明</summary>

```python
line = "  a,b,,c  "
print(repr(line.strip()))
print(line.strip().split(","))
print("-".join(["x", "y", "z"]))
print("a-b-a".replace("a", "o"))
```

<!-- output -->
```text
'a,b,,c'
['a', 'b', '', 'c']
x-y-z
o-b-o
```
<!-- /output -->

| 方法 | 作用 | 要注意的地方 |
|---|---|---|
| `s.strip()` | 去掉**兩端**空白（`lstrip` / `rstrip` 只去一邊） | `strip("ab")` 去掉的是兩端的 `a`、`b` **字元**，不是子字串 `"ab"`（題 20）；要去掉開頭的子字串用 `removeprefix("ab")`（3.9+） |
| `s.split(sep)` | 依 `sep` 切成 **list** | 兩個 `sep` 相鄰會切出空字串 `''` |
| `s.split()` | 依「任意長度的空白」切 | 自動忽略頭尾和連續空白，不會有 `''`（題 19） |
| `sep.join(list)` | 用 `sep` 把字串串起來 | 是**分隔字串的方法**；元素必須都是 `str`（題 21） |
| `s.replace(old, new)` | 把**全部**的 `old` 換成 `new` | 只換前幾個要給第三個參數 `count` |

`split` 和 `join` 是一對：`",".join(s.split(","))` 會得到原本的 `s`。真正的 CSV 欄位裡可能有逗號（例如 `"Taipei, TW"`），這時不要自己 `split(",")`，用標準庫的 `csv` 模組。

</details>

**題 19**（猜輸出）`split()` vs `split(" ")`

```python
s = "a  b"
print(s.split())
print(s.split(" "))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
['a', 'b']
['a', '', 'b']
```
<!-- /output -->

`a` 和 `b` 中間有**兩個**空白。`split()` 把連續空白當成一個分隔，`split(" ")` 每遇到一個空白就切一刀，兩個空白之間切出一個空字串。切「單字」用不帶參數的 `split()`。

</details>

**題 20**（猜輸出）`join` 一個字串、`strip` 一組字元

```python
print(",".join("abc"))
print("xxhixyx".strip("xy"))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
a,b,c
hi
```
<!-- /output -->

`join` 會迭代傳進來的東西，字串迭代出來是一個一個字元。`strip("xy")` 是從兩端一直去掉 `x` 或 `y` 字元，碰到不是的才停，不是去掉子字串 `"xy"`。

</details>

**題 21**（A 和 B 哪個會報錯）`join` 的元素型別

A

```python
print(",".join(["1", "2"]))
```

B

<!-- verify: error TypeError -->

```python
print(",".join([1, 2]))
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：`join` 的元素必須都是字串，它不會自動轉型。改成 `",".join(map(str, [1, 2]))` 或 `",".join(str(n) for n in [1, 2])`。

A 的輸出：

<!-- output -->
```text
1,2
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(",".join([1, 2]))
          ~~~~~~~~^^^^^^^^
TypeError: sequence item 0: expected str instance, int found
```
<!-- /output -->

</details>

**口答**：split、join、strip、replace 各做什麼？

<details>
<summary>20 秒口答與追問</summary>

split 把字串依分隔符切成 list，不帶參數時會忽略多餘的空白；join 是分隔字串的方法，把 list 串回字串，元素必須都是字串。strip 去掉頭尾空白，replace 把所有符合的子字串換掉。例如用逗號 join 一串名字。

</details>

---

## 3.12 f-string【常考】

<details>
<summary>觀念說明</summary>

在字串前面加 `f`，`{}` 裡放任何運算式，會自動轉成字串，也比舊的 `%` 和 `format()` 寫法簡潔：

```python
name = "Amy"
score = 92.456
print(f"{name} got {score:.2f}")
print(f"{score:.0f}")
n = 1234567
print(f"{n:,}")
x = 3
print(f"{x=}")
print(f"{x * 2}")
print(f"{{x}}")
```

<!-- output -->
```text
Amy got 92.46
92
1,234,567
x=3
6
{x}
```
<!-- /output -->

| 寫法 | 意思 | 例子的結果 |
|---|---|---|
| `{score:.2f}` | 小數點後 2 位（四捨五入到最接近的值；浮點誤差的例外見第 4 章 `round`） | `92.46` |
| `{n:,}` | 千分位逗號 | `1,234,567` |
| `{x=}` | 印出「運算式=值」，debug 用（3.8+） | `x=3` |
| `{{` `}}` | 印出大括號本身 | `{x}` |

</details>

**題 22**（猜輸出）f-string 格式

```python
price = 2.5
qty = 3
print(f"{price * qty:.2f}")
print(f"{qty=}")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
7.50
qty=3
```
<!-- /output -->

`:.2f` 固定兩位小數；`{qty=}` 會連運算式本身一起印出來。

</details>

**口答**：f-string 是什麼？有什麼好處？

<details>
<summary>20 秒口答與追問</summary>

f-string 是在字串前加 f，大括號裡可以直接放變數或運算式。它比用加號串接好讀，還會自動轉成字串，也能指定格式。例如冒號點二 f 可以固定兩位小數，變數後面加等號可以連名字一起印出來，方便 debug。

</details>

---

## 3.13 字串和數字相加的 `TypeError`【必考】

<details>
<summary>觀念說明</summary>

`+` 兩邊型別要一致：`str + str` 是串接，`int + int` 是加法，`str + int` 沒有定義，Python 不會自動把數字轉成字串（題 23 的 B）。三種改法：

```python
age = 30
print("age: " + str(age))
print(f"age: {age}")
print("age:", age)
```

<!-- output -->
```text
age: 30
age: 30
age: 30
```
<!-- /output -->

反過來也一樣不行，而且錯誤訊息不同（`int + str` 時是 `unsupported operand type(s)`）。另外 `*` 可以：`"ab" * 3` 是重複三次（題 23 的 A）。

</details>

**題 23**（A 和 B 哪個會報錯）字串和數字：`+` vs `*`

A

```python
print("ab" * 3)
```

B

<!-- verify: error TypeError -->

```python
print("ab" + 3)
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：字串只能和字串相加。A 的 `str * int` 有定義，是把字串重複幾次。

A 的輸出：

<!-- output -->
```text
ababab
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print("ab" + 3)
          ~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

</details>

**口答**：字串加數字會怎樣？要怎麼改？

<details>
<summary>20 秒口答與追問</summary>

字串加數字會報 TypeError，因為加號兩邊型別要一致，Python 不會自動轉型。要先用 str 把數字轉成字串，或改用 f-string，或在 print 裡用逗號分開。但字串乘整數是合法的，代表重複幾次。

- 追問：`int("3") + 4` 和 `"3" + str(4)` 各是什麼？→ `7` 和 `"34"`，一個是數字加法，一個是字串串接。

</details>

---

## 3.14 四種容器比較【必考】

<details>
<summary>觀念說明</summary>

四種容器用四個問題比較：**有沒有順序**、**能不能改**、**能不能重複**、**怎麼取值**；完整對照表（含 list、能不能當 key、`in` 的速度）在[小抄第 2 節](cheatsheet.md#2-容器比較表)。

</details>

**口答**：tuple、set、dict、str 這四種容器怎麼比較？

<details>
<summary>20 秒口答與追問</summary>

四種容器用四個問題記：有沒有順序、能不能改、能不能重複、怎麼取值。tuple 和 str 有順序但不能改，set 沒順序也不能重複，dict 保留插入順序、key 不重複。取值時 tuple 和 str 用索引，dict 用 key，set 只能用 in。

</details>

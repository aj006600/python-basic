# 第 3 章 tuple、set、dict、str【必考】

> **一句話重點**：tuple 是「不能改的 list」，set 是「只管有沒有、不管順序和重複」，dict 是「用 key 查 value」，str 是「不能改的字元序列，方法都回傳新字串」。面試的輸出題幾乎都在考兩件事：**能不能改**、**怎麼取值**。

list 在第 2 章，物件模型（可變、不可變、`is`）在第 1 章。這章把另外四種容器各講一節，最後用一張總表收尾。

| 考點 | 優先級 |
|---|---|
| tuple 不可變、單元素 tuple 的逗號 | 【必考】 |
| tuple 裡面放 list | 【必考】 |
| tuple 解包 | 【常考】 |
| set 無序不重複、集合運算 | 【必考】 |
| set 不能用索引、不能放 list、`{}` 不是空 set | 【必考】 |
| dict 的 `d[k]` vs `d.get(k)`、`KeyError` | 【必考】 |
| 哪些東西可以當 dict 的 key | 【必考】 |
| 遍歷 dict、邊遍歷邊修改的錯誤 | 【必考】 |
| dict comprehension | 【常考】 |
| `setdefault`、`Counter` | 【加分】 |
| str 不可變、方法都回傳新字串 | 【必考】 |
| `split` / `join` / `strip` / `replace` | 【必考】 |
| f-string | 【常考】 |
| 字串和數字相加的 `TypeError` | 【必考】 |
| 四種容器總表 | 【必考】 |

---

## 觀念說明與最小範例

### 1. tuple

#### tuple 不可變、單元素 tuple 的逗號【必考】

白話：tuple 建好之後，**每一格指向哪個物件就固定了**。可以用索引、切片讀，但不能 `append`、不能改某一格。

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

決定「這是不是 tuple」的是**逗號**，不是括號。括號只是一般的運算括號：

```python
a = (1)
b = (1,)
c = 1, 2
print(type(a).__name__, type(b).__name__, type(c).__name__)
print(b, c)
```

<!-- output -->
```text
int tuple tuple
(1,) (1, 2)
```
<!-- /output -->

| 寫法 | 得到什麼 | 型別 |
|---|---|---|
| `()` | 空 tuple | `tuple` |
| `(1)` | `1`（括號只是運算括號） | `int` |
| `(1,)` | `(1,)` | `tuple` |
| `1, 2` | `(1, 2)`（沒括號也是 tuple） | `tuple` |

#### tuple 裡面放 list【必考】

tuple 不可變的是「**每一格指向誰**」，不是「格子裡的物件」。格子裡放的是 list，那個 list 照樣可以原地修改：

```python
t = ([1, 2], "a")
t[0].append(3)
print(t)
```

<!-- output -->
```text
([1, 2, 3], 'a')
```
<!-- /output -->

```text
t ──► ( Ⓧ, "a" )      兩格永遠指向 Ⓧ 和 "a"，換不掉
Ⓧ = [1, 2, 3]          但 Ⓧ 是 list，可以 append
```

| 操作 | 結果 | 原因 |
|---|---|---|
| `t[0].append(3)` | 成功 | 改的是 list Ⓧ，不是 tuple |
| `t[0] = [9]` | `TypeError` | 想讓 tuple 的第 0 格改指別的物件 |
| `t[0] += [3]` | **`TypeError`，但 list 已經被改了** | 先原地修改 list（成功），再寫回 tuple（失敗），見第 1 章題 13 |
| `hash(t)`、拿 `t` 當 dict key | `TypeError` | 裡面有不可 hash 的 list |

<!-- verify: error TypeError -->

```python
t = ([1, 2], "a")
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

#### tuple 解包【常考】

把 tuple（或任何可迭代物件）的元素一次拆給多個名字。左右兩邊的**個數要一樣**，`*名字` 可以接住「剩下的全部」，而且接到的一定是 **list**：

```python
point = (3, 4)
x, y = point
print(x, y)

a, b = 1, 2
a, b = b, a
print(a, b)

first, *rest = (1, 2, 3, 4)
print(first, rest)
```

<!-- output -->
```text
3 4
2 1
1 [2, 3, 4]
```
<!-- /output -->

`a, b = b, a` 是 Python 的交換寫法：右邊先算出 tuple `(2, 1)`，再拆給左邊。

個數不對就報 `ValueError`：

<!-- verify: error ValueError -->

```python
x, y = (1, 2, 3)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    x, y = (1, 2, 3)
    ^^^^
ValueError: too many values to unpack (expected 2)
```
<!-- /output -->

### 2. set

#### set 無序不重複、集合運算【必考】

白話：set 只回答「**某個東西在不在裡面**」。重複的會自動合併，也不記得放進去的順序。`in` 查詢平均是 O(1)，比 list 的 O(n) 快得多。

```python
nums = {3, 1, 3, 2, 1}
print(len(nums))
print(2 in nums)
print(sorted(nums))
```

<!-- output -->
```text
3
True
[1, 2, 3]
```
<!-- /output -->

印 set 時看到的順序**不代表任何意義**：小整數剛好常常看起來像排好序，字串的順序甚至每次執行都可能不同。需要固定順序就用 `sorted(...)`。

集合運算：

```python
a = {1, 2, 3}
b = {2, 3, 4}
print(a | b)
print(a & b)
print(a - b)
print(a ^ b)
```

<!-- output -->
```text
{1, 2, 3, 4}
{2, 3}
{1}
{1, 4}
```
<!-- /output -->

| 運算子 | 方法 | 意思 | 這裡的結果 |
|---|---|---|---|
| `a \| b` | `a.union(b)` | 聯集：在 a 或 b | `{1, 2, 3, 4}` |
| `a & b` | `a.intersection(b)` | 交集：同時在 a 和 b | `{2, 3}` |
| `a - b` | `a.difference(b)` | 差集：在 a、不在 b | `{1}` |
| `a ^ b` | `a.symmetric_difference(b)` | 對稱差：只在其中一邊 | `{1, 4}` |

增刪元素：

| 方法 | 作用 | 元素不存在時 |
|---|---|---|
| `s.add(x)` | 加入（已經有就什麼都不做） | — |
| `s.remove(x)` | 刪除 | **`KeyError`** |
| `s.discard(x)` | 刪除 | 安靜地什麼都不做 |

#### set 不能用索引、不能放 list、`{}` 不是空 set【必考】

set 沒有順序，所以沒有「第 0 個」：

<!-- verify: error TypeError -->

```python
s = {10, 20, 30}
print(s[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(s[0])
          ~^^^
TypeError: 'set' object is not subscriptable
```
<!-- /output -->

set 的元素和 dict 的 key 一樣要能算 hash，可變的 list 不行：

<!-- verify: error TypeError -->

```python
s = {[1, 2], [3]}
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    s = {[1, 2], [3]}
        ^^^^^^^^^^^^^
TypeError: unhashable type: 'list'
```
<!-- /output -->

要放「一組數字」就改用 tuple：`{(1, 2), (3,)}`。

`{}` 是**空 dict**，空 set 要寫 `set()`：

```python
a = {}
b = set()
c = {1}
print(type(a).__name__, type(b).__name__, type(c).__name__)
```

<!-- output -->
```text
dict set set
```
<!-- /output -->

### 3. dict

#### `d[k]` vs `d.get(k)`、`KeyError`【必考】

```python
d = {"a": 1, "b": 2}
print(d["a"])
print(d.get("z"))
print(d.get("z", 0))
print("z" in d)
```

<!-- output -->
```text
1
None
0
False
```
<!-- /output -->

<!-- verify: error KeyError -->

```python
d = {"a": 1}
print(d["z"])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(d["z"])
          ~^^^^^
KeyError: 'z'
```
<!-- /output -->

| 寫法 | key 存在 | key 不存在 |
|---|---|---|
| `d[k]` | 回傳 value | **`KeyError`** |
| `d.get(k)` | 回傳 value | `None` |
| `d.get(k, 預設值)` | 回傳 value | 預設值 |
| `k in d` | `True` | `False` |

怎麼選：**這個 key 一定要有**（缺了代表資料有問題）→ 用 `d[k]`，讓它早點報錯；**可能沒有**而且有合理預設值 → 用 `d.get(k, 預設值)`。

注意 `in` 查的是 **key**，不是 value：

```python
d = {"a": 1}
print(1 in d)
print("a" in d)
print(1 in d.values())
```

<!-- output -->
```text
False
True
True
```
<!-- /output -->

#### 哪些東西可以當 dict 的 key【必考】

key 必須是 **hashable**（能算出固定的 hash 值），實務上就是「不可變」的東西：

| 可以當 key | 不能當 key |
|---|---|
| `int`、`float`、`bool`、`str`、`None` | `list` |
| `tuple`（裡面也都要能 hash） | `dict` |
| `frozenset` | `set` |

```python
d = {}
d[1] = "int"
d["1"] = "str"
d[(1, 2)] = "tuple"
d[None] = "none"
print(d)
```

<!-- output -->
```text
{1: 'int', '1': 'str', (1, 2): 'tuple', None: 'none'}
```
<!-- /output -->

為什麼 list 不行：dict 用 key 的 hash 決定資料放在哪一格。key 如果是 list，之後被 `append`，hash 跟著變，就再也找不到那筆資料了。

【加分】`1`、`1.0`、`True` 彼此 `==` 而且 hash 相同，在 dict 裡算**同一個 key**：保留第一次出現的 key，value 用最後一次的。見猜輸出題 15。

#### 遍歷 dict、邊遍歷邊修改的錯誤【必考】

直接 `for k in d` 拿到的是 key。Python 3.7 起，dict **保留插入順序**：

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

**邊遍歷邊增刪 key** 會報錯，因為 dict 的大小在迭代中途變了：

<!-- verify: error RuntimeError -->

```python
d = {"a": 1, "b": 2, "c": 3}
for k in d:
    if d[k] == 2:
        del d[k]
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    for k in d:
             ^
RuntimeError: dictionary changed size during iteration
```
<!-- /output -->

兩種正確改法：

```python
d = {"a": 1, "b": 2, "c": 3}
for k in list(d):
    if d[k] == 2:
        del d[k]
print(d)

d = {"a": 1, "b": 2, "c": 3}
d = {k: v for k, v in d.items() if v != 2}
print(d)
```

<!-- output -->
```text
{'a': 1, 'c': 3}
{'a': 1, 'c': 3}
```
<!-- /output -->

| 改法 | 做法 |
|---|---|
| 對**複本**迭代 | `for k in list(d)`：迭代的是另一個 list，刪原本的 dict 不受影響 |
| 建一個**新 dict** | dict comprehension 只留下要的，最常用、最不容易錯 |

只**改既有 key 的 value** 不會報錯（大小沒變），見猜輸出題 14。

#### dict comprehension【常考】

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

第三行是常見的「key 和 value 對調」。如果產生了重複的 key，**後面的覆蓋前面的**。

#### `setdefault`、`Counter`【加分】

兩個常見的「分組」「計數」寫法，點到為止：

```python
from collections import Counter

groups = {}
for name, team in [("Amy", "A"), ("Bob", "B"), ("Cat", "A")]:
    groups.setdefault(team, []).append(name)
print(groups)

c = Counter("banana")
print(c["a"], c["z"])
print(c.most_common(1))
```

<!-- output -->
```text
{'A': ['Amy', 'Cat'], 'B': ['Bob']}
3 0
[('a', 3)]
```
<!-- /output -->

| 寫法 | 作用 |
|---|---|
| `d.setdefault(k, 預設值)` | key 不存在就先放入預設值，然後回傳 `d[k]` |
| `Counter(可迭代物件)` | 計數；查不存在的 key 回傳 0，不會 `KeyError` |
| `defaultdict(list)` | 和 `setdefault` 同目的，key 不存在時自動建立空 list |

### 4. str

#### str 不可變、方法都回傳新字串【必考】

字串不可變，所以**所有字串方法都不會改原字串，而是回傳一個新字串**。沒有接回來，就等於白做：

```python
s = "hello"
s.upper()
print(s)
s = s.upper()
print(s)
```

<!-- output -->
```text
hello
HELLO
```
<!-- /output -->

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

#### `split` / `join` / `strip` / `replace`【必考】

```python
line = "  a,b,,c  "
print(repr(line.strip()))
print(line.strip().split(","))
print("a  b c".split())
print("a  b c".split(" "))
print("-".join(["x", "y", "z"]))
print("a-b-a".replace("a", "o"))
```

<!-- output -->
```text
'a,b,,c'
['a', 'b', '', 'c']
['a', 'b', 'c']
['a', '', 'b', 'c']
x-y-z
o-b-o
```
<!-- /output -->

| 方法 | 作用 | 要注意的地方 |
|---|---|---|
| `s.strip()` | 去掉**兩端**空白（`lstrip` / `rstrip` 只去一邊） | `strip("ab")` 去掉的是兩端的 `a`、`b` **字元**，不是子字串 `"ab"` |
| `s.split(sep)` | 依 `sep` 切成 **list** | 兩個 `sep` 相鄰會切出空字串 `''` |
| `s.split()` | 依「任意長度的空白」切 | 自動忽略頭尾和連續空白，不會有 `''` |
| `sep.join(list)` | 用 `sep` 把字串串起來 | 是**分隔字串的方法**；元素必須都是 `str` |
| `s.replace(old, new)` | 把**全部**的 `old` 換成 `new` | 只換前幾個要給第三個參數 `count` |

`split` 和 `join` 是一對：`",".join(s.split(","))` 會得到原本的 `s`。

#### f-string【常考】

在字串前面加 `f`，`{}` 裡放任何運算式：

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

#### 字串和數字相加的 `TypeError`【必考】

`+` 兩邊型別要一致：`str + str` 是串接，`int + int` 是加法，`str + int` 沒有定義：

<!-- verify: error TypeError -->

```python
age = 30
print("age: " + age)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print("age: " + age)
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

三種改法：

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

反過來也一樣不行，而且錯誤訊息不同（`int + str` 時是 `unsupported operand type(s)`）。另外 `*` 可以：`"ab" * 3` 是重複三次，見 A/B 題 4。

### 5. 四種容器總表【必考】

| | tuple | set | dict | str |
|---|---|---|---|---|
| 寫法 | `(1, 2)`、`(1,)` | `{1, 2}`、空的寫 `set()` | `{"a": 1}`、空的寫 `{}` | `"ab"` |
| **有沒有順序** | 有 | **沒有** | 有（3.7 起保留插入順序） | 有 |
| **能不能改** | 不能 | 能（`add`、`remove`） | 能（`d[k] = v`、`del d[k]`） | 不能（方法回傳新字串） |
| **能不能重複** | 能 | **不能**（自動去重） | key 不能、value 能 | 能 |
| **怎麼取值** | 索引 `t[0]`、切片、解包 | **不能索引**，只能 `in` 或迴圈 | `d[k]`、`d.get(k)` | 索引、切片 |
| 能不能當 dict key / set 元素 | 能（內容都能 hash 時） | 不能（要用 `frozenset`） | 不能 | 能 |
| `x in 容器` 的速度 | O(n) | 平均 O(1) | 平均 O(1)（查 key） | O(n)（查子字串） |

對照組 list（第 2 章）：有順序、能改、能重複、用索引取值、不能當 key、`in` 是 O(n)。

---

## 猜輸出練習

先自己猜，寫下答案再打開。由易到難，每題只測一個觀念。

**題 1.** 單元素 tuple

```python
a = (5)
b = (5,)
print(a * 2, b * 2)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
10 (5, 5)
```
<!-- /output -->

`(5)` 只是加了括號的整數 5，`5 * 2` 是 10；`(5,)` 才是 tuple，tuple 乘 2 是把元素重複兩次。

</details>

**題 2.** 字串方法沒有接回來

```python
s = "hi"
s.upper()
s.replace("h", "H")
print(s)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
hi
```
<!-- /output -->

字串不可變，`upper()` 和 `replace()` 都回傳新字串，但沒有人接，`s` 還是原本的 `"hi"`。

</details>

**題 3.** set 去重

```python
nums = [3, 1, 3, 2, 1]
print(len(nums), len(set(nums)))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
5 3
```
<!-- /output -->

set 會把重複的值合併，只剩 1、2、3 三個。

</details>

**題 4.** `d[k]` 以外的取值方式

```python
d = {"a": 1}
print(d.get("b"), d.get("b", 0), d.get("a", 0))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
None 0 1
```
<!-- /output -->

`get` 找不到 key 時回傳 `None` 或你給的預設值；找得到時預設值不會用到。

</details>

**題 5.** `in` 查的是什麼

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

**題 6.** `split()` vs `split(" ")`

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

`a` 和 `b` 中間有**兩個**空白。`split()` 把連續空白當成一個分隔，`split(" ")` 每遇到一個空白就切一刀，兩個空白之間切出一個空字串。

</details>

**題 7.** tuple 裡的 list

```python
t = (1, [2])
t[1].append(3)
print(t, len(t))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
(1, [2, 3]) 2
```
<!-- /output -->

tuple 的第 1 格一直指向同一個 list，改的是那個 list，tuple 本身沒被改，長度還是 2。

</details>

**題 8.** 集合運算

```python
a = {1, 2, 3}
b = {3, 4}
print(a - b, b - a)
print(a ^ b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
{1, 2} {4}
{1, 2, 4}
```
<!-- /output -->

差集有方向性：`a - b` 是「在 a 不在 b」，`b - a` 是「在 b 不在 a」。`^` 是只在其中一邊的元素。

</details>

**題 9.** dict 字面值裡重複的 key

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

**題 10.** 星號解包

```python
first, *rest = (1, 2, 3)
*init, last = "abc"
print(first, rest)
print(init, last)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1 [2, 3]
['a', 'b'] c
```
<!-- /output -->

`*` 接到的一定是 **list**，就算右邊是 tuple 或字串也一樣。

</details>

**題 11.** `join` 一個字串、`strip` 一組字元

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

**題 12.** f-string 格式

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

**題 13.** dict comprehension 產生重複的 key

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

**題 14.** 邊遍歷邊改 value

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

**題 15.** `1`、`True`、`1.0` 當 key（難）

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

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** set 能不能用索引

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

**A 報錯，`TypeError`**：set 沒有順序，不支援索引（not subscriptable）。要知道某個值在不在，用 B 的 `in`。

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

**題 2.** tuple 裡的 list：改內容 vs 換格子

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

**題 3.** 取不存在的 key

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

**題 4.** 字串和數字：`+` vs `*`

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

**題 5.** `join` 的元素型別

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

**題 6.** 邊遍歷邊刪 key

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

**題 7.** 解包的個數

A

<!-- verify: error ValueError -->

```python
x, y = (1, 2, 3)
print(x, y)
```

B

```python
x, *y = (1, 2, 3)
print(x, y)
```

<details>
<summary>答案</summary>

**A 報錯，`ValueError`**：左邊兩個名字，右邊三個值，對不上。B 的 `*y` 會接住剩下的全部（而且是 list）。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    x, y = (1, 2, 3)
    ^^^^
ValueError: too many values to unpack (expected 2)
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
1 [2, 3]
```
<!-- /output -->

</details>

**題 8.** set 刪除不存在的元素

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

---

## 常見陷阱

### 陷阱 1：以為 `(1)` 是 tuple

❌ 直覺：「有括號就是 tuple，所以 `len(t)` 是 1。」

<!-- verify: error TypeError -->

```python
t = ("only")
print(len(t), t[0])
t = (1)
print(len(t))
```

<!-- output -->
```text
4 o
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(len(t))
          ~~~^^^
TypeError: object of type 'int' has no len()
```
<!-- /output -->

**為什麼錯**：括號只是運算括號，`("only")` 就是字串 `"only"`（長度 4），`(1)` 就是整數 1，`len(1)` 報錯。單元素 tuple 一定要加逗號：`("only",)`、`(1,)`。

### 陷阱 2：以為字串方法會改原字串

❌ 直覺：「呼叫了 `strip()`，`name` 前後的空白就沒了。」

```python
name = "  Amy  "
name.strip()
print(f"[{name}]")
```

<!-- output -->
```text
[  Amy  ]
```
<!-- /output -->

**為什麼錯**：字串不可變，`strip()` 回傳的是新字串。要寫 `name = name.strip()`。這和 list 剛好相反：`nums.sort()` 會原地修改並回傳 `None`（第 2 章）。

### 陷阱 3：以為 `{}` 是空 set

❌ 直覺：「`s = {}` 建了一個空 set，接著 `add` 就好。」

<!-- verify: error AttributeError -->

```python
s = {}
s.add(1)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    s.add(1)
    ^^^^^
AttributeError: 'dict' object has no attribute 'add'
```
<!-- /output -->

**為什麼錯**：`{}` 是空 **dict**（dict 比 set 早出現，佔用了這個寫法），dict 沒有 `add`。空 set 要寫 `set()`。

### 陷阱 4：以為取不存在的 key 會得到 `None`

❌ 直覺：「`d["c"]` 沒有這個 key，就回傳 `None`。」

<!-- verify: error KeyError -->

```python
counts = {"a": 1}
counts["c"] += 1
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    counts["c"] += 1
    ~~~~~~^^^^^
KeyError: 'c'
```
<!-- /output -->

**為什麼錯**：`d[k]` 找不到就報 `KeyError`；`counts["c"] += 1` 會先讀 `counts["c"]`，所以一樣報錯。計數要寫 `counts["c"] = counts.get("c", 0) + 1`，或直接用 `Counter`、`defaultdict(int)`。

### 陷阱 5：用 `set` 去重，以為順序會保留

❌ 直覺：「`list(set([3, 1, 3, 2]))` 是 `[3, 1, 2]`。」

```python
items = [3, 1, 3, 2]
print(list(set(items)))
print(list(dict.fromkeys(items)))
```

<!-- output -->
```text
[1, 2, 3]
[3, 1, 2]
```
<!-- /output -->

**為什麼錯**：set 不記順序，轉回 list 的順序沒有保證（這裡剛好變成排序的樣子，換成字串就每次都可能不同）。要去重又保留原本順序，用 `list(dict.fromkeys(items))`：dict 的 key 不重複，而且保留插入順序。

### 陷阱 6：用 `split(" ")` 切有多個空白的句子

❌ 直覺：「`"a  b".split(" ")` 會得到 `['a', 'b']`。」

```python
words = "hello   world".split(" ")
print(words, len(words))
```

<!-- output -->
```text
['hello', '', '', 'world'] 4
```
<!-- /output -->

**為什麼錯**：`split(" ")` 每個空白都切一刀，連續空白會切出空字串。切「單字」用不帶參數的 `split()`。

### 陷阱 7：遍歷 dict 時直接刪 key

❌ 直覺：「邊跑迴圈邊把不要的 key 刪掉，很合理。」

<!-- verify: error RuntimeError -->

```python
stock = {"apple": 0, "kiwi": 5}
for name in stock:
    if stock[name] == 0:
        del stock[name]
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    for name in stock:
                ^^^^^
RuntimeError: dictionary changed size during iteration
```
<!-- /output -->

**為什麼錯**：迭代中改變 dict 大小會報 `RuntimeError`。改成 `for name in list(stock):`，或 `stock = {k: v for k, v in stock.items() if v != 0}`。

---

## 面試追問鏈

**Q1：tuple 和 list 差在哪？**

答：tuple 不可變、list 可變。tuple 適合表示「內容固定的一組值」，例如座標、函式回傳多個值；list 適合會增減的資料。

- 追問：只有一個元素的 tuple 怎麼寫？→ `(1,)`，逗號才是 tuple 的關鍵，`(1)` 只是整數 1。
- 追問：tuple 一定能當 dict 的 key 嗎？→ 不一定。裡面每個元素都要能 hash，`([1], 2)` 就不行。
- 追問：tuple 裡的 list 能改嗎？→ 能。tuple 固定的是每一格指向哪個物件，那個 list 本身還是可以 `append`。

**Q2：set 是什麼？適合用在哪裡？**

答：set 是無序、不重複的集合，底層是 hash table，`in` 查詢平均 O(1)。適合去重、大量的「在不在」查詢，以及交集、聯集、差集這類運算。

- 追問：為什麼 set 不能用索引？→ 它不記順序，沒有「第幾個」的概念。
- 追問：為什麼 set 不能放 list？→ set 用 hash 找元素位置，list 可變、不能 hash。要放就改用 tuple。
- 追問：去重又要保留順序怎麼做？→ `list(dict.fromkeys(items))`，利用 dict key 不重複、又保留插入順序。

**Q3：`d[k]` 和 `d.get(k)` 差在哪？**

答：key 不存在時，`d[k]` 報 `KeyError`，`d.get(k)` 回傳 `None` 或指定的預設值。

- 追問：那為什麼不全部用 `get`？→ 一定要有的 key，缺了代表資料有問題，用 `d[k]` 讓錯誤馬上浮現；全部用 `get` 可能讓 `None` 一路流到後面，在別的地方才出錯，更難 debug。
- 追問：計數要怎麼寫？→ `d[k] = d.get(k, 0) + 1`，或 `collections.Counter`、`defaultdict(int)`。
- 追問：dict 查詢為什麼快？→ 底層是 hash table，用 key 的 hash 直接算出位置，平均 O(1)。

**Q4：哪些東西可以當 dict 的 key？**

答：hashable 的物件，實務上就是不可變的：`int`、`float`、`str`、`bool`、`None`、`frozenset`，以及元素都能 hash 的 tuple。`list`、`dict`、`set` 不行。

- 追問：為什麼可變的東西不能當 key？→ dict 依 hash 決定存放位置，key 被修改後 hash 變了，就再也找不到那筆資料。
- 追問：`{1: "a", True: "b"}` 結果是什麼？→ `{1: 'b'}`。`1 == True` 而且 hash 相同，被當成同一個 key。
- 追問：自己寫的 class 的物件能當 key 嗎？→ 預設可以（用 `id` 算 hash）；如果自己定義了 `__eq__` 卻沒定義 `__hash__`，就會變成不能 hash。

**Q5：遍歷 dict 的時候可以刪除元素嗎？**

答：不行，迭代中新增或刪除 key 會報 `RuntimeError: dictionary changed size during iteration`。

- 追問：只改 value 可以嗎？→ 可以，dict 大小沒變。
- 追問：正確做法？→ 對 key 的複本迭代：`for k in list(d)`；或用 dict comprehension 建一個新的 dict。
- 追問：dict 的順序可靠嗎？→ Python 3.7 起，語言規格保證 dict 保留插入順序。

**Q6：為什麼 `s.upper()` 之後 `s` 沒有變？**

答：字串不可變，所有字串方法都回傳新字串，原字串不動。要寫 `s = s.upper()`。

- 追問：迴圈裡一直 `s += 字串` 有什麼問題？→ 每次都產生新字串並複製舊內容，最壞是 O(n²)。大量串接應該先放進 list，最後 `"".join(parts)`。
- 追問：`split()` 和 `split(" ")` 差在哪？→ 不帶參數時依任意長度的空白切，忽略頭尾和連續空白；`split(" ")` 每個空白都切，會切出空字串。
- 追問：`strip("ab")` 是去掉子字串 `"ab"` 嗎？→ 不是，是從兩端一直去掉 `a` 或 `b` 字元。要去掉開頭的子字串用 `removeprefix("ab")`（3.9+）。

**Q7：`"age: " + 30` 會怎樣？怎麼改？**

答：`TypeError: can only concatenate str (not "int") to str`，Python 不會自動把數字轉成字串。改成 `"age: " + str(30)`、f-string `f"age: {30}"`，或 `print("age:", 30)`。

- 追問：那 `"3" * 3` 呢？→ 合法，結果是 `"333"`，字串乘整數是重複。
- 追問：`int("3") + 4` 和 `"3" + str(4)` 各是什麼？→ `7` 和 `"34"`，一個是數字加法，一個是字串串接。
- 追問：f-string 有什麼好處？→ 可讀性好、會自動轉字串、可以直接指定格式（例如 `:.2f`），也比 `%` 和 `format()` 簡潔。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：tuple 是什麼？只有一個元素的 tuple 怎麼寫？

tuple 是不可變的序列，建好之後不能新增、刪除或改某一格。決定它是不是 tuple 的是逗號，不是括號，所以只有一個元素時要寫一加逗號。例如括號裡只寫一，那只是整數一而已。

面試官：tuple 裡面放 list，這個 tuple 還算不可變嗎？

tuple 不可變指的是每一格指向哪個物件不能換，但格子裡的 list 本身還是能改。所以對裡面的 list 做 append 會成功，把那一格換成新的 list 就會報 TypeError。這種 tuple 也不能當 dict 的 key。

面試官：tuple 解包是什麼？個數對不上會怎樣？

解包是把 tuple 的元素一次拆給好幾個變數，左右兩邊個數要一樣，不然會報 ValueError。加星號的變數可以接住剩下的全部，而且一定是 list。最常見的例子是 a 逗號 b 等於 b 逗號 a，一行就交換兩個變數。

面試官：set 有什麼特性？適合用在哪裡？

set 是無序而且不重複的集合，底層是 hash table，所以查某個值在不在平均是 O(1)。它很適合拿來去重，也支援聯集、交集、差集。例如兩個使用者清單取交集，就能找出共同的使用者。

面試官：set 能用索引取值嗎？能放 list 嗎？

set 沒有順序，所以不能用索引取值，會報 not subscriptable。它的元素必須能 hash，所以不能放 list，要改用 tuple。另外空的大括號是空 dict，不是空 set，空 set 要寫 set 加括號。

面試官：dict 用中括號取值和用 get 差在哪？

dict 用中括號取值時，key 不存在會報 KeyError；用 get 則會回傳 None 或我給的預設值。差別在於一定要有的 key 我用中括號，讓錯誤早點出現；可能沒有的才用 get。例如讀設定檔的選填欄位，就用 get 給預設值。

面試官：哪些東西可以當 dict 的 key？為什麼 list 不行？

dict 的 key 必須是 hashable，也就是不可變的東西，像數字、字串、裡面都能 hash 的 tuple。因為 dict 用 key 的 hash 決定存放位置，可變的 key 一改就找不到了。所以 list、dict、set 都不能當 key。

面試官：怎麼遍歷 dict？可以邊遍歷邊刪 key 嗎？

for 一個 dict 拿到的是 key，要連 value 一起拿就用 items。迭代途中增刪 key 會報 RuntimeError，因為大小變了，只改 value 沒問題。要刪東西時，我對 key 的複本迭代，或建一個新的 dict。

面試官：dict comprehension 怎麼寫？

dict comprehension 是用大括號加上 key 冒號 value 再接 for，一行建出一個 dict。它比先建空 dict 再用迴圈塞值簡潔，也可以加 if 篩選。例如把單字對應到長度，或把 key 和 value 對調。

面試官：要分組或計數的時候，你會怎麼寫？

setdefault 是 key 不存在時先放入預設值，再回傳那個值，很適合分組。Counter 是專門計數的 dict，查不存在的 key 會回傳零而不是報錯。例如計算每個字出現幾次，一行 Counter 就完成，還能用 most_common 取前幾名。

面試官：呼叫了字串的 upper，為什麼原本的字串沒變？

字串是不可變的，所以 upper、replace、strip 這些方法都不會改原字串，而是回傳一個新字串。這點和 list 的 sort 原地修改剛好相反。所以呼叫完一定要接回來，例如 s 等於 s 點 strip，不然什麼都沒變。

面試官：split、join、strip、replace 各做什麼？

split 把字串依分隔符切成 list，不帶參數時會忽略多餘的空白；join 是分隔字串的方法，把 list 串回字串，元素必須都是字串。strip 去掉頭尾空白，replace 把所有符合的子字串換掉。例如用逗號 join 一串名字。

面試官：f-string 是什麼？有什麼好處？

f-string 是在字串前加 f，大括號裡可以直接放變數或運算式。它比用加號串接好讀，還會自動轉成字串，也能指定格式。例如冒號點二 f 可以固定兩位小數，變數後面加等號可以連名字一起印出來，方便 debug。

面試官：字串加數字會怎樣？要怎麼改？

字串加數字會報 TypeError，因為加號兩邊型別要一致，Python 不會自動轉型。要先用 str 把數字轉成字串，或改用 f-string，或在 print 裡用逗號分開。但字串乘整數是合法的，代表重複幾次。

面試官：tuple、set、dict、str 這四種容器怎麼比較？

四種容器用四個問題記：有沒有順序、能不能改、能不能重複、怎麼取值。tuple 和 str 有順序但不能改，set 沒順序也不能重複，dict 保留插入順序、key 不重複。取值時 tuple 和 str 用索引，dict 用 key，set 只能用 in。

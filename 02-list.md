# 第 2 章 list【必考】

> **一句話重點**：取單一元素越界會報 `IndexError`，**切片越界不會**；會改動 list 的方法（`append`、`sort`、`reverse`、`remove`…）都是**原地修改並回傳 `None`**，所以不要寫 `x = nums.sort()`；也不要一邊迭代一邊增刪同一個 list。

list 是面試「猜輸出」題出現最多的型別。看到一段 list 程式，先問自己：

1. 這是**取一個元素**（可能報錯），還是**切片**（不會報錯）？
2. 這個方法是**原地修改**（回傳 `None`），還是**回傳新東西**？

| 考點 | 優先級 |
|---|---|
| 索引與負索引 | 【必考】 |
| 切片：含頭不含尾、step、反轉、越界 | 【必考】 |
| 取單一元素越界會報錯，切片不會 | 【必考】 |
| `append` / `extend` / `insert` | 【必考】 |
| `remove` / `pop` / `del` | 【必考】 |
| `sort` vs `sorted` | 【必考】 |
| `reverse` vs `reversed` | 【必考】 |
| 哪些方法原地修改並回傳 `None` | 【必考】 |
| 邊迭代邊修改 list 的陷阱 | 【必考】 |
| list comprehension | 【必考】 |
| 解包（unpacking） | 【必考】 |

複製 list（`copy()`、`[:]`、`deepcopy`）和 `[[0] * 3] * 3` 的陷阱在[第 1 章](01-variables-and-objects.md)。

---

## 觀念說明與最小範例

### 1. 索引與負索引【必考】

白話：索引從 **0** 開始數；負索引從**最後面**倒著數，`-1` 是最後一個。

```text
nums = ['a', 'b', 'c', 'd', 'e']

正索引     0    1    2    3    4
負索引    -5   -4   -3   -2   -1
```

```python
nums = ["a", "b", "c", "d", "e"]
print(nums[0], nums[4])
print(nums[-1], nums[-2])
print(nums[len(nums) - 1])
```

<!-- output -->
```text
a e
e d
e
```
<!-- /output -->

`nums[-1]` 等於 `nums[len(nums) - 1]`，取最後一個元素都用 `nums[-1]`。

### 2. 切片：含頭不含尾、step、反轉、越界【必考】

語法是 `nums[start:stop:step]`：**包含 `start`，不包含 `stop`**，每次跳 `step` 格。把切片想成「刀子切在格線上」最好懂：

```text
     ┌───┬───┬───┬───┬───┬───┐
     │ 0 │ 1 │ 2 │ 3 │ 4 │ 5 │
     └───┴───┴───┴───┴───┴───┘
     0   1   2   3   4   5   6       ← 正的切點
    -6  -5  -4  -3  -2  -1           ← 負的切點

nums[1:4]  → 從切點 1 切到切點 4 → [1, 2, 3]，共 4 - 1 = 3 個
```

```python
nums = [0, 1, 2, 3, 4, 5]
print(nums[1:4])
print(nums[:3])
print(nums[3:])
print(nums[-2:])
print(nums[::2])
print(nums[::-1])
print(nums[4:1:-1])
```

<!-- output -->
```text
[1, 2, 3]
[0, 1, 2]
[3, 4, 5]
[4, 5]
[0, 2, 4]
[5, 4, 3, 2, 1, 0]
[4, 3, 2]
```
<!-- /output -->

| 寫法 | 意思 | 結果 |
|---|---|---|
| `nums[:3]` | 前 3 個 | `[0, 1, 2]` |
| `nums[3:]` | 從第 3 個到最後 | `[3, 4, 5]` |
| `nums[-2:]` | 最後 2 個 | `[4, 5]` |
| `nums[::2]` | 每隔一個取一個 | `[0, 2, 4]` |
| `nums[::-1]` | 反轉（新的 list） | `[5, 4, 3, 2, 1, 0]` |
| `nums[4:1:-1]` | 從 4 倒著走到 1（不含 1） | `[4, 3, 2]` |
| `nums[:]` | 整個複製一份（淺複製，第 1 章） | `[0, 1, 2, 3, 4, 5]` |

**省略時的預設值**：`step` 是正的時候，`start` 預設 0、`stop` 預設「到最後」；`step` 是負的時候反過來，`start` 預設最後一個、`stop` 預設「到最前面」。所以 `[::-1]` 就是從最後走到最前面。

**越界行為**：切片的範圍超出 list，就只取「有東西的部分」；範圍是空的（例如 `start` 在 `stop` 後面但 `step` 是正的），就回傳空 list。**不會報錯。**

```python
nums = [0, 1, 2]
print(nums[1:100])
print(nums[5:10])
print(nums[2:1])
```

<!-- output -->
```text
[1, 2]
[]
[]
```
<!-- /output -->

切片永遠回傳**新的 list**，改它不會影響原本的 list。

### 3. 取單一元素越界會報錯，切片不會【必考】

`nums[i]` 是「給我第 i 個」，沒有就只能報錯；`nums[i:j]` 是「給我這個範圍裡有的」，沒有就給空的。

<!-- verify: error IndexError -->

```python
nums = [0, 1, 2]
print(nums[3])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(nums[3])
          ~~~~^^^
IndexError: list index out of range
```
<!-- /output -->

```python
nums = [0, 1, 2]
print(nums[3:])
print(nums[-4:])
```

<!-- output -->
```text
[]
[0, 1, 2]
```
<!-- /output -->

| 寫法（`nums = [0, 1, 2]`） | 結果 |
|---|---|
| `nums[3]` | ❌ `IndexError: list index out of range` |
| `nums[-4]` | ❌ `IndexError: list index out of range` |
| `nums[3:]` | `[]` |
| `nums[-4:]` | `[0, 1, 2]`（從超出的位置開始，等於從頭開始） |

實用技巧：空 list 也想安全地「取最後一個」，可以用 `nums[-1:]`，空的時候會拿到 `[]` 而不是報錯。

### 4. `append` / `extend` / `insert`【必考】

| 方法 | 做什麼 | 時間複雜度 |
|---|---|---|
| `a.append(x)` | 把 `x` **整個**當成一個元素放到最後 | O(1)（攤銷） |
| `a.extend(iterable)` | 把可迭代物件裡的元素**一個一個**放到最後（等於 `a += iterable`） | O(k)，k 是加入的個數 |
| `a.insert(i, x)` | 把 `x` 插在索引 `i` 的**前面**；`i` 超過長度就放最後 | O(n)，後面的元素都要往後挪 |

```python
a = [1, 2]
a.append([3, 4])
print(a)

b = [1, 2]
b.extend([3, 4])
print(b)

c = [1, 2]
c.insert(0, 99)
c.insert(100, 7)
print(c)
```

<!-- output -->
```text
[1, 2, [3, 4]]
[1, 2, 3, 4]
[99, 1, 2, 7]
```
<!-- /output -->

```text
a.append([3, 4]) → [1, 2, [3, 4]]     ← 多了「一個」元素，是個 list（巢狀）
b.extend([3, 4]) → [1, 2, 3, 4]       ← 多了兩個元素
```

`extend` 會把字串拆成一個一個字元，`append` 則把字串整個放進去：

```python
a = ["x"]
a.append("hi")
print(a)

b = ["x"]
b.extend("hi")
print(b)
```

<!-- output -->
```text
['x', 'hi']
['x', 'h', 'i']
```
<!-- /output -->

### 5. `remove` / `pop` / `del`【必考】

| 寫法 | 依什麼刪 | 回傳 | 找不到 / 越界時 |
|---|---|---|---|
| `nums.remove(x)` | **值**，只刪**第一個**符合的 | `None` | `ValueError` |
| `nums.pop()` | 位置，預設最後一個 | **被刪掉的元素** | 空 list：`IndexError` |
| `nums.pop(i)` | 位置 `i` | **被刪掉的元素** | 越界：`IndexError` |
| `del nums[i]`、`del nums[i:j]` | 位置或切片 | 沒有（`del` 是敘述，不是函式） | 單一索引越界：`IndexError` |
| `nums.clear()` | 全部清空 | `None` | 不會報錯 |

```python
nums = [3, 1, 3, 2]
nums.remove(3)
print(nums)

x = nums.pop()
print(x, nums)

y = nums.pop(0)
print(y, nums)

nums = [0, 1, 2, 3, 4]
del nums[1:3]
print(nums)
```

<!-- output -->
```text
[1, 3, 2]
2 [1, 3]
1 [3]
[0, 3, 4]
```
<!-- /output -->

`remove` 找不到會報錯，不確定在不在就先用 `in` 檢查：

<!-- verify: error ValueError -->

```python
nums = [1, 2]
nums.remove(3)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    nums.remove(3)
    ~~~~~~~~~~~^^^
ValueError: list.remove(x): x not in list
```
<!-- /output -->

<!-- verify: error IndexError -->

```python
nums = []
nums.pop()
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    nums.pop()
    ~~~~~~~~^^
IndexError: pop from empty list
```
<!-- /output -->

效能：`pop()` 刪最後一個是 O(1)；`pop(0)`、`del nums[0]`、`remove(x)` 都要把後面的元素往前挪，是 O(n)。需要常常從前面拿東西（例如 BFS 的 queue），用 `collections.deque` 的 `popleft()`。

### 6. `sort` vs `sorted`【必考】

| | `nums.sort()` | `sorted(nums)` |
|---|---|---|
| 是什麼 | list 的**方法** | 內建**函式** |
| 改原本的 list 嗎 | **會**，原地排序 | 不會 |
| 回傳 | **`None`** | 排好的**新 list** |
| 能用在哪 | 只有 list | 任何可迭代物件（tuple、str、dict、set…），一律回傳 list |

```python
nums = [3, 1, 2]
result = sorted(nums)
print(result, nums)

nums.sort()
print(nums)
```

<!-- output -->
```text
[1, 2, 3] [3, 1, 2]
[1, 2, 3]
```
<!-- /output -->

兩個都支援 `key=`（排序依據）和 `reverse=True`（由大到小）：

```python
words = ["banana", "apple", "Cherry"]
print(sorted(words))
print(sorted(words, key=str.lower))
print(sorted(words, key=len, reverse=True))
```

<!-- output -->
```text
['Cherry', 'apple', 'banana']
['apple', 'banana', 'Cherry']
['banana', 'Cherry', 'apple']
```
<!-- /output -->

- 字串預設依字元編碼排，**大寫字母排在所有小寫字母前面**，所以 `'Cherry'` 跑到最前面；要忽略大小寫就用 `key=str.lower`。
- Python 的排序是**穩定**的（stable）：`key` 相同的元素保持原本的先後順序。`'banana'` 和 `'Cherry'` 都是 6 個字，所以照原本的順序排。
- 型別不能互相比較就會報錯，例如 `sorted([3, "1", 2])` 是 `TypeError`（見 A/B 題）。

### 7. `reverse` vs `reversed`【必考】

| 寫法 | 改原本的 list 嗎 | 回傳 |
|---|---|---|
| `nums.reverse()` | **會** | `None` |
| `reversed(nums)` | 不會 | 一個 **iterator**（不是 list），只能走一次 |
| `nums[::-1]` | 不會 | 新的 list |

```python
nums = [1, 2, 3]
r = reversed(nums)
print(type(r).__name__)
print(list(r))
print(list(r))

nums.reverse()
print(nums)
```

<!-- output -->
```text
list_reverseiterator
[3, 2, 1]
[]
[3, 2, 1]
```
<!-- /output -->

`reversed()` 回傳的 iterator 走完一次就空了，所以第二次 `list(r)` 是 `[]`。要拿來用 for 迴圈倒著走很適合；要一個真的 list 就寫 `list(reversed(nums))` 或 `nums[::-1]`。

### 8. 哪些方法原地修改並回傳 `None`【必考】

這是「猜輸出」最常考的點。**會改動 list 的方法，回傳值幾乎都是 `None`**（`pop` 是例外，它回傳被刪掉的元素）。

| 方法 | 改原本的 list？ | 回傳值 |
|---|:---:|---|
| `append`、`extend`、`insert` | ✅ | `None` |
| `remove`、`clear` | ✅ | `None` |
| `sort`、`reverse` | ✅ | `None` |
| `pop` | ✅ | **被刪掉的元素** |
| `copy` | ❌ | 新的 list |
| `index(x)`、`count(x)` | ❌ | 整數 |
| `sorted(nums)`（函式） | ❌ | 新的 list |
| `reversed(nums)`（函式） | ❌ | iterator |

```python
nums = [3, 1, 2]
x = nums.sort()
print(x)
print(nums)
```

<!-- output -->
```text
None
[1, 2, 3]
```
<!-- /output -->

`x = nums.sort()` 把排序的「回傳值」存起來，而回傳值是 `None`。最常見的兩種後果：

- `nums = nums.sort()`：`nums` 變成 `None`，下一行 `nums[0]` 報 `TypeError: 'NoneType' object is not subscriptable`。
- 串接呼叫 `nums.append(4).append(5)`：第一個 `append` 回傳 `None`，`None` 沒有 `append`，報 `AttributeError`。

為什麼要這樣設計？回傳 `None` 是在提醒你「這個方法改的是原本的物件」，不會讓人誤以為拿到了一份新的 list。

### 9. 邊迭代邊修改 list 的陷阱【必考】

`for n in nums` 背後是一個**索引計數器**：每一圈拿目前位置的元素，然後位置 +1。迴圈裡刪掉元素，後面的元素整個往前挪一格，計數器卻照樣 +1，就會**跳過**下一個元素。

```python
nums = [1, 2, 4, 5, 6]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

<!-- output -->
```text
[1, 4, 5]
```
<!-- /output -->

想刪掉所有偶數，結果 `4` 沒被刪掉：

| 第幾圈 | 位置 | 拿到的值 | 動作 | 動作後的 list |
|---|:---:|:---:|---|---|
| 1 | 0 | 1 | 留下 | `[1, 2, 4, 5, 6]` |
| 2 | 1 | 2 | 刪掉 | `[1, 4, 5, 6]` ← `4` 往前挪到位置 1 |
| 3 | 2 | 5 | 留下（**`4` 被跳過了**） | `[1, 4, 5, 6]` |
| 4 | 3 | 6 | 刪掉 | `[1, 4, 5]` |
| 5 | 4 | — | 位置 4 已經沒東西，迴圈結束 | `[1, 4, 5]` |

三種正確寫法：

```python
nums = [1, 2, 4, 5, 6]
odds = [n for n in nums if n % 2 != 0]
print(odds)

nums = [1, 2, 4, 5, 6]
for n in nums[:]:
    if n % 2 == 0:
        nums.remove(n)
print(nums)

nums = [1, 2, 4, 5, 6]
for i in range(len(nums) - 1, -1, -1):
    if nums[i] % 2 == 0:
        del nums[i]
print(nums)
```

<!-- output -->
```text
[1, 5]
[1, 5]
[1, 5]
```
<!-- /output -->

| 寫法 | 說明 |
|---|---|
| list comprehension 建新的 list | **最推薦**，清楚又不會出錯，O(n) |
| 迭代複本 `nums[:]`，刪原本的 | 迭代的和刪的是不同物件，不會跳過；但 `remove` 每次 O(n) |
| 從後面往前用索引刪 | 刪掉的位置在後面，不影響還沒走到的前面 |

迴圈裡一直 `append` 到同一個 list 更糟：list 一直變長，迴圈可能永遠跑不完。

### 10. list comprehension【必考】

`[運算式 for 變數 in 可迭代物件 if 條件]`，等於「建空 list → for 迴圈 → 符合條件就 append」，但更短也比較快。

```python
nums = [1, 2, 3, 4, 5]
print([n * n for n in nums])
print([n for n in nums if n % 2 == 0])
print([n if n % 2 == 0 else 0 for n in nums])
```

<!-- output -->
```text
[1, 4, 9, 16, 25]
[2, 4]
[0, 2, 0, 4, 0]
```
<!-- /output -->

**`if` 放的位置決定意思**：

| 寫法 | 意思 | 元素個數 |
|---|---|---|
| `[n for n in nums if 條件]` | **篩選**：不符合的直接丟掉；`if` 放在 `for` 後面，**不能有 `else`** | 可能變少 |
| `[A if 條件 else B for n in nums]` | **轉換**：每個都留下，只是換成 A 或 B；放在 `for` 前面，**一定要有 `else`** | 和原本一樣多 |

把 `else` 寫在後面的篩選位置是 `SyntaxError`（見 A/B 題）。

多個 `for` 的順序和巢狀迴圈一樣，**左邊的 `for` 是外層**：

```python
pairs = [(i, j) for i in range(2) for j in "ab"]
print(pairs)
```

<!-- output -->
```text
[(0, 'a'), (0, 'b'), (1, 'a'), (1, 'b')]
```
<!-- /output -->

Python 3 的 comprehension 有自己的作用域，裡面的迴圈變數**不會**蓋掉外面同名的變數（見猜輸出題 13）。

### 11. 解包（unpacking）【必考】

把一個可迭代物件裡的元素，依序指定給好幾個名字：

```python
a, b = 1, 2
a, b = b, a
print(a, b)

first, *rest = [1, 2, 3, 4]
print(first, rest)

*init, last = (1, 2, 3)
print(init, last)

x, _, z = "abc"
print(x, z)
```

<!-- output -->
```text
2 1
1 [2, 3, 4]
[1, 2] 3
a c
```
<!-- /output -->

| 規則 | 例子 |
|---|---|
| 左右數量要**剛好一樣**，不然是 `ValueError` | `a, b = [1, 2, 3]` ❌ |
| 加星號的名字收「剩下全部」，**一定是 list**，可以是空的 | `a, *b = [1]` → `b` 是 `[]` |
| 星號最多一個 | `*a, *b = ...` 是 `SyntaxError` |
| 用 `_` 表示「這個值我不要」 | `x, _, z = "abc"` |

`a, b = b, a` 為什麼能交換？右邊先算完，得到 tuple `(2, 1)`，**然後**才依序貼到 `a` 和 `b` 上，所以不需要暫存變數。

數量不對的錯誤訊息：

<!-- verify: error ValueError -->

```python
a, b = [1, 2, 3]
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    a, b = [1, 2, 3]
    ^^^^
ValueError: too many values to unpack (expected 2)
```
<!-- /output -->

<!-- verify: error ValueError -->

```python
a, b, c = [1, 2]
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    a, b, c = [1, 2]
    ^^^^^^^
ValueError: not enough values to unpack (expected 3, got 2)
```
<!-- /output -->

---

## 猜輸出練習

先自己猜，寫下答案再打開。由易到難，每題只測一個觀念。

**題 1.** 負索引

```python
nums = [10, 20, 30]
print(nums[-1], nums[-3])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
30 10
```
<!-- /output -->

`-1` 是最後一個，`-3` 是倒數第三個，也就是第一個。

</details>

**題 2.** 含頭不含尾

```python
nums = [0, 1, 2, 3, 4]
print(nums[1:3])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2]
```
<!-- /output -->

包含索引 1、不包含索引 3，所以只有 1 和 2。個數 = `3 - 1` = 2。

</details>

**題 3.** 切片越界

```python
nums = [1, 2, 3]
print(nums[1:10])
print(nums[10:])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[2, 3]
[]
```
<!-- /output -->

切片超出範圍只取有東西的部分，完全超出就是空 list，都不會報錯。

</details>

**題 4.** `append` 一個 list

```python
a = [1]
a.append([2, 3])
print(len(a))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
2
```
<!-- /output -->

`append` 把 `[2, 3]` 整個當成**一個**元素，`a` 變成 `[1, [2, 3]]`，長度是 2。用 `extend` 才會是 3。

</details>

**題 5.** `sort()` 的回傳值

```python
nums = [3, 1, 2]
print(nums.sort())
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
None
[1, 2, 3]
```
<!-- /output -->

`sort()` 原地排序，回傳 `None`；`nums` 本身已經排好了。

</details>

**題 6.** `sorted` 不改原本的 list

```python
nums = [3, 1, 2]
s = sorted(nums, reverse=True)
print(nums)
print(s)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[3, 1, 2]
[3, 2, 1]
```
<!-- /output -->

`sorted` 回傳新的 list，原本的 `nums` 順序不變。

</details>

**題 7.** step

```python
nums = [0, 1, 2, 3, 4, 5, 6]
print(nums[1::3])
print(nums[::-2])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 4]
[6, 4, 2, 0]
```
<!-- /output -->

`[1::3]` 從索引 1 開始每次跳 3 格：1、4（下一個 7 已經超出）。`[::-2]` 從最後一個開始倒著每次跳 2 格：6、4、2、0。

</details>

**題 8.** `pop` 的回傳值和計算順序

```python
nums = [1, 2, 3]
x = nums.pop(0)
print(x, nums.pop(), nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
1 3 [2]
```
<!-- /output -->

`pop(0)` 拿走 1；`print` 的參數由左到右計算，`nums.pop()` 拿走最後的 3，輪到第三個參數時 `nums` 只剩 `[2]`。

</details>

**題 9.** `insert` 的負索引

```python
nums = [1, 2, 3]
nums.insert(-1, 9)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 2, 9, 3]
```
<!-- /output -->

`insert(i, x)` 插在索引 `i` 的**前面**。`-1` 是最後一個元素（`3`），所以 `9` 插在 `3` 前面，不是放到最後。要放最後用 `append`。

</details>

**題 10.** comprehension 的 `if` 位置

```python
nums = [1, 2, 3, 4]
print([n for n in nums if n > 2])
print([n if n > 2 else 0 for n in nums])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[3, 4]
[0, 0, 3, 4]
```
<!-- /output -->

`if` 在後面是篩選，元素變少；`if ... else` 在前面是轉換，元素個數不變。

</details>

**題 11.** 星號解包

```python
first, *mid, last = [1, 2, 3, 4, 5]
print(mid)
a, *b = [1]
print(a, b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[2, 3, 4]
1 []
```
<!-- /output -->

`*mid` 收中間剩下的全部；`*b` 沒東西可收時是空 list，不會報錯。

</details>

**題 12.** `reversed` 只能走一次

```python
r = reversed([1, 2, 3])
print(list(r))
print(list(r))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[3, 2, 1]
[]
```
<!-- /output -->

`reversed` 回傳 iterator，第一次 `list(r)` 已經把它走完，第二次什麼都拿不到。

</details>

**題 13.** comprehension 的迴圈變數

```python
x = 10
squares = [x * x for x in range(3)]
print(x, squares)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
10 [0, 1, 4]
```
<!-- /output -->

Python 3 的 comprehension 有自己的作用域，裡面的 `x` 和外面的 `x` 是不同的名字，外面的 `x` 還是 10。（一般的 `for x in range(3):` 迴圈就會蓋掉外面的 `x`，結束後 `x` 是 2。）

</details>

**題 14.** 邊迭代邊刪

```python
nums = [2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[2, 3]
```
<!-- /output -->

第 1 圈在位置 0 拿到 2，刪掉第一個 2，list 變成 `[2, 3]`；第 2 圈在位置 1 拿到 3，第二個 2 被跳過了。

</details>

**題 15.** `reverse()` 改的是共用的物件

```python
a = [1, 2, 3]
b = a
b.reverse()
c = a[::-1]
print(a)
print(c)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[3, 2, 1]
[1, 2, 3]
```
<!-- /output -->

`b` 和 `a` 是同一個 list（第 1 章），`b.reverse()` 原地反轉，`a` 也變成 `[3, 2, 1]`；`a[::-1]` 是再反轉一次的新 list。

</details>

**題 16.** 用 step 刪除

```python
nums = [0, 1, 2, 3, 4, 5]
del nums[::2]
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 3, 5]
```
<!-- /output -->

`nums[::2]` 選到索引 0、2、4 的元素，`del` 一次把它們刪掉，剩下奇數位置的 1、3、5。

</details>

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** 索引 vs 切片

A

<!-- verify: error IndexError -->

```python
nums = [1, 2, 3]
print(nums[3])
```

B

```python
nums = [1, 2, 3]
print(nums[3:])
```

<details>
<summary>答案</summary>

**A 報錯，`IndexError`**：索引 3 不存在（最大是 2）。B 是切片，超出範圍回傳空 list。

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
[]
```
<!-- /output -->

</details>

**題 2.** `remove` 找不到

A

<!-- verify: error ValueError -->

```python
nums = [1, 2]
nums.remove(3)
print(nums)
```

B

```python
nums = [1, 2]
if 3 in nums:
    nums.remove(3)
print(nums)
```

<details>
<summary>答案</summary>

**A 報錯，`ValueError`**：`remove` 找不到值就報錯。B 先用 `in` 檢查，3 不在裡面就不刪。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    nums.remove(3)
    ~~~~~~~~~~~^^^
ValueError: list.remove(x): x not in list
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
[1, 2]
```
<!-- /output -->

</details>

**題 3.** 把 `sort()` 的結果存起來

A

```python
nums = [3, 1, 2]
nums.sort()
print(nums[0])
```

B

<!-- verify: error TypeError -->

```python
nums = [3, 1, 2]
nums = nums.sort()
print(nums[0])
```

<details>
<summary>答案</summary>

**B 報錯，`TypeError`**：`nums.sort()` 回傳 `None`，`nums` 被改指向 `None`，`None[0]` 不能取索引。注意報錯的是第 3 行，但寫錯的是第 2 行。

A 的輸出：

<!-- output -->
```text
1
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(nums[0])
          ~~~~^^^
TypeError: 'NoneType' object is not subscriptable
```
<!-- /output -->

</details>

**題 4.** comprehension 的 `else` 放哪

A

```python
nums = [-1, 2, -3]
print([n if n > 0 else 0 for n in nums])
```

B

<!-- verify: error SyntaxError -->

```python
nums = [-1, 2, -3]
print([n for n in nums if n > 0 else 0])
```

<details>
<summary>答案</summary>

**B 報錯，`SyntaxError`**：放在 `for` 後面的 `if` 是篩選，不能接 `else`。程式根本不會開始執行，所以錯誤訊息沒有 `Traceback` 那一行。A 是轉換的寫法，負數換成 0。

A 的輸出：

<!-- output -->
```text
[0, 2, 0]
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
  File "main.py", line 2
    print([n for n in nums if n > 0 else 0])
                                    ^^^^
SyntaxError: invalid syntax
```
<!-- /output -->

</details>

**題 5.** 解包的數量

A

<!-- verify: error ValueError -->

```python
a, b = [1, 2, 3]
print(a, b)
```

B

```python
a, *b = [1, 2, 3]
print(a, b)
```

<details>
<summary>答案</summary>

**A 報錯，`ValueError`**：左邊 2 個名字、右邊 3 個值，數量不合。B 用 `*b` 收剩下的全部。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    a, b = [1, 2, 3]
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

**題 6.** 串接呼叫

A

<!-- verify: error AttributeError -->

```python
nums = [1, 2, 3]
nums.append(4).append(5)
print(nums)
```

B

```python
nums = [1, 2, 3]
nums.extend([4, 5])
print(nums)
```

<details>
<summary>答案</summary>

**A 報錯，`AttributeError`**：`nums.append(4)` 回傳 `None`，再對 `None` 呼叫 `.append(5)`。注意第一個 `append` 已經成功，只是程式在這一行就停了。B 用 `extend` 一次加兩個。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    nums.append(4).append(5)
    ^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'append'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
[1, 2, 3, 4, 5]
```
<!-- /output -->

</details>

**題 7.** 混合型別排序

A

<!-- verify: error TypeError -->

```python
print(sorted([3, "1", 2]))
```

B

```python
print(sorted([3, "1", 2], key=str))
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：`int` 和 `str` 不能比大小。B 用 `key=str` 讓排序依據變成字串 `'3'`、`'1'`、`'2'`，可以比；但排出來的元素還是原本的值，型別沒有變。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(sorted([3, "1", 2]))
          ~~~~~~^^^^^^^^^^^^^
TypeError: '<' not supported between instances of 'str' and 'int'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
['1', 2, 3]
```
<!-- /output -->

</details>

---

## 常見陷阱

### 陷阱 1：`x = nums.sort()`

❌ 直覺：「`sort()` 會回傳排好的 list。」

```python
nums = [3, 1, 2]
nums = nums.sort()
print(nums)
```

<!-- output -->
```text
None
```
<!-- /output -->

**為什麼錯**：`sort()` 原地排序、回傳 `None`，這一行把 `nums` 改成了 `None`。要原地排就單獨寫 `nums.sort()`；要拿到新的 list 就寫 `result = sorted(nums)`。`reverse()`、`append()` 也一樣。

### 陷阱 2：一邊迭代一邊刪除

❌ 直覺：「把所有負數刪掉，應該剩下 `[3]`。」

```python
nums = [-1, -2, 3]
for n in nums:
    if n < 0:
        nums.remove(n)
print(nums)
```

<!-- output -->
```text
[-2, 3]
```
<!-- /output -->

**為什麼錯**：刪掉 `-1` 之後，`-2` 往前挪到位置 0，但迴圈下一圈看的是位置 1，`-2` 被跳過了。用 `[n for n in nums if n >= 0]` 建新的 list。

### 陷阱 3：以為 `append` 一個 list 會合併

❌ 直覺：「`a.append([3, 4])` 之後 `a` 是 `[1, 2, 3, 4]`。」

```python
a = [1, 2]
a.append([3, 4])
print(a)
print(len(a))
```

<!-- output -->
```text
[1, 2, [3, 4]]
3
```
<!-- /output -->

**為什麼錯**：`append` 永遠只加**一個**元素，加的是 list 就變巢狀。合併要用 `extend` 或 `+=`。

### 陷阱 4：以為 `reversed()` 回傳 list

❌ 直覺：「`reversed(nums)[0]` 是最後一個元素。」

<!-- verify: error TypeError -->

```python
nums = [1, 2, 3]
print(reversed(nums)[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(reversed(nums)[0])
          ~~~~~~~~~~~~~~^^^
TypeError: 'list_reverseiterator' object is not subscriptable
```
<!-- /output -->

**為什麼錯**：`reversed()` 回傳的是 iterator，不能取索引，而且只能走一次。要 list 就用 `nums[::-1]` 或 `list(reversed(nums))`；只是要最後一個就直接 `nums[-1]`。

### 陷阱 5：以為 `remove` 會刪掉全部

❌ 直覺：「`remove(1)` 會把所有的 1 都刪掉。」

```python
nums = [1, 2, 1, 3]
nums.remove(1)
print(nums)
```

<!-- output -->
```text
[2, 1, 3]
```
<!-- /output -->

**為什麼錯**：`remove` 只刪**第一個**符合的值。要全部刪掉就用 `[n for n in nums if n != 1]`。

### 陷阱 6：以為切片的 `stop` 有包含

❌ 直覺：「`nums[1:3]` 是第 1 到第 3 個，共 3 個。」

```python
nums = ["a", "b", "c", "d"]
print(nums[1:3])
```

<!-- output -->
```text
['b', 'c']
```
<!-- /output -->

**為什麼錯**：切片含頭不含尾，取到的個數是 `stop - start`。這樣設計的好處是 `nums[:k]` 剛好 k 個，`nums[:k] + nums[k:]` 剛好是原本的 list。

---

## 面試追問鏈

**Q1：索引越界和切片越界有什麼不同？**

答：取單一元素越界（`nums[10]`）會報 `IndexError`；切片越界（`nums[1:10]`）不會報錯，只回傳範圍內有的元素，完全超出就是空 list。

- 追問：為什麼切片要設計成不報錯？→ 切片描述的是「範圍」，取的是範圍和 list 的交集。這讓 `nums[:k]` 取前 k 個時，就算不足 k 個也不用先檢查長度。
- 追問：`nums[::-1]` 和 `nums.reverse()` 差在哪？→ `[::-1]` 回傳新的反轉 list，原本不變；`reverse()` 原地反轉、回傳 `None`。
- 追問：空 list 想安全取最後一個元素？→ `nums[-1] if nums else None`，或用 `nums[-1:]` 拿到長度 0 或 1 的 list。

**Q2：`append` 和 `extend` 差在哪？**

答：`append(x)` 把 `x` 整個當成一個元素加到最後；`extend(iterable)` 把裡面的元素一個一個加進去。`append([3, 4])` 會變巢狀，`extend([3, 4])` 會多兩個元素。

- 追問：`a += [x]` 和哪個一樣？→ 和 `extend` 一樣，原地修改，而且接受任何可迭代物件（第 1 章）。
- 追問：`append` 和 `insert(0, x)` 的時間複雜度？→ `append` 攤銷 O(1)；`insert(0, x)` 要把所有元素往後挪，是 O(n)。常常要從前面加或拿，改用 `collections.deque`。
- 追問：為什麼 `append` 是「攤銷」O(1)？→ list 底層是動態陣列，容量不夠時會配置更大的空間並整批搬過去，這次是 O(n)；但擴充是按比例放大的，平均分攤到每次 `append` 還是 O(1)。

**Q3：`remove`、`pop`、`del` 差在哪？**

答：`remove(x)` 依值刪第一個符合的、回傳 `None`、找不到報 `ValueError`；`pop(i)` 依位置刪並回傳被刪的元素，預設最後一個；`del nums[i]` 依位置或切片刪，是敘述不是函式，沒有回傳值。

- 追問：`pop()` 和 `pop(0)` 效能差在哪？→ `pop()` 是 O(1)；`pop(0)` 後面的元素都要往前挪，是 O(n)。
- 追問：想刪掉所有等於 x 的元素？→ `[n for n in nums if n != x]`。不要在迴圈裡 `remove`，也不要 `while x in nums: nums.remove(x)`（O(n²)）。
- 追問：空 list `pop()` 會怎樣？→ `IndexError: pop from empty list`。

**Q4：`sort` 和 `sorted` 差在哪？**

答：`nums.sort()` 是 list 的方法，原地排序、回傳 `None`；`sorted(x)` 是內建函式，接受任何可迭代物件，回傳新的 list，不改原本的資料。

- 追問：為什麼 `sort()` 要回傳 `None`？→ 刻意的設計：提醒呼叫者這是原地修改，避免誤以為拿到一份新的 list。`append`、`reverse` 也一樣。
- 追問：Python 用什麼排序演算法？穩定嗎？→ Timsort，O(n log n)，**穩定**：key 相同的元素保持原本順序，所以可以分兩次排來達成多條件排序。
- 追問：依多個條件排序？→ `key` 回傳 tuple，例如 `sorted(people, key=lambda p: (p[1], p[0]))`；數字要某一欄降序可以取負號 `(-p[1], p[0])`。

**Q5：為什麼不能一邊迭代 list 一邊刪除元素？**

答：`for` 迴圈背後用索引前進；刪掉一個元素後，後面的元素往前挪一格，索引卻照樣往後走，下一個元素就被跳過了。不會報錯，只會悄悄算錯。

- 追問：怎麼改？→ 用 list comprehension 建新的 list（最推薦）；或迭代複本 `for n in nums[:]`；或從後面往前用索引刪。
- 追問：迴圈裡一直 `append` 呢？→ list 一直變長，迴圈可能永遠跑不完。
- 追問：dict 也能這樣嗎？→ 不行，而且 dict 更嚴格：迭代中改變大小會直接報 `RuntimeError: dictionary changed size during iteration`（第 3 章）。

**Q6：list comprehension 是什麼？和 for 迴圈比有什麼好處？**

答：用一行建立 list 的語法，`[運算式 for 變數 in 可迭代物件 if 條件]`。比 for 迴圈加 `append` 更短、意圖更清楚，速度通常也比較快。

- 追問：`if` 放前面和放後面差在哪？→ 放 `for` 後面是篩選，不能有 `else`，元素會變少；`A if 條件 else B` 放 `for` 前面是轉換，一定要有 `else`，元素個數不變。
- 追問：什麼時候不該用？→ 邏輯太複雜、巢狀超過兩層、或只是為了副作用（例如 `[print(x) for x in nums]`），這些情況用一般 for 迴圈比較好讀。
- 追問：資料很大時呢？→ 改用 generator expression `(x for x in ...)`，一次只產生一個值，不會一次佔用全部記憶體（第 7 章）。

**Q7：什麼是解包？`a, b = b, a` 怎麼做到交換的？**

答：解包是把一個可迭代物件的元素依序指定給多個名字。`a, b = b, a` 先把右邊算完，得到 tuple `(b 的值, a 的值)`，再依序貼到 `a`、`b`，所以不需要暫存變數。

- 追問：左右數量不一樣會怎樣？→ `ValueError`，訊息會說值太多（too many values to unpack）或不夠（not enough values to unpack）。
- 追問：不確定有幾個怎麼辦？→ 用星號收剩下的：`first, *rest = nums`，`rest` 一定是 list，可以是空的。
- 追問：`for i, (x, y) in enumerate(pairs)` 是什麼？→ 迴圈變數也能解包，而且可以巢狀：`enumerate` 給出 `(索引, 元素)`，元素本身再拆成 `x, y`。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：負索引是什麼？

索引從零開始數，負索引從最後面倒著數，負一就是最後一個元素。這樣取最後一個不用先算長度。例如五個元素的 list，負一和索引四拿到的是同一個。

面試官：說明一下切片的規則。

切片寫成開始冒號結束冒號間隔，包含開始、不包含結束，所以取到的個數剛好是結束減開始。間隔是負的就倒著走，冒號冒號負一就是反轉出一個新的 list。範圍超出 list 時只取有東西的部分，不會報錯。

面試官：索引越界和切片越界有什麼不同？

取單一元素越界會報 IndexError，切片越界不會。因為索引是要求一個確定的元素，沒有就只能報錯；切片是要一個範圍，取得到多少就給多少。例如三個元素的 list，索引三會報錯，從三開始切則是空 list。

面試官：append、extend、insert 差在哪？

append 是把東西整個當成一個元素加到最後，extend 是把可迭代物件裡的元素一個一個加進去，insert 是插在指定位置前面。所以 append 一個 list 會變成巢狀，extend 才是合併。另外 insert 要搬動後面的元素，是 O(n)。

面試官：remove、pop、del 差在哪？

remove 是依值刪掉第一個符合的，找不到會報 ValueError；pop 是依位置刪，並回傳被刪掉的元素，空的時候報 IndexError；del 則依位置或切片刪。所以要刪值用 remove，要拿出元素用 pop，例如 stack。

面試官：sort 和 sorted 差在哪？

sort 是 list 的方法，原地排序並回傳 None；sorted 是內建函式，回傳新的 list，原本的不變。所以想保留原始順序就用 sorted，它也能排 tuple 或字串。兩個都支援 key 和 reverse，而且排序是穩定的。

面試官：reverse 和 reversed 差在哪？

reverse 是原地反轉 list，回傳 None；reversed 是內建函式，回傳一個 iterator，不改原本的 list。差別是 iterator 只能走一次，也不能用索引取值。如果要拿到一個新的反轉 list，我會用切片冒號冒號負一。

面試官：哪些 list 方法會回傳 None？x 等於 nums 點 sort 會發生什麼事？

會改動 list 的方法，像 append、sort、reverse、remove，都是原地修改並回傳 None，只有 pop 會回傳被刪的元素。所以寫 x 等於 nums 點 sort，x 會是 None，下一行對它取索引就會報 TypeError。

面試官：為什麼不能一邊迭代 list 一邊刪除元素？

一邊用 for 迭代 list 一邊刪除元素，會跳過元素。因為迴圈背後是索引往前走，刪掉一個之後後面的元素往前挪，下一個就被跳過，而且不會報錯。正確做法是用 list comprehension 建一個新的 list。

面試官：list comprehension 是什麼？if 放前面和放後面有什麼不同？

list comprehension 是用一行建立 list 的語法，比 for 迴圈加 append 更短也更快。要注意 if 的位置：放在 for 後面是篩選，不能有 else；放前面寫成 if else 是轉換，個數不變。太複雜時我會改回一般迴圈。

面試官：什麼是解包？a 逗號 b 等於 b 逗號 a 怎麼做到交換？

解包是把一個可迭代物件的元素依序指定給多個名字，數量不合會報 ValueError。不確定有幾個時可以用星號收剩下的，收到的一定是 list。例如 a 逗號 b 等於 b 逗號 a 就能交換，因為右邊會先算成 tuple 再指定。

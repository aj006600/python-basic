# 第 2 章 list【必考】

> **一句話重點**：list 是「猜輸出」題出現最多的型別。看到 list 程式先問兩件事：這是**取一個元素**（越界會報 `IndexError`），還是**切片**（越界**不會**報錯）？這個方法是**原地修改並回傳 `None`**（`append`、`sort`、`reverse`、`remove`…，所以不要寫 `x = nums.sort()`），還是**回傳新東西**？另外，不要一邊迭代一邊增刪同一個 list。複製 list 和 `[[0] * 3] * 3` 的陷阱在[第 1 章](01-variables-and-objects.md)。

---

## 2.1 索引與負索引【必考】

<details>
<summary>觀念說明</summary>

白話：索引從 **0** 開始數；負索引從**最後面**倒著數，`-1` 是最後一個。題 1 的 `nums`：

```text
nums = [10, 20, 30]

正索引     0    1    2
負索引    -3   -2   -1
```

`nums[-1]` 等於 `nums[len(nums) - 1]`，取最後一個元素都用 `nums[-1]`。

</details>

**題 1**（猜輸出）負索引

```python
nums = [10, 20, 30]
print(nums[-1], nums[-3])
print(nums[len(nums) - 1])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
30 10
30
```
<!-- /output -->

`-1` 是最後一個，`-3` 是倒數第三個，也就是第一個。`nums[len(nums) - 1]` 和 `nums[-1]` 拿到的是同一個元素。

</details>

**口答**：負索引是什麼？

<details>
<summary>20 秒口答與追問</summary>

索引從零開始數，負索引從最後面倒著數，負一就是最後一個元素。這樣取最後一個不用先算長度。例如五個元素的 list，負一和索引四拿到的是同一個。

</details>

---

## 2.2 切片：含頭不含尾、step、反轉【必考】

<details>
<summary>觀念說明</summary>

語法是 `nums[start:stop:step]`：**包含 `start`，不包含 `stop`**，每次跳 `step` 格。把切片想成「刀子切在格線上」最好懂：

```text
     ┌───┬───┬───┬───┬───┬───┐
     │ 0 │ 1 │ 2 │ 3 │ 4 │ 5 │
     └───┴───┴───┴───┴───┴───┘
     0   1   2   3   4   5   6       ← 正的切點
    -6  -5  -4  -3  -2  -1           ← 負的切點

nums[1:4]  → 從切點 1 切到切點 4 → [1, 2, 3]，共 4 - 1 = 3 個
```

含頭不含尾的好處是 `nums[:k]` 剛好 k 個，`nums[:k] + nums[k:]` 剛好是原本的 list。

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

| 寫法 | 意思 |
|---|---|
| `nums[:3]` | 前 3 個 |
| `nums[3:]` | 從第 3 個到最後 |
| `nums[-2:]` | 最後 2 個 |
| `nums[::2]` | 每隔一個取一個 |
| `nums[::-1]` | 反轉（新的 list） |
| `nums[4:1:-1]` | 從 4 倒著走到 1（不含 1） |
| `nums[:]` | 整個複製一份（淺複製，第 1 章） |

**省略時的預設值**：`step` 是正的時候，`start` 預設 0、`stop` 預設「到最後」；`step` 是負的時候反過來，`start` 預設最後一個、`stop` 預設「到最前面」。所以 `[::-1]` 就是從最後走到最前面。

切片永遠回傳**新的 list**，改它不會影響原本的 list。範圍超出 list 時的行為見 2.3。

</details>

**題 2**（猜輸出）含頭不含尾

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

**題 3**（猜輸出）step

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

**口答**：說明一下切片的規則。

<details>
<summary>20 秒口答與追問</summary>

切片寫成開始冒號結束冒號間隔，包含開始、不包含結束，所以取到的個數剛好是結束減開始。間隔是負的就倒著走，冒號冒號負一就是反轉出一個新的 list。範圍超出 list 時只取有東西的部分，不會報錯。

</details>

---

## 2.3 取單一元素越界會報錯，切片不會【必考】

<details>
<summary>觀念說明</summary>

`nums[i]` 是「給我第 i 個」，沒有就只能報錯；`nums[i:j]` 是「給我這個範圍裡有的」，沒有就給空的。

**越界行為**：切片的範圍超出 list，就只取「有東西的部分」；範圍是空的（例如 `start` 在 `stop` 後面但 `step` 是正的），就回傳空 list。**不會報錯。**（題 4）

| 寫法（`nums = [1, 2, 3]`） | 結果 |
|---|---|
| `nums[3]` | ❌ `IndexError: list index out of range` |
| `nums[-4]` | ❌ `IndexError: list index out of range` |
| `nums[3:]` | `[]` |
| `nums[-4:]` | `[1, 2, 3]`（從超出的位置開始，等於從頭開始） |

實用技巧：空 list 也想安全地「取最後一個」，寫 `nums[-1] if nums else None`；或用 `nums[-1:]`，空的時候會拿到 `[]` 而不是報錯。

</details>

**題 4**（猜輸出）切片越界

```python
nums = [1, 2, 3]
print(nums[1:10])
print(nums[10:])
print(nums[2:1])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[2, 3]
[]
[]
```
<!-- /output -->

切片超出範圍只取有東西的部分，完全超出就是空 list；`[2:1]` 的 `start` 在 `stop` 後面，範圍是空的，也是空 list。都不會報錯。

</details>

**題 5**（A 和 B 哪個會報錯）索引 vs 切片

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
print(nums[-4:])
```

<details>
<summary>答案</summary>

**A 報錯，`IndexError`**：索引 3 不存在（最大是 2）。B 是切片，超出範圍不會報錯：`[3:]` 回傳空 list，`[-4:]` 從超出的位置開始，等於從頭開始。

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
[1, 2, 3]
```
<!-- /output -->

</details>

**口答**：索引越界和切片越界有什麼不同？

<details>
<summary>20 秒口答與追問</summary>

取單一元素越界會報 IndexError，切片越界不會。因為索引是要求一個確定的元素，沒有就只能報錯；切片是要一個範圍，取得到多少就給多少。例如三個元素的 list，索引三會報錯，從三開始切則是空 list。

- 追問：為什麼切片要設計成不報錯？→ 切片描述的是「範圍」，取的是範圍和 list 的交集。這讓 `nums[:k]` 取前 k 個時，就算不足 k 個也不用先檢查長度。

</details>

---

## 2.4 `append` / `extend` / `insert`【必考】

<details>
<summary>觀念說明</summary>

| 方法 | 做什麼 | 時間複雜度 |
|---|---|---|
| `a.append(x)` | 把 `x` **整個**當成一個元素放到最後 | O(1)（攤銷） |
| `a.extend(iterable)` | 把可迭代物件裡的元素**一個一個**放到最後（等於 `a += iterable`） | O(k)，k 是加入的個數 |
| `a.insert(i, x)` | 把 `x` 插在索引 `i` 的**前面**；`i` 超過長度就放最後 | O(n)，後面的元素都要往後挪 |

`insert` 的 `i` 是負數時，一樣是插在那個位置的**前面**，所以 `insert(-1, x)` 不會放到最後（題 7）。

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

</details>

**題 6**（猜輸出）`append` 一個 list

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

**題 7**（猜輸出）`insert` 的負索引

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

**口答**：append、extend、insert 差在哪？

<details>
<summary>20 秒口答與追問</summary>

append 是把東西整個當成一個元素加到最後，extend 是把可迭代物件裡的元素一個一個加進去，insert 是插在指定位置前面。所以 append 一個 list 會變成巢狀，extend 才是合併。另外 insert 要搬動後面的元素，是 O(n)。

- 追問：為什麼 `append` 是「攤銷」O(1)？→ list 底層是動態陣列，容量不夠時會配置更大的空間並整批搬過去，這次是 O(n)；但擴充是按比例放大的，平均分攤到每次 `append` 還是 O(1)。

</details>

---

## 2.5 `remove` / `pop` / `del`【必考】

<details>
<summary>觀念說明</summary>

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

`del` 的切片也可以帶 step，`del nums[::2]` 一次刪掉索引 0、2、4…的元素（題 9）。

`remove` 找不到會報錯，不確定在不在就先用 `in` 檢查（題 10）。空 list `pop()` 也會報錯：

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

</details>

**題 8**（猜輸出）`pop` 的回傳值和計算順序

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

**題 9**（猜輸出）用 step 刪除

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

**題 10**（A 和 B 哪個會報錯）`remove` 找不到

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

**口答**：remove、pop、del 差在哪？

<details>
<summary>20 秒口答與追問</summary>

remove 是依值刪掉第一個符合的，找不到會報 ValueError；pop 是依位置刪，並回傳被刪掉的元素，空的時候報 IndexError；del 則依位置或切片刪。所以要刪值用 remove，要拿出元素用 pop，例如 stack。

- 追問：想刪掉所有等於 x 的元素？→ `[n for n in nums if n != x]`。`remove` 只刪第一個；不要在迴圈裡 `remove`（會跳過元素，2.9），也不要 `while x in nums: nums.remove(x)`（O(n²)）。

</details>

---

## 2.6 `sort` vs `sorted`【必考】

<details>
<summary>觀念說明</summary>

| | `nums.sort()` | `sorted(nums)` |
|---|---|---|
| 是什麼 | list 的**方法** | 內建**函式** |
| 改原本的 list 嗎 | **會**，原地排序 | 不會 |
| 回傳 | **`None`** | 排好的**新 list** |
| 能用在哪 | 只有 list | 任何可迭代物件（tuple、str、dict、set…），一律回傳 list |

`sorted` 回傳新的 list、原本的不變（題 11）；`sort()` 原地排好、回傳 `None`（題 16）。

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
- 型別不能互相比較就會報錯，例如 `sorted([3, "1", 2])` 是 `TypeError`；加上 `key=str` 就改成比字串，但排出來的還是原本的元素（題 12）。

</details>

**題 11**（猜輸出）`sorted` 不改原本的 list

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

**題 12**（A 和 B 哪個會報錯）混合型別排序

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

**口答**：sort 和 sorted 差在哪？

<details>
<summary>20 秒口答與追問</summary>

sort 是 list 的方法，原地排序並回傳 None；sorted 是內建函式，回傳新的 list，原本的不變。所以想保留原始順序就用 sorted，它也能排 tuple 或字串。兩個都支援 key 和 reverse，而且排序是穩定的。

- 追問：Python 用什麼排序演算法？穩定嗎？→ Timsort，O(n log n)，**穩定**：key 相同的元素保持原本順序，所以可以分兩次排來達成多條件排序。
- 追問：依多個條件排序？→ 讓 `key` 回傳 tuple，數字要由大到小就加負號，寫法見[第 5 章](05-control-flow-and-functions.md)。
- 追問：只要最大值，或只要前 k 名呢？→ 只要最大值用 `max(nums)`，O(n)，比先排序的 O(n log n) 快；前 k 名用 `sorted(nums, reverse=True)[:k]` 或 `heapq.nlargest(k, nums)`。

</details>

---

## 2.7 `reverse` vs `reversed`【必考】

<details>
<summary>觀念說明</summary>

| 寫法 | 改原本的 list 嗎 | 回傳 |
|---|---|---|
| `nums.reverse()` | **會** | `None` |
| `reversed(nums)` | 不會 | 一個 **iterator**（不是 list），只能走一次 |
| `nums[::-1]` | 不會 | 新的 list |

`reversed()` 回傳的 iterator 走完一次就空了（題 13），也不能用索引取值（題 15）。要拿來用 for 迴圈倒著走很適合；要一個真的 list 就寫 `list(reversed(nums))` 或 `nums[::-1]`。

</details>

**題 13**（猜輸出）`reversed` 只能走一次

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

**題 14**（猜輸出）`reverse()` 改的是共用的物件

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

**題 15**（A 和 B 哪個會報錯）`reversed()` 不能取索引

A

<!-- verify: error TypeError -->

```python
nums = [1, 2, 3]
print(reversed(nums)[0])
```

B

```python
nums = [1, 2, 3]
print(nums[::-1][0])
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：`reversed()` 回傳的是 iterator，不能取索引，而且只能走一次。B 的 `nums[::-1]` 是新的 list，可以取索引。只是要最後一個的話，直接 `nums[-1]` 就好。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(reversed(nums)[0])
          ~~~~~~~~~~~~~~^^^
TypeError: 'list_reverseiterator' object is not subscriptable
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
3
```
<!-- /output -->

</details>

**口答**：reverse 和 reversed 差在哪？

<details>
<summary>20 秒口答與追問</summary>

reverse 是原地反轉 list，回傳 None；reversed 是內建函式，回傳一個 iterator，不改原本的 list。差別是 iterator 只能走一次，也不能用索引取值。如果要拿到一個新的反轉 list，我會用切片冒號冒號負一。

</details>

---

## 2.8 哪些方法原地修改並回傳 `None`【必考】

<details>
<summary>觀念說明</summary>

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

`x = nums.sort()` 把排序的「回傳值」存起來，而回傳值是 `None`（題 16）。最常見的兩種後果：

- `nums = nums.sort()`：`nums` 變成 `None`，下一行 `nums[0]` 報 `TypeError: 'NoneType' object is not subscriptable`（題 17）。
- 串接呼叫 `nums.append(4).append(5)`：第一個 `append` 回傳 `None`，`None` 沒有 `append`，報 `AttributeError`（題 18）。

要原地排就單獨寫 `nums.sort()`；要拿到新的 list 就寫 `result = sorted(nums)`。

為什麼要這樣設計？回傳 `None` 是在提醒你「這個方法改的是原本的物件」，不會讓人誤以為拿到了一份新的 list。會直覺以為 `sort()` 回傳排好的 list，常是因為其他語言這樣設計（JavaScript 的 `arr.sort()` 會回傳陣列）。

</details>

**題 16**（猜輸出）`sort()` 的回傳值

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

**題 17**（A 和 B 哪個會報錯）把 `sort()` 的結果存起來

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

**題 18**（A 和 B 哪個會報錯）串接呼叫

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

**口答**：哪些 list 方法會回傳 None？x 等於 nums 點 sort 會發生什麼事？

<details>
<summary>20 秒口答與追問</summary>

會改動 list 的方法，像 append、sort、reverse、remove，都是原地修改並回傳 None，只有 pop 會回傳被刪的元素。所以寫 x 等於 nums 點 sort，x 會是 None，下一行對它取索引就會報 TypeError。

</details>

---

## 2.9 邊迭代邊修改 list 的陷阱【必考】

<details>
<summary>觀念說明</summary>

`for n in nums` 背後是一個**索引計數器**：每一圈拿目前位置的元素，然後位置 +1。迴圈裡刪掉元素，後面的元素整個往前挪一格，計數器卻照樣 +1，就會**跳過**下一個元素。不會報錯，只會悄悄算錯。

題 19 想刪掉所有偶數，結果 `4` 沒被刪掉：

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

</details>

**題 19**（猜輸出）邊迭代邊刪

```python
nums = [1, 2, 4, 5, 6]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 4, 5]
```
<!-- /output -->

第 2 圈在位置 1 拿到 2，刪掉之後 `4` 往前挪到位置 1；第 3 圈看的是位置 2，拿到 5，`4` 被跳過了。

</details>

**口答**：為什麼不能一邊迭代 list 一邊刪除元素？

<details>
<summary>20 秒口答與追問</summary>

一邊用 for 迭代 list 一邊刪除元素，會跳過元素。因為迴圈背後是索引往前走，刪掉一個之後後面的元素往前挪，下一個就被跳過，而且不會報錯。正確做法是用 list comprehension 建一個新的 list。

- 追問：dict 也能這樣邊迭代邊刪嗎？→ 不行，而且更嚴格：迭代中改變大小會直接報 `RuntimeError`，見[第 3 章](03-tuple-set-dict-str.md)。

</details>

---

## 2.10 list comprehension【必考】

<details>
<summary>觀念說明</summary>

`[運算式 for 變數 in 可迭代物件 if 條件]`，等於「建空 list → for 迴圈 → 符合條件就 append」，但更短也比較快。

**`if` 放的位置決定意思**（題 20）：

| 寫法 | 意思 | 元素個數 |
|---|---|---|
| `[n for n in nums if 條件]` | **篩選**：不符合的直接丟掉；`if` 放在 `for` 後面，**不能有 `else`** | 可能變少 |
| `[A if 條件 else B for n in nums]` | **轉換**：每個都留下，只是換成 A 或 B；放在 `for` 前面，**一定要有 `else`** | 和原本一樣多 |

把 `else` 寫在後面的篩選位置是 `SyntaxError`（題 21）。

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

Python 3 的 comprehension 有自己的作用域，裡面的迴圈變數**不會**蓋掉外面同名的變數（題 22）。

</details>

**題 20**（猜輸出）comprehension 的 `if` 位置

```python
nums = [1, 2, 3, 4]
print([n * n for n in nums])
print([n for n in nums if n > 2])
print([n if n > 2 else 0 for n in nums])
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, 4, 9, 16]
[3, 4]
[0, 0, 3, 4]
```
<!-- /output -->

`if` 在後面是篩選，元素變少；`if ... else` 在前面是轉換，元素個數不變。

</details>

**題 21**（A 和 B 哪個會報錯）comprehension 的 `else` 放哪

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

**題 22**（猜輸出）comprehension 的迴圈變數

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

**口答**：list comprehension 是什麼？if 放前面和放後面有什麼不同？

<details>
<summary>20 秒口答與追問</summary>

list comprehension 是用一行建立 list 的語法，比 for 迴圈加 append 更短也更快。要注意 if 的位置：放在 for 後面是篩選，不能有 else；放前面寫成 if else 是轉換，個數不變。太複雜時我會改回一般迴圈。

- 追問：什麼時候不該用？→ 邏輯太複雜、巢狀超過兩層、或只是為了副作用（例如 `[print(x) for x in nums]`），這些情況用一般 for 迴圈比較好讀。
- 追問：資料很大時呢？→ 改用 generator expression，一次只產生一個值，不會一次佔用全部記憶體，見[第 7 章](07-concepts.md)。

</details>

---

## 2.11 解包（unpacking）【必考】

<details>
<summary>觀念說明</summary>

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
| 加星號的名字收「剩下全部」，**一定是 list**（右邊是 tuple 或字串也一樣），可以是空的 | `a, *b = [1]` → `b` 是 `[]`；`*a, b = "abc"` → `a` 是 `['a', 'b']` |
| 星號最多一個 | `*a, *b = ...` 是 `SyntaxError` |
| 用 `_` 表示「這個值我不要」 | `x, _, z = "abc"` |

`a, b = b, a` 為什麼能交換？右邊先算完，得到 tuple `(2, 1)`，**然後**才依序貼到 `a` 和 `b` 上，所以不需要暫存變數。

數量太多的錯誤訊息見題 24；數量不夠時：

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

</details>

**題 23**（猜輸出）星號解包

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

**題 24**（A 和 B 哪個會報錯）解包的數量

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

**口答**：什麼是解包？a 逗號 b 等於 b 逗號 a 怎麼做到交換？

<details>
<summary>20 秒口答與追問</summary>

解包是把一個可迭代物件的元素依序指定給多個名字，數量不合會報 ValueError。不確定有幾個時可以用星號收剩下的，收到的一定是 list。例如 a 逗號 b 等於 b 逗號 a 就能交換，因為右邊會先算成 tuple 再指定。

- 追問：`for i, (x, y) in enumerate(pairs)` 是什麼？→ 迴圈變數也能解包，而且可以巢狀：`enumerate` 給出 `(索引, 元素)`，元素本身再拆成 `x, y`。

</details>

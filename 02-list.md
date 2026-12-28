# 第 2 章 list

> list 的重點幾乎都是兩件事：這個操作**有沒有改到原本的 list**、**回傳的是什麼**；以及**越界時會不會報錯**。

## 2.1 索引與切片

`nums[i]` 取一個，`nums[start:stop:step]` 取一段：**含頭不含尾**；負數從後面數，`-1` 是最後一個。切片永遠回傳**新的 list**。

```python
nums = [0, 1, 2, 3, 4, 5]
print(nums[-1])
print(nums[1:4])
print(nums[:3], nums[-2:])
print(nums[::2])
print(nums[::-1])
```

<!-- output -->
```text
5
[1, 2, 3]
[0, 1, 2] [4, 5]
[0, 2, 4]
[5, 4, 3, 2, 1, 0]
```
<!-- /output -->

**越界**：取單一元素越界會報 `IndexError`；切片越界不會報錯，只取有東西的部分：

<!-- verify: error IndexError -->

```python
nums = [1, 2, 3]
print(nums[5:])
print(nums[5])
```

<!-- output -->
```text
[]
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(nums[5])
          ~~~~^^^
IndexError: list index out of range
```
<!-- /output -->

## 2.2 `append` vs `extend`

`append(x)` 把 `x` **整個當成一個元素**加到最後；`extend(x)` 把 `x` 裡的元素**一個一個**加進去，等於 `+=`：

```python
a = [1, 2]
a.append([3, 4])
print(a)

b = [1, 2]
b.extend([3, 4])
print(b)
```

<!-- output -->
```text
[1, 2, [3, 4]]
[1, 2, 3, 4]
```
<!-- /output -->

## 2.3 刪除：`remove`、`pop`、`del`

| 寫法 | 依什麼刪 | 回傳 | 找不到時 |
|---|---|---|---|
| `nums.remove(x)` | 值，只刪**第一個** | `None` | `ValueError` |
| `nums.pop(i)` | 位置，不給 `i` 就是最後一個 | **被刪掉的元素** | `IndexError` |
| `del nums[i]` | 位置或切片 | 沒有（`del` 不是函式） | `IndexError` |

```python
nums = [3, 1, 3, 2]
nums.remove(3)
print(nums)
x = nums.pop()
print(x, nums)
```

<!-- output -->
```text
[1, 3, 2]
2 [1, 3]
```
<!-- /output -->

## 2.4 會改 list 的方法回傳 `None`

**會改動 list 的方法（`append`、`extend`、`remove`、`sort`、`reverse`）都回傳 `None`**，只有 `pop` 回傳被刪掉的元素。要拿到新的 list，用不改原本的寫法：

| 改原本的 list，回傳 `None` | 不改原本的，回傳新的 list |
|---|---|
| `nums.sort()` | `sorted(nums)` |
| `nums.reverse()` | `nums[::-1]` |

最常見的錯是把回傳值存起來：

```python
nums = [3, 1, 2]
print(sorted(nums), nums)
x = nums.sort()
print(x, nums)
```

<!-- output -->
```text
[1, 2, 3] [3, 1, 2]
None [1, 2, 3]
```
<!-- /output -->

寫成 `nums = nums.sort()`，`nums` 就變成 `None` 了。

## 2.5 不要邊迭代邊刪

`for` 迴圈背後是一個位置計數器。迴圈裡刪掉一個元素，後面的元素往前挪一格，計數器卻照樣往下走，**下一個元素就被跳過了**。不會報錯，只會悄悄算錯：

```python
nums = [1, 2, 4, 5]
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

刪掉 `2` 之後，`4` 挪到 `2` 原本的位置，迴圈直接走到 `5`。改法：用 comprehension 做一個新的 list：

```python
nums = [1, 2, 4, 5]
nums = [n for n in nums if n % 2 != 0]
print(nums)
```

<!-- output -->
```text
[1, 5]
```
<!-- /output -->

## 2.6 list comprehension

`[運算式 for 變數 in 可迭代物件 if 條件]`，等於「建空 list、跑 for 迴圈、符合條件就 append」。`if` 放的位置決定意思：

| 寫法 | 意思 |
|---|---|
| `[n for n in nums if n > 0]` | **篩選**：不符合的丟掉；放在後面，不能加 `else` |
| `[n if n > 0 else 0 for n in nums]` | **轉換**：每個都留下；放在前面，一定要有 `else` |

```python
nums = [3, -1, 2]
print([n for n in nums if n > 0])
print([n if n > 0 else 0 for n in nums])
```

<!-- output -->
```text
[3, 2]
[3, 0, 2]
```
<!-- /output -->

## 2.7 解包

等號左邊放多個名字，右邊就會**按位置**拆開貼過去，名字和元素的個數對不上就報 `ValueError`。最常考的是交換：

```python
a, b = 1, 2
a, b = b, a
print(a, b)
```

<!-- output -->
```text
2 1
```
<!-- /output -->

能交換，是因為右邊先算好 `(b, a)`，再拆開貼給左邊。

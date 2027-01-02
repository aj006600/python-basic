# 第 3 章 dict、tuple、set

> dict 用 key 找值，set 只管「在不在裡面」，tuple 是不可變的 list。三者共用一條規則：dict 的 key 和 set 的元素都必須是**不可變**的，所以 tuple 可以，list 不行。

## 3.1 dict 取值：`d[k]` vs `d.get(k)` ★

`d[k]` 找不到 key 會報 `KeyError`；`d.get(k)` 找不到回傳 `None`，或第二個參數給的預設值。`in` 查的是 **key**，不是 value：

<!-- verify: error KeyError -->

```python
d = {"a": 1}
print(d.get("b"), d.get("b", 0))
print("a" in d, 1 in d)
print(d["b"])
```

<!-- output -->
```text
None 0
True False
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(d["b"])
          ~^^^^^
KeyError: 'b'
```
<!-- /output -->

不確定 key 在不在就用 `get`，或先用 `in` 檢查。dict 會記住放進去的順序（Python 3.7 起保證）。

## 3.2 什麼能當 key

dict 是用 key 的 hash 值找位置。可變的東西內容一改，hash 就跟著變，之後會找不到，所以 key 必須是**不可變**的：`int`、`str`、`tuple` 可以；`list`、`dict`、`set` 不行。

```python
grid = {(0, 0): "start", (2, 3): "goal"}
print(grid[(2, 3)])
```

<!-- output -->
```text
goal
```
<!-- /output -->

換成 list 當 key，`{[0, 0]: "start"}` 會報 `TypeError: unhashable type: 'list'`。set 的元素也是同一套規則。

## 3.3 遍歷 dict 時不能增刪 key ★

邊遍歷邊刪 key 會直接報錯（改 value 沒關係）：

<!-- verify: error RuntimeError -->

```python
d = {"a": 1, "b": 2}
for k in d:
    if d[k] == 1:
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

改法：遍歷 key 的複本 `list(d)`，刪的是原本的 dict：

```python
d = {"a": 1, "b": 2}
for k in list(d):
    if d[k] == 1:
        del d[k]
print(d)
```

<!-- output -->
```text
{'b': 2}
```
<!-- /output -->

## 3.4 tuple

tuple 建好之後不能增刪、不能改某一格（`t[0] = 9` 會報 `TypeError`）。常考三件事：

1. 只有一個元素要加逗號：`(1)` 只是數字 1，`(1,)` 才是 tuple。
2. 不可變指的是每一格**指向哪個物件**不能換；裡面放的 list 自己還是能改。
3. 交換 `a, b = b, a`：右邊先做出 tuple `(b, a)`，再按位置拆開貼給左邊（解包）。

```python
print(type((1)), type((1,)))

t = (1, [2])
t[1].append(3)
print(t)

a, b = 1, 2
a, b = b, a
print(a, b)
```

<!-- output -->
```text
<class 'int'> <class 'tuple'>
(1, [2, 3])
2 1
```
<!-- /output -->

## 3.5 set ★

set **自動去重、沒有順序**，不能用索引取值。最常用來做兩件事：去重，和快速查「在不在裡面」：

```python
nums = [3, 1, 3, 2, 1]
print(sorted(set(nums)))
print(2 in set(nums))
print(type({}), type(set()))
```

<!-- output -->
```text
[1, 2, 3]
True
<class 'dict'> <class 'set'>
```
<!-- /output -->

- `{}` 是空 dict，空 set 要寫 `set()`。
- `in` 查 list 要從頭一個一個比（O(n)），查 set 是用 hash 直接找（平均 O(1)）。資料多、又要常常查，就先轉成 set。
- 交集 `a & b`、聯集 `a | b`、差集 `a - b`。

## 3.6 四種容器比較

面試常問「list 和 tuple 差在哪」「list 和 set 差在哪」，用這張表回答：

| | list `[1, 2]` | tuple `(1, 2)` | dict `{"a": 1}` | set `{1, 2}` |
|---|---|---|---|---|
| 可變 | ✓ | ✗ | ✓ | ✓ |
| 有順序 | ✓ | ✓ | ✓ | ✗ |
| 可重複 | ✓ | ✓ | ✗ | ✗ |
| 怎麼取值 | 索引 `a[0]` | 索引 `t[0]` | key `d["a"]` | 不能取值，只能查在不在 |
| `in` 的速度 | O(n) | O(n) | O(1)，查 key | O(1) |
| 什麼時候用 | 會增減的一串資料 | 固定的一組值、當 dict 的 key | 用 key 查值 | 去重、快速查在不在 |

dict 的「不可重複」指的是 key：同一個 key 只會有一個，value 可以重複。

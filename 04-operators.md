# 第 4 章 運算

> 運算的重點是**結果的型別和值**：`/` 一定回傳 float、`//` 往下取整、float 不能用 `==` 比、`and` / `or` 回傳的是運算元本身、字串和數字不能直接相加。

## 4.1 `/`、`//`、`%` ★

`/` 一定回傳 **float**，整除也一樣；`//` 是**往下取整**（往負無窮的方向），`%` 是餘數：

```python
print(7 / 2, 4 / 2)
print(7 // 2, 7 % 2)
print(-7 // 2)
```

<!-- output -->
```text
3.5 2.0
3 1
-4
```
<!-- /output -->

`-7 / 2` 是 -3.5，往下取整是 **-4**，不是 -3。

`/` 的結果拿去當索引會報 `TypeError: list indices must be integers or slices, not float`，例如 `nums[len(nums) / 2]`。算索引要用 `//`。

## 4.2 浮點數不能用 `==` 比 ★

float 用二進位存，`0.1` 這種數字存不精確，加起來會有一點誤差：

```python
import math

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
```

<!-- output -->
```text
0.30000000000000004
False
True
```
<!-- /output -->

比較 float 用 `math.isclose(a, b)`，或 `abs(a - b) < 1e-9`。

## 4.3 真值與假值

當成條件時，被當成「假」的只有這些：`False`、`None`、`0`、`0.0`、空字串 `""`、空的容器（`[]`、`{}`、`()`、`set()`）。**其他全部都是真**，包括 `"0"`、`" "`、`[0]`：

```python
print(bool("0"), bool(" "), bool([0]))
print(bool(0), bool(""), bool([]))
```

<!-- output -->
```text
True True True
False False False
```
<!-- /output -->

所以判斷 list 是不是空的，直接寫 `if nums:`。

## 4.4 `and` / `or` 回傳運算元本身 ★

`and` / `or` 回傳的不一定是 `True` / `False`，而是**其中一個運算元**：

- `a or b`：回傳第一個為真的；都是假，就回傳最後一個。
- `a and b`：回傳第一個為假的；都是真，就回傳最後一個。

而且會**短路**：結果已經確定，右邊就不執行。

```python
print(0 or "default")
print(3 and 5)
print(0 and 1 / 0)
```

<!-- output -->
```text
default
5
0
```
<!-- /output -->

最後一行沒有報除以零的錯，因為 `0` 已經是假，`1 / 0` 根本沒執行。

## 4.5 型別轉換：`TypeError` vs `ValueError`

- **型別不對**，例如字串加數字：`TypeError`。
- **型別對了，但內容不合法**，例如 `int("3.5")`：`ValueError`。

從 `input()`、檔案、API 讀進來的資料都是**字串**，要先轉型才能算：

<!-- verify: error TypeError -->

```python
age = "20"
print(int(age) + 1)
print("age: " + str(21))
print("age: " + 21)
```

<!-- output -->
```text
21
age: 21
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print("age: " + 21)
          ~~~~~~~~^~~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

`int("3.5")` 會報 `ValueError: invalid literal for int() with base 10: '3.5'`：`int()` 不接受有小數點的字串，要先轉 float 再轉 int，也就是 `int(float("3.5"))`。

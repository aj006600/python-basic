# 第 1 章練習：變數與物件

先自己講出答案再展開。題目不照教學的順序排，也不標考的是哪一節。教學在 [01-variables-and-objects.md](../01-variables-and-objects.md)。

**題 1**（猜輸出）

```python
def f(lst):
    lst.append(1)
    lst = [0]
    lst.append(2)

nums = []
f(nums)
print(nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1]
```
<!-- /output -->

`append(1)` 改的是 `nums` 那個物件；`lst = [0]` 之後 `lst` 換貼到新的 list，後面的 `append(2)` 跟 `nums` 無關。見 [1.5](../01-variables-and-objects.md#15-函式參數也是貼名字)。

</details>

**題 2**（猜輸出）

```python
a = [1, [2, 3]]
b = a.copy()
b[0] = 100
b.append(5)
b[1].append(4)
print(a)
print(b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[1, [2, 3, 4]]
[100, [2, 3, 4], 5]
```
<!-- /output -->

`copy()` 是淺複製：`b[0] = 100` 和 `b.append(5)` 改的是新的外層，`a` 看不到；`b[1]` 和 `a[1]` 是同一個內層 list，`append(4)` 兩邊都看得到。見 [1.6](../01-variables-and-objects.md#16-淺複製與深複製)。

</details>

**題 3**（A 和 B 哪個會報錯）

A

<!-- verify: error TypeError -->

```python
s = "hello"
s[0] = "H"
print(s)
```

B

```python
s = "hello"
s = "H" + s[1:]
print(s)
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：字串不可變，不能改某一個字元。B 是做出新字串再讓 `s` 換貼。見 [1.2](../01-variables-and-objects.md#12-可變與不可變)。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    s[0] = "H"
    ~^^^
TypeError: 'str' object does not support item assignment
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Hello
```
<!-- /output -->

</details>

**題 4**（猜輸出）

```python
rows = [[]] * 3
rows[0].append("x")
print(rows)

d = dict.fromkeys(["a", "b"], [])
d["a"].append(1)
print(d)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
[['x'], ['x'], ['x']]
{'a': [1], 'b': [1]}
```
<!-- /output -->

和 `[[0] * 3] * 3` 同一個陷阱：`[[]] * 3` 的三格是同一個空 list，`dict.fromkeys(keys, [])` 讓每個 key 都指向同一個 list。要各自獨立，寫 `[[] for _ in range(3)]`、`{k: [] for k in keys}`。見 [1.7](../01-variables-and-objects.md#17-0--3--3)。

</details>

**題 5**（猜輸出）

```python
a = [1, 2]
b = a[:]
print(a == b, a is b)
b.append(3)
print(a == b)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
True False
False
```
<!-- /output -->

`a[:]` 做出一個新的 list：值一樣，但不是同一個物件。之後 `b.append(3)` 只改到 `b`，兩邊的值就不一樣了。見 [1.3](../01-variables-and-objects.md#13--與-is)。

</details>

**題 6**（猜輸出）

```python
def f(n, lst):
    n += 1
    lst += [n]

x = 0
nums = []
f(x, nums)
f(x, nums)
print(x, nums)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
0 [1, 1]
```
<!-- /output -->

`n += 1` 只讓函式裡的 `n` 換貼，外面的 `x` 一直是 0，所以兩次呼叫的 `n` 都是 1。`lst += [n]` 是 list 的原地修改，外面的 `nums` 看得到。見 [1.4](../01-variables-and-objects.md#14-a--b-vs-a--a--b)、[1.5](../01-variables-and-objects.md#15-函式參數也是貼名字)。

</details>

**題 7**（猜輸出）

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

字串的方法都回傳新字串，前兩行的結果沒有人接，`s` 還是 `"hi"`。見 [1.2](../01-variables-and-objects.md#12-可變與不可變)。

</details>

## 口答

每題先自己講一次，控制在 20 秒內，再展開對照。

**口答 1**：Python 的變數是什麼？`b = a` 的時候發生了什麼事？

<details>
<summary>參考說法</summary>

Python 的變數是貼在物件上的名字，賦值只是把名字指向某個物件，不會複製。所以兩個名字指向同一個 list 時，從其中一個 append，另一個也看得到。但如果是把其中一個名字重新賦值到新的 list，另一個就不受影響。

</details>

**口答 2**：可變和不可變型別差在哪？各舉幾個例子。

<details>
<summary>參考說法</summary>

可變型別像 list、dict、set 可以原地修改，不可變型別像 int、str、tuple 建立後就不能改，任何修改都會產生新物件。差別在共用的時候，改可變物件會影響所有指向它的名字。例如 x 等於五、y 等於 x，x 加等於一之後，y 還是五。

</details>

**口答 3**：Python 傳參數是傳值還是傳參照？

<details>
<summary>參考說法</summary>

Python 傳的是物件的參照，參數名字指向呼叫端的同一個物件。所以在函式裡 append，呼叫端看得到；但把參數重新賦值成新的 list，呼叫端看不到。如果要改外面的整數，只能 return 新的值再接回來。

</details>

**口答 4**：淺複製和深複製差在哪？什麼時候用深複製？

<details>
<summary>參考說法</summary>

淺複製只做出新的外層，裡面的元素還是同一批物件，像 copy 方法、切片、list 建構子都是。所以巢狀 list 淺複製之後，改內層兩邊都會變。深複製是 copy 模組的 deepcopy，連內層也複製一份，兩邊完全獨立，但比較慢，所以只在巢狀的可變結構、兩邊要各改各的時候才用。

</details>

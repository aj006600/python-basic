# 第 5 章 流程控制

> Python 的 `for` 是直接拿出每個元素，不是數索引。`range` 含頭不含尾；要索引用 `enumerate`、要兩個一起走用 `zip`；`break` / `continue` 只管最內層的迴圈。

## 5.1 `range` 的邊界 ★

`range(start, stop, step)` 和切片一樣**含頭不含尾**；倒著數要給負的 `step`，而且一樣不含 `stop`：

```python
print(list(range(5)))
print(list(range(1, 10, 3)))
print(list(range(5, 0, -1)))
print(list(range(5, 0)))
```

<!-- output -->
```text
[0, 1, 2, 3, 4]
[1, 4, 7]
[5, 4, 3, 2, 1]
[]
```
<!-- /output -->

`range(5, 0, -1)` 不含 0，要倒數到 0 得寫 `range(5, -1, -1)`。`range(5, 0)` 沒給負的 `step`，從 5 往上走不到 0，所以是空的，不會報錯。

## 5.2 `break` / `continue`

`break` 跳出整個迴圈；`continue` 跳過這一圈剩下的部分，直接進下一圈：

```python
for n in range(6):
    if n == 4:
        break
    if n % 2 == 0:
        continue
    print(n)
```

<!-- output -->
```text
1
3
```
<!-- /output -->

`n` 是偶數時 `continue`，不印；走到 4 時 `break`，後面的 5 就不跑了。

兩個都**只影響最內層的迴圈**：

```python
for i in range(2):
    for j in range(3):
        if j == 1:
            break
        print(i, j)
```

<!-- output -->
```text
0 0
1 0
```
<!-- /output -->

`break` 只跳出 `j` 的迴圈，外層的 `i` 照樣跑下一圈。

## 5.3 `enumerate` / `zip` ★

要索引就用 `enumerate`，不用寫 `range(len(nums))`；兩個 list 要一起走就用 `zip`。**`zip` 以最短的為準**，多出來的直接丟掉，不會報錯：

```python
names = ["amy", "bob", "cat"]
scores = [90, 80]

for i, name in enumerate(names):
    print(i, name)

for name, score in zip(names, scores):
    print(name, score)
```

<!-- output -->
```text
0 amy
1 bob
2 cat
amy 90
bob 80
```
<!-- /output -->

`"cat"` 沒有對應的分數，`zip` 就直接停了。

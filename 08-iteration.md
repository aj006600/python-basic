# 第 8 章 迭代

> iterator 會記住走到哪，**只能走一次**；generator 用 `yield` 一次產生一個值，要用的時候才算，所以省記憶體。

## 8.1 iterable 與 iterator ★

- **iterable**：能用 `for` 走的東西，例如 list、str、dict、檔案。
- **iterator**：會記住走到哪裡的東西，用 `next()` 一次拿一個，**走完就空了**。

`iter(x)` 把 iterable 變成 iterator：

```python
nums = [1, 2, 3]
it = iter(nums)
print(next(it))
print(next(it))
print(list(it))
print(list(it))
```

<!-- output -->
```text
1
2
[3]
[]
```
<!-- /output -->

`list(it)` 只拿到剩下的 `[3]`，第二次就是空的。list 本身可以一直重新走，因為每次 `for` 都會重新 `iter()` 一個新的 iterator。

`for` 迴圈背後就是這樣運作：先 `iter()`，再一直 `next()`；走完時 `next()` 會丟出 `StopIteration`，`for` 接到就結束。

## 8.2 generator 與 `yield`

函式裡有 `yield`，呼叫它就不會馬上執行，而是回傳一個 **generator**（一種 iterator）。每次要下一個值，才執行到下一個 `yield` 並暫停在那裡：

```python
def count_up(n):
    for i in range(n):
        print("yield", i)
        yield i

g = count_up(2)
print("start")
for x in g:
    print("got", x)
```

<!-- output -->
```text
start
yield 0
got 0
yield 1
got 1
```
<!-- /output -->

`count_up(2)` 這行什麼都沒印，要等 `for` 來拿值才開始跑。`return` 是結束函式，`yield` 是交出一個值後暫停，下次從暫停的地方繼續。

好處是一次只產生一個值，不用把全部資料放進記憶體，適合大檔案、大量資料。generator 也是 iterator，一樣只能走一次。

## 8.3 generator expression vs list comprehension

中括號 `[n * n for n in nums]` 是 list comprehension，**一次建出整個 list**；小括號 `(n * n for n in nums)` 是 generator expression，**要用的時候才算**：

```python
squares = (n * n for n in range(4))
print(sum(squares))
print(sum(squares))
```

<!-- output -->
```text
14
0
```
<!-- /output -->

第二次是 0，因為 generator 已經走完了。

| | list comprehension | generator expression |
|---|---|---|
| 記憶體 | 一次全部放進去 | 一次一個 |
| 能走幾次 | 很多次 | 一次 |
| 能索引、`len()` | ✓ | ✗ |
| 適合 | 資料不大、要重複用 | 資料很大、只走一次（加總、找最大） |

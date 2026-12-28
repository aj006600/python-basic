# 第 7 章 例外處理

> 讀錯誤先看最後一行（什麼錯）和最後一個 `File`（哪一行）；`try` 只接預期會發生的例外；`finally` 和 `with` 保證一定會清理。

## 7.1 讀 traceback

traceback 由下往上讀：**最後一行**是錯誤類型和訊息，**最後一個 `File`** 是出錯的那一行。但出錯的那一行不一定是寫錯的那一行，要往回追那個值是從哪裡來的：

<!-- verify: error ZeroDivisionError -->

```python
def average(nums):
    return sum(nums) / len(nums)

scores = []
print(average(scores))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print(average(scores))
          ~~~~~~~^^^^^^^^
  File "main.py", line 2, in average
    return sum(nums) / len(nums)
           ~~~~~~~~~~^~~~~~~~~~~
ZeroDivisionError: division by zero
```
<!-- /output -->

錯在第 2 行的除法，但真正的原因是第 4 行傳進來的是空 list。

常見的錯誤類型：

| 錯誤 | 什麼時候發生 |
|---|---|
| `TypeError` | 型別不對，例如字串加數字、對 `None` 取索引 |
| `ValueError` | 型別對但值不合法，例如 `int("3.5")` |
| `KeyError` | dict 沒有這個 key |
| `IndexError` | 索引超出範圍 |
| `AttributeError` | 物件沒有這個屬性或方法，例如 `None.append` |
| `NameError` | 名字沒定義，常是拼錯或忘了 import |

## 7.2 `try` / `except` / `else` / `finally`

`try` 裡出錯就跳到對應的 `except`；沒出錯就執行 `else`；`finally` **一定會執行**，就算前面已經 `return`：

```python
def parse(s):
    try:
        n = int(s)
    except ValueError:
        print("bad:", s)
        return None
    else:
        print("ok:", n)
        return n
    finally:
        print("done")

parse("3")
parse("x")
```

<!-- output -->
```text
ok: 3
done
bad: x
done
```
<!-- /output -->

## 7.3 只接預期會發生的例外

`except` 要寫出具體的錯誤類型。空的 `except:` 會把所有錯都吞掉，bug 就被藏起來了：

```python
def get_price(item):
    try:
        return item["price"] * 1.1
    except:
        return 0

print(get_price({"price": "100"}))
```

<!-- output -->
```text
0
```
<!-- /output -->

原本只想處理「沒有 `price`」，但 `"100"` 是字串，乘法其實報了 `TypeError`，也被吞掉變成 0。改成 `except KeyError:`，型別錯誤就會照樣報出來。要接多種，寫 `except (KeyError, ValueError):`。

## 7.4 `raise`

用 `raise` 自己丟出例外，呼叫的人用 `except ... as e` 接住，`e` 就是那個例外，印出來是錯誤訊息：

```python
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("insufficient balance")
    return balance - amount

try:
    withdraw(100, 200)
except ValueError as e:
    print("error:", e)
```

<!-- output -->
```text
error: insufficient balance
```
<!-- /output -->

在 `except` 裡只寫 `raise`，會把原本的例外再往外丟，常用在「記錄下來，但不處理」。要自訂錯誤類型，繼承 `Exception` 就好：`class PaymentError(Exception): pass`。

## 7.5 `with`

`finally` 最常用來釋放資源，例如關檔案、關連線。更常見的寫法是 `with`：區塊結束時自動清理，**就算中間出錯也會**，等於幫你寫好 `try` / `finally`：

```python
with open("note.txt", "w") as f:
    f.write("hi")
print(f.closed)

f = open("note.txt")
try:
    print(f.read())
finally:
    f.close()
```

<!-- output -->
```text
True
hi
```
<!-- /output -->

上半段的 `with` 和下半段的 `try` / `finally` 做的是同一件事。原理是進入 `with` 時呼叫物件的 `__enter__`，離開時呼叫 `__exit__`。

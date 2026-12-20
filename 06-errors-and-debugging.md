# 第 6 章 讀錯誤訊息與 Debug【必考】

> **一句話重點**：traceback **由下往上讀**：最後一行說「什麼錯」，最後一個 `File` 和 `^^^` 說「錯在哪一行的哪個運算」，再往上才是「怎麼一路呼叫到這裡」。但**報錯的那一行不一定是寫錯的那一行**，要往回追那個值是從哪裡來的。面試的 Debug 題就是：給你程式和錯誤訊息，問「哪裡錯、為什麼、怎麼改」，照一套固定的讀法和答題四步驟回答。

---

## 6.1 讀 traceback 與答題四步驟【必考】

<details>
<summary>觀念說明</summary>

traceback 是 Python 出錯時印出的「事故報告」。它的排列是**最早的呼叫在最上面、出事的地方在最下面**（標題的 most recent call last 就是這個意思），所以要**由下往上讀**。題 1 的 traceback 照這個順序讀：

```text
Traceback (most recent call last):          ③ 最後才看：誰呼叫誰（由上往下 = 由外往內）
  File "main.py", line 8, in <module>          主程式第 8 行呼叫 load(...)
    print(load(["amy,30", "bob"]))
          ~~~~^^^^^^^^^^^^^^^^^^^
  File "main.py", line 6, in load              load 的第 6 行（list comprehension 裡）呼叫 parse(x)
    return [parse(x) for x in lines]
            ~~~~~^^^
  File "main.py", line 2, in parse          ② 再看：最後一個 File 就是出事的那一行
    name, age = line.split(",")
    ^^^^^^^^^                                  ^^^ 指出是哪個運算出事：解包成 name, age
ValueError: not enough values to unpack (expected 2, got 1)
                                            ① 先看：錯誤類型 ValueError，解包時只拿到 1 個值
```

| 步驟 | 看哪裡 | 讀到什麼 |
|---|---|---|
| ① | **最後一行**：`錯誤類型: 訊息` | 什麼錯 |
| ② | **最後一個 `File`**：檔名、行號、函式名，加上那行程式和 `^^^` | 錯在哪一行的哪個運算 |
| ③ | **往上的每一段**：呼叫過程，每段一層函式 | 怎麼一路呼叫到這裡；最上面的 `File` 是最外層的起點，不是錯的地方 |

`^^^` 和 `~~~` 是 Python 3.11 開始才有的標記：`^` 指出**真正失敗的那個運算**，`~` 是它周圍的運算式。舊版本只會給行號。

面試的 Debug 題照四步驟回答，每一步一兩句：**這是什麼錯 → 發生在哪一行 → 真正的原因在哪一行 → 怎麼改**（表格見[小抄第 5 節](cheatsheet.md#5-debug-答題四步驟)）。第 3 步是拉開分數的地方：只說「第 3 行錯了」不夠，要說出**為什麼這個值會是這樣**。

</details>

**題 1**（Debug）讀取名單

<!-- verify: error ValueError -->

```python
def parse(line):
    name, age = line.split(",")
    return name, int(age)

def load(lines):
    return [parse(x) for x in lines]

print(load(["amy,30", "bob"]))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    print(load(["amy,30", "bob"]))
          ~~~~^^^^^^^^^^^^^^^^^^^
  File "main.py", line 6, in load
    return [parse(x) for x in lines]
            ~~~~~^^^
  File "main.py", line 2, in parse
    name, age = line.split(",")
    ^^^^^^^^^
ValueError: not enough values to unpack (expected 2, got 1)
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`ValueError`，解包時只拿到 1 個值。
2. **哪一行**：最後一個 `File`，`parse` 的第 2 行 `name, age = line.split(",")`。最上面的 `File` 是**最外層**的呼叫（主程式第 8 行），它只是起點，`print` 沒有問題。
3. **真正原因**：**資料**。`"bob"` 沒有逗號，`split(",")` 只切出一段。
4. **怎麼改**：先確認資料格式。壞掉的那一筆要跳過並記錄，或在 `parse` 裡檢查後主動 `raise` 一個說清楚是哪一行的錯誤（6.5）。

</details>

**口答**：看到一段 traceback，你會怎麼讀？Debug 題你會怎麼回答？

<details>
<summary>20 秒口答與追問</summary>

讀 traceback 要由下往上。最後一行是錯誤類型和訊息，最後一個 File 是出事的行號，最上面只是最外層的起點。Debug 題我照四個步驟回答：先說這是什麼錯，再說發生在哪一行，接著往回追真正的原因在哪一行，最後給一到兩種改法。第三步最重要，要說出值為什麼會是這樣。

- 追問：如果最後一個 `File` 是套件內部的檔案呢？→ 通常不是套件的 bug。往上找**最後一個屬於自己程式碼**的那一層，看自己傳了什麼參數進去。

</details>

---

## 6.2 報錯的那一行不一定是寫錯的那一行【必考】

<details>
<summary>觀念說明</summary>

報錯的那一行只是第一個「用到」錯誤值的地方。看到錯誤先問：**這個值是從哪裡來的？** 往回追哪一行賦值給它、哪個函式回傳它（題 2）。

常見的「報錯行 ≠ 寫錯行」：

| 報錯的樣子 | 真正原因通常在 |
|---|---|
| `'NoneType' object is not subscriptable`、`'NoneType' object has no attribute ...` | 前面某個**回傳 `None`** 的東西：`sort()`、`append()` 這類原地修改方法、**忘了 `return`** 的函式、`dict.get()` 找不到（題 2、25、26、27、33） |
| 函式裡的 `KeyError`、`IndexError`、`TypeError`、`ValueError` | **呼叫端傳進來的資料**不對（題 1） |
| `'int' object is not callable`、`'list' object is not callable` | 更前面把 `sum`、`list` 這類內建函式的名字**拿去當變數**（題 31） |
| `UnboundLocalError` | 函式裡對同名變數賦值，常常在**後面**某一行（題 28 是同一行的等號左邊） |
| `SyntaxError` | 常常是**上一行**沒關的括號、少的逗號（題 24） |
| `RecursionError` | 終止條件（base case）寫錯或漏了（題 32） |

</details>

**題 2**（Debug）排序後取第一個

<!-- verify: error TypeError -->

```python
nums = [3, 1, 2]
x = nums.sort()
print(x[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(x[0])
          ~^^^
TypeError: 'NoneType' object is not subscriptable
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，對 `None` 取索引。
2. **哪一行**：第 3 行 `x[0]`。
3. **真正原因**：第 2 行。`list.sort()` 是**原地排序、回傳 `None`**（第 2 章），所以 `x` 是 `None`。第 3 行只是第一個「用到」這個 `None` 的地方。
4. **怎麼改**：要新的排序結果就用 `sorted()`；要原地排就分成兩行。

改法一：`sorted()` 回傳新的 list

```python
nums = [3, 1, 2]
x = sorted(nums)
print(x[0])
```

<!-- output -->
```text
1
```
<!-- /output -->

改法二：原地排序，之後直接用 `nums`

```python
nums = [3, 1, 2]
nums.sort()
print(nums[0])
```

<!-- output -->
```text
1
```
<!-- /output -->

</details>

**口答**：報錯的那一行就是寫錯的那一行嗎？

<details>
<summary>20 秒口答與追問</summary>

報錯的那一行只是第一個用到錯誤值的地方，不一定是寫錯的地方。例如 x 等於 nums 點 sort，下一行取 x 的第零個就報 TypeError，但錯在上一行，因為 sort 回傳 None。所以看到 None 的錯誤，我會先往回追值從哪來。

- 追問：怎麼找到真正的原因？→ 往回追那個值從哪裡來：哪一行賦值給它、哪個函式回傳它。必要時在中間 `print` 出來，或用 `breakpoint()` 進 debugger 一步一步看。

</details>

---

## 6.3 try / except / else / finally 的執行順序【必考】

<details>
<summary>觀念說明</summary>

| 區塊 | 什麼時候執行 |
|---|---|
| `try` | 先執行，可能出錯的程式放這裡 |
| `except 錯誤類型` | `try` 裡發生**符合的**錯誤時，跳過 `try` 剩下的部分，執行這裡 |
| `else` | `try` **沒有**發生錯誤時 |
| `finally` | **一定**執行：有沒有錯、有沒有被接住、有沒有 `return` 都一樣 |

`finally` 最常用來**釋放資源**（關檔案、關連線、釋放 lock）。檔案和連線這種情況更常用 `with`，它會自動做同樣的事（第 7 章）。

猜輸出題中途報錯時，答案要包含「報錯前印了什麼」和「是什麼錯」。

</details>

**題 3**（猜輸出）錯誤發生後，try 剩下的部分

```python
try:
    print("a")
    int("x")
    print("b")
except ValueError:
    print("c")
print("d")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
a
c
d
```
<!-- /output -->

`int("x")` 出錯後，`try` 剩下的 `print("b")` 被跳過，直接到 `except`；處理完繼續往下執行。

</details>

**題 4**（猜輸出）四個區塊都用上

```python
def parse(text):
    try:
        n = int(text)
    except ValueError:
        print("not a number")
        return None
    else:
        print("ok")
        return n
    finally:
        print("done")

print(parse("12"))
print(parse("ab"))
```

<details>
<summary>答案</summary>

<!-- output -->
```text
ok
done
12
not a number
done
None
```
<!-- /output -->

`return` 之前，`finally` 會先跑完，所以 `done` 印在回傳值前面。

```text
parse("12")：try ✅ → else（印 ok，準備回傳 12）→ finally（印 done）→ 回傳 12
parse("ab")：try ❌ ValueError → except（印 not a number，準備回傳 None）→ finally（印 done）→ 回傳 None
```

</details>

**題 5**（猜輸出）沒被接住的錯誤，finally 還會跑嗎

<!-- verify: error ZeroDivisionError -->

```python
try:
    print(1 / 0)
finally:
    print("cleanup")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
cleanup
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(1 / 0)
          ~~^~~
ZeroDivisionError: division by zero
```
<!-- /output -->

沒有 `except`，錯誤沒被接住，但 `finally` 還是會先執行，然後錯誤繼續往外丟，程式停止並印出 traceback。

</details>

**題 6**（猜輸出）finally 裡也有 return

```python
def f():
    try:
        return 1
    finally:
        return 2

print(f())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
2
```
<!-- /output -->

`finally` 裡的 `return` 會**蓋掉** `try` 裡準備好的回傳值（如果 `try` 裡是丟出錯誤，連錯誤都會被吞掉）。所以不要在 `finally` 裡寫 `return`。

</details>

**題 7**（猜輸出）else 裡的錯誤

<!-- verify: error ZeroDivisionError -->

```python
try:
    x = 1
except ZeroDivisionError:
    print("caught")
else:
    print(10 / 0)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print(10 / 0)
          ~~~^~~
ZeroDivisionError: division by zero
```
<!-- /output -->

`except` 只保護 **`try` 區塊**裡的程式。`else` 裡的錯誤不會被同一組 `except` 接住，所以 `caught` 不會印，程式直接報錯。這也是 `else` 的用途：讓 `try` 只包住真正可能出錯的那一行。

</details>

**題 8**（猜輸出）迴圈裡的 continue 和 finally

```python
for s in ["1", "x"]:
    try:
        n = int(s)
    except ValueError:
        print("skip", s)
        continue
    finally:
        print("checked", s)
    print("got", n)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
checked 1
got 1
skip x
checked x
```
<!-- /output -->

`"1"`：`try` 成功 → `finally` → 繼續往下印 `got 1`。
`"x"`：`except` 印 `skip x` → 遇到 `continue`，但**離開 `try` 之前 `finally` 一定要跑**，所以先印 `checked x` 才進入下一圈；`got` 那行被跳過。

</details>

**口答**：try、except、else、finally 的執行順序是什麼？

<details>
<summary>20 秒口答與追問</summary>

try 先執行，發生符合的錯誤就跳到 except，沒有錯誤就執行 else，finally 則一定會執行。所以 try 裡就算已經 return，離開函式前還是會先跑 finally。finally 通常用來關檔案或連線，不過這種情況更常直接用 with。

</details>

---

## 6.4 except 的比對順序與 bare except【常考】

<details>
<summary>觀念說明</summary>

多個 `except` 時，Python **由上往下找第一個符合的**，後面的就不看了。子類別也算符合，所以**具體的錯誤要寫在前面**，`Exception` 這種大範圍的放最後（題 9）。一次接多種錯誤，用 **tuple**：`except (KeyError, IndexError) as e:`（寫成 `or` 是錯的，見題 13）；或用它們共同的父類別接（題 11）。

**不要寫 bare except**（`except:` 什麼都不寫）或 `except Exception: pass`：它會把**所有**錯誤都吞掉，包括你自己的 bug，程式安靜地回傳錯的結果（題 14）。只接你**預期會發生**的錯誤。

另外 bare except 也會接住 `KeyboardInterrupt`（按 Ctrl+C）和 `SystemExit`，讓程式連停都停不下來。`except Exception` 不會接這兩個（它們直接繼承 `BaseException`），但一樣會吞掉 bug，所以也要少用。

```text
BaseException
 ├── KeyboardInterrupt        ← bare except 也會接到這些
 ├── SystemExit
 └── Exception                ← except Exception 只到這裡
      ├── ValueError
      ├── TypeError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── ArithmeticError
      │    └── ZeroDivisionError
      ├── NameError
      │    └── UnboundLocalError
      ├── AttributeError
      ├── OSError
      │    └── FileNotFoundError
      ├── ImportError
      │    └── ModuleNotFoundError
      └── RuntimeError
           └── RecursionError
```

</details>

**題 9**（猜輸出）except 的順序

```python
try:
    int("x")
except Exception:
    print("Exception")
except ValueError:
    print("ValueError")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
Exception
```
<!-- /output -->

由上往下找第一個符合的。`ValueError` 是 `Exception` 的子類別，被第一個 `except` 接走了，第二個永遠不會執行。

</details>

**題 10**（猜輸出）錯誤被接住後，訊息長什麼樣

```python
d = {"a": 1}
try:
    d["b"]
except KeyError as e:
    print("missing:", e)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
missing: 'b'
```
<!-- /output -->

`KeyError` 印出來的是 key 的 `repr`，所以字串 key 會帶引號 `'b'`。其他錯誤（例如 `ValueError`）印出來的就是訊息本身，不會加引號。

</details>

**題 11**（猜輸出）用父類別接

```python
try:
    [1, 2][5]
except LookupError as e:
    print(type(e).__name__)
```

<details>
<summary>答案</summary>

<!-- output -->
```text
IndexError
```
<!-- /output -->

`IndexError` 和 `KeyError` 都是 `LookupError` 的子類別，用父類別可以一起接。`type(e).__name__` 是**實際的**錯誤類型，不是 `except` 寫的那個。

</details>

**題 12**（A 和 B 哪個會報錯）用哪一種錯誤接

A

```python
try:
    [1][5]
except LookupError:
    print("caught")
```

B

<!-- verify: error IndexError -->

```python
try:
    [1][5]
except KeyError:
    print("caught")
```

<details>
<summary>答案</summary>

**B 報錯，`IndexError`**：`[1][5]` 丟出的是 `IndexError`，`except KeyError` 不符合，錯誤沒被接住。A 的 `LookupError` 是 `IndexError` 的父類別，接得住。

A 的輸出：

<!-- output -->
```text
caught
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    [1][5]
    ~~~^^^
IndexError: list index out of range
```
<!-- /output -->

</details>

**題 13**（猜輸出）`except ... or ...` 的陷阱

<!-- verify: error TypeError -->

```python
try:
    "a" + 1
except ValueError or TypeError:
    print("caught")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    "a" + 1
    ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

`ValueError or TypeError` 會先被計算：`or` 回傳第一個真值，也就是 `ValueError`（第 4 章）。所以這行等於 `except ValueError:`，`TypeError` 沒被接住。要接多種錯誤，寫成 tuple：`except (ValueError, TypeError):`。

</details>

**題 14**（A 和 B 哪個會報錯）bare except 吞掉打錯字

A

```python
def get_name(user):
    try:
        return user["name"].uper()
    except:
        return "unknown"

print(get_name({"name": "amy"}))
```

B

<!-- verify: error AttributeError -->

```python
def get_name(user):
    try:
        return user["name"].uper()
    except KeyError:
        return "unknown"

print(get_name({"name": "amy"}))
```

<details>
<summary>答案</summary>

**B 報錯，`AttributeError`**：`.uper()` 打錯字了。本來只想處理「沒有 `name` 這個 key」，A 的 bare except 卻連這個 `AttributeError` 也吞掉，程式沒壞，但**結果是錯的，而且找不到原因**。B 只接預期的 `KeyError`，打錯字直接報錯，一眼就看到。

A 的輸出：

<!-- output -->
```text
unknown
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    print(get_name({"name": "amy"}))
          ~~~~~~~~^^^^^^^^^^^^^^^^^
  File "main.py", line 3, in get_name
    return user["name"].uper()
           ^^^^^^^^^^^^^^^^^
AttributeError: 'str' object has no attribute 'uper'. Did you mean: 'upper'?
```
<!-- /output -->

</details>

**口答**：有好幾個 except 時怎麼比對？為什麼不要寫什麼都接的 except？

<details>
<summary>20 秒口答與追問</summary>

except 是由上往下找第一個符合的，子類別也算，所以具體的錯誤要寫前面，Exception 放最後。我也不會寫什麼都不加的 except，因為它連打錯字這種 bug 都會吞掉，連 Ctrl C 都接住。只接自己預期會發生的錯誤。

- 追問：那什麼時候可以接比較大範圍的錯誤？→ 程式的最外層，例如 API server 處理每個 request 的地方：記錄完整的錯誤（`logging.exception`）後回傳 500，或記錄後用 `raise` 再丟出去，不要默默吞掉。

</details>

---

## 6.5 raise 與 raise from【常考】

<details>
<summary>觀念說明</summary>

參數不合法時，與其讓程式帶著錯的值繼續跑、在很遠的地方才出事，不如**一開始就主動 `raise`**，訊息寫清楚：

<!-- verify: error ValueError -->

```python
def set_age(age):
    if age < 0:
        raise ValueError(f"age must be >= 0, got {age}")
    return age

set_age(-1)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    set_age(-1)
    ~~~~~~~^^^^
  File "main.py", line 3, in set_age
    raise ValueError(f"age must be >= 0, got {age}")
ValueError: age must be >= 0, got -1
```
<!-- /output -->

呼叫端可以用 `except ValueError as e` 接住，`e` 印出來就是那段訊息：

```python
def set_age(age):
    if age < 0:
        raise ValueError(f"age must be >= 0, got {age}")
    return age

try:
    set_age(-1)
except ValueError as e:
    print("error:", e)
```

<!-- output -->
```text
error: age must be >= 0, got -1
```
<!-- /output -->

沒被接住的錯誤會一層一層往外傳，直到遇到符合的 `except`（題 15）。

在 `except` 裡只寫 `raise`（不加東西）是**把同一個錯誤再丟出去**，常用在「記一下 log，但不打算處理」：

<!-- verify: error ZeroDivisionError -->

```python
try:
    1 / 0
except ZeroDivisionError:
    print("log: division failed")
    raise
```

<!-- output -->
```text
log: division failed
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    1 / 0
    ~~^~~
ZeroDivisionError: division by zero
```
<!-- /output -->

把低層的錯誤轉成更有意義的錯誤時，用 `raise 新錯誤 from 原錯誤`，traceback 會把兩個都印出來，不會弄丟真正的原因。這裡順便示範自訂錯誤類型：繼承 `Exception` 就好。

<!-- verify: error ConfigError -->

```python
class ConfigError(Exception):
    pass

def parse_port(text):
    try:
        return int(text)
    except ValueError as e:
        raise ConfigError(f"port must be a number, got {text!r}") from e

parse_port("80a")
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in parse_port
    return int(text)
ValueError: invalid literal for int() with base 10: '80a'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "main.py", line 10, in <module>
    parse_port("80a")
    ~~~~~~~~~~^^^^^^^
  File "main.py", line 8, in parse_port
    raise ConfigError(f"port must be a number, got {text!r}") from e
ConfigError: port must be a number, got '80a'
```
<!-- /output -->

中間那句 *The above exception was the direct cause of the following exception* 就是 `from` 造成的：上面是原因（`int()` 的 `ValueError`），下面是你丟出的新錯誤。呼叫端只要 `except ConfigError` 就能處理所有設定錯誤，不用知道底層是哪個函式失敗。

</details>

**題 15**（猜輸出）錯誤從函式裡往外傳

```python
def inner():
    raise KeyError("x")

def outer():
    print("outer start")
    inner()
    print("outer end")

try:
    outer()
except KeyError:
    print("caught")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
outer start
caught
```
<!-- /output -->

`inner` 丟出錯誤後，`outer` 沒有接，錯誤繼續往外傳到最外層的 `try`。`outer end` 不會印出。

</details>

**口答**：什麼時候要自己 raise？raise from 是做什麼的？

<details>
<summary>20 秒口答與追問</summary>

參數不合法、程式不該繼續的時候，我會主動 raise 並寫清楚收到的值，讓錯誤在源頭就被發現，不會帶著錯的值跑到很遠才出事。raise from 是把低層的錯誤轉成比較有意義的錯誤，同時保留原本的錯誤當作原因，traceback 會兩個都印，原因不會弄丟。

- 追問：要 raise 哪一種錯誤？→ 選最貼近的內建錯誤：值不對用 `ValueError`、型別不對用 `TypeError`；需要讓呼叫端分辨時，可以自訂 `class ConfigError(Exception)`。
- 追問：不加 `from` 會怎樣？→ 在 `except` 裡丟新錯誤，Python 也會印出兩個錯誤，但中間那句會變成 *During handling of the above exception, another exception occurred*，看起來像是處理錯誤時又出錯了；`from` 明確表達「這是原因」。

</details>

---

## 6.6 常見錯誤類型【必考】

<details>
<summary>觀念說明</summary>

每種錯誤的典型訊息和第一個要懷疑的地方，整理在[小抄第 6 節](cheatsheet.md#6-常見錯誤對照表)。大部分在本章的題目或別章都有完整的例子：

| 錯誤類型 | 在哪裡練 |
|---|---|
| `SyntaxError` | 題 16（括號沒關）、題 24（少逗號）；少冒號見下面 |
| `IndentationError` | 下面 |
| `NameError` | 題 23（變數在函式裡定義、在外面用）；`del` 之後再用（第 1 章） |
| `TypeError` | 字串加數字：題 17、20；`None` 取索引：題 2、25；不能呼叫：題 31；少傳參數：題 22；unhashable：題 30；不同型別比大小：題 33、34 |
| `ValueError` | `int()` 轉不了：題 21；解包的個數不合：題 1（第 2 章） |
| `IndexError` | 題 19；切片不會報錯（第 2 章） |
| `KeyError` | 題 10、18；`get`、`in`（第 3 章） |
| `AttributeError` | `None` 沒有這個方法：題 26、27。另一個常見成因是用了別的語言的方法名，例如 list 沒有 `push`（那是 JavaScript），要用 `append` |
| `ZeroDivisionError` | 題 5、7。最常見的是空資料算平均，先檢查：`avg = sum(scores) / len(scores) if scores else 0` |
| `UnboundLocalError` | 題 28（第 5 章） |
| `RecursionError` | 題 32 |
| `ModuleNotFoundError`、`FileNotFoundError` | 下面 |
| `RuntimeError`（dictionary changed size） | 題 29 |

**SyntaxError（少冒號）**

<!-- verify: error SyntaxError -->

```python
print("start")
if True
    print("end")
```

<!-- output -->
```text
  File "main.py", line 2
    if True
           ^
SyntaxError: expected ':'
```
<!-- /output -->

- **白話**：這段不是合法的 Python，**整個檔案一行都不會執行**（題 16）。
- **常見成因**：少了冒號；括號、引號沒關；dict 或 list 少了逗號；`if` 裡用 `=` 而不是 `==`。
- **改法**：看 `^` 指的位置**和它的上一行**；新版 Python 的訊息常直接告訴你答案（例如 `Maybe you meant '=='`、`Perhaps you forgot a comma?`）。

**IndentationError：縮排錯誤**

<!-- verify: error IndentationError -->

```python
def greet():
print("hi")
```

<!-- output -->
```text
  File "main.py", line 2
    print("hi")
    ^^^^^
IndentationError: expected an indented block after function definition on line 1
```
<!-- /output -->

- **白話**：縮排不對。`def`、`if`、`for` 後面的區塊一定要縮排。`IndentationError` 是 `SyntaxError` 的子類別，所以它也是「整個檔案都不會執行」。
- **常見成因**：冒號後面的區塊忘了縮排；同一個區塊縮排的空格數不一樣；混用 tab 和空白。
- **改法**：統一用 4 個空白；讓編輯器把 tab 轉成空白。

**ModuleNotFoundError：找不到模組**

<!-- verify: error ModuleNotFoundError -->

```python
import reqeusts
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    import reqeusts
ModuleNotFoundError: No module named 'reqeusts'
```
<!-- /output -->

- **白話**：`import` 的模組找不到。
- **常見成因**：套件名稱打錯；套件沒裝；**裝在別的環境**（虛擬環境沒啟用、`pip` 和 `python` 不是同一個）。
- **改法**：確認名稱；用 `python -m pip install 套件` 確保裝到正在用的那個 Python。

**FileNotFoundError：檔案不存在**

<!-- verify: error FileNotFoundError -->

```python
with open("data.txt") as f:
    print(f.read())
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    with open("data.txt") as f:
         ~~~~^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'data.txt'
```
<!-- /output -->

- **白話**：找不到這個檔案。
- **常見成因**：相對路徑是相對於**執行程式時所在的資料夾**（current working directory），不是程式檔所在的資料夾；檔名打錯。
- **改法**：用程式檔的位置組路徑：`Path(__file__).parent / "data.txt"`；或先 `path.exists()` 檢查、`try / except FileNotFoundError` 給預設值。

</details>

**題 16**（猜輸出）有 SyntaxError 的檔案

<!-- verify: error SyntaxError -->

```python
print("start")
print("end"
```

<details>
<summary>答案</summary>

<!-- output -->
```text
  File "main.py", line 2
    print("end"
         ^
SyntaxError: '(' was never closed
```
<!-- /output -->

**`start` 沒有印出來。** Python 要先把整個檔案編譯成 bytecode 才開始執行，`SyntaxError` 在編譯階段就發生了，所以一行都不會跑（注意沒有 `Traceback` 那行）。對比：`NameError`、`TypeError` 這些是**執行到那一行**才發生，前面的 `print` 會正常印出。括號沒關時，訊息會指回**開括號**的位置。

</details>

**口答**：常見的錯誤類型有哪些？你怎麼分？

<details>
<summary>20 秒口答與追問</summary>

常見的錯誤我會先分大類。TypeError 是型別不能做這個運算，像字串加數字；ValueError 是型別對但值不對，像 int 轉 3.5；KeyError 和 IndexError 是找不到 key 或索引超出範圍。認出類型，就知道先懷疑哪裡。

</details>

---

## 6.7 Debug 練習【必考】

<details>
<summary>觀念說明</summary>

每題給程式和真實的錯誤訊息。照四步驟回答：**什麼錯 → 哪一行 → 真正原因 → 怎麼改（至少兩種）**，講完再打開答案。

</details>

**題 17**（Debug）印出總額

<!-- verify: error TypeError -->

```python
prices = [100, 250]
total = sum(prices)
print("Total: " + total)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print("Total: " + total)
          ~~~~~~~~~~^~~~~~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，字串不能和整數相加。
2. **哪一行**：第 3 行，`"Total: " + total`。
3. **真正原因**：同一行。`total` 是 `int`，Python 不會自動轉成字串。
4. **怎麼改**：

改法一：f-string（最推薦，可讀性最好）

```python
prices = [100, 250]
total = sum(prices)
print(f"Total: {total}")
```

<!-- output -->
```text
Total: 350
```
<!-- /output -->

改法二：先用 `str()` 轉成字串

```python
prices = [100, 250]
total = sum(prices)
print("Total: " + str(total))
```

<!-- output -->
```text
Total: 350
```
<!-- /output -->

（`print("Total:", total)` 用逗號分開也可以，`print` 會自己轉成字串並加一個空白。）

</details>

**題 18**（Debug）計算每個字出現幾次

<!-- verify: error KeyError -->

```python
text = "a b a"
counts = {}
for w in text.split():
    counts[w] += 1
print(counts)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    counts[w] += 1
    ~~~~~~^^^
KeyError: 'a'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`KeyError: 'a'`，dict 裡沒有 `'a'` 這個 key。
2. **哪一行**：第 4 行，`counts[w] += 1`。
3. **真正原因**：`+=` 要先讀 `counts["a"]` 的舊值，但第一次遇到 `"a"` 時還沒有初始化。
4. **怎麼改**：

改法一：`get` 給預設值 0

```python
text = "a b a"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1
print(counts)
```

<!-- output -->
```text
{'a': 2, 'b': 1}
```
<!-- /output -->

改法二：`Counter`（計數專用，最簡潔；`defaultdict(int)` 也可以，第 3 章）

```python
from collections import Counter

text = "a b a"
counts = Counter(text.split())
print(dict(counts))
```

<!-- output -->
```text
{'a': 2, 'b': 1}
```
<!-- /output -->

</details>

**題 19**（Debug）相鄰兩個數相加

<!-- verify: error IndexError -->

```python
nums = [1, 2, 3]
for i in range(len(nums)):
    print(nums[i] + nums[i + 1])
```

<!-- output -->
```text
3
5
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(nums[i] + nums[i + 1])
                    ~~~~^^^^^^^
IndexError: list index out of range
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`IndexError`，索引超出範圍。注意前兩次有成功印出 3 和 5。
2. **哪一行**：第 3 行，`nums[i + 1]`。
3. **真正原因**：第 2 行的範圍。`i` 走到最後一個索引 2 時，`i + 1` 是 3，超出範圍（差一錯誤，off-by-one）。
4. **怎麼改**：

改法一：範圍少走一格

```python
nums = [1, 2, 3]
for i in range(len(nums) - 1):
    print(nums[i] + nums[i + 1])
```

<!-- output -->
```text
3
5
```
<!-- /output -->

改法二：用 `zip` 把相鄰的兩個配對，完全不用管索引

```python
nums = [1, 2, 3]
for a, b in zip(nums, nums[1:]):
    print(a + b)
```

<!-- output -->
```text
3
5
```
<!-- /output -->

Python 3.10 起還有更直接的 `itertools.pairwise(nums)`。原則：能用 `for x in nums`、`zip`、`enumerate` 就不要自己算索引。

</details>

**題 20**（Debug）加總從 CSV 讀進來的價格

<!-- verify: error TypeError -->

```python
prices = ["120", "80", "45"]
total = 0
for p in prices:
    total += p
print(total)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    total += p
TypeError: unsupported operand type(s) for +=: 'int' and 'str'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，`int` 和 `str` 不能用 `+=` 相加。訊息裡的 `'int' and 'str'` 說出是哪兩個型別撞在一起。
2. **哪一行**：第 4 行，`total += p`。
3. **真正原因**：從檔案讀進來的資料都是字串，`p` 是 `"120"` 不是 `120`。外部資料（檔案、API、使用者的 `input()`）讀進來通常是字串。
4. **怎麼改**：

改法一：相加前轉型

```python
prices = ["120", "80", "45"]
total = 0
for p in prices:
    total += int(p)
print(total)
```

<!-- output -->
```text
245
```
<!-- /output -->

改法二：一次轉型再用 `sum`

```python
prices = ["120", "80", "45"]
total = sum(int(p) for p in prices)
print(total)
```

<!-- output -->
```text
245
```
<!-- /output -->

</details>

**題 21**（Debug）價格裡有小數

<!-- verify: error ValueError -->

```python
prices = ["10", "3.5", "20"]
total = 0
for p in prices:
    total += int(p)
print(total)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    total += int(p)
             ~~~^^^
ValueError: invalid literal for int() with base 10: '3.5'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`ValueError`，`"3.5"` 不能用 `int()` 轉成整數。
2. **哪一行**：第 4 行，`int(p)`。
3. **真正原因**：資料裡有小數，`int()` 只接受整數格式的字串。
4. **怎麼改**：

改法一：改用 `float()`

```python
prices = ["10", "3.5", "20"]
total = 0
for p in prices:
    total += float(p)
print(total)
```

<!-- output -->
```text
33.5
```
<!-- /output -->

改法二：資料可能有壞值時，`try / except` 跳過並記錄

```python
prices = ["10", "3.5", "abc"]
total = 0
for p in prices:
    try:
        total += float(p)
    except ValueError:
        print("skip:", p)
print(total)
```

<!-- output -->
```text
skip: abc
13.5
```
<!-- /output -->

（金額要精確時用 `decimal.Decimal`，避免浮點誤差，見第 4 章。）

</details>

**題 22**（Debug）打招呼

<!-- verify: error TypeError -->

```python
def greet(name, greeting):
    return f"{greeting}, {name}!"

print(greet("Amy"))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(greet("Amy"))
          ~~~~~^^^^^^^
TypeError: greet() missing 1 required positional argument: 'greeting'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，`greet()` 少了一個必要參數 `greeting`。
2. **哪一行**：第 4 行，呼叫 `greet("Amy")`。
3. **真正原因**：函式定義兩個參數，呼叫只給一個。常見的情況是函式加了新參數但呼叫端沒改，或 class 的方法忘了寫 `self`。
4. **怎麼改**：

改法一：呼叫時補上參數

```python
def greet(name, greeting):
    return f"{greeting}, {name}!"

print(greet("Amy", "Hello"))
```

<!-- output -->
```text
Hello, Amy!
```
<!-- /output -->

改法二：給 `greeting` 預設值，讓它變成可選參數

```python
def greet(name, greeting="Hi"):
    return f"{greeting}, {name}!"

print(greet("Amy"))
```

<!-- output -->
```text
Hi, Amy!
```
<!-- /output -->

</details>

**題 23**（Debug）讀取資料後印出來

<!-- verify: error NameError -->

```python
def load():
    data = [1, 2, 3]
    return len(data)

n = load()
print(n, data)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print(n, data)
             ^^^^
NameError: name 'data' is not defined
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`NameError`，`data` 不存在。
2. **哪一行**：第 6 行，`print(n, data)`。
3. **真正原因**：`data` 是 `load()` 裡的區域變數，函式結束就消失了，外面看不到。`NameError` 其他常見的成因：打錯字（訊息會附上 `Did you mean: ...?` 的建議）、定義之前就用、忘了 `import`。
4. **怎麼改**：

改法一：把需要的東西 `return` 出來

```python
def load():
    data = [1, 2, 3]
    return data

data = load()
print(len(data), data)
```

<!-- output -->
```text
3 [1, 2, 3]
```
<!-- /output -->

改法二：兩個都要就一起回傳（回傳 tuple，再解包）

```python
def load():
    data = [1, 2, 3]
    return len(data), data

n, data = load()
print(n, data)
```

<!-- output -->
```text
3 [1, 2, 3]
```
<!-- /output -->

</details>

**題 24**（Debug）模型設定

<!-- verify: error SyntaxError -->

```python
config = {
    "model": "gpt",
    "temperature": 0.2
    "max_tokens": 100,
}
print(config)
```

<!-- output -->
```text
  File "main.py", line 3
    "temperature": 0.2
                   ^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`SyntaxError`，而且訊息直接提示 `Perhaps you forgot a comma?`。整個檔案沒有執行（沒有 `Traceback` 那行）。
2. **哪一行**：第 3 行，`^^^` 指在 `0.2`。
3. **真正原因**：第 3 行**行尾**少了逗號，Python 讀到第 4 行的 `"max_tokens"` 才發現接不上。
4. **怎麼改**：

改法一：補上逗號

```python
config = {
    "model": "gpt",
    "temperature": 0.2,
    "max_tokens": 100,
}
print(config)
```

<!-- output -->
```text
{'model': 'gpt', 'temperature': 0.2, 'max_tokens': 100}
```
<!-- /output -->

改法二：改用 `dict()` 加關鍵字參數，少了逗號一樣會報錯，但 key 不用加引號、比較不容易漏

```python
config = dict(
    model="gpt",
    temperature=0.2,
    max_tokens=100,
)
print(config)
```

<!-- output -->
```text
{'model': 'gpt', 'temperature': 0.2, 'max_tokens': 100}
```
<!-- /output -->

習慣上**每一行都加逗號**（包括最後一行），之後新增一行就不會忘記。

</details>

**題 25**（Debug）取最小值

<!-- verify: error TypeError -->

```python
def get_sorted(nums):
    nums.sort()

result = get_sorted([3, 1, 2])
print(result[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    print(result[0])
          ~~~~~~^^^
TypeError: 'NoneType' object is not subscriptable
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，對 `None` 取索引。
2. **哪一行**：第 5 行，`result[0]`。
3. **真正原因**：第 2 行附近：`get_sorted` **沒有 `return`**，沒寫 `return` 的函式回傳 `None`（第 5 章），所以 `result` 是 `None`。（報錯行 ≠ 寫錯行）
4. **怎麼改**：

改法一：補上 `return`

```python
def get_sorted(nums):
    nums.sort()
    return nums

result = get_sorted([3, 1, 2])
print(result[0])
```

<!-- output -->
```text
1
```
<!-- /output -->

改法二：直接回傳 `sorted()` 的結果，也不會改到呼叫端傳進來的 list

```python
def get_sorted(nums):
    return sorted(nums)

result = get_sorted([3, 1, 2])
print(result[0])
```

<!-- output -->
```text
1
```
<!-- /output -->

</details>

**題 26**（Debug）找不到使用者

<!-- verify: error AttributeError -->

```python
def find_user(users, name):
    for u in users:
        if u["name"] == name:
            return u

users = [{"name": "amy", "email": "amy@x.com"}]
user = find_user(users, "bob")
print(user.get("email"))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 8, in <module>
    print(user.get("email"))
          ^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'get'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`AttributeError`，`None` 沒有 `get` 方法，代表 `user` 是 `None`。
2. **哪一行**：第 8 行。
3. **真正原因**：`find_user` 找不到時，迴圈跑完就結束了，函式沒有寫最後的 `return`，自動回傳 `None`；呼叫端也沒有處理「找不到」的情況。（報錯行 ≠ 寫錯行）
4. **怎麼改**：

改法一：把 `return None` 寫出來（讓讀程式的人知道這是刻意的），呼叫端先檢查 `None`

```python
def find_user(users, name):
    for u in users:
        if u["name"] == name:
            return u
    return None

users = [{"name": "amy", "email": "amy@x.com"}]
user = find_user(users, "bob")
if user is None:
    print("user not found")
else:
    print(user.get("email"))
```

<!-- output -->
```text
user not found
```
<!-- /output -->

改法二：找不到就丟出清楚的例外，由呼叫端決定怎麼處理

```python
def find_user(users, name):
    for u in users:
        if u["name"] == name:
            return u
    raise LookupError(f"user {name!r} not found")

users = [{"name": "amy", "email": "amy@x.com"}]
try:
    user = find_user(users, "bob")
    print(user["email"])
except LookupError as e:
    print("error:", e)
```

<!-- output -->
```text
error: user 'bob' not found
```
<!-- /output -->

兩種設計的取捨：回傳 `None` 要靠呼叫端記得檢查（型別提示寫成 `-> dict | None`，mypy、pyright 這類型別檢查工具會提醒呼叫端先檢查）；丟例外則是忘了處理會立刻爆出來。

</details>

**題 27**（Debug）加入名單

<!-- verify: error AttributeError -->

```python
names = ["amy", "bob"]
names = names.append("cat")
names.append("dan")
print(names)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    names.append("dan")
    ^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'append'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`AttributeError`，`None` 沒有 `append` 方法。
2. **哪一行**：第 3 行，`names.append("dan")`。
3. **真正原因**：第 2 行。`append()` 原地修改、回傳 `None`，`names = names.append(...)` 把 `None` 接回 `names`。（報錯行 ≠ 寫錯行）
4. **怎麼改**：

改法一：原地修改的方法不要接回傳值

```python
names = ["amy", "bob"]
names.append("cat")
names.append("dan")
print(names)
```

<!-- output -->
```text
['amy', 'bob', 'cat', 'dan']
```
<!-- /output -->

改法二：一定要用賦值的寫法，就用會產生新 list 的 `+`

```python
names = ["amy", "bob"]
names = names + ["cat"]
names = names + ["dan"]
print(names)
```

<!-- output -->
```text
['amy', 'bob', 'cat', 'dan']
```
<!-- /output -->

</details>

**題 28**（Debug）計數器

<!-- verify: error UnboundLocalError -->

```python
total = 0

def add(n):
    total = total + n

add(5)
print(total)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    add(5)
    ~~~^^^
  File "main.py", line 4, in add
    total = total + n
            ^^^^^
UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`UnboundLocalError`，區域變數 `total` 還沒有值就被讀取。
2. **哪一行**：第 4 行，等號右邊的 `total`。
3. **真正原因**：同一行的「賦值」讓 `total` 在整個函式裡都變成區域變數，右邊要讀的也是這個還沒有值的區域變數，而不是外面的 `total`（作用域規則見第 5 章）。
4. **怎麼改**：

改法一：當參數傳進去，`return` 新值（推薦：函式不偷改外面的東西）

```python
total = 0

def add(total, n):
    return total + n

total = add(total, 5)
print(total)
```

<!-- output -->
```text
5
```
<!-- /output -->

改法二：宣告 `global`（能動，但全域狀態難追蹤，少用）

```python
total = 0

def add(n):
    global total
    total = total + n

add(5)
print(total)
```

<!-- output -->
```text
5
```
<!-- /output -->

</details>

**題 29**（Debug）刪掉不及格的人

<!-- verify: error RuntimeError -->

```python
scores = {"amy": 50, "bob": 90, "cat": 40}
for name in scores:
    if scores[name] < 60:
        del scores[name]
print(scores)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    for name in scores:
                ^^^^^^
RuntimeError: dictionary changed size during iteration
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`RuntimeError`，迭代 dict 的過程中它的大小改變了。
2. **哪一行**：第 2 行 `for name in scores`：刪掉 `amy` 之後，迴圈要拿下一個 key 時才發現 dict 變了。
3. **真正原因**：第 4 行在迴圈裡 `del`。
4. **怎麼改**：

改法一：走 key 的複本

```python
scores = {"amy": 50, "bob": 90, "cat": 40}
for name in list(scores):
    if scores[name] < 60:
        del scores[name]
print(scores)
```

<!-- output -->
```text
{'bob': 90}
```
<!-- /output -->

改法二：用 dict comprehension 做出新的 dict（不改原本的，最乾淨）

```python
scores = {"amy": 50, "bob": 90, "cat": 40}
scores = {name: s for name, s in scores.items() if s >= 60}
print(scores)
```

<!-- output -->
```text
{'bob': 90}
```
<!-- /output -->

list 邊走邊刪**不會報錯**，但會默默跳過元素，更危險（第 2 章）。

</details>

**題 30**（Debug）去除重複的座標

<!-- verify: error TypeError -->

```python
points = [[1, 2], [3, 4], [1, 2]]
unique = set(points)
print(len(unique))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    unique = set(points)
TypeError: unhashable type: 'list'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError: unhashable type: 'list'`。
2. **哪一行**：第 2 行，`set(points)`。
3. **真正原因**：set 的元素必須能算 hash（不可變），但每個座標是 list（第 3 章）。
4. **怎麼改**：

改法一：把每個 list 轉成 tuple

```python
points = [[1, 2], [3, 4], [1, 2]]
unique = set(tuple(p) for p in points)
print(len(unique))
```

<!-- output -->
```text
2
```
<!-- /output -->

改法二：還需要保留原本的順序時，用 list 一個一個檢查（資料量大時改法一比較快）

```python
points = [[1, 2], [3, 4], [1, 2]]
unique = []
for p in points:
    if p not in unique:
        unique.append(p)
print(unique)
```

<!-- output -->
```text
[[1, 2], [3, 4]]
```
<!-- /output -->

</details>

**題 31**（Debug）算平均

<!-- verify: error TypeError -->

```python
sum = 0
for n in [1, 2, 3]:
    sum += n
print(sum)

avg = sum([4, 5, 6]) / 3
print(avg)
```

<!-- output -->
```text
6
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    avg = sum([4, 5, 6]) / 3
          ~~~^^^^^^^^^^^
TypeError: 'int' object is not callable
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，`int` 不能被呼叫。前面的 `print(sum)` 有正常印出 6。
2. **哪一行**：第 6 行，`sum([4, 5, 6])`。
3. **真正原因**：第 1 行把內建函式 `sum` 的名字拿去當變數，從那之後 `sum` 是整數 6，不再是函式。（報錯行 ≠ 寫錯行）
4. **怎麼改**：

改法一：變數換名字，不要蓋掉內建函式（正解）

```python
total = 0
for n in [1, 2, 3]:
    total += n
print(total)

avg = sum([4, 5, 6]) / 3
print(avg)
```

<!-- output -->
```text
6
5.0
```
<!-- /output -->

改法二：如果是在別人的程式裡、不方便改名，可以從 `builtins` 拿回原本的函式（治標）

```python
import builtins

sum = 0
for n in [1, 2, 3]:
    sum += n
print(sum)

avg = builtins.sum([4, 5, 6]) / 3
print(avg)
```

<!-- output -->
```text
6
5.0
```
<!-- /output -->

在 Jupyter 或 REPL 裡已經蓋掉的話，`del sum` 刪掉自己的變數，名字照 LEGB 往外找，就會重新找到內建的 `sum`（第 5 章）。預防：不要用內建函式的名字當變數（`list`、`dict`、`str`、`max`、`id`、`input` 都常被蓋掉），linter（例如 ruff 的 A 規則）可以抓出來。

</details>

**題 32**（Debug）Fibonacci

<!-- verify: error RecursionError -->

```python
def fib(n):
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

print(fib(5))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print(fib(5))
          ~~~^^^
  File "main.py", line 4, in fib
    return fib(n - 1) + fib(n - 2)
           ~~~^^^^^^^
  File "main.py", line 4, in fib
    return fib(n - 1) + fib(n - 2)
           ~~~^^^^^^^
  File "main.py", line 4, in fib
    return fib(n - 1) + fib(n - 2)
           ~~~^^^^^^^
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`RecursionError`，函式一直呼叫自己停不下來，超過 Python 的上限（預設大約 1000 層）。
2. **哪一行**：第 4 行一直重複（traceback 只印幾次，其他用 `Previous line repeated` 省略）。
3. **真正原因**：遞迴停不下來，通常是沒寫終止條件（base case），或像這裡寫了但永遠碰不到：第 2 行的終止條件不完整。`fib(2)` 會呼叫 `fib(0)`，`fib(0)` 再呼叫 `fib(-1)`……永遠碰不到 `n == 1`。（報錯行 ≠ 寫錯行）
4. **怎麼改**：

改法一：終止條件涵蓋 0 和 1

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(5))
```

<!-- output -->
```text
5
```
<!-- /output -->

改法二：改成迴圈，沒有遞迴深度的問題，也比較快

```python
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print(fib(5))
```

<!-- output -->
```text
5
```
<!-- /output -->

</details>

**題 33**（Debug）分數排序

<!-- verify: error TypeError -->

```python
def to_score(text):
    if text.isdigit():
        return int(text)

scores = [to_score(t) for t in ["90", "abc", "70"]]
print(sorted(scores))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print(sorted(scores))
          ~~~~~~^^^^^^^^
TypeError: '<' not supported between instances of 'NoneType' and 'int'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，`None` 和 `int` 不能用 `<` 比較。
2. **哪一行**：第 6 行，`sorted(scores)`。
3. **真正原因**：第 2–3 行。`to_score("abc")` 不是數字，`if` 不成立，函式走到結尾**沒有 `return`，回傳 `None`**，於是 `scores` 是 `[90, None, 70]`。（報錯行 ≠ 寫錯行）
4. **怎麼改**：

改法一：所有路徑都有回傳值（這裡給預設值 0）

```python
def to_score(text):
    if text.isdigit():
        return int(text)
    return 0

scores = [to_score(t) for t in ["90", "abc", "70"]]
print(sorted(scores))
```

<!-- output -->
```text
[0, 70, 90]
```
<!-- /output -->

改法二：保留 `None` 表示「無效」，排序前過濾掉

```python
def to_score(text):
    if text.isdigit():
        return int(text)
    return None

scores = [to_score(t) for t in ["90", "abc", "70"]]
print(sorted(s for s in scores if s is not None))
```

<!-- output -->
```text
[70, 90]
```
<!-- /output -->

</details>

**題 34**（Debug）模型回傳的信心分數

<!-- verify: error TypeError -->

```python
import json

reply = '{"label": "spam", "confidence": "0.92"}'
data = json.loads(reply)
if data["confidence"] > 0.8:
    print("auto-approve:", data["label"])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 5, in <module>
    if data["confidence"] > 0.8:
       ^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: '>' not supported between instances of 'str' and 'float'
```
<!-- /output -->

<details>
<summary>答案</summary>

1. **什麼錯**：`TypeError`，`str` 和 `float` 不能比大小。
2. **哪一行**：第 5 行的比較。
3. **真正原因**：模型輸出的 `confidence` 是字串 `"0.92"`（JSON 裡有引號），`json.loads` 照實解析成 `str`。JSON 解析成功不代表欄位的型別對。
4. **怎麼改**：

改法一：使用前轉型

```python
import json

reply = '{"label": "spam", "confidence": "0.92"}'
data = json.loads(reply)
if float(data["confidence"]) > 0.8:
    print("auto-approve:", data["label"])
```

<!-- output -->
```text
auto-approve: spam
```
<!-- /output -->

改法二：寫一個驗證函式，把「缺欄位、型別不對、JSON 壞掉」都收在一起處理，失敗就走人工審核

```python
import json

def parse_reply(text):
    try:
        data = json.loads(text)
        return data["label"], float(data["confidence"])
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        print(f"invalid reply ({type(e).__name__}): {e}")
        return None

for reply in ['{"label": "spam", "confidence": "0.92"}',
              '{"label": "spam"}',
              'Sure! Here is the JSON:']:
    result = parse_reply(reply)
    if result is None:
        print("-> send to human review")
    elif result[1] > 0.8:
        print("auto-approve:", result[0])
```

<!-- output -->
```text
auto-approve: spam
invalid reply (KeyError): 'confidence'
-> send to human review
invalid reply (JSONDecodeError): Expecting value: line 1 column 1 (char 0)
-> send to human review
```
<!-- /output -->

模型輸出不可信：要檢查**格式**（是不是合法 JSON）、**欄位**（有沒有）、**型別**（是不是數字），失敗時要有退路（重試、預設值、轉人工），而且只接預期會發生的那幾種錯（6.4）。更完整的做法是用 Pydantic 定義 schema 驗證（第 8 章）。

</details>

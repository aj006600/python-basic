# 第 6 章 讀錯誤訊息與 Debug【必考】

> **一句話重點**：traceback **由下往上讀**：最後一行說「什麼錯」，最後一個 `File` 和 `^^^` 說「錯在哪一行的哪個運算」，再往上才是「怎麼一路呼叫到這裡」。但**報錯的那一行不一定是寫錯的那一行**，要往回追那個值是從哪裡來的。

面試的 Debug 題就是：給你程式和錯誤訊息，問「哪裡錯、為什麼、怎麼改」。這章教一套固定的讀法和答題順序，再把常見的錯誤一個一個看過。

| 考點 | 優先級 |
|---|---|
| 怎麼讀 traceback | 【必考】 |
| Debug 答題四步驟 | 【必考】 |
| 報錯的那一行不一定是寫錯的那一行 | 【必考】 |
| 常見錯誤類型（圖鑑） | 【必考】 |
| try / except / else / finally 的執行順序 | 【必考】 |
| except 的比對順序、不要寫 bare except | 【常考】 |
| raise：主動丟出錯誤 | 【常考】 |
| raise ... from：保留原始錯誤 | 【加分】 |

---

## 觀念說明與最小範例

### 1. 怎麼讀 traceback【必考】

traceback 是 Python 出錯時印出的「事故報告」。它的排列是**最早的呼叫在最上面、出事的地方在最下面**（標題的 most recent call last 就是這個意思），所以要**由下往上讀**。

<!-- verify: error KeyError -->

```python
def get_price(item):
    return item["price"]

def total(items):
    s = 0
    for it in items:
        s += get_price(it)
    return s

cart = [{"price": 10}, {"name": "pen"}]
print(total(cart))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 11, in <module>
    print(total(cart))
          ~~~~~^^^^^^
  File "main.py", line 7, in total
    s += get_price(it)
         ~~~~~~~~~^^^^
  File "main.py", line 2, in get_price
    return item["price"]
           ~~~~^^^^^^^^^
KeyError: 'price'
```
<!-- /output -->

照這個順序讀：

```text
Traceback (most recent call last):          ③ 最後才看：誰呼叫誰（由上往下 = 由外往內）
  File "main.py", line 11, in <module>         主程式第 11 行呼叫 total(cart)
    print(total(cart))
          ~~~~~^^^^^^
  File "main.py", line 7, in total             total 的第 7 行呼叫 get_price(it)
    s += get_price(it)
         ~~~~~~~~~^^^^
  File "main.py", line 2, in get_price      ② 再看：最後一個 File 就是出事的那一行
    return item["price"]
           ~~~~^^^^^^^^^                       ^^^ 指出是哪個運算出事：取 ["price"]
KeyError: 'price'                           ① 先看：錯誤類型 KeyError，找不到的 key 是 'price'
```

| 步驟 | 看哪裡 | 這個例子讀到什麼 |
|---|---|---|
| ① | **最後一行**：`錯誤類型: 訊息` | `KeyError: 'price'` → 有個 dict 沒有 `'price'` 這個 key |
| ② | **最後一個 `File`**：檔名、行號、函式名，加上那行程式和 `^^^` | 第 2 行、`get_price` 裡的 `item["price"]` |
| ③ | **往上的每一段**：呼叫過程，每段一層函式 | 主程式 → `total` → `get_price`，是在處理 `cart` 的某個元素時出事 |

`^^^` 和 `~~~` 是 Python 3.11 開始才有的標記：`^` 指出**真正失敗的那個運算**，`~` 是它周圍的運算式。舊版本只會給行號。

讀完的結論：`cart` 第二個元素 `{"name": "pen"}` 沒有 `price`。錯誤發生在 `get_price`，但問題出在**資料**。

### 2. Debug 答題四步驟【必考】

面試時照這個順序講，每一步一兩句：

| 步驟 | 要說什麼 | 從哪裡看 |
|---|---|---|
| 1. **這是什麼錯** | 錯誤類型 + 白話翻譯 | traceback 最後一行 |
| 2. **發生在哪一行** | 行號和那一行在做什麼 | 最後一個 `File`、`^^^` |
| 3. **真正的原因在哪一行** | 那個出問題的值是從哪裡來的 | 往回追變數的來源，必要時往上看呼叫過程 |
| 4. **怎麼改** | 給一到兩種改法，說明差別 | |

第 3 步是拉開分數的地方：只說「第 3 行錯了」不夠，要說出**為什麼這個值會是這樣**。

### 3. 報錯的那一行不一定是寫錯的那一行【必考】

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

照四步驟回答：

1. **什麼錯**：`TypeError`，對 `None` 取索引。
2. **哪一行**：第 3 行 `x[0]`。
3. **真正原因**：第 2 行。`list.sort()` 是**原地排序、回傳 `None`**，所以 `x` 是 `None`。第 3 行只是第一個「用到」這個 `None` 的地方。
4. **怎麼改**：要新的排序結果就用 `sorted()`；要原地排就分成兩行。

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

常見的「報錯行 ≠ 寫錯行」：

| 報錯的樣子 | 真正原因通常在 |
|---|---|
| `'NoneType' object is not subscriptable`、`'NoneType' object has no attribute ...` | 前面某個**回傳 `None`** 的東西：`sort()`、`append()` 這類原地修改方法、**忘了 `return`** 的函式、`dict.get()` 找不到 |
| 函式裡的 `KeyError`、`IndexError`、`TypeError` | **呼叫端傳進來的資料**不對 |
| `'int' object is not callable`、`'list' object is not callable` | 更前面把 `sum`、`list` 這類內建函式的名字**拿去當變數** |
| `UnboundLocalError` | 函式**後面**某一行對同名變數賦值 |
| `SyntaxError` | 常常是**上一行**沒關的括號、少的逗號 |
| `RecursionError` | 終止條件（base case）寫錯或漏了 |

### 4. try / except / else / finally 的執行順序【必考】

| 區塊 | 什麼時候執行 |
|---|---|
| `try` | 先執行，可能出錯的程式放這裡 |
| `except 錯誤類型` | `try` 裡發生**符合的**錯誤時，跳過 `try` 剩下的部分，執行這裡 |
| `else` | `try` **沒有**發生錯誤時 |
| `finally` | **一定**執行：有沒有錯、有沒有被接住、有沒有 `return` 都一樣 |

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

`finally` 最常用來**釋放資源**（關檔案、關連線）。檔案這種情況更常用 `with`，它會自動做同樣的事（第 7 章）。

### 5. except 的比對順序、不要寫 bare except【常考】

多個 `except` 時，Python **由上往下找第一個符合的**，後面的就不看了。子類別也算符合，所以**具體的錯誤要寫在前面**，`Exception` 這種大範圍的放最後：

```python
try:
    int("x")
except Exception:
    print("Exception")
except ValueError:
    print("ValueError")
```

<!-- output -->
```text
Exception
```
<!-- /output -->

`ValueError` 是 `Exception` 的子類別，被第一個 `except` 接走了，第二個永遠不會執行。

一次接多種錯誤，用 **tuple**：

```python
try:
    [1, 2][5]
except (KeyError, IndexError) as e:
    print(type(e).__name__, e)
```

<!-- output -->
```text
IndexError list index out of range
```
<!-- /output -->

**不要寫 bare except**（`except:` 什麼都不寫）或 `except Exception: pass`：它會把**所有**錯誤都吞掉，包括你自己的 bug。

```python
def get_name(user):
    try:
        return user["name"].uper()
    except:
        return "unknown"

print(get_name({"name": "amy"}))
```

<!-- output -->
```text
unknown
```
<!-- /output -->

本來只想處理「沒有 `name` 這個 key」，結果 `.uper()` 打錯字的 `AttributeError` 也被吞掉，程式安靜地回傳錯的結果。只接你**預期會發生**的錯誤：

<!-- verify: error AttributeError -->

```python
def get_name(user):
    try:
        return user["name"].uper()
    except KeyError:
        return "unknown"

print(get_name({"name": "amy"}))
```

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

這樣打錯字會直接報錯，一眼就看到。另外 bare except 也會接住 `KeyboardInterrupt`（按 Ctrl+C）和 `SystemExit`，讓程式連停都停不下來。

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

### 6. raise：主動丟出錯誤【常考】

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

### 7. raise ... from：保留原始錯誤【加分】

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

---

## 常見錯誤圖鑑

每一種都是：最小重現程式 → 真實錯誤訊息 → 白話翻譯、常見成因、改法。

### SyntaxError：語法錯誤

<!-- verify: error SyntaxError -->

```python
x = 5
if x = 1:
    print(x)
```

<!-- output -->
```text
  File "main.py", line 2
    if x = 1:
       ^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```
<!-- /output -->

| | |
|---|---|
| **白話** | 這段不是合法的 Python，**整個檔案一行都不會執行**（注意沒有 `Traceback` 那行，因為程式根本沒開始跑） |
| **常見成因** | `if` 裡用 `=` 而不是 `==`；少了冒號；括號、引號沒關；dict 或 list 少了逗號 |
| **改法** | 看 `^` 指的位置**和它的上一行**；新版 Python 的訊息常直接告訴你答案（例如 `Maybe you meant '=='`） |

括號沒關的版本，訊息會指回**開括號**的位置：

<!-- verify: error SyntaxError -->

```python
print("start")
print("end"
```

<!-- output -->
```text
  File "main.py", line 2
    print("end"
         ^
SyntaxError: '(' was never closed
```
<!-- /output -->

### IndentationError：縮排錯誤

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

| | |
|---|---|
| **白話** | 縮排不對。`def`、`if`、`for` 後面的區塊一定要縮排 |
| **常見成因** | 冒號後面的區塊忘了縮排；同一個區塊縮排的空格數不一樣；混用 tab 和空白 |
| **改法** | 統一用 4 個空白；讓編輯器把 tab 轉成空白 |

`IndentationError` 是 `SyntaxError` 的子類別，所以它也是「整個檔案都不會執行」。

### NameError：名字不存在

<!-- verify: error NameError -->

```python
message = "hi"
print(mesage)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(mesage)
          ^^^^^^
NameError: name 'mesage' is not defined. Did you mean: 'message'?
```
<!-- /output -->

| | |
|---|---|
| **白話** | 用了一個還不存在的名字 |
| **常見成因** | 打錯字；變數在定義之前就用了；變數定義在函式裡，卻在函式外面用；忘了 `import` |
| **改法** | 看 `Did you mean` 的建議；確認定義的位置和順序 |

### TypeError：型別不對

`TypeError` 是 Debug 題最常見的錯誤，一個類型有很多種樣子，下面五個都要認得。

**① 字串加數字**

<!-- verify: error TypeError -->

```python
age = 18
print("age: " + age)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print("age: " + age)
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

| | |
|---|---|
| **白話** | 字串只能和字串用 `+` 串起來，Python 不會自動把數字轉成字串 |
| **常見成因** | 組訊息時直接加數字；`input()` 讀進來的東西是字串，拿去和數字運算 |
| **改法** | `"age: " + str(age)`，或用 f-string：`f"age: {age}"` |

**② NoneType 不能取索引**

<!-- verify: error TypeError -->

```python
nums = [3, 1, 2]
first = nums.sort()
print(first[0])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(first[0])
          ~~~~~^^^
TypeError: 'NoneType' object is not subscriptable
```
<!-- /output -->

| | |
|---|---|
| **白話** | 對 `None` 用了 `[]` |
| **常見成因** | 接了原地修改方法（`sort`、`append`、`reverse`）的回傳值；函式忘了 `return` |
| **改法** | 往回追這個變數是從哪來的；改用 `sorted()`，或補上 `return` |

**③ 物件不能呼叫**

<!-- verify: error TypeError -->

```python
sum = 10
print(sum([1, 2, 3]))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(sum([1, 2, 3]))
          ~~~^^^^^^^^^^^
TypeError: 'int' object is not callable
```
<!-- /output -->

| | |
|---|---|
| **白話** | 對一個不是函式的東西加了 `()` |
| **常見成因** | 把 `sum`、`list`、`str`、`max` 這些內建函式的名字拿去當變數，之後要用函式時已經被蓋掉了 |
| **改法** | 變數換名字（`total`、`nums`），不要用內建函式的名字 |

**④ 少傳參數**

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

| | |
|---|---|
| **白話** | 呼叫函式時參數給得不夠（或給太多） |
| **常見成因** | 函式加了新參數但呼叫端沒改；class 的方法忘了寫 `self` |
| **改法** | 把參數補上；或給參數預設值 `greeting="Hi"` |

**⑤ unhashable（不能雜湊）**

<!-- verify: error TypeError -->

```python
seen = set()
seen.add([1, 2])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    seen.add([1, 2])
    ~~~~~~~~^^^^^^^^
TypeError: unhashable type: 'list'
```
<!-- /output -->

| | |
|---|---|
| **白話** | set 的元素和 dict 的 key 必須是不可變的（能算 hash），list 不行 |
| **常見成因** | 把 list 放進 set、拿 list 當 dict 的 key |
| **改法** | 換成 tuple：`seen.add((1, 2))` |

### ValueError：型別對，但值不對

<!-- verify: error ValueError -->

```python
price = int("3.5")
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    price = int("3.5")
ValueError: invalid literal for int() with base 10: '3.5'
```
<!-- /output -->

| | |
|---|---|
| **白話** | 型別對了（`int()` 可以吃字串），但這個字串的**內容**沒辦法轉成整數 |
| **常見成因** | `int("3.5")`、`int("")`、`int("12a")`；解包時個數不合，例如 `a, b = [1, 2, 3]`；`list.remove(x)` 但 `x` 不在 list 裡 |
| **改法** | 帶小數就先 `float()`；不確定格式就 `try / except ValueError` |

### IndexError：索引超出範圍

<!-- verify: error IndexError -->

```python
nums = [10, 20, 30]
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

| | |
|---|---|
| **白話** | 只有 3 個元素，合法的索引是 0、1、2（或 -1 到 -3） |
| **常見成因** | 差一（off-by-one）：`range(len(nums) + 1)`、`nums[i + 1]` 走到最後一個；對空 list 取 `[0]` |
| **改法** | 檢查迴圈範圍；先判斷 `if nums:`。注意**切片不會報錯**：`nums[1:10]` 只回傳有的部分 |

### KeyError：dict 沒有這個 key

<!-- verify: error KeyError -->

```python
user = {"name": "Amy"}
print(user["age"])
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(user["age"])
          ~~~~^^^^^^^
KeyError: 'age'
```
<!-- /output -->

| | |
|---|---|
| **白話** | 用 `d[key]` 取值，但 dict 裡沒有這個 key |
| **常見成因** | key 打錯字或大小寫不同；計數時第一次遇到的 key 還沒初始化；外部資料（JSON、API 回應）少了欄位 |
| **改法** | `user.get("age")`（找不到回傳 `None`）、`user.get("age", 0)`；先 `if "age" in user`；計數用 `defaultdict(int)` 或 `Counter` |

### AttributeError：物件沒有這個屬性或方法

<!-- verify: error AttributeError -->

```python
nums = [1, 2]
nums.push(3)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    nums.push(3)
    ^^^^^^^^^
AttributeError: 'list' object has no attribute 'push'
```
<!-- /output -->

| | |
|---|---|
| **白話** | 這個型別沒有這個方法，例如 list 沒有 `push`（那是 JavaScript），要用 `append` |
| **常見成因** | 用了別的語言的方法名；方法名打錯；搞錯變數的型別（以為是字串，其實是 list） |
| **改法** | 確認型別（`type(x)`）和方法名稱 |

**NoneType 沒有某屬性**：和 TypeError ② 是同一類問題，最常見的是把原地修改方法的回傳值接回原變數：

<!-- verify: error AttributeError -->

```python
names = ["amy", "bob"]
names = names.append("cat")
names.append("dan")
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

報錯在第 3 行，但寫錯的是第 2 行：`append()` 回傳 `None`，`names` 從那一行開始就變成 `None` 了。改成只寫 `names.append("cat")`。

### ZeroDivisionError：除以 0

<!-- verify: error ZeroDivisionError -->

```python
scores = []
avg = sum(scores) / len(scores)
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    avg = sum(scores) / len(scores)
          ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```
<!-- /output -->

| | |
|---|---|
| **白話** | 分母是 0 |
| **常見成因** | 算平均時資料是空的；`%` 和 `//` 的除數是 0 |
| **改法** | 先檢查：`avg = sum(scores) / len(scores) if scores else 0` |

### UnboundLocalError：區域變數還沒有值就被讀取

<!-- verify: error UnboundLocalError -->

```python
count = 0

def add():
    count += 1

add()
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    add()
    ~~~^^
  File "main.py", line 4, in add
    count += 1
    ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
<!-- /output -->

| | |
|---|---|
| **白話** | 函式裡**只要有對 `count` 賦值**（包括 `+=`），整個函式裡的 `count` 都被當成區域變數。`count += 1` 要先讀 `count`，但這個區域變數還沒有值 |
| **常見成因** | 想在函式裡修改外面的變數 |
| **改法** | 最好：當參數傳進來、`return` 新值；不得已才用 `global count`（巢狀函式用 `nonlocal`） |

只讀不改就沒事：函式裡只有 `print(count)`，`count` 會去外面找，不會報錯（第 5 章細講作用域）。

### RecursionError：遞迴太深

<!-- verify: error RecursionError -->

```python
def fact(n):
    return n * fact(n - 1)

print(fact(5))
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 4, in <module>
    print(fact(5))
          ~~~~^^^
  File "main.py", line 2, in fact
    return n * fact(n - 1)
               ~~~~^^^^^^^
  File "main.py", line 2, in fact
    return n * fact(n - 1)
               ~~~~^^^^^^^
  File "main.py", line 2, in fact
    return n * fact(n - 1)
               ~~~~^^^^^^^
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

| | |
|---|---|
| **白話** | 函式一直呼叫自己停不下來，超過 Python 的上限（預設大約 1000 層） |
| **常見成因** | 沒寫終止條件（base case）；終止條件寫了但永遠碰不到（例如 `n == 0`，但 `n` 一次減 2 或從負數開始） |
| **改法** | 補上 `if n <= 1: return 1`；真的需要很深的遞迴就改寫成迴圈 |

### ModuleNotFoundError：找不到模組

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

| | |
|---|---|
| **白話** | `import` 的模組找不到 |
| **常見成因** | 套件名稱打錯；套件沒裝；**裝在別的環境**（虛擬環境沒啟用、`pip` 和 `python` 不是同一個） |
| **改法** | 確認名稱；用 `python -m pip install 套件` 確保裝到正在用的那個 Python |

### FileNotFoundError：檔案不存在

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

| | |
|---|---|
| **白話** | 找不到這個檔案 |
| **常見成因** | 相對路徑是相對於**執行程式時所在的資料夾**（current working directory），不是程式檔所在的資料夾；檔名打錯 |
| **改法** | 用程式檔的位置組路徑：`Path(__file__).parent / "data.txt"`；或先 `path.exists()` 檢查、`try / except FileNotFoundError` 給預設值 |

### RuntimeError：迭代 dict 時改變它的大小

<!-- verify: error RuntimeError -->

```python
scores = {"amy": 50, "bob": 90, "cat": 40}
for name in scores:
    if scores[name] < 60:
        del scores[name]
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

| | |
|---|---|
| **白話** | 一邊用 `for` 走過 dict，一邊刪除（或新增）key，Python 直接報錯 |
| **常見成因** | 在迴圈裡 `del d[k]`、`d.pop(k)`、`d[new_key] = ...` |
| **改法** | 走過 key 的複本：`for name in list(scores):`；或用 dict comprehension 做一個新的：`{k: v for k, v in scores.items() if v >= 60}` |

list 邊走邊刪**不會報錯**，但會默默跳過元素，更危險（第 2 章）。

### 錯誤類型對照表

| 錯誤類型 | 一句話 | 第一個要懷疑的地方 |
|---|---|---|
| `SyntaxError` | 不是合法的 Python，整個檔案沒有執行 | `^` 的位置和**上一行**：冒號、括號、逗號、`=` vs `==` |
| `IndentationError` | 縮排不對 | 冒號後的區塊有沒有縮排、空白數是否一致 |
| `NameError` | 名字不存在 | 打錯字、定義順序、作用域、`import` |
| `TypeError` | 型別不能做這個運算 | 字串加數字、`None`（往回追）、內建函式名被蓋掉、參數個數、unhashable |
| `ValueError` | 型別對但值不對 | `int()` 的字串內容、解包個數 |
| `IndexError` | list 索引超出範圍 | 差一、空 list |
| `KeyError` | dict 沒有這個 key | 打錯字、沒初始化、外部資料缺欄位 → `get` / `in` |
| `AttributeError` | 沒有這個屬性或方法 | 是 `None` 嗎？型別搞錯了嗎？ |
| `ZeroDivisionError` | 除以 0 | 空資料算平均 |
| `UnboundLocalError` | 區域變數還沒有值就被讀取 | 函式裡有沒有對同名變數賦值 |
| `RecursionError` | 遞迴太深 | 終止條件 |
| `ModuleNotFoundError` | 找不到模組 | 名稱、有沒有裝、裝在哪個環境 |
| `FileNotFoundError` | 找不到檔案 | 相對路徑相對於哪裡 |
| `RuntimeError`（dictionary changed size） | 迭代 dict 時改了它的大小 | 迴圈裡的 `del` / 新增 → 走 `list(d)` |

---

## 猜輸出練習

先自己猜，寫下答案再打開。程式中途報錯時，答案要包含「報錯前印了什麼」和「是什麼錯」。

**題 1.** 錯誤發生後，try 剩下的部分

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

**題 2.** else 和 finally

```python
try:
    n = int("5")
except ValueError:
    print("bad")
else:
    print("good", n)
finally:
    print("end")
```

<details>
<summary>答案</summary>

<!-- output -->
```text
good 5
end
```
<!-- /output -->

沒有錯誤 → 跳過 `except`、執行 `else`，最後 `finally`。

</details>

**題 3.** 錯誤被接住後，訊息長什麼樣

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

**題 4.** 有 SyntaxError 的檔案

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

**`start` 沒有印出來。** Python 要先把整個檔案編譯成 bytecode 才開始執行，`SyntaxError` 在編譯階段就發生了，所以一行都不會跑。對比：`NameError`、`TypeError` 這些是**執行到那一行**才發生，前面的 `print` 會正常印出。

</details>

**題 5.** except 的順序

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

由上往下找第一個符合的。`ValueError` 是 `Exception` 的子類別，第一個就符合了。

</details>

**題 6.** 錯誤從函式裡往外傳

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

**題 7.** 用父類別接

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

**題 8.** try 裡的 return 和 finally

```python
def f():
    try:
        return "try"
    finally:
        print("finally")

print(f())
```

<details>
<summary>答案</summary>

<!-- output -->
```text
finally
try
```
<!-- /output -->

`return "try"` 先準備好回傳值，但離開函式前一定要跑 `finally`，所以 `finally` 先印，`print(f())` 才印出回傳值。

</details>

**題 9.** 沒被接住的錯誤，finally 還會跑嗎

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

**題 10.** finally 裡也有 return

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

**題 11.** else 裡的錯誤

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

**題 12.** 迴圈裡的 continue 和 finally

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

**題 13.** `except ... or ...` 的陷阱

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

---

## A 和 B 哪個會報錯

每題只有一個會報錯。先說出：**哪個報錯、是哪一種錯、另一個印出什麼**，再打開答案。

**題 1.** 字串和數字

A

<!-- verify: error TypeError -->

```python
age = 18
print("age: " + age)
```

B

```python
age = 18
print(f"age: {age}")
```

<details>
<summary>答案</summary>

**A 報錯，`TypeError`**：字串不能直接 `+` 數字。B 的 f-string 會自動把 `age` 轉成字串。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print("age: " + age)
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
age: 18
```
<!-- /output -->

</details>

**題 2.** 中括號 vs get

A

<!-- verify: error KeyError -->

```python
user = {"name": "Amy"}
print(user["age"])
```

B

```python
user = {"name": "Amy"}
print(user.get("age"))
```

<details>
<summary>答案</summary>

**A 報錯，`KeyError`**：`[]` 找不到 key 會報錯；`get` 找不到回傳 `None`（或你給的預設值）。

A 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(user["age"])
          ~~~~^^^^^^^
KeyError: 'age'
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
None
```
<!-- /output -->

</details>

**題 3.** 索引 vs 切片

A

<!-- verify: error IndexError -->

```python
nums = [1, 2, 3]
print(nums[3])
```

B

```python
nums = [1, 2, 3]
print(nums[1:5])
```

<details>
<summary>答案</summary>

**A 報錯，`IndexError`**：取單一元素超出範圍會報錯；切片超出範圍只會回傳有的部分。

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
[2, 3]
```
<!-- /output -->

</details>

**題 4.** 字串轉數字

A

```python
print(int("12"))
```

B

<!-- verify: error ValueError -->

```python
print(int("1.5"))
```

<details>
<summary>答案</summary>

**B 報錯，`ValueError`**：`int()` 只接受整數格式的字串。`"1.5"` 要先 `float("1.5")`，再看要不要 `int()`。

A 的輸出：

<!-- output -->
```text
12
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    print(int("1.5"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '1.5'
```
<!-- /output -->

</details>

**題 5.** 讀外面的變數 vs 改外面的變數

A

```python
count = 0

def show():
    print(count)

show()
```

B

<!-- verify: error UnboundLocalError -->

```python
count = 0

def add():
    count += 1
    print(count)

add()
```

<details>
<summary>答案</summary>

**B 報錯，`UnboundLocalError`**：函式裡對 `count` 賦值，`count` 就變成區域變數，`+=` 要先讀它卻還沒有值。A 只讀不改，會去外面找到 `count = 0`。

A 的輸出：

<!-- output -->
```text
0
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    add()
    ~~~^^
  File "main.py", line 4, in add
    count += 1
    ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
<!-- /output -->

</details>

**題 6.** 用哪一種錯誤接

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

**題 7.** 迴圈裡刪 dict 的 key

A

```python
d = {"a": 1, "b": 2}
for k in list(d):
    del d[k]
print(d)
```

B

<!-- verify: error RuntimeError -->

```python
d = {"a": 1, "b": 2}
for k in d:
    del d[k]
print(d)
```

<details>
<summary>答案</summary>

**B 報錯，`RuntimeError`**：迭代 dict 時改變它的大小。A 走的是 `list(d)` 這份 key 的複本，刪原本的 dict 沒有影響。

A 的輸出：

<!-- output -->
```text
{}
```
<!-- /output -->

B 的輸出：

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    for k in d:
             ^
RuntimeError: dictionary changed size during iteration
```
<!-- /output -->

</details>

---

## Debug 練習

每題給程式和真實的錯誤訊息。照四步驟回答：**什麼錯 → 哪一行 → 真正原因 → 怎麼改（至少兩種）**，講完再打開答案。

**Debug 1.** 印出總額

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

**Debug 2.** 計算每個字出現幾次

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

改法二：`Counter`（計數專用，最簡潔；`defaultdict(int)` 也可以）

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

**Debug 3.** 相鄰兩個數相加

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

</details>

**Debug 4.** 加總價格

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

**Debug 5.** 打招呼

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
3. **真正原因**：函式定義兩個參數，呼叫只給一個。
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

**Debug 6.** 讀取資料後印出來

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
3. **真正原因**：`data` 是 `load()` 裡的區域變數，函式結束就消失了，外面看不到。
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

**Debug 7.** 模型設定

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

**Debug 8.** 取最小值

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
3. **真正原因**：第 2 行附近：`get_sorted` **沒有 `return`**，沒寫 `return` 的函式回傳 `None`，所以 `result` 是 `None`。（報錯行 ≠ 寫錯行）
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

**Debug 9.** 加入名單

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

**Debug 10.** 計數器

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
3. **真正原因**：同一行的「賦值」讓 `total` 在整個函式裡都變成區域變數，右邊要讀的也是這個還沒有值的區域變數，而不是外面的 `total`。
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

**Debug 11.** 刪掉不及格的人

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

</details>

**Debug 12.** 去除重複的座標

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
3. **真正原因**：set 的元素必須能算 hash（不可變），但每個座標是 list。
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

**Debug 13.** 算平均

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

</details>

**Debug 14.** Fibonacci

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

1. **什麼錯**：`RecursionError`，遞迴超過最大深度。
2. **哪一行**：第 4 行一直重複（traceback 只印幾次，其他用 `Previous line repeated` 省略）。
3. **真正原因**：第 2 行的終止條件不完整。`fib(2)` 會呼叫 `fib(0)`，`fib(0)` 再呼叫 `fib(-1)`……永遠碰不到 `n == 1`。（報錯行 ≠ 寫錯行）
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

**Debug 15.** 分數排序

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

---

## 常見陷阱

### 陷阱 1：traceback 從上往下讀

❌ 直覺：「第一個 `File` 指的那行就是錯的地方，所以是第 8 行的 `print` 有問題。」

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

**為什麼錯**：最上面的 `File` 是**最外層**的呼叫（主程式第 8 行），它只是起點。由下往上讀：最後一行是 `ValueError`，解包時只拿到 1 個值；最後一個 `File` 是 `parse` 的第 2 行。真正的原因是**資料** `"bob"` 沒有逗號，`split(",")` 只切出一段。

### 陷阱 2：以為報錯的那一行就是要改的那一行

❌ 直覺：「錯在第 3 行，把 `x[0]` 改掉就好。」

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

**為什麼錯**：第 3 行只是第一個「用到」錯誤值的地方。`x` 是 `None`，因為第 2 行的 `sort()` 回傳 `None`。看到 `None` 相關的錯誤，**往回追這個變數是從哪來的**。

### 陷阱 3：用 bare except 或 `except Exception: pass` 讓錯誤消失

❌ 直覺：「全部接起來，程式就不會壞了。」

```python
def to_int(text):
    try:
        return int(txt)
    except:
        return 0

print(to_int("42"))
```

<!-- output -->
```text
0
```
<!-- /output -->

**為什麼錯**：`txt` 打錯字（應該是 `text`），是 `NameError`，卻被 bare except 吞掉，每次都安靜地回傳 0。程式沒壞，但**結果是錯的，而且找不到原因**。只接預期的錯誤：`except ValueError:`。

### 陷阱 4：except 的順序寫反

❌ 直覺：「兩個 `except` 都寫了，`KeyError` 會進到第二個。」

```python
d = {}
try:
    d["x"]
except Exception:
    print("something went wrong")
except KeyError:
    print("key not found")
```

<!-- output -->
```text
something went wrong
```
<!-- /output -->

**為什麼錯**：由上往下找**第一個符合的**，`KeyError` 是 `Exception` 的子類別，被第一個接走。具體的錯誤寫在前面，`Exception` 放最後。

### 陷阱 5：`except A or B` 以為兩個都會接

❌ 直覺：「`except ValueError or TypeError` 兩種錯誤都接得到。」

<!-- verify: error TypeError -->

```python
try:
    len(5)
except ValueError or TypeError:
    print("caught")
```

<!-- output -->
```text
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    len(5)
    ~~~^^^
TypeError: object of type 'int' has no len()
```
<!-- /output -->

**為什麼錯**：`ValueError or TypeError` 會先算出 `ValueError`，等於只寫了 `except ValueError`。要寫成 tuple：`except (ValueError, TypeError):`。

### 陷阱 6：以為 SyntaxError 之前的程式會先執行

❌ 直覺：「第 1 行沒問題，會先印出 `start` 再報錯。」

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

**為什麼錯**：Python 先編譯整個檔案才執行，語法錯誤在編譯時就被發現，一行都不會跑。執行階段的錯誤（`NameError`、`TypeError`……）才會讓前面的程式先執行。

---

## 面試追問鏈

**Q1：看到一段 traceback，你會怎麼讀？**

答：由下往上。先看最後一行的錯誤類型和訊息，知道是什麼錯；再看最後一個 `File` 的行號和 `^^^`，知道錯在哪一行的哪個運算；最後才往上看呼叫過程，知道是怎麼走到這裡的。

- 追問：`most recent call last` 是什麼意思？→ 最近的呼叫排在最後面。最上面是最外層的起點，最下面是真正出事的地方。
- 追問：`^^^` 和 `~~~` 分別代表什麼？→ `^` 是真正失敗的那個運算，`~` 是它周圍的運算式。這是 Python 3.11 開始才有的，舊版只給行號。
- 追問：如果最後一個 `File` 是套件內部的檔案呢？→ 通常不是套件的 bug。往上找**最後一個屬於自己程式碼**的那一層，看自己傳了什麼參數進去。

**Q2：報錯的那一行一定是寫錯的那一行嗎？**

答：不一定。報錯的那一行是「第一個用到錯誤值的地方」，真正寫錯的地方常在前面。例如 `x = nums.sort()` 之後 `x[0]` 報 `TypeError`，錯的是 `sort()` 回傳 `None` 那一行。

- 追問：怎麼找到真正的原因？→ 往回追那個值從哪裡來：哪一行賦值給它、哪個函式回傳它。必要時在中間 `print` 出來，或用 `breakpoint()` 進 debugger 一步一步看。
- 追問：還有哪些常見的「報錯行 ≠ 寫錯行」？→ 函式忘了 `return` 回傳 `None`、內建函式名被變數蓋掉（`sum = 0` 之後 `sum([...])`）、SyntaxError 的原因在上一行、遞迴的終止條件寫錯。
- 追問：`'NoneType' object has no attribute 'append'` 你第一個懷疑什麼？→ 有人把 `append()` 這類原地修改方法的回傳值接回變數，或某個函式沒有 `return`。

**Q3：try / except / else / finally 分別什麼時候執行？**

答：`try` 先執行；裡面發生符合的錯誤就跳到 `except`；沒發生錯誤就執行 `else`；`finally` 不管有沒有錯、有沒有 `return` 都一定執行。

- 追問：`else` 裡的程式為什麼不直接寫在 `try` 裡？→ 讓 `try` 只包住真正可能出錯的那一行，避免把 `else` 裡的錯誤也誤接成同一種錯誤。
- 追問：`try` 裡 `return` 了，`finally` 還會跑嗎？→ 會，在真正離開函式之前跑。但 `finally` 裡不要寫 `return`，它會蓋掉原本的回傳值，甚至吞掉錯誤。
- 追問：`finally` 通常拿來做什麼？→ 釋放資源：關檔案、關連線、釋放 lock。檔案和連線更常用 `with`，離開區塊時自動關閉。

**Q4：為什麼不建議寫 bare except？**

答：`except:` 會接住所有錯誤，包括自己的 bug（打錯字的 `NameError`、`AttributeError`），程式不會壞但結果是錯的，而且很難找原因。它還會接住 `KeyboardInterrupt` 和 `SystemExit`，讓程式按 Ctrl+C 也停不下來。

- 追問：`except Exception` 和 bare except 差在哪？→ `except Exception` 不會接 `KeyboardInterrupt`、`SystemExit`（它們直接繼承 `BaseException`），但一樣會吞掉 bug，所以也要少用。
- 追問：那什麼時候可以接比較大範圍的錯誤？→ 程式的最外層，例如 API server 處理每個 request 的地方：記錄完整的錯誤（`logging.exception`）後回傳 500，或記錄後用 `raise` 再丟出去，不要默默吞掉。
- 追問：多個 `except` 的順序重要嗎？→ 重要。由上往下找第一個符合的，子類別也算符合，所以具體的錯誤要寫在前面。

**Q5：`KeyError` 和 `IndexError` 差在哪？怎麼避免？**

答：`KeyError` 是 dict 找不到 key，`IndexError` 是 list、tuple、字串的索引超出範圍，兩個都是 `LookupError` 的子類別。

- 追問：dict 怎麼避免 `KeyError`？→ `d.get(key, 預設值)`、先 `if key in d`、計數用 `defaultdict(int)` 或 `Counter`。
- 追問：list 怎麼避免 `IndexError`？→ 檢查迴圈範圍和空 list；能用 `for x in nums`、`zip`、`enumerate` 就不要自己算索引。另外切片超出範圍不會報錯。
- 追問：`except KeyError as e` 印出 `e` 長什麼樣？→ 是 key 的 `repr`，字串 key 會帶引號，例如 `'b'`。

**Q6：`UnboundLocalError` 為什麼會發生？**

答：Python 在**編譯函式時**就決定每個名字是區域還是全域：函式裡只要有對某個名字賦值（包括 `+=`），它在整個函式裡都是區域變數。賦值之前先讀它，就是 `UnboundLocalError`。

- 追問：為什麼只讀外面的變數就沒事？→ 沒有賦值，它就不是區域變數，會照 LEGB 規則往外找（第 5 章）。
- 追問：怎麼修？→ 最好用參數傳入、`return` 新值；不得已用 `global`，巢狀函式改外層函式的變數用 `nonlocal`。
- 追問：它和 `NameError` 的關係？→ `UnboundLocalError` 是 `NameError` 的子類別，都是「這個名字現在沒有值」。

**Q7：什麼時候要自己 `raise`？`raise ... from` 是做什麼的？**

答：參數或狀態不合法、程式不該繼續跑的時候，就主動 `raise`，並寫清楚訊息，讓錯誤在源頭就被發現。`raise 新錯誤 from 原錯誤` 是把低層的錯誤轉成比較有意義的錯誤，同時保留原本的錯誤當作原因。

- 追問：要 raise 哪一種錯誤？→ 選最貼近的內建錯誤：值不對用 `ValueError`、型別不對用 `TypeError`；需要讓呼叫端分辨時，可以自訂 `class ConfigError(Exception)`。
- 追問：`except` 裡只寫 `raise` 是什麼意思？→ 把同一個錯誤原封不動再丟出去，常用在「先記錄 log，但不在這一層處理」。
- 追問：不加 `from` 會怎樣？→ 在 `except` 裡丟新錯誤，Python 也會印出兩個錯誤，但中間那句會變成 *During handling of the above exception, another exception occurred*，看起來像是處理錯誤時又出錯了；`from` 明確表達「這是原因」。

---

## 20 秒口答

先看面試官的問題，自己講一次、控制在 20 秒內，再對照下面的回答。

面試官：看到一段 traceback，你會怎麼讀？

讀 traceback 要由下往上。最後一行是錯誤類型和訊息，最後一個 File 是出事的行號，Python 3.11 之後還會用小箭頭標出是哪個運算。再往上是呼叫過程，最上面是最外層的起點，所以不能從第一行開始找錯。

面試官：給你一段會報錯的程式，你會怎麼回答？

Debug 題我會照四個步驟回答。先說這是什麼錯並翻成白話，再說發生在哪一行，接著往回追真正的原因在哪一行，最後給一到兩種改法並說明差別。第三步最重要，因為光說哪一行錯不夠，要說出值為什麼會是這樣。

面試官：報錯的那一行就是寫錯的那一行嗎？

報錯的那一行只是第一個用到錯誤值的地方，不一定是寫錯的地方。例如 x 等於 nums 點 sort，下一行取 x 的第零個就報 TypeError，但錯在上一行，因為 sort 回傳 None。所以看到 None 的錯誤，我會先往回追值從哪來。

面試官：常見的錯誤類型有哪些？你怎麼分？

常見的錯誤我會先分大類。TypeError 是型別不能做這個運算，像字串加數字；ValueError 是型別對但值不對，像 int 轉 3.5；KeyError 和 IndexError 是找不到 key 或索引超出範圍。認出類型，就知道先懷疑哪裡。

面試官：try、except、else、finally 的執行順序是什麼？

try 先執行，發生符合的錯誤就跳到 except，沒有錯誤就執行 else，finally 則一定會執行。所以 try 裡就算已經 return，離開函式前還是會先跑 finally。finally 通常用來關檔案或連線，不過這種情況更常直接用 with。

面試官：有好幾個 except 時怎麼比對？為什麼不要寫什麼都接的 except？

except 是由上往下找第一個符合的，子類別也算，所以具體的錯誤要寫前面，Exception 放最後。我也不會寫什麼都不加的 except，因為它連打錯字這種 bug 都會吞掉，連 Ctrl C 都接住。只接自己預期會發生的錯誤。

面試官：什麼時候要自己 raise 錯誤？

raise 是主動丟出錯誤，用在參數不合法、程式不該繼續的時候。這樣錯誤會在源頭被發現，而不是帶著錯的值跑到很遠才出事。例如年齡是負數，就丟出 ValueError 並寫清楚收到的值。

面試官：raise from 是做什麼的？

raise from 是把低層的錯誤轉成比較有意義的錯誤，同時保留原本的錯誤當作原因。traceback 會兩個都印，中間寫著上面是下面的直接原因。例如把埠號轉整數失敗的 ValueError 轉成自訂的設定錯誤，原因不會弄丟。

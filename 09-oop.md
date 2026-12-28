# 第 9 章 物件導向

> class 是設計圖，物件是照著做出來的實例，`self` 就是物件自己。物件導向的三大特性在 Python 裡分別是：繼承（`super()`）、多態（覆寫和鴨子型別）、封裝（`_x` 和 `@property`）。

## 9.1 class、`__init__`、`self`

`__init__` 在物件建立後自動執行，用來設定初始屬性。`self` 是「這個物件自己」：用物件呼叫方法時，Python 會自動把物件當成第一個參數傳進去，所以 `d.bark()` 就是 `Dog.bark(d)`：

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name}: woof"

d = Dog("Lucky")
print(d.bark())
print(Dog.bark(d))
```

<!-- output -->
```text
Lucky: woof
Lucky: woof
```
<!-- /output -->

所以定義方法時一定要寫 `self`。忘了寫，呼叫時會報 `TypeError: Dog.bark() takes 0 positional arguments but 1 was given`。

## 9.2 類別變數 vs 實例變數

- **類別變數**：寫在 class 底下，所有實例**共用一份**。
- **實例變數**：在方法裡用 `self.x = ...` 設定，每個物件各一份。

讀屬性時先找物件自己，沒有才找類別。所以類別變數放 list，所有物件改到的是同一個 list：

```python
class Cart:
    items = []

    def add(self, x):
        self.items.append(x)

a = Cart()
b = Cart()
a.add("apple")
print(b.items)
```

<!-- output -->
```text
['apple']
```
<!-- /output -->

改法：每個物件自己的狀態，一律在 `__init__` 裡用 `self.items = []` 建立。這和[可變預設參數](06-functions.md#62-預設參數只建立一次)是同一個問題：可變物件只建立一次，被大家共用。

方法也分三種，差在第一個參數：一般方法收 `self`（物件）；`@classmethod` 收 `cls`（類別），拿得到類別變數；`@staticmethod` 什麼都不收，只是放在 class 裡的普通函式。

## 9.3 繼承與 `super()`

`class Dog(Animal)` 讓 `Dog` 自動擁有 `Animal` 的屬性和方法。子類別定義同名方法，就會**覆寫**父類別的版本，`__init__` 也一樣：子類別寫了自己的 `__init__`，父類別的就不會自動執行，要用 `super().__init__(...)` 呼叫：

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

d = Dog("Lucky", "shiba")
print(d.name, d.breed)
print(isinstance(d, Animal))
```

<!-- output -->
```text
Lucky shiba
True
```
<!-- /output -->

少了 `super().__init__(name)`，父類別裡的 `self.name = name` 從來沒執行，`d.name` 就會報 `AttributeError: 'Dog' object has no attribute 'name'`。

判斷型別用 `isinstance`，它會把父類別也算進去。

## 9.4 多態：覆寫與鴨子型別

多態是**同一個呼叫，在不同物件上做不同的事**。Python 有兩種做法：子類別覆寫父類別的方法（9.3），以及**鴨子型別**：不管物件是什麼型別、繼承誰，只要有這個方法就能用：

```python
class Dog:
    def speak(self):
        return "woof"

class Robot:
    def speak(self):
        return "beep"

for x in [Dog(), Robot()]:
    print(x.speak())
```

<!-- output -->
```text
woof
beep
```
<!-- /output -->

`Dog` 和 `Robot` 沒有共同的父類別，但都有 `speak`，就能放在一起用。少了這個方法的物件，要執行到 `x.speak()` 才會報 `AttributeError`。

## 9.5 封裝：`_x` 與 `@property`

Python **沒有真正的 private**，靠命名慣例：`_x` 代表「內部用，外面不要直接碰」，但 Python 不會擋。

`@property` 加在方法上，讀的時候就**不用加括號**，看起來像屬性，其實每次都在呼叫方法：

```python
class Rect:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    @property
    def area(self):
        return self.w * self.h

r = Rect(2, 3)
print(r.area)
r.w = 10
print(r.area)
```

<!-- output -->
```text
6
30
```
<!-- /output -->

`area` 沒有存起來，每次讀都重新算，所以 `w` 改了之後就變成 30。

想在**設定值時檢查**，再加一個 `@名字.setter`，`a.balance = 值` 就會呼叫它。真正的值存在 `_balance`：

<!-- verify: error ValueError -->

```python
class Account:
    def __init__(self):
        self._balance = 0

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("balance cannot be negative")
        self._balance = value

a = Account()
a.balance = 50
print(a.balance)
a.balance = -1
```

<!-- output -->
```text
50
Traceback (most recent call last):
  File "main.py", line 18, in <module>
    a.balance = -1
    ^^^^^^^^^
  File "main.py", line 12, in balance
    raise ValueError("balance cannot be negative")
ValueError: balance cannot be negative
```
<!-- /output -->

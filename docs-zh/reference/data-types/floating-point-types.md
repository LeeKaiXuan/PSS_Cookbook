---
title: 浮點數型別
description: LRM 3.1 §7.3 Floating-point types
source: 34e760da4861
---

# 浮點數型別 {#float-type}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

| 型別 | 寬度 | 格式 | 有效位數 |
| :--- | :---- | :----- | :----- |
| `float32` | 32 位元 | IEEE 754 binary32 | 約 7 位 |
| `float64` | 64 位元 | IEEE 754 binary64 | 約 15 位 |

```sv linenums="1"
float64 volt = 1.5;
float64 tiny = 2.5e-9;
float32 big  = 16777217;           //  big: 16777216.0, too many digits
```

數字的寫法請看[浮點數](../literals/floating-point.md#floating-point)。

## 計算 {#float-operator}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

只要其中一個值是浮點數，結果就是 `float64`：

```sv linenums="1"
float64 a = 7 / 2;                 //  a: 3.0, integer division
float64 b = 7 / 2.0;               //  b: 3.5
float64 c = 2 ** 0.5;              //  c: 1.414214
float64 d = 2.0 ** -1;             //  d: 0.5
```

下面的 `x + y` 會先用整數計算，所以可能溢位 (LRM 3.1 §8.7)：

```sv linenums="1"
bit [2] x = 3;
bit [2] y = 2;
float64 f = 10.0;

float64 g = x + y + f;             //  g: 11.0, x + y is 1 in 2 bits
float64 h = (float64) x + y + f;   //  h: 15.0
```

## 轉換 {#float-convert}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

不需要轉型。小數部分會直接捨去，不會四捨五入：

```sv linenums="1"
int a = 2.9;                       //  a: 2
int b = -2.9;                      //  b: -2
```

也請看[型別轉換](conversion.md#conversion-float)。

## 比較 {#float-compare}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

請用範圍比較，不要用 `==`，因為大部分的值都不精確：

```sv linenums="1"
float64 a    = 0.1 + 0.2;
bool    same = (a == 0.3);                      //  same: false
bool    near = (a in [0.299999..0.300001]);     //  near: true
```

同樣的計算，在 model 裡和在測試裡的結果也可能有些微差異 (LRM 3.1 §7.3.2)。

## 隨機值 {#float-random}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

浮點數欄位不能是 `rand`。請改用隨機整數：

```sv linenums="1"
action set_volt {
    rand int in [0..1000] n;
    float64               volt;

    exec post_solve { volt = n / 1000.0; }      //  volt: 0.000, 0.001, ... 1.000
}
```

## 用在 constraint {#float-constraint}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

```sv linenums="1"
action send {
    float64           limit = 2.5;
    rand int in [0..9] size;

    constraint size <= limit;                   //  size: 0, 1, 2
}
```

## 用在產生的程式碼 {#float-template}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

`{{ }}` 會寫出小數點後 6 位：

```sv linenums="1"
action set_volt {
    float64 volt = 1.5;

    exec body C = """
        set_volt({{volt}});
    """;                                        //  set_volt(1.500000);
}
```

當作[其他語言的函式](../functions/index.md#foreign-function)的參數時：

| PSS | C, C++ | SystemVerilog |
| :-- | :----- | :------------ |
| `float32` | `float` | `shortreal` |
| `float64` | `double` | `real` |

```sv linenums="1"
import target C function void set_volt(float64 volt);
```

## 不合法的浮點數 {#float-illegal}

???+ failure "不合法的浮點數"
    ```sv linenums="1"
    action send {
        rand float64 volt;                 //  ILLEGAL (1)
        float64      a = 5.5;

        exec post_solve {
            int b;

            randomize a;                   //  ILLEGAL (1)
            b = a % 2;                     //  ILLEGAL (2)
            b = a >> 1;                    //  ILLEGAL (2)
            b = a[0];                      //  ILLEGAL (2)
        }
    }
    ```

    1.  浮點數不能是隨機的。
    2.  `%`、`~`、`&`、`|`、`^`、`<<`、`>>` 和選取位元都只能用在整數。

---
title: 型別轉換
description: LRM 3.1 §7.12 Data type conversion
source: 7e066bfe4de0
---

# 型別轉換 {#conversion}

`bool` 和 `enum` 的轉型請看 [Bool](bool.md#bool-cast) 和 [Enum](enum.md#enum-reference-and-cast)。

## 不需要轉型 {#conversion-implicit}
<!-- md:pssgen 2.4.0 -->

值會自動變成目標的型別，例如在指定敘述、函式引數或 `return` 裡 (LRM 3.1 §8.7.2)：

```sv linenums="1"
bit [16] a = 0x1234;
bit [8]  b = a;             //  b: 0x34, the upper bits are lost

int [8]  s = -1;
bit [16] u = s;             //  u: 0xFFFF, sign-extended
```

## 轉成整數 {#conversion-integer}
<!-- md:pssgen 3.1.0 -->

=== "位元變少"
    ```sv linenums="1"
    bit [16] a = 0x1234;
    int      v = (bit [4]) a;      //  v: 4
    ```

=== "位元變多"
    ```sv linenums="1"
    int [8] s = -2;
    int     v = (bit [16]) s;      //  v: 65534 (0xFFFE)
    ```

=== "`bit` 轉 `int`"
    ```sv linenums="1"
    bit [8] a = 0xFF;
    int     v = (int [8]) a;       //  v: -1
    ```

=== "`int` 轉 `bit`"
    ```sv linenums="1"
    int [8] s = -1;
    int     v = (bit [8]) s;       //  v: 255
    ```

!!! info "PSSGen"
    v2.4.0 到 v3.0.0 接受這些轉型，但正負號可能錯誤，例如 `(int [4]) 9` 的結果是 9，不是 -7。

轉型只作用在緊接著它的運算元：

```sv linenums="1"
bit [8] a = 0x1F;
int v = (bit [4]) a + 1;           //  v: 16 (15 + 1)
int w = (bit [4]) (a + 1);         //  w: 0  (0x20)
```

## 什麼時候需要轉型 {#conversion-needed}
<!-- md:pssgen 3.1.0 -->

=== "保留進位"
    ```sv linenums="1"
    bit [8] a = 200;
    bit [8] b = 100;
    bit [8] avgA = (a + b) >> 1;                //  avgA: 22, 8-bit sum
    bit [8] avgB = ((bit [16]) a + b) >> 1;     //  avgB: 150
    ```

=== "比較 `bit` 和 `int`"
    ```sv linenums="1"
    bit [32] x = 1;
    int      y = -10;
    bool ltA = x < y;                //  ltA: true, y is taken as unsigned
    bool ltB = (int) x < y;          //  ltB: false
    ```

!!! info "PSSGen"
    在 `constraint` 裡，`a + b` 永遠不會溢位，所以 `constraint avg == (a + b) >> 1;` 就算不轉型也會得到 150。

## 浮點數 {#conversion-float}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
int     a = 3;
float64 f = a / 2;                 //  f: 1.0, integer division
float64 g = (float64) a / 2;       //  g: 1.5
int     v = (int) 2.9;             //  v: 2, not rounded
int     w = (int) (-2.9);          //  w: -2
```

## Reference {#conversion-ref}
<!-- md:pssgen-unsupported -->

轉成 derived type 時，如果 object 不是那個型別，結果是 `null`：

```sv linenums="1"
component base_c { }
component uart_c : base_c { int baud = 9600; }

function int get_baud(ref base_c c) {
    ref uart_c u = (ref uart_c) c;
    if (u != null) return u.baud;
    return 0;
}
```

## 不合法的轉型 {#conversion-illegal}

???+ failure "不合法的轉型"
    ```sv linenums="1"
    struct cfg_s { int len; }

    cfg_s             cfg;
    array<bit [8], 2> bytes;

    int      a = (int) "12";         //  ILLEGAL (1)
    string   b = (string) 5;         //  ILLEGAL (1)
    int      c = (int) cfg;          //  ILLEGAL (1)
    bit [16] d = (bit [16]) bytes;   //  ILLEGAL (1)
    ```

    1.  只有數字、`bool`、enum 和 reference 可以轉型。

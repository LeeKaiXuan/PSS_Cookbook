---
title: Type Conversion
description: LRM 3.1 §7.12 Data type conversion
---

# Type Conversion {#conversion}

For `bool` and `enum`, see [Bool](bool.md#bool-cast) and [Enum](enum.md#enum-reference-and-cast).

## Without a cast {#conversion-implicit}
<!-- md:pssgen 2.4.0 -->

A value takes the type of its target, e.g., in an assignment, a function argument or a `return`
(LRM 3.1 §8.7.2):

```sv linenums="1"
bit [16] a = 0x1234;
bit [8]  b = a;             //  b: 0x34, the upper bits are lost

int [8]  s = -1;
bit [16] u = s;             //  u: 0xFFFF, sign-extended
```

## Cast to an integer {#conversion-integer}
<!-- md:pssgen 3.1.0 -->

=== "Fewer bits"
    ```sv linenums="1"
    bit [16] a = 0x1234;
    int      v = (bit [4]) a;      //  v: 4
    ```

=== "More bits"
    ```sv linenums="1"
    int [8] s = -2;
    int     v = (bit [16]) s;      //  v: 65534 (0xFFFE)
    ```

=== "`bit` to `int`"
    ```sv linenums="1"
    bit [8] a = 0xFF;
    int     v = (int [8]) a;       //  v: -1
    ```

=== "`int` to `bit`"
    ```sv linenums="1"
    int [8] s = -1;
    int     v = (bit [8]) s;       //  v: 255
    ```

!!! info "PSSGen"
    v2.4.0 to v3.0.0 accept these casts, but the sign can be wrong, e.g., `(int [4]) 9`
    gives 9, not -7.

A cast applies only to the operand next to it:

```sv linenums="1"
bit [8] a = 0x1F;
int v = (bit [4]) a + 1;           //  v: 16 (15 + 1)
int w = (bit [4]) (a + 1);         //  w: 0  (0x20)
```

## When a cast is needed {#conversion-needed}
<!-- md:pssgen 3.1.0 -->

=== "Keep the carry"
    ```sv linenums="1"
    bit [8] a = 200;
    bit [8] b = 100;
    bit [8] avgA = (a + b) >> 1;                //  avgA: 22, 8-bit sum
    bit [8] avgB = ((bit [16]) a + b) >> 1;     //  avgB: 150
    ```

=== "Compare `bit` and `int`"
    ```sv linenums="1"
    bit [32] x = 1;
    int      y = -10;
    bool ltA = x < y;                //  ltA: true, y is taken as unsigned
    bool ltB = (int) x < y;          //  ltB: false
    ```

!!! info "PSSGen"
    In a `constraint`, `a + b` never overflows, so `constraint avg == (a + b) >> 1;` gives 150 even
    without the cast.

## Floating point {#conversion-float}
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

A cast to a derived type gives `null` if the object is not of that type:

```sv linenums="1"
component base_c { }
component uart_c : base_c { int baud = 9600; }

function int get_baud(ref base_c c) {
    ref uart_c u = (ref uart_c) c;
    if (u != null) return u.baud;
    return 0;
}
```

## Illegal casts {#conversion-illegal}

???+ failure "Illegal cast"
    ```sv linenums="1"
    struct cfg_s { int len; }

    cfg_s             cfg;
    array<bit [8], 2> bytes;

    int      a = (int) "12";         //  ILLEGAL (1)
    string   b = (string) 5;         //  ILLEGAL (1)
    int      c = (int) cfg;          //  ILLEGAL (1)
    bit [16] d = (bit [16]) bytes;   //  ILLEGAL (1)
    ```

    1.  Only numbers, `bool`, enums and references can be cast.

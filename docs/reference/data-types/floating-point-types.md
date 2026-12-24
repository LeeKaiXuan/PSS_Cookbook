---
title: Floating-Point Types
description: LRM 3.1 §7.3 Floating-point types
---

# Floating-Point Types {#float-type}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

| Type | Width | Format | Digits |
| :--- | :---- | :----- | :----- |
| `float32` | 32 bits | IEEE 754 binary32 | about 7 |
| `float64` | 64 bits | IEEE 754 binary64 | about 15 |

```sv linenums="1"
float64 volt = 1.5;
float64 tiny = 2.5e-9;
float32 big  = 16777217;           //  big: 16777216.0, too many digits
```

For how to write a number, see [Floating Point](../literals/floating-point.md#floating-point).

## Calculate {#float-operator}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

With at least one floating-point value, the result is `float64`:

```sv linenums="1"
float64 a = 7 / 2;                 //  a: 3.0, integer division
float64 b = 7 / 2.0;               //  b: 3.5
float64 c = 2 ** 0.5;              //  c: 1.414214
float64 d = 2.0 ** -1;             //  d: 0.5
```

`x + y` below is calculated with integers first, so it can overflow (LRM 3.1 §8.7):

```sv linenums="1"
bit [2] x = 3;
bit [2] y = 2;
float64 f = 10.0;

float64 g = x + y + f;             //  g: 11.0, x + y is 1 in 2 bits
float64 h = (float64) x + y + f;   //  h: 15.0
```

## Convert {#float-convert}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

No cast is needed. The fractional part is lost, not rounded:

```sv linenums="1"
int a = 2.9;                       //  a: 2
int b = -2.9;                      //  b: -2
```

See also [Type Conversion](conversion.md#conversion-float).

## Compare {#float-compare}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

Use a range instead of `==`, because most values are not exact:

```sv linenums="1"
float64 a    = 0.1 + 0.2;
bool    same = (a == 0.3);                      //  same: false
bool    near = (a in [0.299999..0.300001]);     //  near: true
```

The same calculation can also give slightly different results in the model and in the test
(LRM 3.1 §7.3.2).

## Random value {#float-random}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

A floating-point field cannot be `rand`. Use a random integer:

```sv linenums="1"
action set_volt {
    rand int in [0..1000] n;
    float64               volt;

    exec post_solve { volt = n / 1000.0; }      //  volt: 0.000, 0.001, ... 1.000
}
```

## In a constraint {#float-constraint}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

```sv linenums="1"
action send {
    float64           limit = 2.5;
    rand int in [0..9] size;

    constraint size <= limit;                   //  size: 0, 1, 2
}
```

## In generated code {#float-template}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

`{{ }}` writes 6 digits after the decimal point:

```sv linenums="1"
action set_volt {
    float64 volt = 1.5;

    exec body C = """
        set_volt({{volt}});
    """;                                        //  set_volt(1.500000);
}
```

As a parameter of a [function in another language](../functions/index.md#foreign-function):

| PSS | C, C++ | SystemVerilog |
| :-- | :----- | :------------ |
| `float32` | `float` | `shortreal` |
| `float64` | `double` | `real` |

```sv linenums="1"
import target C function void set_volt(float64 volt);
```

## Illegal floating point {#float-illegal}

???+ failure "Illegal floating point"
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

    1.  Floating-point values cannot be random.
    2.  `%`, `~`, `&`, `|`, `^`, `<<`, `>>` and bit selects need integers.

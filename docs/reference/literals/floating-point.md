---
title: Floating Point
description: LRM 3.1 §4.6.2 Floating-point constants
---

# Floating Point {#floating-point}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

```sv linenums="1"
float64 fltA = 14.72;   //  fltA: 0 -> 14.72
float64 fltB = 39e8;    //  fltB: 0 -> 3900000000 (39 * 10**8)
float64 fltC = 2.5E+3;  //  fltC: 0 -> 2500
float64 fltD = 1e-9;    //  fltD: 0 -> 0.000000001
```

???+ failure "Illegal"
    ```sv linenums="1"
    float64 fltA = 1.;      //  ILLEGAL SYNTAX (1)
    float64 fltB = .5;      //  ILLEGAL SYNTAX (1)
    float64 fltC = 20 .15;  //  ILLEGAL SYNTAX (2)
    ```

    1.  A decimal point needs a digit on each side.
    2.  No whitespace inside the number.

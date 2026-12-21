---
title: Bool
description: LRM 3.1 §7.4 Booleans
---

# Bool {#bool}
<!-- md:pssgen 3.0.0 -->

`bool` has two values, `true` (= 1) and `false` (= 0). An uninitialized `bool` is `false`.

```sv linenums="1"
bool flagA;                  //  flagA: false
bool flagB = true;           //  flagB: true
```

## Cast {#bool-cast}
<!-- md:pssgen 3.1.0 -->

A non-zero value cast to `bool` is `true`, and zero is `false`. A `bool` cast to a number is `1` or
`0` (LRM 3.1 §7.12).

```sv linenums="1"
bit [8] castA = (bit [8]) true;   //  castA: 1
int     castB = (int) false;      //  castB: 0
bool    castC = (bool) 5;         //  castC: true
bool    castD = (bool) 0;         //  castD: false
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    A number to `bool`, e.g., `(bool) 5`

## Random {#bool-random}
<!-- md:pssgen 3.0.0 -->

```sv linenums="1"
rand bool    flag;
rand bit [4] val;
constraint if (flag) {
    val == 3;                     //  (flag, val): (true, 3)
} else {
    val == 9;                     //  (flag, val): (false, 9)
}
```

---
title: Bool
description: LRM 3.1 §7.4 Booleans
source: d30129171363
---

# Bool {#bool}
<!-- md:pssgen 3.0.0 -->

`bool` 有兩個值：`true` (= 1) 和 `false` (= 0)。沒有初始化的 `bool` 是 `false`。

```sv linenums="1"
bool flagA;                  //  flagA: false
bool flagB = true;           //  flagB: true
```

## 轉型 {#bool-cast}
<!-- md:pssgen 3.1.0 -->

非零的值轉成 `bool` 是 `true`，零是 `false`。`bool` 轉成數字是 `1` 或 `0` (LRM 3.1 §7.12)。

```sv linenums="1"
bit [8] castA = (bit [8]) true;   //  castA: 1
int     castB = (int) false;      //  castB: 0
bool    castC = (bool) 5;         //  castC: true
bool    castD = (bool) 0;         //  castD: false
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    數字轉成 `bool`，例如 `(bool) 5`

## 隨機 {#bool-random}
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

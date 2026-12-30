---
title: Constraint
description: LRM 3.1 §13.1 Algebraic constraints
source: fcbcad3fc78c
---

# Constraint {#constraint}
<!-- md:pssgen 2.4.0 -->

constraint 限制 `rand` 欄位的值。所有 constraint 必須同時成立，順序沒有影響。

```sv linenums="1"
rand bit [4] a, b, c, d;

constraint a in [1..3, 8];                    //  a: 1, 2, 3 or 8
constraint { b < a; c == 5; }                 //  several at once
constraint d_c { (d == 0) || (d == 15); }     //  with a name
```

derived type 裡同名的 constraint 會遮住 base 的，沒有名字的則是累加 (LRM 3.1 §13.1.3)。

???+ failure "無解"
    ```sv linenums="1"
    int n = 3;
    rand bit [4] a;

    constraint { a > 5; a < 3; }    //  ILLEGAL (1)
    constraint n == 4;              //  ILLEGAL (2)
    ```

    1.  兩個 constraint 互相矛盾。
    2.  `n` 不是 `rand`，所以一直是 `3`。

!!! Failure "<!-- md:pssgen-unsupported -->"
    繼承另一個 action 的 action

## `if`-`else` {#constraint-if-else}
<!-- md:pssgen 2.4.0 -->

`else` 可以省略。條件本身也會受到限制：這裡的 `a` 永遠不會是 `0`，因為沒有任何 `b` 小於 `0` (LRM 3.1 §13.1.7)。

```sv linenums="1"
rand bit [4] a, b;

constraint {
    if (a > 5) {
        b == 1;
    } else {
        b < a;
    }
}
```

!!! info "PSSGen"
    v2.4.0 以前，求解 `if` 時會當作條件永遠成立。

## 蘊含 `->` {#constraint-implication}
<!-- md:pssgen-unsupported -->

`a -> b` 等同於 `if (a) { b; }`，也等同於 `!a || b` (LRM 3.1 §13.1.6)。

```sv linenums="1"
rand bit [1] mode;
rand bit [4] len, pad;

constraint {
    mode == 1 -> len > 8;
    mode == 1 -> { len > 8; pad == 0; }
}
```

## `foreach` {#constraint-foreach}
<!-- md:pssgen 3.1.0 -->

限制 collection 的每個 element，可以用 index、iterator，或兩者都用 (LRM 3.1 §13.1.8)。set 只能用 iterator。

```sv linenums="1"
rand array<bit [4], 3> arrA, arrB, arrC;

constraint {
    foreach (arrA[i]) {
        if (i > 0) { arrA[i] > arrA[i-1]; }    //  arrA[0] < arrA[1] < arrA[2]
    }
    foreach (e : arrB)    { e in [2..3]; }     //  every element: 2 or 3
    foreach (e : arrC[i]) { e <= i; }          //  arrC[1]: 0 or 1
}
```

!!! info "PSSGen"
    v2.0.0 就可以使用，但在 v3.1.0 以前，求解可能會因為錯誤而停止，大多發生在一個 element 和另一個有關聯時。

## `unique` {#constraint-unique}
<!-- md:pssgen 1.0.0 -->

讓所有的值都不同 (LRM 3.1 §13.1.10)。

```sv linenums="1"
rand bit [2] a, b, c;
constraint unique {a, b, c};
```

### 用在 array 或 list {#constraint-unique-array}
<!-- md:lrm 3.1 -->
<!-- md:pssgen 3.1.0 -->

```sv linenums="1"
rand array<bit [4], 4> arrA, arrB;

constraint unique arrA;            //  all elements differ
constraint unique arrB[1..3];      //  arrB[1], arrB[2] and arrB[3] differ
```

如果值很多，請看[用 `shuffle()` 產生不重複的隨機值](../../recipes/unique-random-values.md)。

## 行內 `with` {#constraint-with}
<!-- md:pssgen 1.0.0 -->

只限制 sub-action 的這一次執行 (LRM 3.1 §13.1.4)。可以使用已經執行過的 sub-action 的欄位。

```sv linenums="1"
action sub { rand bit [4] val; }

action top {
    rand bit [4] val, max;
    sub s1, s2;

    activity {
        s1 with { val < 15; };
        s2 with { val > s1.val; };
        do sub with { val <= max; };         //  sub.val <= top.max
        do sub with { val == this.val; };    //  sub.val == top.val
    }
}
```

名字會先在 sub-action 裡找，所以 `this.val` 才是 `top` 的 `val`。

???+ failure "不合法的 with"
    ```sv linenums="1"
    activity {
        s1 with { val == s2.val; };    //  ILLEGAL (1)
        s2;
    }
    ```

    1.  `s2` 還沒有執行。請改用[同時限制兩者的 constraint](#constraint-sub-action)。

!!! info "PSSGen"
    action 會比它的 sub-action 先求解，而且不會往後看。請替後面的 sub-action 留空間：如果沒有 `val < 15`，`s1.val` 可能是 `15`，`s2` 就會無解。

## 限制 sub-action {#constraint-sub-action}
<!-- md:pssgen-unsupported -->

外層 action 的 constraint 可以建立 sub-action 之間的關係，順序不限 (LRM 3.1 §13.1.4)。

```sv linenums="1"
action top {
    sub s1, s2;
    constraint s1.val < s2.val;

    activity { s1; s2; }
}
```

## `forall` {#constraint-forall}
<!-- md:pssgen-unsupported -->

限制這個 action 底下某個型別的所有 instance，不管是用 handle 還是 `do` 執行 (LRM 3.1 §13.1.9)。`in <path>` 可以只限制其中一部分。

```sv linenums="1"
action top {
    sub s1;
    constraint forall (it : sub) { it.val <= 3; }

    activity {
        s1;        //  val: 0..3
        do sub;    //  val: 0..3
    }
}
```

## `default` {#constraint-default}
<!-- md:pssgen 2.4.0 -->

給 `rand` 欄位一個固定的值，除非外層 action 設定另一個 `default`，或用 `default disable` 移除它 (LRM 3.1 §13.1.11)。一般的 constraint 不能蓋過它。

```sv linenums="1"
action sub {
    rand bit [4] val;
    constraint default val == 1;
}

action top {
    activity {
        do sub;                                //  val: 1
        do sub with { default val == 2; };     //  val: 2
        do sub with { default disable val; };  //  val: random
    }
}
```

???+ failure "不合法的 default"
    ```sv linenums="1"
    int          n;
    rand bit [4] a;

    constraint default n == 4;            //  ILLEGAL (1)
    constraint { default a == 1; a > 5; } //  ILLEGAL (2)
    ```

    1.  `n` 不是 `rand`。
    2.  `a` 必須是 `1`，所以無解。如果想要會讓步的值，請用 [`soft`](#constraint-soft)。

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 2.4.0 --> 對同一個 action 的欄位使用 `default`
    - <!-- md:pssgen 3.1.0 --> 在 `with` 裡使用 `default` 和 `default disable`

!!! Failure "<!-- md:pssgen-unsupported -->"
    對 sub-action 的欄位使用 `default`，例如 `constraint default s1.val == 2;`

## `soft` {#constraint-soft}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

只有在沒有一般 constraint 或 `default` constraint 和它矛盾時才成立。兩個 `soft` constraint 之間，後面的優先；寫在 `with` 裡的又比前兩者優先 (LRM 3.1 §13.1.12)。

```sv linenums="1"
rand bit [4] a, b, c;

constraint soft a == 5;                      //  a: 5
constraint { soft b == 5; b > 8; }           //  b: 9..15
constraint { soft c == 1; soft c == 2; }     //  c: 2
```

## `dist` {#constraint-dist}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

設定每個值被選到的比例 (LRM 3.1 §13.1.13)。它會讓步給其他所有 constraint。

| 權重 | 用在範圍時 | 範例 | 各個值的權重 |
| :----- | :--------- | :------ | :------ |
| `:= w` | 每個值都是 `w` | `[0..3 := 1, 4 := 1]` | 1, 1, 1, 1, 1 |
| `:/ w` | 所有值平分 `w` | `[0..3 :/ 1, 4 := 1]` | ¼, ¼, ¼, ¼, 1 |

```sv linenums="1"
rand bit [4] x;
constraint dist x in [0 := 1, 1 := 3];    //  x: 0 (25%), 1 (75%)
```

沒有寫權重的值是 `:= 1`。權重不能使用 `rand` 欄位。

## Generic constraint {#generic-constraint}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

名字後面有 `()` 的 constraint，只在使用它的地方有效。它可以有參數；如果有回傳型別，還可以回傳一個值 (LRM 3.1 §13.1.2)。

```sv linenums="1"
rand bit [8] size, x, y;

constraint small_c() { size <= 10; }
constraint big_c()   { size > 200; }
constraint small_c() || big_c();          //  size: 0..10 or 201..255

constraint numeric max_c(numeric a, numeric b) (a < b) ? b : a;
constraint size == max_c(x, y);
```

!!! Warning "`dynamic constraint` 已淘汰"
    從 LRM 3.1 開始，請寫 `constraint small_c() { ... }`，不要寫 `dynamic constraint small_c { ... }`。

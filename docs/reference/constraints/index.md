---
title: Constraints
description: LRM 3.1 §13.1 Algebraic constraints
---

# Constraints {#constraint}
<!-- md:pssgen 2.4.0 -->

A constraint limits the values of the `rand` fields. All constraints must hold at the same time, in
any order.

```sv linenums="1"
rand bit [4] a, b, c, d;

constraint a in [1..3, 8];                    //  a: 1, 2, 3 or 8
constraint { b < a; c == 5; }                 //  several at once
constraint d_c { (d == 0) || (d == 15); }     //  with a name
```

A derived type hides a base constraint of the same name, and adds to the unnamed ones
(LRM 3.1 §13.1.3).

???+ failure "No solution"
    ```sv linenums="1"
    int n = 3;
    rand bit [4] a;

    constraint { a > 5; a < 3; }    //  ILLEGAL (1)
    constraint n == 4;              //  ILLEGAL (2)
    ```

    1.  The two constraints contradict each other.
    2.  `n` is not `rand`, so it stays `3`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    An action that is derived from another action

## `if`-`else` {#constraint-if-else}
<!-- md:pssgen 2.4.0 -->

The `else` part is optional. The condition is constrained too: here `a` is never `0`, because no `b`
is less than `0` (LRM 3.1 §13.1.7).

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
    Before v2.4.0 the `if` is solved as if its condition were always true.

## Implication `->` {#constraint-implication}
<!-- md:pssgen-unsupported -->

`a -> b` is the same as `if (a) { b; }` and as `!a || b` (LRM 3.1 §13.1.6).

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

Constrains every element of a collection, by index, by iterator, or both (LRM 3.1 §13.1.8). A set
takes only an iterator.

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
    Since v2.0.0, but before v3.1.0 the solve may stop with an error, mostly when an element depends on
    another one.

## `unique` {#constraint-unique}
<!-- md:pssgen 1.0.0 -->

Makes all the values different (LRM 3.1 §13.1.10).

```sv linenums="1"
rand bit [2] a, b, c;
constraint unique {a, b, c};
```

### On an array or a list {#constraint-unique-array}
<!-- md:lrm 3.1 -->
<!-- md:pssgen 3.1.0 -->

```sv linenums="1"
rand array<bit [4], 4> arrA, arrB;

constraint unique arrA;            //  all elements differ
constraint unique arrB[1..3];      //  arrB[1], arrB[2] and arrB[3] differ
```

For many values, see [Unique Random Values with `shuffle()`](../../recipes/unique-random-values.md).

## In-line `with` {#constraint-with}
<!-- md:pssgen 1.0.0 -->

Constrains one traversal of a sub-action (LRM 3.1 §13.1.4). It may use the fields of a sub-action
that is already traversed.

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

A name is looked up in the sub-action first, so `this.val` is the `val` of `top`.

???+ failure "Illegal with"
    ```sv linenums="1"
    activity {
        s1 with { val == s2.val; };    //  ILLEGAL (1)
        s2;
    }
    ```

    1.  `s2` is not traversed yet. Use a [constraint on both](#constraint-sub-action) instead.

!!! info "PSSGen"
    An action is solved before its sub-actions, without looking ahead. Leave room for the later ones:
    without `val < 15`, `s1.val` may be `15`, and then `s2` has no solution.

## On sub-actions {#constraint-sub-action}
<!-- md:pssgen-unsupported -->

A constraint of the containing action may relate its sub-actions, in any order
(LRM 3.1 §13.1.4).

```sv linenums="1"
action top {
    sub s1, s2;
    constraint s1.val < s2.val;

    activity { s1; s2; }
}
```

## `forall` {#constraint-forall}
<!-- md:pssgen-unsupported -->

Constrains every instance of a type below this action, traversed by a handle or by `do`
(LRM 3.1 §13.1.9). `in <path>` limits it to one part.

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

Gives a `rand` field a fixed value, unless the containing action sets another `default` or removes it
with `default disable` (LRM 3.1 §13.1.11). An ordinary constraint does not override it.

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

???+ failure "Illegal default"
    ```sv linenums="1"
    int          n;
    rand bit [4] a;

    constraint default n == 4;            //  ILLEGAL (1)
    constraint { default a == 1; a > 5; } //  ILLEGAL (2)
    ```

    1.  `n` is not `rand`.
    2.  `a` must be `1`, so there is no solution. Use [`soft`](#constraint-soft) for a value that
        gives way.

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 2.4.0 --> `default` on a field of the same action
    - <!-- md:pssgen 3.1.0 --> `default` and `default disable` in a `with`

!!! Failure "<!-- md:pssgen-unsupported -->"
    `default` on a field of a sub-action, e.g., `constraint default s1.val == 2;`

## `soft` {#constraint-soft}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

Holds only if no ordinary or `default` constraint contradicts it. Between two `soft` constraints, a
later one wins, and one in a `with` wins over both (LRM 3.1 §13.1.12).

```sv linenums="1"
rand bit [4] a, b, c;

constraint soft a == 5;                      //  a: 5
constraint { soft b == 5; b > 8; }           //  b: 9..15
constraint { soft c == 1; soft c == 2; }     //  c: 2
```

## `dist` {#constraint-dist}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

Sets how often each value is chosen (LRM 3.1 §13.1.13). It gives way to every other constraint.

| Weight | On a range | Example | Weights |
| :----- | :--------- | :------ | :------ |
| `:= w` | Each value gets `w` | `[0..3 := 1, 4 := 1]` | 1, 1, 1, 1, 1 |
| `:/ w` | The values share `w` | `[0..3 :/ 1, 4 := 1]` | ¼, ¼, ¼, ¼, 1 |

```sv linenums="1"
rand bit [4] x;
constraint dist x in [0 := 1, 1 := 3];    //  x: 0 (25%), 1 (75%)
```

A value without a weight has `:= 1`. A weight cannot use a `rand` field.

## Generic constraint {#generic-constraint}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

A constraint with `()` after its name applies only where it is used. It may take parameters, and
with a result type it gives a value (LRM 3.1 §13.1.2).

```sv linenums="1"
rand bit [8] size, x, y;

constraint small_c() { size <= 10; }
constraint big_c()   { size > 200; }
constraint small_c() || big_c();          //  size: 0..10 or 201..255

constraint numeric max_c(numeric a, numeric b) (a < b) ? b : a;
constraint size == max_c(x, y);
```

!!! Warning "`dynamic constraint` is deprecated"
    Since LRM 3.1, write `constraint small_c() { ... }` instead of
    `dynamic constraint small_c { ... }`.

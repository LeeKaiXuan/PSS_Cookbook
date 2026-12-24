---
title: Activity Control Flow
description: LRM 3.1 §11.4 Activity control flow constructs
---

# Activity Control Flow

These statements choose or repeat actions in an `activity`. The examples use an action `sub` with a
field `rand bit [8] val;`. For the statements in an `exec` block, see
[Procedural Constructs](../procedural/index.md).

## `repeat` {#activity-repeat}
<!-- md:pssgen 1.0.0 -->

Runs the actions one round after another (LRM 3.1 §11.4.1).

```sv linenums="1"
activity {
    repeat (2) {
        do A;                         //  A, A
    }
}
```

With an index, which counts from `0`:

```sv linenums="1"
activity {
    repeat (i : 3) {
        do sub with { val == i; };    //  val: 0, 1, 2
    }
}
```

## `repeat`-`while` {#activity-repeat-while}
<!-- md:pssgen 3.1.0 -->

Checks the condition after each round (LRM 3.1 §11.4.2).

```sv linenums="1"
sub s1;

activity {
    repeat {
        s1 with { val <= 1; };
    } while (s1.val != 0);        //  val: 1, ..., 1, 0
}
```

## `foreach` {#activity-foreach}
<!-- md:pssgen 2.0.0 -->

Runs once for each element of an array, a list, a map or a set (LRM 3.1 §11.4.3).

```sv linenums="1"
array<int, 3> arr = {5, 6, 7};

activity {
    foreach (arr[i]) {                    //  index
        do sub with { val == i; };        //  val: 0, 1, 2
    }
    foreach (e : arr) {                   //  element
        do sub with { val == e; };        //  val: 5, 6, 7
    }
}
```

A list works the same way. This example uses both the element and the index:

```sv linenums="1"
list<int> vals = {5, 6, 7};

activity {
    foreach (e : vals[i]) {
        do sub with { val == e + i; };    //  val: 5, 7, 9
    }
}
```

???+ failure "Illegal foreach"
    ```sv linenums="1"
    foreach (arr) { do A; }    //  ILLEGAL (1)
    ```

    1.  An index or an element is required. To only count, use `repeat (arr.size())`.

!!! info "PSSGen"
    `foreach (arr)` is accepted without an error.

## `if`-`else` {#activity-if-else}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
rand bit [4] x;

activity {
    if (x > 10) {
        do A;          //  x: 11..15
    } else if (x > 5) {
        do B;          //  x: 6..10
    } else {
        do C;          //  x: 0..5
    }
}
```

The braces may stand on their own lines. For a single statement they may be left out:

```sv linenums="1"
activity {
    if (x > 5) do A;
    else       do B;
    do C;              //  always, not a part of the else
}
```

???+ failure "Illegal if"
    ```sv linenums="1"
    if (x > 5) do sub with { val == 1; };    //  ILLEGAL (1)
    else       do B;
    ```

    1.  The `;` after `}` is a second, empty statement, which ends the `if` before the `else`. Write
        `if (x > 5) { do sub with { val == 1; }; }`.

!!! info "PSSGen"
    Before v3.1.0 the extra `;` is accepted.

## `match` {#activity-match}
<!-- md:pssgen 2.0.0 -->

Runs the branch whose range contains the value. If several branches match, one of them is chosen at
random (LRM 3.1 §11.4.6), whereas in an `exec` block that is [an error](../procedural/index.md#match).

```sv linenums="1"
rand bit [3] x;

activity {
    match (x) {
        [0..1]:  do A;
        [2, 3]:  do B;
        default: do C;
    }
}
```

???+ failure "Illegal match"
    ```sv linenums="1"
    int x = 5;

    activity {
        match (x) {    //  ILLEGAL (1)
            [0]: do A;
            [1]: do sub with { val == 1; };    //  ILLEGAL (2)
        }
    }
    ```

    1.  No branch matches, and there is no `default`.
    2.  A branch takes one statement. The `;` after `}` is a second, empty one. Write
        `[1]: { do sub with { val == 1; }; }`.

!!! info "PSSGen"
    - If several branches match, PSSGen always runs the first one.
    - Before v3.1.0 the extra `;` is accepted.

## `select` {#activity-select}
<!-- md:pssgen 1.0.0 -->

Runs one branch, chosen at random (LRM 3.1 §11.4.4). It needs at least two branches.

```sv linenums="1"
activity {
    select {
        do A;             //  50%
        do B;             //  50%
    }
}
```

`[...]` is a weight. A branch without one has the weight `1`:

```sv linenums="1"
activity {
    select {
        [1]: do A;        //  25%
        [3]: do B;        //  75%
    }
}
```

`(...)` is a condition. A branch is possible only if it is true:

```sv linenums="1"
rand bit [1] a;

activity {
    select {
        (a == 0): do A;    //  only if a == 0
        do B;
    }
}
```

Both together, with the condition first:

```sv linenums="1"
activity {
    select {
        (a == 0)[1]: do A;    //  a == 0: 25%, a == 1: never
        [3]:         do B;    //  a == 0: 75%, a == 1: always
    }
}
```

At least one branch must be possible.

!!! info "PSSGen"
    If the `select` is the first random choice of the test, close seeds choose the same branch, e.g., all
    the seeds from 1 to 200. To see both, use seeds that are far apart, or a `repeat`.

## `replicate` {#activity-replicate}
<!-- md:pssgen-unsupported -->

Writes a statement `n` times in place (LRM 3.1 §11.5.1). The enclosing block decides the order, where
`repeat` always runs one round after another.

```sv linenums="1"
activity {
    schedule {
        do A;
        replicate (i : 3) do sub with { val == i; };    //  4 actions in any order
    }
}
```

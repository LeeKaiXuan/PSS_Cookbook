---
title: Activity 流程控制
description: LRM 3.1 §11.4 Activity control flow constructs
source: f9d9b4597af3
---

# Activity 流程控制

這些敘述用來在 `activity` 裡選擇或重複執行 action。範例使用的 action `sub` 有一個欄位 `rand bit [8] val;`。`exec` block 裡的敘述請看[程序式敘述](../procedural/index.md)。

## `repeat` {#activity-repeat}
<!-- md:pssgen 1.0.0 -->

一輪接著一輪執行 action (LRM 3.1 §11.4.1)。

```sv linenums="1"
activity {
    repeat (2) {
        do A;                         //  A, A
    }
}
```

加上 index，從 `0` 開始數：

```sv linenums="1"
activity {
    repeat (i : 3) {
        do sub with { val == i; };    //  val: 0, 1, 2
    }
}
```

## `repeat`-`while` {#activity-repeat-while}
<!-- md:pssgen 3.1.0 -->

每一輪結束後檢查條件 (LRM 3.1 §11.4.2)。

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

對 array、list、map 或 set 的每個 element 執行一次 (LRM 3.1 §11.4.3)。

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

list 的用法相同。這個範例同時使用 element 和 index：

```sv linenums="1"
list<int> vals = {5, 6, 7};

activity {
    foreach (e : vals[i]) {
        do sub with { val == e + i; };    //  val: 5, 7, 9
    }
}
```

???+ failure "不合法的 foreach"
    ```sv linenums="1"
    foreach (arr) { do A; }    //  ILLEGAL (1)
    ```

    1.  一定要有 index 或 element。只想計算次數時，請用 `repeat (arr.size())`。

!!! info "PSSGen"
    `foreach (arr)` 不會報錯。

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

大括號可以自己一行。只有一個敘述時可以省略：

```sv linenums="1"
activity {
    if (x > 5) do A;
    else       do B;
    do C;              //  always, not a part of the else
}
```

???+ failure "不合法的 if"
    ```sv linenums="1"
    if (x > 5) do sub with { val == 1; };    //  ILLEGAL (1)
    else       do B;
    ```

    1.  `}` 後面的 `;` 是第二個敘述（空敘述），它會在 `else` 之前就結束 `if`。請寫 `if (x > 5) { do sub with { val == 1; }; }`。

!!! info "PSSGen"
    v3.1.0 以前，多餘的 `;` 不會報錯。

## `match` {#activity-match}
<!-- md:pssgen 2.0.0 -->

執行範圍包含該值的分支。如果有多個分支符合，會隨機選一個 (LRM 3.1 §11.4.6)；但在 `exec` block 裡，這是[錯誤](../procedural/index.md#match)。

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

???+ failure "不合法的 match"
    ```sv linenums="1"
    int x = 5;

    activity {
        match (x) {    //  ILLEGAL (1)
            [0]: do A;
            [1]: do sub with { val == 1; };    //  ILLEGAL (2)
        }
    }
    ```

    1.  沒有分支符合，也沒有 `default`。
    2.  一個分支只能有一個敘述。`}` 後面的 `;` 是第二個敘述（空敘述）。請寫 `[1]: { do sub with { val == 1; }; }`。

!!! info "PSSGen"
    - 有多個分支符合時，PSSGen 永遠執行第一個。
    - v3.1.0 以前，多餘的 `;` 不會報錯。

## `select` {#activity-select}
<!-- md:pssgen 1.0.0 -->

隨機選一個分支執行 (LRM 3.1 §11.4.4)。至少需要兩個分支。

```sv linenums="1"
activity {
    select {
        do A;             //  50%
        do B;             //  50%
    }
}
```

`[...]` 是權重。沒有寫權重的分支，權重是 `1`：

```sv linenums="1"
activity {
    select {
        [1]: do A;        //  25%
        [3]: do B;        //  75%
    }
}
```

`(...)` 是條件。條件成立時，這個分支才可能被選到：

```sv linenums="1"
rand bit [1] a;

activity {
    select {
        (a == 0): do A;    //  only if a == 0
        do B;
    }
}
```

兩者一起使用時，條件寫在前面：

```sv linenums="1"
activity {
    select {
        (a == 0)[1]: do A;    //  a == 0: 25%, a == 1: never
        [3]:         do B;    //  a == 0: 75%, a == 1: always
    }
}
```

至少要有一個分支可以選。

!!! info "PSSGen"
    如果 `select` 是測試中第一個隨機選擇，數字接近的 seed 會選到同一個分支，例如 1 到 200 的所有 seed。想看到兩種結果，請用差距很大的 seed，或使用 `repeat`。

## `replicate` {#activity-replicate}
<!-- md:pssgen-unsupported -->

把一個敘述原地寫 `n` 次 (LRM 3.1 §11.5.1)。順序由外層的區塊決定；`repeat` 則永遠是一輪接著一輪執行。

```sv linenums="1"
activity {
    schedule {
        do A;
        replicate (i : 3) do sub with { val == i; };    //  4 actions in any order
    }
}
```

---
title: Action 排程
description: LRM 3.1 §11.3 Action scheduling statements
source: bcf713ca4783
---

# Action 排程

範例使用的 action `sub` 有一個欄位 `rand bit [8] val;`。

| 敘述 | 裡面的敘述的順序 |
| :-------- | :---------------------------- |
| [`sequence`](#sequence) | 一個接著一個。 |
| [`parallel`](#parallel) | 全部一起開始，不會互相等待。 |
| [`schedule`](#schedule) | 由工具選擇，可以重疊。 |

每個區塊裡的所有東西都完成後，activity 才會繼續往下執行。

## 執行 action {#traverse}
<!-- md:pssgen 1.0.0 -->

每次執行 (traverse) 都會重新隨機化這個 action，再執行它 (LRM 3.1 §11.3.1)。

```sv linenums="1"
action top {
    sub s1;

    activity {
        s1;                              //  by handle
        do sub;                          //  by type
        do sub with { val == 1; };       //  with a constraint
        first: do sub;                   //  by type, with a label
        do sub with { val == first.val; };
    }
}
```

也請看 [`with`](../constraints/index.md#constraint-with) 和 [Action 屬性初始化](action-attribute-initialization.md)。

???+ failure "不合法的執行"
    ```sv linenums="1"
    activity {
        if (s1.val > 0) { do sub; }    //  ILLEGAL (1)
        s1;
        s1;                            //  ILLEGAL (2)
    }
    ```

    1.  `s1` 執行之前，它的欄位沒有值。
    2.  在一個區塊和它裡面的區塊中，同一個 handle 只能執行一次。請用第二個 handle 或 `do`。

!!! Failure "<!-- md:pssgen-unsupported -->"
    用 label 讀取欄位，例如 `first.val`。請改用 handle。

!!! info "PSSGen"
    同一個 handle 執行兩次時，不會回報。

## `sequence` {#sequence}
<!-- md:pssgen 1.0.0 -->

`activity` 預設就是 `sequence`，關鍵字可以省略 (LRM 3.1 §11.3.3)。

```sv linenums="1"
activity {
    do A;
    { do B; do C; }
    sequence { do D; do E; }    //  A, B, C, D, E
}
```

## `parallel` {#parallel}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
activity {
    parallel {
        do A;
        { do B; do C; }    //  B starts together with A
    }
    do D;                  //  after A and C are complete
}
```

如果一個分支必須等待另一個分支，例如等它的 output 或 resource，就不合法 (LRM 3.1 §11.3.4)。

## `schedule` {#schedule}
<!-- md:pssgen 1.0.0 -->

每個敘述都會執行，順序不限，只要符合其他排程規則 (LRM 3.1 §11.3.5)。

```sv linenums="1"
activity {
    do A;            //  first
    schedule {
        do B;        //  B and C in any order
        do C;
    }
    do D;            //  last
}
```

裡面的區塊會保持自己的順序：

```sv linenums="1"
activity {
    schedule {
        { do A; do B; }    //  A before B
        { do C; do D; }    //  C before D
    }
}
```

迴圈也一樣：

```sv linenums="1"
activity {
    schedule {
        repeat (2) { do A; }
        do B;                   //  before, between or after the two A
    }
}
```

如果一個 sub-action 要使用另一個的值，請把它們放在同一個區塊：

```sv linenums="1"
sub s1, s2;

activity {
    schedule {
        {
            s1 with { val == 1; };
            s2 with { val == s1.val + 1; };    //  after s1
        }
        do C;
    }
}
```

!!! info "PSSGen"
    action 永遠不會重疊，只有分支的順序是隨機的。以上面的 `repeat` 為例，結果是 A, A, B 或 B, A, A，不會是 A, B, A。

## 提早繼續 {#join}
<!-- md:pssgen-unsupported -->

在 `parallel` 或 `schedule` 後面加上 `join`，可以讓下一個敘述在區塊完成之前就開始 (LRM 3.1 §11.3.6)：

| 寫法 | 下一個敘述要等待 |
| :-------- | :--------------------------- |
| `join_branch(L1, L2)` | 有這些 label 的分支 |
| `join_select(n)` | 工具事先選好的 `n` 個分支 |
| `join_first(n)` | 執行時最先完成的 `n` 個分支 |
| `join_none` | 不用等待 |

```sv linenums="1"
activity {
    schedule join_branch(L1) {
        L1: do A;
        L2: do B;
    }
    do C;    //  after A, B may still be running
}
```

!!! info "PSSGen"
    `schedule` 後面的 `join` 不會報錯，但沒有作用：下一個敘述永遠在整個區塊之後。

## `atomic` {#atomic}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

讓整個區塊保持完整：外面的 action 可以等待整個區塊，區塊也可以等待外面的 action，但不能只等待區塊的一部分 (LRM 3.1 §11.3.7)。

```sv linenums="1"
activity {
    schedule {
        atomic { do A; do B; }
        do C;                     //  never A, then C, then B
    }
}
```

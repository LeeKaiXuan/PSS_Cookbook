---
title: Action handle 陣列
description: LRM 3.1 §11.3.2 Action handle array traversal
source: 2c604a32d79a
---

# Action handle 陣列

action handle 陣列是由 action handle 組成的陣列，用方括號宣告，例如 `sub sub_arr[4];`。`activity` 可以執行陣列中的一個 element，也可以執行整個陣列：
```sv linenums="1"
action sub {
    rand bit [4] val;
}

action top {
    sub arr_0[2];
    sub arr_1[2];

    activity {
        arr_0[0];                       //  one element, like a single action handle
        arr_0[1] with { val == 2; };    //  an element may have an inline constraint
        arr_1;                          //  whole array: arr_1[0], arr_1[1]
    }
}
```

!!! Warning
    執行整個陣列時，不能使用屬性初始化或行內 constraint：`arr_1 with { val == 2; };` 不合法。

## 執行的方式 {#traversal-context}
執行整個陣列時，由外層的區塊決定 element 的排程方式：

| 外層區塊                                   | 意思                                                                     |
| :---------------------------------------- | :---------------------------------------------------------------------------- |
| [`parallel`](#traversal_parallel) | 所有 element 同時執行。                   |
| [`schedule`](#traversal_schedule) | 所有 element 各自獨立排程。                 |
| [`select`](#traversal_select)     | 隨機選一個 element 執行。                         |
| [`sequence`](#traversal_sequence) | 所有 element 從 `0` 到 `N-1` 依序執行。 |

下面的範例使用上面宣告的 action `sub`。

## `parallel` {#traversal_parallel}
<!-- md:pssgen-unsupported -->

所有 element 同時執行：一起開始，不會互相等待。
```sv linenums="1"
action top {
    sub sub_arr[2];

    activity {
        parallel {
            sub_arr;    //  same as: sub_arr[0]; sub_arr[1];
        }
    }
}
```

## `schedule` {#traversal_schedule}
<!-- md:pssgen-unsupported -->

所有 element 各自獨立排程：每個 element 都會執行，順序不限，只要符合它們的其他排程要求；執行時間也可以重疊。
```sv linenums="1"
action top {
    sub sub_arr[2];

    activity {
        schedule {
            sub_arr;    //  sub_arr[0] first, sub_arr[1] first, or overlapping
        }
    }
}
```

## `select` {#traversal_select}
<!-- md:pssgen-unsupported -->

隨機選一個 element 執行。`select` 區塊至少需要兩個分支。如果其中一個分支是陣列，陣列的每個 element 都是候選，而且這個分支的權重會套用到每個 element (LRM 3.1 §11.4.4)。
```sv linenums="1"
action other { }

action top {
    sub sub_arr[2];

    activity {
        select {
            do other;
            sub_arr;    //  one of: other, sub_arr[0], sub_arr[1]
        }
    }
}
```

## `sequence` {#traversal_sequence}
<!-- md:pssgen-unsupported -->

所有 element 從 `0` 到 `N-1` 依序執行。`activity` 沒有外層區塊時，效果也一樣。
```sv linenums="1"
action top {
    sub sub_arr[2];

    activity {
        sequence {
            sub_arr;    //  sub_arr[0], then sub_arr[1]
        }
    }
}
```

## 多維陣列 {#traversal_multidimensional}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

action handle 陣列可以有多個維度。可以執行一個 element、一個子陣列，或整個陣列：
```sv linenums="1"
action A { }

action entry {
    rand int in [0..2] traverse_mode;
    A a_arr[3][2];

    activity {
        match (traverse_mode) {
            [0]: {
                a_arr[2][0];    //  one element
                a_arr[1][1];
            }
            [1]: a_arr[1];      //  sub-array: { a_arr[1][0]; a_arr[1][1]; }
            [2]: a_arr;         //  whole array: a_arr[0][0], a_arr[0][1], ..., a_arr[2][1]
        }
    }
}
```

- `sequence`：依序處理外層維度，每個外層 element 會先處理完它的所有內層維度。以 `a[2][2]` 為例，順序是 `a[0][0]`、`a[0][1]`、`a[1][0]`、`a[1][1]`。
- `select`：選一個最內層的 element（一個 action handle）執行。
- 執行子陣列時，同樣不能使用屬性初始化或行內 constraint。

## PSSGen 的替代寫法 {#traversal_pssgen}
!!! info "PSSGen"
    到 v3.1.0 為止，不管在哪種區塊，都不支援執行 action handle 陣列，整個陣列或單一 element 都不行。請改成每個 action 寫一行：
    ```sv linenums="1"
    action top {
        activity {
            schedule {
                do sub with { val == 1; };
                do sub with { val == 2; };
            }
        }
    }
    ```
    這種寫法從 v1.0.0 開始可以用在 `schedule`、`select` 和 `sequence`。`parallel` 區塊本身尚未支援。

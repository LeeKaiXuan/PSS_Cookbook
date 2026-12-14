---
title: Action Handle Array Traversal
description: LRM 3.1 §11.3.2 Action handle array traversal
---

# Action Handle Array Traversal

An action handle array is an array of action handles, declared in the square form (e.g.,
`sub sub_arr[4];`). An `activity` can traverse one element of the array, or the array as a whole:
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
    An attribute initialization list or an inline constraint cannot be applied when a whole array is
    traversed: `arr_1 with { val == 2; };` is illegal.

## Traversal Context
When the whole array is traversed, the enclosing block decides how its elements are scheduled:

| Context                                   | Semantics                                                                     |
| :---------------------------------------- | :---------------------------------------------------------------------------- |
| [`parallel`](#traversal_parallel) | All array elements are scheduled for traversal in parallel.                   |
| [`schedule`](#traversal_schedule) | All array elements are scheduled for traversal independently.                 |
| [`select`](#traversal_select)     | One array element is randomly selected and traversed.                         |
| [`sequence`](#traversal_sequence) | All array elements are scheduled for traversal in sequence from `0` to `N-1`. |

The examples below use the action `sub` declared above.

## `parallel` {#traversal_parallel}
<!-- md:pssgen-unsupported -->

All array elements are scheduled for traversal in parallel: they start together, and none of them
waits for another to complete.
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

All array elements are scheduled for traversal independently: every element is traversed, in any
order that their other scheduling requirements allow, and they may also overlap.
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

One array element is randomly selected and traversed. A `select` block needs at least two branches.
When one of them is an array, every element of the array is a candidate, and a weight on that branch
applies to each element (LRM 3.1 §11.4.4).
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

All array elements are scheduled for traversal in sequence from `0` to `N-1`. An `activity` without
an enclosing block behaves the same way.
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

## Multidimensional Arrays {#traversal_multidimensional}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

An action handle array may have more than one dimension. A traversal can name one element,
one sub-array, or the whole array:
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

- `sequence`: the outer dimension is traversed in order, each element with all of its
  sub-dimensions, e.g., `a[0][0]`, `a[0][1]`, `a[1][0]`, `a[1][1]` for `a[2][2]`.
- `select`: one leaf element (one action handle) is selected and traversed.
- An attribute initialization list or an inline constraint cannot be applied when a
  sub-array is traversed either.

## PSSGen Workaround {#traversal_pssgen}
!!! info "PSSGen"
    Traversing an action handle array, as a whole or by element, is not supported in any block, up
    to and including v3.1.0. Write one traversal statement per action instead:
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
    This works in `schedule`, `select` and `sequence` since v1.0.0. The `parallel` block itself is not
    supported.

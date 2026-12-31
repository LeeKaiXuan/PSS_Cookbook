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

| Enclosing block                   | What runs                                          |
| :-------------------------------- | :------------------------------------------------- |
| [`parallel`](#traversal_parallel) | Every element; all of them start together          |
| [`schedule`](#traversal_schedule) | Every element, in any order, possibly overlapping  |
| [`select`](#traversal_select)     | One element, chosen at random                      |
| [`sequence`](#traversal_sequence) | Every element, one after another, from index `0`   |

The examples below use the action `sub` declared above.

## `parallel` {#traversal_parallel}
<!-- md:pssgen-unsupported -->

The elements start together, and none of them waits for another to complete.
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

Every element runs, in any order that its other scheduling requirements allow. The elements may
also overlap.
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

One element is chosen at random, and only that one runs. A `select` block needs at least two branches.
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

The elements run one after another, starting at index `0`. An `activity` without an enclosing block
behaves the same way.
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
action top {
    sub grid_a[2][3];
    sub grid_b[2][3];
    sub grid_c[2][3];

    activity {
        grid_a[1][2];   //  one element
        grid_b[0];      //  sub-array: grid_b[0][0], grid_b[0][1], grid_b[0][2]
        grid_c;         //  whole array: grid_c[0][0], ..., grid_c[1][2]
    }
}
```

- `sequence`: the last index changes fastest. `grid_c` runs row `0` completely, from `grid_c[0][0]`
  to `grid_c[0][2]`, and then row `1`.
- `select`: only one action handle runs, e.g., `grid_c[1][0]`, not a whole row.
- A sub-array cannot have an attribute initialization list or an inline constraint either.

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

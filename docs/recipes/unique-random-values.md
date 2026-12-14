---
title: Unique Random Values with shuffle()
description: Draw distinct random values from a pool instead of solving a large unique constraint
---

# Unique Random Values with `shuffle()`

## Problem
Several variables must take pairwise-distinct random values. A `unique` constraint
expresses this directly, but the solver has to search for the values, and the search gets
harder the more of the pool the variables use up.

## Solution
Fill a `list` with every candidate value, `shuffle()` it, and take the values from the
front of the list. Each value is used at most once, so the results are distinct without
any solver work.

=== ":fontawesome-regular-face-frown:{.red} Using `unique`"
    ```sv linenums="1"
    rand array<bit [4], 4> nibbleArray;
    constraint {
        unique {nibbleArray[0], nibbleArray[1], nibbleArray[2], nibbleArray[3]};
    }
    ...
    //  do something with solved nibbleArray
    ```

=== ":fontawesome-regular-face-smile:{.green} Using `shuffle`"
    ```sv linenums="1"
    array<bit [4], 4> nibbleArray;
    list <bit [4]   > element_pool;
    exec pre_solve {
        repeat (i : 16) element_pool.push_back(i);  //  element_pool: {} -> {0..15}
        element_pool.shuffle();
        foreach(nibbleArray[i]) nibbleArray[i] = element_pool.pop_front();
    }
    ...
    //  do something with solved nibbleArray
    ```

!!! note "LRM 3.1: `unique` on a whole array"
    Since LRM 3.1, `unique` also takes an array or a list, or a slice of it, without braces (LRM 3.1 §13.1.10):
    ```sv linenums="1"
    constraint {
        unique nibbleArray;         //  all elements differ
        unique nibbleArray[0..2];   //  nibbleArray[0], nibbleArray[1] and nibbleArray[2] differ
    }
    ```
    Up to LRM 3.0, list the *element*s in braces, as in the example above.

!!! info "PSSGen"
    - `unique nibbleArray;` and the slice form are supported since v3.1.0.
    - Since v3.1.0, `unique` is solved even when the values use up the whole pool (e.g., 16
      distinct `bit [4]` values). Earlier versions stop with a `randomize fail` error in that
      case, so use `shuffle()` there.

## See also
- [List: function void `shuffle()`](../reference/data-types/collections/lists.md#shuffle)
- [List: function `pop_front()`](../reference/data-types/collections/lists.md#pop_front)

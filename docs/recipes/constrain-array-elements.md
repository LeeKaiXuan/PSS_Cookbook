---
title: Constrain Every Array Element
description: Apply the same constraint to each element of a random array with foreach
---

# Constrain Every Array Element

## Problem
Every element of a random array must satisfy the same constraint, and writing one
constraint per index does not scale with the array size.

## Solution
Use a `foreach` constraint with an *index_identifier*. The constraint body is applied to
each element in turn.

=== ":fontawesome-regular-face-frown:{.red} List *element*s one by one"
    ```sv linenums="1"
    rand array<bit [4], 4> nibbleArray;
    constraint {
        nibbleArray[0] in [2..3];
        nibbleArray[1] in [2..3];
        nibbleArray[2] in [2..3];
        nibbleArray[3] in [2..3];
    }
    ...
    //  do something with solved nibbleArray
    ```

=== ":fontawesome-regular-face-smile:{.green} Using `foreach`"
    ```sv linenums="1"
    rand array<bit [4], 4> nibbleArray;
    constraint {
        foreach(nibbleArray[i]) nibbleArray[i] in [2..3];   // (1)!
    }
    ...
    //  do something with solved nibbleArray
    ```

    1. The *iterator_identifier* format, `foreach (i : nibbleArray) i in [2..3];`, means the same, because the iterator is an alias of the *element* (LRM 3.1 §13.1.8).

!!! info "PSSGen"
    The *iterator_identifier* format works since v3.1.0. Earlier versions accept it, but the
    solve often stops with a `randomize fail` error, so use the *index_identifier* format there.

## See also
- [Array: `foreach` statement](../reference/data-types/collections/arrays.md#foreach)
- [Procedural: `foreach` statement](../reference/procedural/index.md#foreach)

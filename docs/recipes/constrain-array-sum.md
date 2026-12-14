---
title: Constrain the Sum of an Array
description: Use the array sum() method inside a constraint block
---

# Constrain the Sum of an Array

## Problem
The elements of a random array are free individually, but their total must equal a
given value (for example, a set of sizes that must add up to a buffer length).

## Solution
Call `sum()` on the array inside a `constraint` block. Per-element constraints, such as a
range, can be combined with it.

```sv linenums="1"
rand array<int, 4> sizes;

constraint {
    sizes.sum() == 64;
    foreach (sizes[i]) sizes[i] in [1..32];
}
//  e.g., sizes: {0, 0, 0, 0} -> {9, 30, 4, 21}
```

!!! note
    - A `sum()` constraint applies to an array of random `bit` or `int` *element*s (LRM 3.1 §7.9.2.2).
      Outside a constraint, [`sum()`](../reference/data-types/collections/arrays.md#sum_float) also
      takes floating-point *element*s.
    - The same constraint works on a square-form declaration (`rand int intArray [2];`).

!!! info "PSSGen"
    Give every element a small range. The elements of a `sum()` constraint are found by trying
    random values, so if an element has no range (e.g., a plain `int`) or the ranges are wide
    (e.g., four elements in `[1..4096]`), the solve stops with a `randomize fail` error.

## See also
- [Array: function int `sum()`](../reference/data-types/collections/arrays.md#sum_int)

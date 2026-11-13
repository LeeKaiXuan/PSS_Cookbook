---
title: Constrain the Sum of an Array
description: Use the array sum() method inside a constraint block
---

# Constrain the Sum of an Array

## Problem
The elements of a random array are free individually, but their total must equal a
given value (for example, a set of sizes that must add up to a buffer length).

## Solution
Call `sum()` on the array inside a `constraint` block. The solver treats it as a
constraint over all elements, so other per-element constraints can be combined with it.

```sv linenums="1"
rand array<int, 2> intArray;

constraint {
    intArray.sum() == 3;
    intArray[0] == 2;   //  intArray: {0, 0} -> {2, 1}
}
```

!!! note
    `sum()` applies to arrays whose *element* type is an integer type (`bit` or `int`).
    The same constraint works on a square-form declaration (`rand int intArray [2];`).

## See also
- [Array: function int `sum()`](../reference/data-types/collections/arrays.md#sum_int)

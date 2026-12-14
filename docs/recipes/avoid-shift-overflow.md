---
title: Avoid Overflow when Left-Shifting
description: Keep shifted values from overflowing the operand width
---

# Avoid Overflow when Left-Shifting

## Problem
Shift operators act on the bit-width of the left operand. If the shift amount on the RHS is greater than or equal to that width, the result overflows to `0`, which is usually meaningless.

```sv linenums="1"
bit [8] byteVal  = 8'h01;
bit [8] byteShift = byteVal << 9; //  byteShift: 0 -> 8'h00 (overflowed to zero)
```

!!! info "LRM 3.1: a wider target widens the shift"
    LRM 3.1 defines how the width of a numeric expression is chosen (§8.7). When an
    expression is assigned, a target wider than the expression is propagated into it, and a
    shift passes that width on to its left operand. So `bit [16] r = byteVal << 9;` shifts at
    16 bits and gives `16'h0200`. The overflow above happens because the target is as narrow
    as the operand, and it also happens wherever the shift is self-determined (no wider
    target is propagated into it). The solutions below do not depend on these rules, so they
    give the same result with any tool.

## Solution
Make sure the shift happens at a width that can hold the result. Any one of the following works.

=== ":fontawesome-regular-face-smile:{.green} Solution 1"
    Declare the operand wide enough so the shift amount stays within its bit-width.
    ```sv linenums="1"
    bit [16] wideVal   = 16'h0001;
    bit [16] wideShift = wideVal << 9; //  wideShift: 0 -> 16'h0200 (fits without overflow)
    ```

=== ":fontawesome-regular-face-smile:{.green} Solution 2"
    Assign the narrow value into a wider destination before shifting.
    ```sv linenums="1"
    bit [8 ] narrowVal = 8'h01;
    bit [16] dstVal    = narrowVal;   //  extend to 16 bits first
    dstVal = dstVal << 9;             //  dstVal: 0 -> 16'h0200
    ```

=== ":fontawesome-regular-face-smile:{.green} Solution 3"
    Cast the operand to a wider type before applying the shift.
    ```sv linenums="1"
    bit [8]  byteVal   = 8'h01;
    bit [16] castShift = ((bit [16]) byteVal) << 9; //  castShift: 0 -> 16'h0200
    ```

!!! info "PSSGen"
    - A wider target widens the shift since v3.0.0. In v2.4.0 and v2.4.1,
      `bit [16] r = byteVal << 9;` gives `0`.
    - The cast in Solution 3 is supported since v2.4.0.

## See also
- [Operators and Expressions](../reference/operators/index.md)

---
title: Operators and Expressions
description: LRM 3.1 §8 Operators and expressions
---

# Operators and Expressions

## Expression operators and data types {#expression-operators-and-data-types}
What each operator does, and the types it works on (LRM 3.1 §8.4):

<div class="operators" markdown>

| Write | To | Operands | Result | PSSGen |
| :--- | :--- | :--- | :--- | :--- |
| `a + b` `a - b`<br>`a * b` `a / b`<br>`a ** b` | Calculate | Numbers | A number | <!-- md:pssgen 2.0.0 --><br>`**`: <!-- md:pssgen-unsupported --> |
| `a % b` | Remainder | Integers | An integer | <!-- md:pssgen 1.0.0 --> |
| `-a` | Change the sign | A number | Same type as `a` | <!-- md:pssgen 1.0.0 --> |
| `a < b` `a <= b`<br>`a > b` `a >= b` | Compare the size | Numbers | Boolean | <!-- md:pssgen 2.0.0 --> |
| `a == b` `a != b` | Compare for equality | Any plain-data or reference type | Boolean | <!-- md:pssgen 2.0.0 --> |
| `a in [1..5]` | Check if a set has the value | Any plain-data type | Boolean | <!-- md:pssgen 1.0.0 --> |
| `a && b` `a || b` | Logical AND, OR | Booleans | Boolean | <!-- md:pssgen 2.0.0 --> |
| `!a` | Logical NOT | Boolean | Boolean | <!-- md:pssgen 1.0.0 --> |
| `c ? a : b` | Choose `a` if `c` is true, else `b` | `c`: Boolean<br>`a`, `b`: any plain-data or reference type | Same type as `a` and `b` | <!-- md:pssgen 3.1.0 --> |
| [`a & b` `a | b`<br>`a ^ b`](bitwise-operators.md#operator_binarybitwise_binary_bitwise_operators "AND OR XOR") | AND, OR, XOR of each bit | Integers | An integer | <!-- md:pssgen 2.1.0 --> |
| `~a` | Invert each bit | An integer | Same type as `a` | <!-- md:pssgen 2.4.0 --> |
| `&a` `|a` `^a` | Reduce all the bits to one | An integer | One bit | <!-- md:pssgen-unsupported --> |
| `a << n` `a >> n` | Shift left, right | Integers | An integer | <!-- md:pssgen 1.0.0 --> |
| `a[i]` | Select one bit | Integers | An integer | <!-- md:pssgen 2.2.0 --> |
| `a[7:4]` | Select a range of bits | Integers | An integer | <!-- md:pssgen 2.4.0 --> |
| `a[i]` | Select an element | `a`: array, list or map | The *element* type of `a` | <!-- md:pssgen 2.2.0 --> |
| `(int) a` | Convert the type (`cast`) | Number, Boolean or enum | The type in `()` | <!-- md:pssgen 2.4.0 --> |

</div>

!!! info "Result width"
    The data types above say *what kind* of value an operator returns. Its bit size and
    signedness follow the evaluation rules for numeric expressions (LRM 3.1 §8.7): in
    `bit [16] z = x + y;` the 16-bit target is propagated into `x + y`, so the sum does not
    overflow at the operands' width.

!!! tip "Recipe: [Avoid overflow when left-shifting](../../recipes/avoid-shift-overflow.md)"

!!! info "PSSGen"
    - `cast` converts to integer types only.
    - The result width follows these rules since v3.1.0, with two exceptions:
        - Inside a `constraint`, expressions are evaluated on integers of unlimited size, so an
          intermediate result never overflows.
        - A number without a size (e.g., `1`) is 65 bits wide. The LRM requires at least 32 bits, so
          `(0xFFFFFFFF + 1) == 0` is false in PSSGen but true by the LRM.

## Operator precedence and associativity {#operator-precedence-and-associativity}
Without parentheses, the operator with the lower level number is evaluated first (LRM 3.1 §8.4.1):

| Level | Operators |
| :---: | :--- |
| 1 | `()` `[]` |
| 2 | `cast`, unary `-` `!` `~` `&` `|` `^` |
| 3 | `**` |
| 4 | `*` `/` `%` |
| 5 | binary `+` `-` |
| 6 | `<<` `>>` |
| 7 | `<` `<=` `>` `>=` `in` |
| 8 | `==` `!=` |
| 9 | binary `&` |
| 10 | binary `^` |
| 11 | binary `|` |
| 12 | `&&` |
| 13 | `||` |
| 14 | `?:` |

On the same level, evaluation goes from left to right: `a - b + c` is `(a - b) + c`. Only `cast` and `?:`
go from right to left: `a ? b : c ? d : e` is `a ? b : (c ? d : e)`.

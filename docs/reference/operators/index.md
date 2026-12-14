---
title: Operators and Expressions
description: LRM 3.1 §8 Operators and expressions
---

# Operators and Expressions

## Expression operators and data types {#expression-operators-and-data-types}
| Operator token                                                                            | Operator name                         | Operand data types                    | Result data type              | PSSGen |
| :---------------------------------------------------------------------------------------- | :------------------------------------ | :-----------------------------------: | :---------------------------: | :--- |
| `?:`                                                                                      | Conditional operator                  | Any plain-data type or reference type (condition is Boolean) | Same as operands              | <!-- md:pssgen 3.1.0 --> |
| `-`                                                                                       | Unary arithmetic negation operator    | Numeric                               | Same as operand               | <!-- md:pssgen 1.0.0 --> |
| `~`                                                                                       | Unary bitwise negation operator       | Integer                               | Same as operand               | <!-- md:pssgen 2.4.0 --> |
| `!`                                                                                       | Unary Boolean negation operator       | Boolean                               | Boolean                       | <!-- md:pssgen 1.0.0 --> |
| `& | ^`                                                                                   | Unary bitwise reduction operators     | Integer                               | Bit                           | <!-- md:pssgen-unsupported --> |
| `+ - * / **`                                                                              | Binary arithmetic operators           | Numeric                               | Numeric                       | <!-- md:pssgen 2.0.0 --><br>`**`: <!-- md:pssgen-unsupported --> |
| `%`                                                                                       | Binary modulus operator               | Integer                               | Integer                       | <!-- md:pssgen 1.0.0 --> |
| [`& | ^`](bitwise-operators.md#operator_binarybitwise_binary_bitwise_operators "AND OR XOR")  | Binary bitwise operators              | Integer                               | Integer                       | <!-- md:pssgen 2.1.0 --> |
| `>> <<`                                                                                   | Binary shift operators                | Integer                               | Integer                       | <!-- md:pssgen 1.0.0 --> |
| `&& ||`                                                                                   | Binary Boolean logical operators      | Boolean                               | Boolean                       | <!-- md:pssgen 2.0.0 --> |
| `< <= > >=`                                                                               | Binary relational operators           | Numeric                               | Boolean                       | <!-- md:pssgen 2.0.0 --> |
| `== !=`                                                                                   | Binary logical equality operators     | Any plain-data type or reference type | Boolean                       | <!-- md:pssgen 2.0.0 --> |
| `cast`, written as `(type) expression`                                                    | Data type conversion operator         | Numeric, Boolean, enum                | Casting type                  | <!-- md:pssgen 2.4.0 --> |
| `in`                                                                                      | Binary set membership operator        | Any plain-data type                   | Boolean                       | <!-- md:pssgen 1.0.0 --> |
| `[expression]`                                                                            | Index operator                        | Array, list, map                      | Same as element of collection | <!-- md:pssgen 2.2.0 --> |
| `[expression]`                                                                            | Bit-select operators                  | Integer                               | Integer                       | <!-- md:pssgen 2.2.0 --> |
| `[expression:expression]`                                                                 | Part-select operator                  | Integer                               | Integer                       | <!-- md:pssgen 2.4.0 --> |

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
| Operator                          | Associativity | Precedence    |
| :-------------------------------- | :-----------: | :-----------: |
| `()` `[]`                         | Left          | 1 (Highest)   |
| `cast`                            | Right         | 2             |
| `-` `!` `~` `&` `|` `^` (unary)   |               | 2             |
| `**`                              | Left          | 3             |
| `*` `/` `%`                       | Left          | 4             |
| `+` `-` (binary)                  | Left          | 5             |
| `<<` `>>`                         | Left          | 6             |
| `<` `<=` `>` `>=` `in`            | Left          | 7             |
| `==` `!=`                         | Left          | 8             |
| `&` (binary)                      | Left          | 9             |
| `^` (binary)                      | Left          | 10            |
| `|` (binary)                      | Left          | 11            |
| `&&`                              | Left          | 12            |
| `||`                              | Left          | 13            |
| `?:` (conditional operator)       | Right         | 14 (Lowest)   |

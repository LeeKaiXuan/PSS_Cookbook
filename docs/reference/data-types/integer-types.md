---
title: Integer Types
description: LRM 3.1 §7.2 Integer types
---

# Integer Types

## Bit {#datatypes_integertypes_bit}
<!-- md:pssgen 1.0.0 -->

`bit` is an integer data type with default properties: **unsigned**, **1-bit** width, **{0, 1}** domain.

### Declare a bit {#declare-a-bit}
```sv linenums="1"
bit singleBit;
```

### Declare **8-bit** wide `bit` type {#declare-8-bits-wide-bit-type}
Possible values determined by the bit width are **{0..(2^width^-1)}**
=== "single bound"
    ```sv linenums="1"
    bit [8] singleByte;     //  possible values: {0..255};
    ```

=== "dual bound"
    ```sv linenums="1"
    bit [7:0] singleByte;   //  possible values: {0..255};
    ```

    !!! note "lower bound must be `0`"
    !!! warning "**Dual bounds** are deprecated since LRM 2.0 and removed in LRM 3.1 (§7.2.1)"
        Use the single-bound form, `bit [8]`.
    !!! info "PSSGen"
        Dual bounds are an error since v3.1.0. Every version accepts the single-bound form.


### Declared with a specified value domain {#declared-with-specified-value-domain}
<!-- md:pssgen 2.4.0 -->

The values of the variable are within the intersection of the possible values by width and value domain.
```sv linenums="1"
bit [8] in [0, 1, 5]             singleByte;    //  value domain: {0, 1, 5}
bit [8] in [..2]                 singleByte;    //  value domain: {0, 1, 2}
bit [8] in [6..8]                singleByte;    //  value domain: {6, 7, 8}
bit [8] in [254..]               singleByte;    //  value domain: {254, 255}
bit [8] in [5, ..2, 6..8, 254..] singleByte;    //  value domain: {0, 1, 2, 5, 6, 7, 8, 254, 255}
```

!!! info "Default value"
    An uninitialized variable is `0`. Since LRM 3.1, if the value domain does not include `0`, the
    variable takes the smallest value of the domain instead (LRM 3.1 §7.2.1): `bit [8] in [6..8] singleByte;` starts as `6`.
    Up to LRM 3.0 the default value is `0` for every domain.

!!! tip
    Specifying a value domain is useful for random variables. The following examples are equivalent:
    === "value domain within declaration"
        ```sv linenums="1"
        rand bit [8] in [5, ..2, 6..8, 253..] singleByte;
        ```

    === "value domain within `constraint`"
        ```sv linenums="1"
        rand bit [8] singleByte;
        constraint {
            singleByte in [0..2, 5..8, 253..255];
        }
        ```

    An open-ended range (e.g., `..2` or `253..`) is legal in a value domain, but not in the range list of the `in` operator, where a range needs both bounds (LRM 3.1 §8.5.9).

!!! Success "PSSGen: supported domain forms"
    - <!-- md:pssgen 2.4.0 --> ranges, e.g., `[..2]`, `[6..8]`, `[254..]`
    - <!-- md:pssgen 3.1.0 --> single values, alone or together with ranges, e.g., `[0, 1, 5]`, `[5, ..2, 6..8, 254..]`

!!! info "PSSGen"
    The smallest value of the domain is the default value since v3.1.0.

## Integer {#datatypes_integertypes_integer}
<!-- md:pssgen 1.0.0 -->

`int` is an integer data type with default properties: **signed**, **32-bit** width, **{-2^31^..(2^31^-1)}** domain.

### Declare an integer {#declare-an-integer}
```sv linenums="1"
int int32;
```

!!! info "PSSGen"
    A plain `int` is 32 bits wide since v3.1.0. Earlier versions keep larger values, so a result
    that does not fit in 32 bits (e.g., `1 << 31`) differs between the versions.

### Declare **8-bit** wide `int` type {#declare-8-bits-wide-int-type}
Possible values determined by the bit width are **{-2^width-1^..(2^width-1^-1)}**
=== "single bound"
    ```sv linenums="1"
    int [8] int8;       //  possible values: {-128..127}
    ```

=== "dual bound"
    ```sv linenums="1"
    int [7:0] int8;     //  possible values: {-128..127}
    ```

    !!! note "lower bound must be `0`"
    !!! warning "**Dual bounds** are deprecated since LRM 2.0 and removed in LRM 3.1 (§7.2.1)"
        Use the single-bound form, `int [8]`.
    !!! info "PSSGen"
        Dual bounds are an error since v3.1.0. Every version accepts the single-bound form.

### Declared with a specified value domain {#declared-with-specified-value-domain_1}
<!-- md:pssgen 2.4.0 -->

The values of the variable are within the intersection of the possible values by width and value domain.
```sv linenums="1"
int [8] in [0, 1, 5]                  int8; //  value domain: {0, 1, 5}
int [8] in [..(-127)]                 int8; //  value domain: {-128, -127}
int [8] in [6..8]                     int8; //  value domain: {6, 7, 8}
int [8] in [126..]                    int8; //  value domain: {126, 127}
int [8] in [5, ..(-127), 6..8, 126..] int8; //  value domain: {-128, -127, 5, 6, 7, 8, 126, 127}
```

!!! info "Default value"
    An uninitialized variable is `0`. Since LRM 3.1, if the value domain does not include `0`, the
    variable takes the smallest value of the domain instead (LRM 3.1 §7.2.1): `int [8] in [6..8] int8;` starts as `6`.
    Up to LRM 3.0 the default value is `0` for every domain.

!!! tip
    Specifying a value domain is useful for random variables. The following examples are equivalent:
    === "value domain within declaration"
        ```sv linenums="1"
        rand int [8] in [5, ..(-127), 6..8, 126..] int8;
        ```

    === "value domain within `constraint`"
        ```sv linenums="1"
        rand int [8] int8;
        constraint {
            int8 in [-128..-127, 5..8, 126..127];
        }
        ```

    An open-ended range (e.g., `..(-127)` or `126..`) is legal in a value domain, but not in the range list of the `in` operator, where a range needs both bounds (LRM 3.1 §8.5.9).

!!! Success "PSSGen: supported domain forms"
    - <!-- md:pssgen 2.4.0 --> ranges, e.g., `[..(-127)]`, `[6..8]`, `[126..]`
    - <!-- md:pssgen 3.1.0 --> single values, alone or together with ranges, e.g., `[0, 1, 5]`, `[5, ..(-127), 6..8, 126..]`

!!! info "PSSGen"
    The smallest value of the domain is the default value since v3.1.0.

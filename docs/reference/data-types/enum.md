---
title: Enum
description: LRM 3.1 §7.5 Enumeration types
---

# Enum {#enum}
<!-- md:pssgen 1.0.0 -->

An `enum` is a type whose values are a set of named integer constants (items).

- An item without a value is the previous item + 1. The first item defaults to `0`.
- Values need not be contiguous or ascending, and may be negative. No two items may share a value.
- An uninitialized variable is the first declared item, not the item with value `0`.

```sv linenums="1"
enum color_e  { RED, GREEN, BLUE };          //  RED: 0, GREEN: 1, BLUE: 2
enum gap_e    { A, B = 5, C, D = -2 };       //  A: 0, B: 5, C: 6, D: -2
enum mode_e   { HIGH = 5, LOW = 0 };

mode_e mode;                                 //  mode: HIGH
```

???+ failure "Illegal enum"
    ```sv linenums="1"
    enum dup_e { A = 1, B = 1 };  //  ILLEGAL (1)
    ```

    1.  Two items have the same value.

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> declaration, implicit and explicit values
    - <!-- md:pssgen 3.0.0 --> the first item as the default value

!!! info "PSSGen"
    - Before v3.0.0, an uninitialized enum variable is an error (`INTVAR-0001`).
    - Duplicate values are accepted without an error since v3.0.0, and since v2.4.0 when an implicit
      value repeats one (`{ A = 1, B = 0, C }`). The two items compare equal.

## Base type {#enum-base-type}
<!-- md:lrm 2.1 --> <!-- md:pssgen-unsupported -->

`: <integer type>` after the name sets the width and signedness of the item values.

```sv linenums="1"
enum opcode_e : bit [2] { NOP, LD, ST, JMP };          //  JMP: 3
enum level_e  : int [4] { NEG = -8, ZERO = 0, POS = 7 };
```

???+ failure "Illegal base type"
    ```sv linenums="1"
    enum small_e : bit [2] { A = 3, B };         //  ILLEGAL (1)
    enum small_e : bit [2] { A = -1 };           //  ILLEGAL (2)
    enum small_e : int in [1..10] { A = 1 };     //  ILLEGAL (3)
    ```

    1.  `A` is the largest `bit [2]` value, so `B` has no value left.
    2.  An unsigned base type has no negative value.
    3.  A base type cannot have a value domain.

## Reference and cast {#enum-reference-and-cast}
<!-- md:pssgen 2.4.0 -->

An item is referenced as `<type>::<item>`. Where the expected type is the enum type, e.g., on the
right of an assignment or in `==`, the item name alone is enough. Casts convert between an enum and
`int`, `bit`, `bool` or another enum (LRM 3.1 §7.12).

```sv linenums="1"
enum config_modes_e { UNKNOWN, MODE_A = 10, MODE_B = 20 };

config_modes_e m;
config_modes_e n = config_modes_e::MODE_B;   //  n: MODE_B
m = MODE_A;                                  //  m: UNKNOWN -> MODE_A
int  v  = (int) m;                           //  v: 10
m = (config_modes_e) 20;                     //  m: MODE_A -> MODE_B
bool nz = (bool) config_modes_e::UNKNOWN;    //  nz: false
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    A value to an enum or to `bool`, e.g., `(config_modes_e) 20`, `(bool) config_modes_e::UNKNOWN`

## Random {#enum-random}
<!-- md:pssgen 3.0.0 -->

A `rand` enum takes only its items, and a constraint narrows them further.

```sv linenums="1"
enum config_modes_e { UNKNOWN, MODE_A = 10, MODE_B = 20, MODE_C = 35, MODE_D = 40 };

rand config_modes_e mode;
constraint mode != UNKNOWN;    //  MODE_A, MODE_B, MODE_C or MODE_D
```

!!! info "PSSGen"
    Before v3.0.0, a `rand` enum takes any integer value, not only its items.

## Value domain {#enum-value-domain}
<!-- md:pssgen-unsupported -->

`in [...]` after the type name restricts a variable to some items. When randomized, the domain acts
as a constraint. An uninitialized variable is the first declared item inside the domain.

```sv linenums="1"
rand config_modes_e in [MODE_A..MODE_C] modeAC;   //  MODE_A, MODE_B or MODE_C
rand config_modes_e in [..MODE_B]       modeUB;   //  UNKNOWN, MODE_A or MODE_B
rand config_modes_e in [MODE_B..]       modeBD;   //  MODE_B, MODE_C or MODE_D
     config_modes_e in [MODE_C, MODE_A] modeCA;   //  modeCA: MODE_A
```

!!! info "Default value"
    The first item inside the domain as the default is new in LRM 3.1.

## Extend {#enum-extend}
<!-- md:pssgen-unsupported -->

`extend enum` adds items. Their values follow the same rules, as if they were appended to the
declaration (LRM 3.1 §17.2.4).

```sv linenums="1"
enum color_e { RED, GREEN };
extend enum color_e { BLUE };   //  BLUE: 2
```

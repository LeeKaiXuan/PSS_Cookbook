---
title: Struct
description: LRM 3.1 §7.8 Structs
---

# Struct {#struct}
<!-- md:pssgen 1.0.0 -->

A `struct` groups data fields. An uninitialized field keeps its own default value.

```sv linenums="1"
struct cfg_s {
    int size;
    int gap = 7;
}

cfg_s cfg;         //  cfg.size: 0, cfg.gap: 7
cfg.size = 3;      //  cfg.size: 0 -> 3
```

???+ failure "Illegal struct"
    ```sv linenums="1"
    action sub { }

    struct pkt_s {
        sub s1;          //  ILLEGAL (1)
        exec body { }    //  ILLEGAL (2)
    }
    ```

    1.  A field must be of a data type, not an action or a component.
    2.  A struct cannot have the `exec` kinds `body`, `init_down` and `init_up`.

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> fields, with or without an initial value
    - <!-- md:pssgen 3.0.0 --> the default value of a field without an initial value

!!! info "PSSGen"
    A field of an action or a component type is accepted without an error.

## Struct literal {#struct-literal}
<!-- md:pssgen-unsupported -->

`{.<field> = <expression>, ...}` sets fields by name, in any order. A field that is not listed gets
its default value.

```sv linenums="1"
struct point_s { int x; int y; }
struct shape_s { point_s pos; int size; }

point_s pA = {.x = 1, .y = 2};                    //  pA:   {.x = 1, .y = 2}
point_s pB = {.y = 2};                            //  pB:   {.x = 0, .y = 2}
shape_s box = {.pos = {.x = 1, .y = 2}, .size = 3};
bool    same = pB == {.x = 0, .y = 2};            //  same: true
```

!!! Warning "List every field that has an initial value"
    For a field such as `int gap = 7`, the LRM is not clear about the value when the literal leaves it
    out: `7` (LRM 3.1 §4.8.4) or `0` (LRM 3.1 §8.4.2).

???+ failure "Illegal literal"
    ```sv linenums="1"
    point_s pA = {.x = 1, .x = 2};    //  ILLEGAL (1)
    point_s pB = {.z = 1};            //  ILLEGAL (2)
    ```

    1.  A field is listed twice.
    2.  `point_s` has no field `z`.

## Assign and compare {#struct-assign-and-compare}
<!-- md:pssgen 2.4.0 -->

`=` copies every field, and `==` compares every field. Both sides must be of the same struct type,
except that `=` also takes a [derived struct](#struct-inheritance) on the right.

```sv linenums="1"
point_s pA;
point_s pB;
bool    same;

exec post_solve {
    pA.x = 1;
    pB   = pA;            //  pB.x: 0 -> 1
    pB.x = 9;             //  pB.x: 1 -> 9, pA.x: 1
    same = (pA == pB);    //  same: false
}
```

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 2.4.0 --> `=`
    - <!-- md:pssgen 3.0.0 --> `==`, `!=`

!!! info "PSSGen"
    Two different struct types are accepted without an error: `=` copies the fields with the same
    name, and `==` is `false`.

## Random {#struct-random}
<!-- md:pssgen 1.0.0 -->

Only a `rand` field of a `rand` struct is randomized (LRM 3.1 §13.4.1). A constraint may stand in
the struct or where the struct is used.

```sv linenums="1"
struct pkt_s {
    rand bit [4] len;
    rand bit [4] pad;
    bit [4]      id;
    constraint len + pad == 12;
}

action send {
    rand pkt_s pktA;                    //  pktA.len, pktA.pad: random, pktA.id: 0
    pkt_s      pktB;                    //  pktB: nothing is random
    constraint pktA.len in [3, 5];      //  (len, pad): (3, 9) or (5, 7)
}
```

A struct may also have `pre_solve` and `post_solve` blocks, which work as in an action.

!!! Failure "<!-- md:pssgen-unsupported -->"
    `exec` blocks in a struct

## Inheritance {#struct-inheritance}
<!-- md:pssgen-unsupported -->

`struct <name> : <base>` takes over the members of the base struct (LRM 3.1 §17.1):

| Same name in both | Result |
| :---------------- | :----- |
| Field, named `constraint` | The derived one hides the base one. A hidden field is `super.<field>`. |
| `exec` block of the same kind | The derived one replaces the base one. `super;` runs the base one. |
| Unnamed `constraint` | Both apply. |

```sv linenums="1"
struct base_s {
    rand bit [4] len;
    int          sum;
    constraint len_c { len < 4; }
    constraint len != 0;
    exec post_solve { sum = len; }
}

struct derived_s : base_s {
    rand bit [4] pad;
    constraint len_c { len > 10; }                //  len: 11..15
    exec post_solve { super; sum = sum + pad; }   //  sum: len + pad
}
```

A derived struct can be assigned to a base struct, which copies only the base fields. The reverse is
illegal.

## Extend {#struct-extend}
<!-- md:pssgen-unsupported -->

`extend struct` adds members to a struct that is already declared (LRM 3.1 §17.2.3):

```sv linenums="1"
struct pkt_s { rand bit [4] len; }

extend struct pkt_s {
    rand bit [4] pad;
    constraint pad == len;
}
```

---
title: Action Attribute Initialization
description: LRM 3.1 §11.3.1.2 Action attribute initialization
---

# Action Attribute Initialization {#action-attribute-initialization}
<!-- md:lrm 3.1 --> <!-- md:pssgen 3.1.0 -->

`{.<attribute> = <expression>, ...}` sets the attributes of a sub-action when it is traversed:

```sv linenums="1"
action sub {
    int val = 1;
}

action top {
    sub s1;

    activity {
        s1 {.val = 3};                  //  by handle, val: 1 -> 3
        do sub {.val = 4};              //  by type,   val: 1 -> 4
        do sub;                         //  val: 1
        repeat (i : 3) {
            do sub {.val = i};          //  val: 0, then 1, then 2
        }
    }
}
```

## At the declaration {#initialize-at-the-declaration}
<!-- md:pssgen 3.1.0 -->

A list on the handle declaration applies first, then the list on the traversal:

```sv linenums="1"
action sub {
    int a;
    int b;
}

action top {
    sub s1 {.a = 1, .b = 2};

    activity {
        s1 {.a = 3};    //  a: 1 -> 3, b: 2
    }
}
```

## With a constraint {#initialize-with-a-constraint}
<!-- md:pssgen 3.1.0 -->

The list is applied before `pre_solve` and the randomization, so constraints see the new values.
It comes before `with`:

```sv linenums="1"
action sub {
    int          max;
    rand bit [8] size;
    constraint size <= max;
}

action top {
    activity {
        do sub {.max = 4} with { size > 2; };    //  size: 3 or 4
    }
}
```

!!! Warning "A `rand` attribute does not keep its initial value"
    The solver overwrites it (LRM 3.1 §13.4.12). Use `with { size == 4; }` instead.

## Attribute paths {#initialize-attribute-paths}
<!-- md:pssgen 3.1.0 -->

- The left side may be a path into a struct, e.g., `.cfg.size = 4`.
- The right side may use the attributes of the containing action, including its `rand` ones. If the
  sub-action has an attribute with the same name, write `this.` before it.

```sv linenums="1"
action sub {
    int val = 1;
}

action top {
    rand bit [4] val;

    activity {
        do sub {.val = this.val};    //  val of top
    }
}
```

???+ failure "Illegal initialization"
    ```sv linenums="1"
    action top {
        rand bit [4] val;
        sub s1, s2;
        sub arr[2];

        activity {
            do sub {.val = val};      //  ILLEGAL (1)
            s1;
            s2 {.val = s1.val};       //  ILLEGAL (2)
            arr {.val = 3};           //  ILLEGAL (3)
        }
    }
    ```

    1.  `val` is found in `sub` first, and an attribute of the sub-action is not allowed on the right
        side. Write `this.val`.
    2.  An attribute of another sub-action is not allowed either. Declare `val` of `sub` as `rand` and
        use `s2 with { val == s1.val; };`.
    3.  A whole array cannot be initialized, only its elements, e.g., `arr[0] {.val = 3};`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    An element of an [action handle array](action-handle-array-traversal.md), e.g., `arr[0] {.val = 3};`

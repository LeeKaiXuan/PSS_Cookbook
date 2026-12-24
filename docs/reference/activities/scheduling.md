---
title: Action Scheduling
description: LRM 3.1 §11.3 Action scheduling statements
---

# Action Scheduling

The examples use an action `sub` with a field `rand bit [8] val;`.

| Statement | Order of the statements in it |
| :-------- | :---------------------------- |
| [`sequence`](#sequence) | One after another. |
| [`parallel`](#parallel) | All start together. None waits for another one. |
| [`schedule`](#schedule) | The tool chooses. They may overlap. |

After each block, the activity goes on when everything in the block is complete.

## Traverse an action {#traverse}
<!-- md:pssgen 1.0.0 -->

Each traversal randomizes the action and runs it (LRM 3.1 §11.3.1).

```sv linenums="1"
action top {
    sub s1;

    activity {
        s1;                              //  by handle
        do sub;                          //  by type
        do sub with { val == 1; };       //  with a constraint
        first: do sub;                   //  by type, with a label
        do sub with { val == first.val; };
    }
}
```

See also [`with`](../constraints/index.md#constraint-with) and
[Action Attribute Initialization](action-attribute-initialization.md).

???+ failure "Illegal traversal"
    ```sv linenums="1"
    activity {
        if (s1.val > 0) { do sub; }    //  ILLEGAL (1)
        s1;
        s1;                            //  ILLEGAL (2)
    }
    ```

    1.  The fields of `s1` have no value before `s1` is traversed.
    2.  A handle can be traversed only once in a block and the blocks in it. Use a second handle or `do`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    Reading a field through a label, e.g., `first.val`. Use a handle instead.

!!! info "PSSGen"
    Traversing a handle twice is not reported.

## `sequence` {#sequence}
<!-- md:pssgen 1.0.0 -->

The default in an `activity`. The keyword is optional (LRM 3.1 §11.3.3).

```sv linenums="1"
activity {
    do A;
    { do B; do C; }
    sequence { do D; do E; }    //  A, B, C, D, E
}
```

## `parallel` {#parallel}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
activity {
    parallel {
        do A;
        { do B; do C; }    //  B starts together with A
    }
    do D;                  //  after A and C are complete
}
```

It is illegal if one branch must wait for another one, e.g., for its output or for a resource
(LRM 3.1 §11.3.4).

## `schedule` {#schedule}
<!-- md:pssgen 1.0.0 -->

Every statement runs, in any order that the other scheduling rules allow (LRM 3.1 §11.3.5).

```sv linenums="1"
activity {
    do A;            //  first
    schedule {
        do B;        //  B and C in any order
        do C;
    }
    do D;            //  last
}
```

A block in it keeps its own order:

```sv linenums="1"
activity {
    schedule {
        { do A; do B; }    //  A before B
        { do C; do D; }    //  C before D
    }
}
```

So does a loop:

```sv linenums="1"
activity {
    schedule {
        repeat (2) { do A; }
        do B;                   //  before, between or after the two A
    }
}
```

Put a sub-action that uses the value of another one in the same block:

```sv linenums="1"
sub s1, s2;

activity {
    schedule {
        {
            s1 with { val == 1; };
            s2 with { val == s1.val + 1; };    //  after s1
        }
        do C;
    }
}
```

!!! info "PSSGen"
    The actions never overlap, and only the order of the branches is random. With the `repeat` above, the
    result is A, A, B or B, A, A, but never A, B, A.

## Continue early {#join}
<!-- md:pssgen-unsupported -->

A `join` after `parallel` or `schedule` lets the next statement start before the block is complete
(LRM 3.1 §11.3.6):

| Specifier | The next statement waits for |
| :-------- | :--------------------------- |
| `join_branch(L1, L2)` | The branches with these labels |
| `join_select(n)` | `n` branches that the tool chooses in advance |
| `join_first(n)` | The first `n` branches that complete at run time |
| `join_none` | Nothing |

```sv linenums="1"
activity {
    schedule join_branch(L1) {
        L1: do A;
        L2: do B;
    }
    do C;    //  after A, B may still be running
}
```

!!! info "PSSGen"
    A `join` after `schedule` is accepted but has no effect: the next statement always comes after the
    whole block.

## `atomic` {#atomic}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

Keeps the block together: an action outside may wait for the whole block or the block for it, but not
for a part of the block (LRM 3.1 §11.3.7).

```sv linenums="1"
activity {
    schedule {
        atomic { do A; do B; }
        do C;                     //  never A, then C, then B
    }
}
```

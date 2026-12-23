---
title: Flow Objects
description: LRM 3.1 §9.3 Flow objects
---

# Flow Objects {#flow-object}

A flow object is data that one action gives to another. The kind decides the order of the two actions
(LRM 3.1 §9.3):

| Kind | Order | Writers | Readers |
| :--- | :---- | :------ | :------ |
| [`buffer`](#buffer) | The writer ends before a reader starts | 1 | Any number |
| [`stream`](#stream) | Both start at the same time | 1 | 1 |
| [`state`](#state) | A writer never runs at the same time as another writer or a reader | One after another | Any number |

## `buffer` {#buffer}
<!-- md:pssgen 3.1.0 -->

E.g., data in a memory.

```sv linenums="1"
buffer data_b {
    rand bit [8] size;
}

component pss_top {
    pool data_b data_p;    //  holds the objects
    bind data_p *;         //  for all the actions, also in sub-components

    action write { output data_b dst; }
    action read  { input  data_b src; }

    action top {
        activity {
            do write with { dst.size == 7; };
            do read;       //  src.size: 7
        }
    }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    - `pool`, and `bind` in a component. Leave out lines 6 and 7, and the example works.
    - A buffer that inherits, e.g., `buffer data_b : base_s { }`

!!! info "PSSGen"
    Before v3.1.0, `read` does not get the object of the `write` before it.

An action can have both:

```sv linenums="1"
action copy {
    input  data_b src;
    output data_b dst;
    constraint dst.size == src.size;
}
```

A field that is not `rand` is set in `post_solve` of the writer:

```sv linenums="1"
action write {
    output data_b dst;
    exec post_solve { dst.addr = 100; }
}
```

### Choose the writer {#flow-bind}
<!-- md:pssgen 3.1.0 -->

If there are several writers, a reader can get the object of any of them. `bind` in the activity
selects one (LRM 3.1 §11.9):

```sv linenums="1"
action top {
    write w1, w2;
    read  r;

    activity {
        w1 with { dst.size == 1; };
        w2 with { dst.size == 2; };
        r;                     //  src.size: 1
        bind w1.dst r.src;
    }
}
```

!!! info "PSSGen"
    - Without `bind`, a reader usually gets the object of the last writer. If the activity runs the same
      handles in a loop, it can be an older one.
    - With `bind` in a loop, e.g., `repeat (3) { w; r; bind w.dst r.src; }`, every round gets the same
      values, even if a `with` asks for another value in each round, and there is no error (v3.1.1).
      Put `w`, `r` and `bind` in an action of their own, and repeat this action.
    - With `bind`, or if the tool adds the writer, the `rand` fields of the object are chosen again after
      the `post_solve` of the writer. A value that `post_solve` calculates from them, e.g., a checksum, is
      then wrong, and there is no error (v3.1.1). Use a constraint in the object instead:
      `constraint sum == a + b;`.
    - A constraint on a reader, e.g., `do read with { src.size == 9; };`, does not change the writer
      before it. If the value does not fit, one more writer is added. Put the constraint on the writer.

### Array of inputs {#flow-array}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
action merge {
    input data_b src[2];
}

action top {
    write w1, w2;
    merge m;

    activity {
        w1;
        w2;
        m;
        bind w1.dst m.src[0];
        bind w2.dst m.src[1];
    }
}
```

### Output of a compound action {#flow-compound}
<!-- md:pssgen-unsupported -->

The compound action passes on the object of a sub-action (LRM 3.1 §11.10):

```sv linenums="1"
action wrap {
    output data_b dst;
    write w;

    activity {
        w;
        bind dst w.dst;
    }
}
```

## Missing action {#flow-inference}
<!-- md:pssgen 3.1.0 -->

If an input has no writer in the activity, the tool adds an action that writes it
(LRM 3.1 §14.1):

```sv linenums="1"
action top {
    activity {
        do read;    //  runs write, then read
    }
}
```

## `stream` {#stream}
<!-- md:pssgen-unsupported -->

E.g., data on a bus.

```sv linenums="1"
stream data_t {
    rand bit [8] size;
}

component pss_top {
    pool data_t data_p;
    bind data_p *;

    action send    { output data_t dst; }
    action receive { input  data_t src; }

    action top {
        activity {
            parallel {
                do send;
                do receive;
            }
        }
    }
}
```

## `state` {#state}
<!-- md:pssgen-unsupported -->

E.g., the power mode. The pool holds one object, the current state. An action reads it with `input`,
and replaces it with `output`.

```sv linenums="1"
enum mode_e { OFF, ON };

state power_s {
    rand mode_e mode;
    constraint initial -> mode == OFF;    //  the first state
}

component pss_top {
    pool power_s power_p;
    bind power_p *;

    action turn_on {
        input  power_s cur;
        output power_s nxt;
        constraint cur.mode == OFF;
        constraint nxt.mode == ON;
    }

    action send {
        input power_s cur;
        constraint cur.mode == ON;
    }

    action top {
        activity { do send; }    //  runs turn_on, then send
    }
}
```

`initial` is `true` for the state before the first `output`. `prev` is the state before this one:

```sv linenums="1"
state power_s {
    rand mode_e mode;
    constraint !initial -> mode != prev.mode;
}
```

## `pool`, `bind` {#flow-pool}
<!-- md:pssgen-unsupported -->

Actions can exchange an object only if both fields are bound to the same pool (LRM 3.1 §13.4.5).

Only for the actions of some sub-components:

```sv linenums="1"
component pss_top {
    uart_c uart0, uart1, uart2;

    pool data_b data_p;
    bind data_p {uart0.*, uart1.*};    //  not uart2
}
```

For one field of an action. This wins over `*`:

```sv linenums="1"
component pss_top {
    pool data_b tx_p;
    pool data_b rx_p;

    bind tx_p {write.dst, send.src};
    bind rx_p {receive.dst, read.src};
}
```

If a component and its sub-component both `bind` with `*`, the upper component wins.

## Illegal flow objects {#flow-illegal}

???+ failure "Illegal flow object"
    ```sv linenums="1"
    action hold { data_b b; }        //  ILLEGAL (1)

    action late {
        write w;
        read  r;
        activity {
            r;
            w;
            bind w.dst r.src;        //  ILLEGAL (2)
        }
    }

    action twice {
        write w1, w2;
        read  r;
        activity {
            w1;
            w2;
            r;
            bind w1.dst r.src;
            bind w2.dst r.src;       //  ILLEGAL (3)
        }
    }

    action differ {
        write w;
        read  r;
        activity {
            w with { dst.size == 1; };
            r with { src.size == 2; };
            bind w.dst r.src;        //  ILLEGAL (4)
        }
    }
    ```

    1.  A `buffer` field in an action needs `input` or `output`.
    2.  The writer must end before the reader starts.
    3.  A buffer has only one writer.
    4.  Both have the same object, so `size` cannot be 1 and 2.

    Also illegal: `bind` of two different types, an input that no action can write, and an exchange
    without a [`pool`](#flow-pool).

!!! info "PSSGen"
    - An exchange without a `pool` is accepted.
    - Before v3.1.0, (1) to (4) are accepted too.

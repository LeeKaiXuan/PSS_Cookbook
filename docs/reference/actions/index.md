---
title: Actions
description: LRM 3.1 §9.2 Actions
---

# Actions

An action is one step of a test. It is declared in a component.

| Kind | Has | Runs |
| :--- | :-- | :--- |
| [Atomic](#atomic-action) | `exec body` | Its own code |
| [Compound](#compound-action) | `activity` | Other actions |

## Atomic action {#atomic-action}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
component pss_top {
    action write {
        rand bit [8] size;     //  chosen by the solver
        int          total;    //  set in an exec block
        constraint size > 0;

        exec post_solve { total = size * 2; }

        //  the generated code
        exec body SV = """
            write({{size}}, {{total}});
        """;
    }
}
```

See [Constraints](../constraints/index.md) and [Exec Blocks](../exec/index.md).

## Compound action {#compound-action}
<!-- md:pssgen 1.0.0 -->

An `activity` runs other actions, by handle or by type. A field of the compound action can be passed
down in a [`with`](../constraints/index.md#constraint-with):

```sv linenums="1"
action sub {
    rand bit [4] val;
}

action top {
    rand bit [4] max;
    sub s1;                              //  action handle

    activity {
        s1 with { val <= max; };         //  by handle
        do sub with { val == max; };     //  by type
    }
}
```

A compound action may run other compound actions:

```sv linenums="1"
action pair {
    activity { do A; do B; }
}

action top {
    activity {
        repeat (2) { do pair; }    //  A, B, A, B
        do C;
    }
}
```

See [Action Scheduling](../activities/scheduling.md) and
[Activity Control Flow](../activities/control-flow.md).

???+ failure "Illegal action"
    ```sv linenums="1"
    action top {
        activity { do sub; }
        exec body SV = """ ... """;    //  ILLEGAL (1)
    }
    ```

    1.  An action has either an `activity` or an `exec body`, not both (LRM 3.1 §9.2.1). Move the code
        to an action of its own.

!!! info "PSSGen"
    Before v3.1.0 an action with both is accepted.

## Action of another component {#action-of-component}
<!-- md:pssgen 1.0.0 -->

Write `<component>::<action>`. The component must be instantiated in the component of the action that
runs it, or below (LRM 3.1 §9.1.5).

```sv linenums="1"
component uart_c {
    action write { }
}

component usb_c {
    action write { }
}

component pss_top {
    uart_c uart;
    usb_c  usb;

    action top {
        uart_c::write w;

        activity {
            w;
            do usb_c::write;
        }
    }
}
```

### `comp` {#action-comp}
<!-- md:pssgen 3.0.0 -->

`comp` is the component instance that runs the action. If there are several instances, one of them is
chosen at random, unless a constraint selects one:

```sv linenums="1"
component uart_c {
    int id;

    action send {
        int port;
        exec post_solve { port = comp.id; }    //  read a component field
    }
}

component pss_top {
    uart_c u0, u1;
    exec init_up { u0.id = 1; u1.id = 2; }

    action top {
        activity {
            //  port: 1 or 2
            do uart_c::send;

            //  port: 2
            do uart_c::send with { comp == this.comp.u1; };
        }
    }
}
```

???+ failure "Illegal component"
    ```sv linenums="1"
    component bus_c {
        action write { }
    }

    component pss_top {
        action top {
            activity { do bus_c::write; }    //  ILLEGAL (1)
        }
    }
    ```

    1.  `pss_top` has no instance of `bus_c`.

!!! info "PSSGen"
    - An action of a component without an instance is accepted, and runs on `pss_top`.
    - v3.0.0 always chooses the first instance instead of a random one.

## Inheritance {#action-inheritance}
<!-- md:pssgen-unsupported -->

`action <name> : <base>` takes over the members of the base action. The rules for members with the
same name are the same as for a [struct](../data-types/struct.md#struct-inheritance).

```sv linenums="1"
action base_a {
    rand bit [4] len;
    constraint len > 0;
}

action short_a : base_a {
    constraint len < 10;    //  len: 1..9
}
```

### `abstract` {#abstract-action}
<!-- md:pssgen-unsupported -->

An abstract action is only a base for other actions. It cannot be run, and it may also be declared in a
package (LRM 3.1 §9.2.3.3).

```sv linenums="1"
package my_pkg {
    abstract action base_a {
        rand bit [4] len;
    }
}

component pss_top {
    import my_pkg::*;

    action send_a : base_a { }

    action top {
        activity { do send_a; }
    }
}
```

???+ failure "Illegal abstract"
    ```sv linenums="1"
    action plain_a { }
    abstract action base_a : plain_a { }    //  ILLEGAL (1)

    action top {
        activity { do base_a; }             //  ILLEGAL (2)
    }
    ```

    1.  The base of an abstract action must be abstract too.
    2.  An abstract action cannot be run.

### `override` {#override-action}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

Replaces an action of the base component. An activity that names the base action runs the one of the
actual component. The new action inherits from the one it replaces (LRM 3.1 §9.2.2).

```sv linenums="1"
component base_c {
    action send { }
}

component uart_c : base_c {
    override action send { }
}

component pss_top {
    uart_c uart;

    action top {
        activity { do base_c::send; }    //  runs uart_c::send
    }
}
```

---
title: Components
description: LRM 3.1 §9.1 Components
---

# Components {#component}
<!-- md:pssgen 1.0.0 -->

A component holds the actions, the data and the functions of one part of the system, e.g., a UART.

```sv linenums="1"
component uart_c {
    int id;

    action send { }
}
```

The tool creates one instance of the root component, `pss_top`, and everything in it. A tool may let
you choose another root (LRM 3.1 §9.1.4).

## Instances {#component-instance}
<!-- md:pssgen 1.0.0 -->

The components form a tree under `pss_top`. An action can run only if its component has an instance.

One or more instances:

```sv linenums="1"
component pss_top {
    uart_c uart;
    spi_c  spi0, spi1;
}
```

An array of instances:

```sv linenums="1"
component pss_top {
    uart_c uarts[3];

    exec init_down {
        foreach (uarts[i]) uarts[i].id = i;    //  id: 0, 1, 2
    }
}
```

!!! info "PSSGen"
    `foreach` in an `exec` block needs v2.0.0.

A two-dimensional array:

```sv linenums="1"
component pss_top {
    uart_c uarts[2][2];

    exec init_down { uarts[1][0].id = 10; }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    A two-dimensional array of instances

An instance inside another component:

```sv linenums="1"
component soc_c {
    uart_c uart;
}

component pss_top {
    soc_c soc;

    exec init_down { soc.uart.id = 3; }
}
```

## Fields {#component-field}
<!-- md:pssgen 3.0.0 -->

The configuration of the component. An action reads it with
[`comp`](../actions/index.md#action-comp), also in a constraint:

```sv linenums="1"
component uart_c {
    int max = 4;

    action send {
        rand bit [4] len;
        int          limit;

        constraint len < comp.max;               //  len: 0..3
        exec post_solve { limit = comp.max; }    //  limit: 0 -> 4
    }
}
```

A field is set by a constant in its declaration, or by an
[`init_down` or `init_up`](../exec/index.md#exec-init) block, which wins:

```sv linenums="1"
component uart_c {
    int           id;                         //  id: 0
    string        name = "uart";
    array<int, 3> baud = {10, 20, 30};
    int           size = 1;

    exec init_down { size = 2; }              //  size: 1 -> 2
}
```

After that, the fields cannot change.

A struct field, as a [literal](../data-types/struct.md#struct-literal) or member by member:

```sv linenums="1"
component uart_c {
    cfg_s cfgA = {.x = 1, .y = 2};
    cfg_s cfgB;

    exec init_down { cfgB.x = 1; cfgB.y = 2; }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    A struct literal, e.g., `cfgA` above. Use the form of `cfgB`.

### `static const` {#component-static-const}
<!-- md:pssgen 3.0.0 -->

A constant of the component type. It needs no instance, and is read without `comp`:

```sv linenums="1"
component uart_c {
    static const int MAX = 8;

    action send {
        int size;
        exec post_solve { size = MAX; }          //  size: 0 -> 8
    }
}

component pss_top {
    uart_c uart;

    action top {
        int size;
        exec post_solve { size = uart_c::MAX; }  //  size: 0 -> 8
    }
}
```

As a bit width:

```sv linenums="1"
component uart_c {
    static const int WIDTH = 8;

    action send {
        rand bit [WIDTH] data;
    }
}
```

!!! info "PSSGen"
    A bit width needs v3.1.0.

### `mutable` {#component-mutable}
<!-- md:lrm 3.1 -->
<!-- md:pssgen 3.1.0 -->

A field that an action can change while the test is solved, e.g., in `post_solve`
(LRM 3.1 §9.1.6):

```sv linenums="1"
component uart_c {
    mutable int count;

    action send {
        exec post_solve { comp.count = comp.count + 1; }
    }
}
```

## Functions {#component-function}
<!-- md:pssgen 3.0.0 -->

A [function](../functions/index.md) of a component is called with `comp`:

```sv linenums="1"
component uart_c {
    function int twice(int x) { return x * 2; }

    action send {
        int size;
        exec post_solve { size = comp.twice(3); }    //  size: 0 -> 6
    }
}
```

## Names from outside {#component-namespace}
<!-- md:pssgen 1.0.0 -->

A type in a component is named `<component>::<type>`:

```sv linenums="1"
component uart_c {
    struct cfg_s { int speed; }
    action send { }
}

component pss_top {
    uart_c uart;

    action top {
        uart_c::cfg_s cfg;
        activity { do uart_c::send; }
    }
}
```

A component in a [package](../packages/index.md):

```sv linenums="1"
package my_pkg {
    component uart_c {
        action send { }
    }
}

component pss_top {
    my_pkg::uart_c uart;

    action top {
        activity { do my_pkg::uart_c::send; }
    }
}
```

### `import` {#component-import}
<!-- md:pssgen 3.1.0 -->

After `import`, the package name is not needed:

```sv linenums="1"
component pss_top {
    import my_pkg::*;
    uart_c uart;

    action top {
        activity { do uart_c::send; }
    }
}
```

## References {#component-ref}
<!-- md:pssgen 3.1.0 -->

`ref` points to an instance that is somewhere else in the tree. It is `null` until it is set
(LRM 3.1 §7.10).

```sv linenums="1"
component pss_top {
    uart_c     uart0, uart1;
    ref uart_c main;

    exec init_down { main = uart1; }

    action top {
        activity {
            do uart_c::send with { comp == this.comp.main; };    //  runs on uart1
        }
    }
}
```

### `instance ref` {#component-instance-ref}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

A reference that counts as an instance, so the actions of the component can run on it
(LRM 3.1 §9.1.5.3).

```sv linenums="1"
component hub_c {
    instance ref uart_c port;

    action run {
        activity { do uart_c::send; }    //  runs on pss_top.uart
    }
}

component pss_top {
    uart_c uart;
    hub_c  hub;

    exec init_down { hub.port = uart; }
}
```

## Inheritance {#component-inheritance}
<!-- md:pssgen-unsupported -->

`component <name> : <base>` takes over the members of the base component.

```sv linenums="1"
component base_c {
    int id;
    action reset { }
}

component uart_c : base_c {    //  has id and reset
    action send { }
}
```

To replace an action of the base, see [`override`](../actions/index.md#override-action).

## `pure component` {#pure-component}
<!-- md:pssgen 1.0.0 -->

A component with only functions, constants and other pure components, e.g., for registers. A tool can
handle a large number of them (LRM 3.1 §9.1.7).

```sv linenums="1"
pure component reg_c {
    function bit [32] read();
    function void write(bit [32] val);
}

component uart_c {
    reg_c regs[100];
}
```

## Illegal components {#component-illegal}

???+ failure "Illegal component"
    ```sv linenums="1"
    component uart_c {
        static const int MAX = 8;
        int              id  = 1;
        rand int         len;            //  ILLEGAL (1)
        int              num = id + 1;   //  ILLEGAL (2)
        uart_c           sub;            //  ILLEGAL (3)
        constraint id > 0;               //  ILLEGAL (4)

        struct data_s {
            rand int val;
            constraint val > id;         //  ILLEGAL (5)
        }

        action send {
            int a, b;
            exec post_solve {
                a = id;                  //  ILLEGAL (6)
                b = comp.MAX;            //  ILLEGAL (7)
            }
        }
    }

    pure component reg_c {
        int val;                         //  ILLEGAL (8)
        action read { }                  //  ILLEGAL (9)
    }
    ```

    1.  A component field cannot be `rand`.
    2.  The initial value must be a constant. Use `init_down`.
    3.  A component cannot contain itself.
    4.  A component cannot have constraints.
    5.  A struct cannot use a field of the component, only a `static const`.
    6.  Use `comp.id`.
    7.  A `static const` is read without `comp`.
    8.  A pure component can only have `static const` fields.
    9.  A pure component cannot have actions, `exec` blocks or instances of components that are not
        pure.

!!! info "PSSGen"
    - (2), (8) and (9) are accepted without an error.
    - (3) stops with a `StackOverflowError`.
    - Before v3.1.0, (7) is accepted too.

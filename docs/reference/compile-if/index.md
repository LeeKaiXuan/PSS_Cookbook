---
title: Conditional Compilation
description: LRM 3.1 §19 Conditional code processing
---

# Conditional Compilation {#compile}

## `compile if` {#compile-if}
<!-- md:pssgen-unsupported -->

Only one of the two blocks is compiled. The condition uses constants of a package
(LRM 3.1 §19.2):

```sv linenums="1"
package cfg_pkg {
    const bool DEBUG = true;
    const int  VER   = 2;
}

component pss_top {
    compile if (cfg_pkg::VER >= 2) {
        action start { rand bit [8] mode; }
    } else {
        action start { }
    }
}
```

=== "Action"
    ```sv linenums="1"
    action write {
        rand bit [32] addr;

        compile if (cfg_pkg::VER >= 2) {
            rand bit [4] burst;
        }
    }
    ```

=== "Struct"
    ```sv linenums="1"
    struct packet_s {
        rand bit [8] len;

        compile if (cfg_pkg::DEBUG) {
            int id;
        }
    }
    ```

=== "Constraint"
    ```sv linenums="1"
    constraint {
        compile if (cfg_pkg::DEBUG) {
            len == 1;
        } else {
            len in [1..64];
        }
    }
    ```

=== "Exec block"
    ```sv linenums="1"
    exec post_solve {
        compile if (cfg_pkg::DEBUG) {
            len = 1;
        }
    }
    ```

=== "Package"
    ```sv linenums="1"
    compile if (cfg_pkg::DEBUG) {
        const int LOOPS = 1;
    } else {
        const int LOOPS = 100;
    }
    ```

!!! info "PSSGen"
    Since v3.1.0, `compile if` is an error. Before that, both blocks can be compiled without a
    message, whatever the condition is.

### More than two cases {#compile-if-nested}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
compile if (cfg_pkg::VER == 1) {
    const int LANES = 1;
} else {
    compile if (cfg_pkg::VER == 2) {
        const int LANES = 4;
    } else {
        const int LANES = 8;
    }
}
```

## `compile has` {#compile-has}
<!-- md:pssgen-unsupported -->

`true` if a constant or type is declared **before** this line (LRM 3.1 §19.3).

=== "Default value"
    ```sv linenums="1"
    compile if (!(compile has (LANES))) {
        const int LANES = 4;      //  only if no file before sets LANES
    }
    ```

=== "Optional constant"
    ```sv linenums="1"
    compile if (compile has (cfg_pkg::FAST) && cfg_pkg::FAST) {
        const int LOOPS = 1;
    } else {
        const int LOOPS = 100;    //  also if cfg_pkg has no FAST
    }
    ```

=== "Type"
    ```sv linenums="1"
    compile if (compile has (dma_pkg::desc_s)) {
        const bool HAS_DMA = true;
    } else {
        const bool HAS_DMA = false;
    }
    ```

## `compile assert` {#compile-assert}
<!-- md:pssgen-unsupported -->

Stops with an error if the condition is `false`. The message is optional (LRM 3.1 §19.4):

```sv linenums="1"
compile assert (cfg_pkg::VER >= 2, "VER must be 2 or more");
compile assert (compile has (cfg_pkg::DEBUG));
```

!!! info "PSSGen"
    The condition is not checked: `compile assert (false);` gives no error.

## Illegal conditional compilation {#compile-illegal}

???+ failure "Illegal conditional compilation"
    ```sv linenums="1"
    struct limit_s { static const int MAX = 8; }

    compile if (limit_s::MAX == 8) {            //  ILLEGAL (1)
        const int A = 1;
    }

    compile if (cfg_pkg::VER == 1) {
        const int B = 1;
    } else compile if (cfg_pkg::VER == 2) {     //  ILLEGAL (2)
        const int B = 2;
    }

    component pss_top {
        action step { }
        action top {
            activity {
                compile if (cfg_pkg::DEBUG) {   //  ILLEGAL (3)
                    do step;
                }
            }
        }
    }
    ```

    1.  Only constants of a package, not of a struct, component or action.
    2.  `else` needs `{ }`. See [More than two cases](#compile-if-nested).
    3.  Not in an activity. Use `if`.

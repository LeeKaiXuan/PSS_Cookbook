---
title: Packages
description: LRM 3.1 §18.1 Packages
---

# Packages {#package}
<!-- md:pssgen 3.0.0 -->

A package groups types, constants, functions and components under one name.

```sv linenums="1"
package my_pkg {
    const int MAX = 8;
    enum      mode_e { SLOW, FAST };
    struct    cfg_s { int speed; }

    function int twice(int x) { return x * 2; }
}
```

The same package can be declared in several places, e.g., in several files. It has the members of all
of them:

```sv linenums="1"
package my_pkg { const int MIN = 1; }
package my_pkg { const int MAX = 8; }
```

Code that is not in a package is in the global one, and is visible everywhere.

!!! info "PSSGen"
    A package with only components works since v1.0.0, and with structs and functions since v2.0.0.

## Use a member {#package-member}

### With the package name {#package-qualified}
<!-- md:pssgen 3.0.0 -->

```sv linenums="1"
component pss_top {
    action send {
        my_pkg::cfg_s  cfg;
        my_pkg::mode_e mode;
        int            size;

        exec post_solve {
            size = my_pkg::MAX;
            mode = my_pkg::mode_e::FAST;
        }
    }
}
```

### `import` one member {#import-member}
<!-- md:pssgen 3.1.0 -->

```sv linenums="1"
component pss_top {
    import my_pkg::cfg_s;

    action send {
        cfg_s cfg;
    }
}
```

### `import` all the members {#import-all}
<!-- md:pssgen 3.1.0 -->

```sv linenums="1"
component pss_top {
    import my_pkg::*;

    action send {
        cfg_s cfg;
        int   size;
        exec post_solve { size = MAX; }
    }
}
```

## Where to `import` {#import-scope}
<!-- md:pssgen 3.1.0 -->

`import` comes first in a file, a package or a component, and is valid only there
(LRM 3.1 §18.1.3).

For a whole file:

```sv linenums="1"
import my_pkg::*;

component pss_top { ... }
```

In another package. A user of `b_pkg` does not get the members of `a_pkg`:

```sv linenums="1"
package a_pkg { const int A = 4; }

package b_pkg {
    import a_pkg::*;
    const int B = A + 1;    //  B: 5
}
```

## Same name {#name-conflict}
<!-- md:pssgen 3.1.0 -->

The search goes from the inside out. At each level, the first match wins (LRM 3.1 §18.3):

1. A declaration in the same component or package
2. `import my_pkg::MAX`
3. `import my_pkg::*`

```sv linenums="1"
package a_pkg { const int MAX = 1; }
package b_pkg { const int MAX = 2; }

component pss_top {
    import a_pkg::*;
    import b_pkg::MAX;

    action send {
        int valA, valB;
        exec post_solve {
            valA = MAX;           //  valA: 0 -> 2
            valB = a_pkg::MAX;    //  valB: 0 -> 1
        }
    }
}
```

An `import` in the component is found before the package around it:

```sv linenums="1"
package a_pkg { const int MAX = 1; }

package b_pkg {
    const int MAX = 2;

    component uart_c {
        import a_pkg::*;

        action send {
            int val;
            exec post_solve { val = MAX; }    //  val: 0 -> 1
        }
    }
}
```

`::` names the global one:

```sv linenums="1"
struct cfg_s { int num; }

component pss_top {
    import my_pkg::*;

    action send {
        cfg_s   cfgA;    //  my_pkg::cfg_s
        ::cfg_s cfgB;    //  the global cfg_s
    }
}
```

## Nested package {#nested-package}
<!-- md:pssgen 3.0.0 -->

These two are the same:

```sv linenums="1"
package my_lib {
    package util { const int MAX = 8; }
}
```

```sv linenums="1"
package my_lib::util { const int MAX = 8; }
```

```sv linenums="1"
exec post_solve { size = my_lib::util::MAX; }
```

`import my_lib::*;` does not import the members of `util`, only its name: `util::MAX`.

### Alias {#package-alias}
<!-- md:pssgen 3.1.0 -->

A short name for a package (LRM 3.1 §18.1.4):

```sv linenums="1"
component pss_top {
    import my_lib::util as ut;

    action send {
        int size;
        exec post_solve { size = ut::MAX; }
    }
}
```

## Core library {#core-library}
<!-- md:pssgen-unsupported -->

`std_pkg` is a package that comes with PSS (LRM 3.1 §21):

```sv linenums="1"
component pss_top {
    import std_pkg::*;
}
```

## Illegal packages {#package-illegal}

???+ failure "Illegal package"
    ```sv linenums="1"
    package my_pkg {
        const int A = B;           //  ILLEGAL (1)
        const int B = 1;
        int       num;             //  ILLEGAL (2)
        action send { }            //  ILLEGAL (3)
    }

    component pss_top {
        int id;
        import my_pkg::*;          //  ILLEGAL (4)
    }
    ```

    1.  A constant can only use constants that are declared before it.
    2.  Data in a package must be `const`.
    3.  Only an [`abstract`](../actions/index.md#abstract-action) action is allowed in a package.
    4.  `import` must come first.

???+ failure "Illegal name"
    ```sv linenums="1"
    package a_pkg { const int MAX = 1; }
    package b_pkg { const int MAX = 2; }
    package c_pkg { import a_pkg::*; }

    component uart_c {
        import a_pkg::MAX;
        import b_pkg::MAX;                      //  ILLEGAL (1)
    }

    component spi_c {
        import a_pkg::MAX;                      //  ILLEGAL (2)
        static const int MAX = 3;
    }

    component i2c_c {
        import a_pkg::*;
        import b_pkg::*;
        action send {
            int val;
            exec post_solve { val = MAX; }      //  ILLEGAL (3)
        }
    }

    component gpio_c {
        import c_pkg::*;
        action send {
            int val;
            exec post_solve { val = MAX; }      //  ILLEGAL (4)
        }
    }
    ```

    1.  The same name cannot be imported from two packages.
    2.  The component already has this name.
    3.  With two `*`, neither `MAX` is imported. Use `a_pkg::MAX`.
    4.  `c_pkg` has only imported `MAX`, so it is not a member of `c_pkg`.

!!! info "PSSGen"
    v3.0.0 accepts *Illegal package* (1) and *Illegal name* (2).

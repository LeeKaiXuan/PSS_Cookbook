---
title: Functions
description: LRM 3.1 §20.2 Functions
---

# Functions {#function}
<!-- md:pssgen 2.0.0 -->

```sv linenums="1"
function int twice(int x) {
    return x * 2;
}

action send {
    int size;
    exec post_solve { size = twice(3); }    //  size: 0 -> 6
}
```

A function is called from an [`exec` block](../exec/index.md) or from another function. For the
statements in it, see [Procedural Constructs](../procedural/index.md).

Without a return value, it is `void`:

```sv linenums="1"
function void add(list<int> vals, int x) {
    vals.push_back(x);
}

exec post_solve { add(vals, 7); }           //  vals: {} -> {7}
```

A returned value that is not needed is dropped with `(void)`:

```sv linenums="1"
exec post_solve { (void)twice(3); }
```

A function can call itself:

```sv linenums="1"
function int fact(int n) {
    if (n <= 1) return 1;
    return n * fact(n - 1);
}

exec post_solve { val = fact(5); }          //  val: 0 -> 120
```

## Where to declare {#function-scope}

| Declared in | Called with |
| :---------- | :---------- |
| Outside of everything | `twice(3)` |
| [Package](#package-function) | `my_pkg::twice(3)` |
| [Component](#instance-function) | `comp.next(3)` |
| [Component, `static`](#static-function) | `uart_c::twice(3)` |

### In a package {#package-function}
<!-- md:pssgen 2.0.0 -->

See [Packages](../packages/index.md).

```sv linenums="1"
package my_pkg {
    function int twice(int x) { return x * 2; }
}

component pss_top {
    action send {
        int size;
        exec post_solve { size = my_pkg::twice(3); }
    }
}
```

After `import my_pkg::*;`, the package name is not needed.

### In a component {#instance-function}
<!-- md:pssgen 3.0.0 -->

The function belongs to an instance, and can use its fields:

```sv linenums="1"
component uart_c {
    int base;

    function int next(int x) { return base + x; }

    action send {
        int addr;
        exec post_solve { addr = comp.next(1); }
    }
}
```

### `static` {#static-function}
<!-- md:pssgen-unsupported -->

The function belongs to the component type. It needs no instance, and cannot use the fields:

```sv linenums="1"
component uart_c {
    static function int twice(int x) { return x * 2; }

    action send {
        int size;
        exec post_solve { size = twice(3); }
    }
}

component pss_top {
    action top {
        int size;
        exec post_solve { size = uart_c::twice(3); }
    }
}
```

## Parameters {#function-parameter}
<!-- md:pssgen 2.0.0 -->

A number, `bool`, `string` or enum is copied. A struct or a collection is not, so the function changes
the original (LRM 3.1 §20.3.2):

```sv linenums="1"
function void put(cfg_s cfg, int x) {
    cfg.speed = x;
    x = 0;
}

exec post_solve {
    int num = 5;
    put(cfg, num);    //  cfg.speed: 0 -> 5, num: 5
}
```

### Default value {#default-parameter}
<!-- md:pssgen 2.0.0 -->

```sv linenums="1"
function int add(int x, int y = 100) { return x + y; }

exec post_solve {
    valA = add(3, 200);    //  valA: 0 -> 203
    valB = add(3);         //  valB: 0 -> 103
}
```

### `const` {#const-parameter}
<!-- md:lrm 3.0 -->
<!-- md:pssgen 3.1.0 -->

The function cannot change the parameter. Needed to pass a constant or a literal of a struct or a
collection (LRM 3.1 §20.2.3):

```sv linenums="1"
function int total(const array<int, 3> vals) { return vals.sum(); }

exec post_solve { val = total({4, 5, 6}); }    //  val: 0 -> 15
```

## Return types {#return-type}
<!-- md:pssgen 2.0.0 -->

A list:

```sv linenums="1"
function list<int> count_to(int num) {
    list<int> vals;
    repeat (i : num) vals.push_back(i);
    return vals;
}

exec post_solve { vals = count_to(3); }     //  vals: {} -> {0, 1, 2}
```

A struct:

```sv linenums="1"
function cfg_s make_cfg(int speed) {
    cfg_s cfg;
    cfg.speed = speed;
    return cfg;
}

exec post_solve { cfg = make_cfg(4); }      //  cfg.speed: 0 -> 4
```

A component instance, as a [`ref`](../components/index.md#component-ref):

```sv linenums="1"
component pss_top {
    uart_c uart0, uart1;

    function ref uart_c choose(int num) {
        if (num == 0) return uart0;
        return uart1;
    }

    action send {
        int id;
        exec post_solve { id = comp.choose(1).id; }    //  the id of uart1
    }
}
```

!!! info "PSSGen"
    A struct needs v2.4.0, and a `ref` needs v3.1.0.

## `solve`, `target` {#solve-target}
<!-- md:pssgen 3.1.0 -->

Limit where a function can be called. Without them, it can be called everywhere
(LRM 3.1 §20.2.1.3).

| | Called from |
| :- | :---------- |
| `solve` | `init_down`, `init_up`, `pre_solve`, `post_solve`, `pre_body` |
| `target` | `run_start`, `body`, `run_end` |

```sv linenums="1"
solve  function int  alloc(int size) { return size * 4; }
target function void start(int addr) { write_reg(addr, 1); }
```

## `pure` {#pure-function}
<!-- md:pssgen 3.1.0 -->

The result depends only on the parameters, so a tool may skip repeated calls (LRM 3.1 §20.2.6).

```sv linenums="1"
pure function int twice(int x) { return x * 2; }
```

## Other languages {#foreign-function}

### `import` {#import-function}
<!-- md:pssgen-unsupported -->

Calls a function that is written in C, C++ or SystemVerilog. Only here can a parameter be `output` or
`inout` (LRM 3.1 §20.4.1).

```sv linenums="1"
import target C function int  read_reg(int addr);
import target C function void get_status(int addr, output int val);
```

!!! info "PSSGen"
    The declaration is accepted, but the function cannot be called.

### Target template {#template-function}
<!-- md:pssgen-unsupported -->

Gives the code itself, e.g., in assembly. The function must be `void` (LRM 3.1 §20.6).

```sv linenums="1"
target ASM function void store(bit [32] val, bit [32] addr) = """
    li t0, {{val}}
    li t1, {{addr}}
    sw t0, 0(t1)
""";
```

### `export` {#export-function}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

Lets the code in the other language call a PSS function (LRM 3.1 §20.4.2).

```sv linenums="1"
package my_pkg {
    target function void on_irq(int id) { count_irq(id); }
    export target function on_irq;
}
```

## Illegal functions {#function-illegal}

???+ failure "Illegal function"
    ```sv linenums="1"
    function int  add(int x = 1, int y) { return x + y; }     //  ILLEGAL (1)
    function int  inc(int x, int y = x) { return x + y; }     //  ILLEGAL (2)
    function void get(output int x) { x = 1; }                //  ILLEGAL (3)
    function void clr(const list<int> v) { v.clear(); }       //  ILLEGAL (4)
    ```

    1.  After a parameter with a default value, all the others need one too.
    2.  A default value must be a constant.
    3.  `output` and `inout` are allowed only in an `import` function.
    4.  A `const` parameter cannot be changed.

???+ failure "Illegal call"
    ```sv linenums="1"
    function int  twice(int x) { return x * 2; }
    function void nop(int x) { }
    function int  first(array<int, 2> v) { return v[0]; }
    target function int read(int x) { return x; }
    function int  half(int x) { if (x > 1) return x / 2; }

    exec post_solve {
        val = twice();          //  ILLEGAL (1)
        val = nop(1);           //  ILLEGAL (2)
        val = first({4, 5});    //  ILLEGAL (3)
        val = read(1);          //  ILLEGAL (4)
        val = half(0);          //  ILLEGAL (5)
    }
    ```

    1.  A parameter without a default value needs a value.
    2.  A `void` function has no value.
    3.  A literal needs a `const` parameter.
    4.  A `target` function cannot be called from `post_solve`.
    5.  This call ends without a `return`, so it has no value (LRM 3.1 §20.7.5).

!!! info "PSSGen"
    - *Illegal call* (2) stops with a `NullPointerException`.
    - *Illegal call* (5) is accepted, and returns `0`.
    - Before v3.1.0, *Illegal call* (3) and (4) are accepted too.

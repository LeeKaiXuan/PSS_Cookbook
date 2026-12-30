---
title: Component
description: LRM 3.1 §9.1 Components
source: b440a9cbce42
---

# Component {#component}
<!-- md:pssgen 1.0.0 -->

component 把系統中一個部分的 action、資料和函式放在一起，例如一個 UART。

```sv linenums="1"
component uart_c {
    int id;

    action send { }
}
```

工具會建立一個 root component `pss_top` 的 instance，以及它裡面的所有東西。有些工具可以讓你選擇其他 root (LRM 3.1 §9.1.4)。

## Instance {#component-instance}
<!-- md:pssgen 1.0.0 -->

component 在 `pss_top` 底下形成樹狀結構。action 所屬的 component 要有 instance，這個 action 才能執行。

一個或多個 instance：

```sv linenums="1"
component pss_top {
    uart_c uart;
    spi_c  spi0, spi1;
}
```

instance 的陣列：

```sv linenums="1"
component pss_top {
    uart_c uarts[3];

    exec init_down {
        foreach (uarts[i]) uarts[i].id = i;    //  id: 0, 1, 2
    }
}
```

!!! info "PSSGen"
    在 `exec` block 裡使用 `foreach` 需要 v2.0.0。

二維陣列：

```sv linenums="1"
component pss_top {
    uart_c uarts[2][2];

    exec init_down { uarts[1][0].id = 10; }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    instance 的二維陣列

放在另一個 component 裡面的 instance：

```sv linenums="1"
component soc_c {
    uart_c uart;
}

component pss_top {
    soc_c soc;

    exec init_down { soc.uart.id = 3; }
}
```

## 欄位 {#component-field}
<!-- md:pssgen 3.0.0 -->

欄位是 component 的設定。action 用 [`comp`](../actions/index.md#action-comp) 讀取，也可以用在 constraint 裡：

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

欄位可以在宣告時用常數設定，也可以在 [`init_down` 或 `init_up`](../exec/index.md#exec-init) 區塊裡設定，後者優先：

```sv linenums="1"
component uart_c {
    int           id;                         //  id: 0
    string        name = "uart";
    array<int, 3> baud = {10, 20, 30};
    int           size = 1;

    exec init_down { size = 2; }              //  size: 1 -> 2
}
```

在這之後，欄位就不能再修改。

struct 欄位可以用 [literal](../data-types/struct.md#struct-literal) 設定，也可以逐一設定成員：

```sv linenums="1"
component uart_c {
    cfg_s cfgA = {.x = 1, .y = 2};
    cfg_s cfgB;

    exec init_down { cfgB.x = 1; cfgB.y = 2; }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    struct 的 literal，例如上面的 `cfgA`。請用 `cfgB` 的寫法。

### `static const` {#component-static-const}
<!-- md:pssgen 3.0.0 -->

屬於 component 型別的常數。不需要 instance，讀取時也不用寫 `comp`：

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

當作位元寬度：

```sv linenums="1"
component uart_c {
    static const int WIDTH = 8;

    action send {
        rand bit [WIDTH] data;
    }
}
```

!!! info "PSSGen"
    當作位元寬度需要 v3.1.0。

### `mutable` {#component-mutable}
<!-- md:lrm 3.1 -->
<!-- md:pssgen 3.1.0 -->

求解測試的過程中，action 可以修改的欄位，例如在 `post_solve` 裡修改 (LRM 3.1 §9.1.6)：

```sv linenums="1"
component uart_c {
    mutable int count;

    action send {
        exec post_solve { comp.count = comp.count + 1; }
    }
}
```

## 函式 {#component-function}
<!-- md:pssgen 3.0.0 -->

component 的[函式](../functions/index.md)用 `comp` 呼叫：

```sv linenums="1"
component uart_c {
    function int twice(int x) { return x * 2; }

    action send {
        int size;
        exec post_solve { size = comp.twice(3); }    //  size: 0 -> 6
    }
}
```

## 從外面使用 {#component-namespace}
<!-- md:pssgen 1.0.0 -->

component 裡的型別寫成 `<component>::<type>`：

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

[package](../packages/index.md) 裡的 component：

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

`import` 之後就不用寫 package 的名字：

```sv linenums="1"
component pss_top {
    import my_pkg::*;
    uart_c uart;

    action top {
        activity { do uart_c::send; }
    }
}
```

## Reference {#component-ref}
<!-- md:pssgen 3.1.0 -->

`ref` 指向樹中其他位置的 instance。設定之前是 `null` (LRM 3.1 §7.10)。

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

這種 reference 也算是一個 instance，所以該 component 的 action 可以在上面執行 (LRM 3.1 §9.1.5.3)。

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

## 繼承 {#component-inheritance}
<!-- md:pssgen-unsupported -->

`component <name> : <base>` 會繼承 base component 的成員。

```sv linenums="1"
component base_c {
    int id;
    action reset { }
}

component uart_c : base_c {    //  has id and reset
    action send { }
}
```

要取代 base 的 action，請看 [`override`](../actions/index.md#override-action)。

## `pure component` {#pure-component}
<!-- md:pssgen 1.0.0 -->

只有函式、常數和其他 pure component 的 component，例如用來描述 register。工具可以處理大量的 pure component (LRM 3.1 §9.1.7)。

```sv linenums="1"
pure component reg_c {
    function bit [32] read();
    function void write(bit [32] val);
}

component uart_c {
    reg_c regs[100];
}
```

## 不合法的 component {#component-illegal}

???+ failure "不合法的 component"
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

    1.  component 的欄位不能是 `rand`。
    2.  初始值必須是常數。請用 `init_down`。
    3.  component 不能包含自己。
    4.  component 不能有 constraint。
    5.  struct 不能使用 component 的欄位，只能使用 `static const`。
    6.  請用 `comp.id`。
    7.  讀取 `static const` 時不寫 `comp`。
    8.  pure component 只能有 `static const` 欄位。
    9.  pure component 不能有 action、`exec` block，也不能有非 pure component 的 instance。

!!! info "PSSGen"
    - (2)、(8) 和 (9) 不會報錯。
    - (3) 會以 `StackOverflowError` 停止。
    - v3.1.0 以前，(7) 也不會報錯。

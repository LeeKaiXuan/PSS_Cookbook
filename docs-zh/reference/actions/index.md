---
title: Action
description: LRM 3.1 §9.2 Actions
source: de094612697c
---

# Action

action 是測試的一個步驟，宣告在 component 裡。

| 種類 | 內容 | 執行 |
| :--- | :-- | :--- |
| [Atomic](#atomic-action) | `exec body` | 自己的程式碼 |
| [Compound](#compound-action) | `activity` | 其他 action |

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

請看 [Constraint](../constraints/index.md) 和 [Exec Block](../exec/index.md)。

## Compound action {#compound-action}
<!-- md:pssgen 1.0.0 -->

`activity` 用 handle 或型別來執行其他 action。compound action 的欄位可以用 [`with`](../constraints/index.md#constraint-with) 往下傳：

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

compound action 也可以執行其他 compound action：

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

請看 [Action 排程](../activities/scheduling.md)和 [Activity 流程控制](../activities/control-flow.md)。

???+ failure "不合法的 action"
    ```sv linenums="1"
    action top {
        activity { do sub; }
        exec body SV = """ ... """;    //  ILLEGAL (1)
    }
    ```

    1.  一個 action 只能有 `activity` 或 `exec body` 其中之一，不能兩個都有 (LRM 3.1 §9.2.1)。請把程式碼移到另一個 action。

!!! info "PSSGen"
    v3.1.0 以前，兩個都有的 action 不會報錯。

## 其他 component 的 action {#action-of-component}
<!-- md:pssgen 1.0.0 -->

寫成 `<component>::<action>`。執行它的 action 所屬的 component 裡面或更下層，必須有那個 component 的 instance (LRM 3.1 §9.1.5)。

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

`comp` 是執行這個 action 的 component instance。有多個 instance 時會隨機選一個，除非用 constraint 指定：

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

???+ failure "不合法的 component"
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

    1.  `pss_top` 沒有 `bus_c` 的 instance。

!!! info "PSSGen"
    - component 沒有 instance 時，它的 action 不會報錯，而是在 `pss_top` 上執行。
    - v3.0.0 永遠選第一個 instance，不會隨機選。

## 繼承 {#action-inheritance}
<!-- md:pssgen-unsupported -->

`action <name> : <base>` 會繼承 base action 的成員。成員名字相同時，規則和 [struct](../data-types/struct.md#struct-inheritance) 一樣。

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

abstract action 只用來當其他 action 的 base。它不能執行，但可以宣告在 package 裡 (LRM 3.1 §9.2.3.3)。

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

???+ failure "不合法的 abstract"
    ```sv linenums="1"
    action plain_a { }
    abstract action base_a : plain_a { }    //  ILLEGAL (1)

    action top {
        activity { do base_a; }             //  ILLEGAL (2)
    }
    ```

    1.  abstract action 的 base 也必須是 abstract。
    2.  abstract action 不能執行。

### `override` {#override-action}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

取代 base component 的 action。activity 裡寫的是 base 的 action，執行的會是實際 component 的那一個。新的 action 會繼承被它取代的 action (LRM 3.1 §9.2.2)。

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

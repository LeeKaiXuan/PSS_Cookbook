---
title: Component
description: PSS 入門：component、設定和 instance
source: 5b68536318be
---

# Component

Component 把一個硬體區塊的 action 和設定放在一起。這裡的設計有兩個 UART。

```sv linenums="1" title="components.pss"
struct uart_cfg_s {
    int id;
    int baud;
}

component uart_c {
    uart_cfg_s cfg;

    action setup {
        exec body SV = """uart_init({{comp.cfg.id}}, {{comp.cfg.baud}});""";
    }

    action send {
        rand bit [8] data;
        constraint data in [65..90];

        exec body SV = """uart_send({{comp.cfg.id}}, {{data}});""";
    }
}

component pss_top {
    uart_c uart0, uart1;

    exec init_down {
        uart0.cfg.id   = 0;
        uart0.cfg.baud = 9600;
        uart1.cfg.id   = 1;
        uart1.cfg.baud = 115200;
    }

    action root_a {
        activity {
            do uart_c::setup with { comp == this.comp.uart0; };
            do uart_c::setup with { comp == this.comp.uart1; };

            repeat (3) {
                do uart_c::send;
            }
        }
    }
}
```

```bash
pssgen components.pss -o test.sv
```

```text title="test.sv"
uart_init(0, 9600);
uart_init(1, 115200);
uart_send(1, 89);
uart_send(1, 83);
uart_send(0, 84);
```

- `struct`：把多個值放在同一個名字底下。
- `uart_c uart0, uart1;`：這個 component 的兩個 instance。
- `exec init_down`：在所有 action 之前，先設定好每個 instance。
- `comp`：action 所在的 instance。`comp.cfg.id` 是它的設定。
- `with { comp == this.comp.uart0; }`：指定 instance。沒有指定時由工具選擇，例如那三次 `send`。

## 試試看 {#try-it}

- 只在 `uart1` 上傳送。
- 加上第三個 UART。`send` 這個 action 不用改。

延伸閱讀：[Components](../reference/components/index.md)、[Struct](../reference/data-types/struct.md)

**下一頁：**計算 checksum，請看[函式](functions.md)。

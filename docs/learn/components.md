---
title: Components
description: Learn PSS - components, configuration and instances
---

# Components

A component groups the actions and the settings of one block. Here the design has two UARTs.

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

- `struct`: several values under one name.
- `uart_c uart0, uart1;`: two instances of the component.
- `exec init_down`: sets the instances up, before any action.
- `comp`: the instance that the action runs on. `comp.cfg.id` is its setting.
- `with { comp == this.comp.uart0; }`: chooses the instance. Without it, the tool chooses, as for the
  three `send`.

## Try it

- Send only on `uart1`.
- Add a third UART. The `send` action does not change.

More: [Components](../reference/components/index.md),
[Struct](../reference/data-types/struct.md)

**Next:** calculate a checksum, in [Functions](functions.md).

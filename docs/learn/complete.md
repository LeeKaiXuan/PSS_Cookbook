---
title: Complete Example
description: Learn PSS - two connected UARTs, with everything from the previous pages
---

# Complete Example

`uart0` is connected to `uart1`. The test sends packets with a checksum and checks that they arrive,
with some idle time in between.

```sv linenums="1" title="uart.pss"
struct uart_cfg_s {
    int id;
    int baud;
}

buffer packet_b {
    rand array<bit [8], 2> payload;
    rand bit [8] sum;

    constraint sum == payload[0] + payload[1];
}

component uart_c {
    uart_cfg_s cfg;

    action setup {
        exec body SV = """uart_init({{comp.cfg.id}}, {{comp.cfg.baud}});""";
    }

    action send {
        output packet_b pkt;

        exec body SV = """
uart_send({{comp.cfg.id}}, {{pkt.payload[0]}});
uart_send({{comp.cfg.id}}, {{pkt.payload[1]}});
uart_send({{comp.cfg.id}}, {{pkt.sum}});""";
    }

    action receive {
        input packet_b pkt;

        exec body SV = """
uart_expect({{comp.cfg.id}}, {{pkt.payload[0]}});
uart_expect({{comp.cfg.id}}, {{pkt.payload[1]}});
uart_expect({{comp.cfg.id}}, {{pkt.sum}});""";
    }

    action idle {
        rand int in [1..9] cycles;

        exec body SV = """uart_idle({{comp.cfg.id}}, {{cycles}});""";
    }
}

component pss_top {
    uart_c uart0, uart1;

    // For other PSS tools:
    // pool packet_b packet_p;
    // bind packet_p *;

    exec init_down {
        uart0.cfg.id   = 0;
        uart0.cfg.baud = 9600;
        uart1.cfg.id   = 1;
        uart1.cfg.baud = 9600;
    }

    action transfer {
        uart_c::send    s;
        uart_c::receive r;

        activity {
            s with { comp == this.comp.uart0; };
            r with { comp == this.comp.uart1; };
            bind s.pkt r.pkt;
        }
    }

    action root_a {
        rand int in [2..4] count;

        activity {
            do uart_c::setup with { comp == this.comp.uart0; };
            do uart_c::setup with { comp == this.comp.uart1; };
            repeat (count) {
                select {
                    [3]: do transfer;
                    [1]: do uart_c::idle;
                }
            }
        }
    }
}
```

```bash
pssgen uart.pss -o test.sv -seed 2
```

```text title="test.sv"
uart_init(0, 9600);
uart_init(1, 9600);
uart_send(0, 95);
uart_send(0, 14);
uart_send(0, 109);
uart_expect(1, 95);
uart_expect(1, 14);
uart_expect(1, 109);
uart_idle(1, 9);
uart_send(0, 121);
uart_send(0, 57);
uart_send(0, 178);
uart_expect(1, 121);
uart_expect(1, 57);
uart_expect(1, 178);
```

The new parts:

- `transfer` runs two actions, and `root_a` runs `transfer`. This way you build large tests from small
  ones.
- `constraint sum == ...` is in the packet itself, so every packet has a correct checksum, and no
  `post_solve` is needed.
- `count` is random, so the length of the test changes too.
- `send` and `receive` run on different UARTs, but use the same packet.

You now have one model. Every seed gives another test.

## What next?

| You want to | Go to |
| :---------- | :---- |
| Look up the syntax of something | [Reference](../reference/index.md) |
| Solve a common problem | [Recipes](../recipes/index.md) |
| Know what PSSGen supports | [Support Matrix](../support-matrix.md) |
| Split a model into files | [Packages](../reference/packages/index.md) |

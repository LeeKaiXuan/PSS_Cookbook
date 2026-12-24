---
title: Functions
description: Learn PSS - functions and post_solve
---

# Functions

Some values are not random, but calculated from random values, e.g., a checksum.

```sv linenums="1" title="functions.pss"
component pss_top {
    function bit [8] checksum(array<bit [8], 4> bytes) {
        bit [8] sum = 0;
        foreach (b : bytes) {
            sum = sum + b;
        }
        return sum;
    }

    action send_packet {
        rand array<bit [8], 4> payload;
        rand bool bad;
        bit [8] sum;

        exec post_solve {
            sum = comp.checksum(payload);
            if (bad) {
                sum = sum + 1;
            }
        }

        exec body SV = """
uart_send({{payload[0]}});
uart_send({{payload[1]}});
uart_send({{payload[2]}});
uart_send({{payload[3]}});
uart_send({{sum}});""";
    }

    action root_a {
        activity {
            do send_packet with { bad == false; };
            do send_packet with { bad == true; };
        }
    }
}
```

```bash
pssgen functions.pss -o test.sv
```

```text title="test.sv"
uart_send(151);
uart_send(235);
uart_send(127);
uart_send(236);
uart_send(237);
uart_send(36);
uart_send(5);
uart_send(123);
uart_send(47);
uart_send(212);
```

Each action runs in three steps:

1. The tool chooses the `rand` fields.
2. `exec post_solve` calculates the other fields. The code runs in the tool, not in the test.
3. `exec body` writes the test.

`comp.checksum(...)` calls a function of the component. An action must write `comp.`.

`array<bit [8], 4>` is four bytes, and `foreach` visits each of them.

## Try it

- Make the checksum the XOR of the bytes: `sum = sum ^ b;`.
- Make bad packets rare: put the two `do send_packet` lines in a `select`, with the weights `[9]:` and
  `[1]:`.

More: [Functions](../reference/functions/index.md),
[Exec Blocks](../reference/exec/index.md),
[Procedural Constructs](../reference/procedural/index.md),
[Arrays](../reference/data-types/collections/arrays.md)

**Next:** give the data of one action to another, in [Pass Data](data.md).

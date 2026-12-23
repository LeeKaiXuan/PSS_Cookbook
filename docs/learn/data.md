---
title: Pass Data
description: Learn PSS - give data from one action to another with a buffer
---

# Pass Data

One action sends a byte, and another one must expect the same byte. A `buffer` carries it.

```sv linenums="1" title="data.pss"
buffer byte_b {
    rand bit [8] data;
}

component pss_top {
    // PSS needs these two lines, but PSSGen does not support them yet:
    // pool byte_b byte_p;
    // bind byte_p *;

    action send {
        output byte_b sent;
        constraint sent.data in [65..90];

        exec body SV = """uart_send({{sent.data}});""";
    }

    action check {
        input byte_b expected;

        exec body SV = """uart_expect({{expected.data}});""";
    }

    action transfer {
        send  s;
        check c;

        activity {
            s;
            c;
            bind s.sent c.expected;
        }
    }

    action root_a {
        activity {
            repeat (3) {
                do transfer;
            }
        }
    }
}
```

```bash
pssgen data.pss -o test.sv
```

```text title="test.sv"
uart_send(83);
uart_expect(83);
uart_send(86);
uart_expect(86);
uart_send(67);
uart_expect(67);
```

- `output`: the action writes the buffer.
- `input`: the action reads a buffer that an earlier action has written.
- `send s;`: gives the action a name, so that other lines can use it. `s;` runs it.
- `bind s.sent c.expected;`: `c` reads the buffer that `s` has written. Without it, `c` may read the
  buffer of an earlier `send`.
- `pool` and `bind byte_p *`: say which actions can exchange data. Remove the `//` for other PSS tools.

## Try it

- Replace the three lines in the `activity` of `transfer` with `do check;`. The test still starts with
  one `uart_send`: `check` needs data, so the tool adds the missing action.

More: [Flow Objects](../reference/flow-objects/index.md)

**Next:** put everything together, in [Complete Example](complete.md).

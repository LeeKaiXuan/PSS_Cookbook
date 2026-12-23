---
title: Activities
description: Learn PSS - run several actions
---

# Activities

An action does one step with `exec body`, or runs other actions with `activity`.

```sv linenums="1" title="activity.pss"
component pss_top {
    action send {
        rand bit [8] data;
        constraint data in [65..90];

        exec body SV = """uart_send({{data}});""";
    }

    action wait_idle {
        exec body SV = """uart_wait_idle();""";
    }

    action root_a {
        activity {
            do send with { data == 65; };

            repeat (3) {
                do send;
            }

            select {
                do wait_idle;
                do send;
            }
        }
    }
}
```

```bash
pssgen activity.pss -o test.sv -seed 1000000
```

```text title="test.sv"
uart_send(65);
uart_send(86);
uart_send(86);
uart_send(76);
uart_wait_idle();
```

- `do send`: runs the action. The steps run from top to bottom.
- `with { ... }`: one more constraint, only for this run.
- `repeat (3)`: every round has new random values.
- `select`: runs one of the lines, chosen at random.

## Try it

- Use `-seed 2000000`. Now `select` chooses `send`. Seeds that are close together, e.g., 1 and 2, often
  make the same choice in PSSGen.
- Write `[9]: do wait_idle;` and `[1]: do send;`. Now `wait_idle` is chosen 9 times out of 10.

More: [Actions](../reference/actions/index.md),
[Activity Control Flow](../reference/activities/control-flow.md),
[Action Scheduling](../reference/activities/scheduling.md)

**Next:** use two UARTs, in [Components](components.md).

---
title: Random Values
description: Learn PSS - rand fields and constraints
---

# Random Values

You say which values are allowed. The tool chooses.

```sv linenums="1" title="random.pss"
component pss_top {
    action root_a {
        rand bit [8] data;
        rand bit [4] delay;

        constraint data in [65..90];
        constraint if (data > 80) { delay > 3; }

        exec body SV = """uart_send({{data}}, {{delay}});""";
    }
}
```

- `rand`: the tool chooses the value. `bit [8]` is 0 to 255, `bit [4]` is 0 to 15.
- `constraint`: a rule that the values must follow. The order of the rules does not matter.
- `{{data}}`: replaced by the value of `data`.

`uart_send` is a task of your testbench. PSS does not need to know it.

## Another seed, another test

```bash
pssgen random.pss -o test.sv -seed 1
pssgen random.pss -o test.sv -seed 2
pssgen random.pss -o test.sv -seed 3
```

```text title="test.sv with seed 1, 2 and 3"
uart_send(86, 6);
uart_send(79, 13);
uart_send(69, 8);
```

The same seed always gives the same test. Your values can be different with another PSSGen version.

## Try it

- Add `constraint delay == 0;`. Now `data` is never above 80.
- Add `constraint data == 0;`. No value is left, and PSSGen reports `over-constrained`.

More: [Constraints](../reference/constraints/index.md),
[Integer Types](../reference/data-types/integer-types.md)

**Next:** run several actions, in [Activities](activity.md).

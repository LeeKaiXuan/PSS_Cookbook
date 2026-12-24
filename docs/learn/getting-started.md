---
title: Getting Started
description: Install PSSGen and generate the first test
---

# Getting Started

At the end of this page you have generated your first test. You need Java. For the version, see the
[PSSGen requirements](https://github.com/andestech/pss-gen#requirements).

## 1. Get PSSGen

[PSSGen](https://github.com/andestech/pss-gen) is a free PSS tool. Download the two `.jar` files of the
[latest release](https://github.com/andestech/pss-gen/releases/latest) into an empty directory:

- `pssgen_<version>.jar`
- `antlr-<version>-complete.jar`

Open a terminal in this directory, and give the command a short name. The other pages use it too:

```bash
pssgen() { java -cp "*" PSSGenMain "$@"; }
```

## 2. Write a PSS file

```sv linenums="1" title="hello.pss"
component pss_top {
    action root_a {
        exec body SV = """$display("Hello PSS");""";
    }
}
```

- `component pss_top`: the top of every model.
- `action root_a`: something that the test does. PSSGen starts from this action.
- `exec body SV`: the code that the action writes into the test. The text between `"""` is
  copied. Here it is SystemVerilog, but it can be C or assembly.

## 3. Generate the test

```bash
pssgen hello.pss -o test.sv
```

```text title="test.sv"
$display("Hello PSS");
```

That is the generated test. You can include it in a testbench, e.g., inside an `initial` block.

!!! tip "If it does not work"
    - `Cannot find root action 'pss_top::root_a'`: the action has another name. Rename it, or add
      `-root pss_top::my_action` to the command.
    - No message, and `test.sv` exists: it worked. PSSGen only prints errors and warnings.

**Next:** let the tool choose the values, in [Random Values](random.md).

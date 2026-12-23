---
title: Exec Blocks
description: LRM 3.1 §20.1 Exec blocks
---

# Exec Blocks {#exec}

An `exec` block holds code that runs at a given stage (LRM 3.1 §20.1.2):

<div class="flow">
<p>1. Build the components</p>
<ol>
<li><a href="#exec-init"><code>init_down</code></a><small>parent first</small></li>
<li><a href="#exec-init"><code>init_up</code></a><small>parent last</small></li>
</ol>
<p>2. Solve, for each action</p>
<ol>
<li><a href="#exec-solve"><code>pre_solve</code></a><small>prepare</small></li>
<li class="flow-tool">solver<small>random values</small></li>
<li><a href="#exec-solve"><code>post_solve</code></a><small>calculate</small></li>
<li><a href="#exec-pre-body"><code>pre_body</code></a><small>addresses known</small></li>
</ol>
<p>3. Generated test, from top to bottom</p>
<ol>
<li><a href="#exec-header"><code>header</code></a></li>
<li><a href="#exec-header"><code>declaration</code></a></li>
<li><a href="#exec-run"><code>run_start</code></a><small>before all</small></li>
<li><a href="#exec-body"><code>body</code></a><small>each action</small></li>
<li><a href="#exec-run"><code>run_end</code></a><small>after all</small></li>
</ol>
</div>

| Kind | Allowed in | Runs |
| :--- | :--------- | :--- |
| [`init_down`](#exec-init) | component | When the components are built, parent first |
| [`init_up`](#exec-init) | component | When the components are built, parent last |
| [`pre_solve`](#exec-solve) | action, struct | Before the random values are chosen |
| [`post_solve`](#exec-solve) | action, struct | After the random values are chosen |
| [`pre_body`](#exec-pre-body) | action, struct | Before the code of the `body` is generated |
| [`header`, `declaration`](#exec-header) | all | At the top of the generated code |
| [`run_start`](#exec-run) | all | In the test, before the first `body` |
| [`body`](#exec-body) | action | In the test, when it is the turn of the action |
| [`run_end`](#exec-run) | all | In the test, after the last `body` |

A buffer, stream, state or resource object allows the same kinds as a struct. Several blocks of the
same kind run as one, in the order of the source.

## `init_down`, `init_up` {#exec-init}
<!-- md:pssgen 3.0.0 -->

Set the fields of a component. A parent can pass a value down in `init_down`, and override a value of
its sub-component in `init_up`.

```sv linenums="1"
component uart_c {
    int start, port, speed;

    exec init_down { port  = start + 1; }     //  2. port: 11
    exec init_up   { speed = 5; }             //  3. speed: 5
}

component pss_top {
    uart_c uart;

    exec init_down { uart.start = 10; }       //  1.
    exec init_up   { uart.speed = 6; }        //  4. speed: 5 -> 6
}
```

An action reads these fields with [`comp`](../actions/index.md#action-comp), but cannot change them.

## `pre_solve`, `post_solve` {#exec-solve}
<!-- md:pssgen 1.0.0 -->

`pre_solve` prepares the fields that the constraints use. `post_solve` calculates from the random
values.

```sv linenums="1"
action write {
    int          max;
    rand bit [4] size;
    int          total;
    constraint size <= max;

    exec pre_solve  { max   = 5; }
    exec post_solve { total = size * 2; }
}
```

Any [procedural statement](../procedural/index.md) can be used:

```sv linenums="1"
exec post_solve {
    int step = 1;
    repeat (3) { sum += step; step += 1; }    //  sum: 0 -> 6
    if (sum > 5) { big = true; }
}
```

In a compound action, both run before the sub-actions are solved, so a sub-action can use the result:

```sv linenums="1"
action top {
    rand bit [2] num;
    int          limit;
    exec post_solve { limit = num + 1; }

    activity {
        do sub with { val <= limit; };
    }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    `exec` blocks in a struct

!!! Warning
    A value that `pre_solve` writes to a `rand` field is lost, because the solver chooses a new one
    (LRM 3.1 §13.4.12).

## `pre_body` {#exec-pre-body}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

Runs after `post_solve`, when the executor and the memory addresses are known.

```sv linenums="1"
exec pre_body { addr = addr_value_solve(make_handle_from_claim(claim)); }
```

## `body` {#exec-body}
<!-- md:pssgen 1.0.0 -->

The code of an atomic action. As a target template, the text is copied into the test and each
`{{expression}}` is replaced by its value (LRM 3.1 §20.5):

```sv linenums="1"
exec body ASM = """
    li a0, {{size}}
""";                         //  li a0, 6
```

Line breaks and indentation are copied as they are.

`ASM` is the target language. The LRM names `C`, `CPP` and `SV`, and a tool may support others. For
`{% if %}` and other directives, see
[Control-flow directives](../literals/string.md#control-flow-directives).

As procedural statements:

```sv linenums="1"
exec body {
    int cmd = 0;
    if (size > 5) cmd = 10;
    send_cmd(cmd);           //  an imported function
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    Procedural statements in `exec body { ... }`. Before v3.1.0 they are ignored without an error.

!!! info "PSSGen"
    Any language name is accepted, and all the languages go to the same file.

## `run_start`, `run_end` {#exec-run}
<!-- md:pssgen-unsupported -->

Run before the first and after the last `body` of the test, e.g., to set up and to check.

```sv linenums="1"
component pss_top {
    exec run_start SV = """ init(); """;
    exec run_end   SV = """ check(); """;
}
```

!!! info "PSSGen"
    Before v3.1.0, `run_start`, `run_end` and `exec file` in an action are ignored without an error.

## `header`, `declaration` {#exec-header}
<!-- md:pssgen 1.0.0 -->

Add code to the top of the generated file: every `header`, then every `declaration`, then the `body`
blocks. Only a target template is allowed.

```sv linenums="1"
action send {
    exec header      C = """ #include "uart.h" """;
    exec declaration C = """ static int count; """;
    exec body        C = """ count++; """;
}
```

!!! Warning
    An action that is traversed twice adds its `header` and `declaration` twice. In C, a repeated
    `static int count = 0;` is an error.

!!! Failure "<!-- md:pssgen-unsupported -->"
    `header` and `declaration` in a component or a struct

### Only once, with a tag {#exec-tag}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

Blocks with an equal tag are added only once (LRM 3.1 §20.5.4). The tag is a struct, with a
[literal](../data-types/struct.md#struct-literal) if it has fields:

```sv linenums="1"
struct count_tag { }
struct op_tag    { int id; }

action send {
    rand bit [2] id;

    //  once in the test
    exec declaration C = count_tag : """ static int count = 0; """;

    //  once for each value of id
    exec header C = op_tag{.id = id} : """ void op_{{id}}(void); """;
}
```

## `exec file` {#exec-file}
<!-- md:pssgen-unsupported -->

Writes a separate file (LRM 3.1 §20.5.2). Blocks with the same file name are joined.

```sv linenums="1"
exec file "sizes.txt"              = """size: {{size}}""";
exec file """data_{{id}}.txt"""    = """id: {{id}}""";       //  data_1.txt, ...
```

## Illegal blocks {#exec-illegal}

???+ failure "Illegal exec"
    ```sv linenums="1"
    component uart_c {
        int id;
        exec pre_solve { id = 1; }               //  ILLEGAL (1)

        action send {
            exec init_up { }                     //  ILLEGAL (2)
            exec post_solve SV = """ ... """;    //  ILLEGAL (3)
            exec header { }                      //  ILLEGAL (4)
            exec pre_solve { comp.id = 1; }      //  ILLEGAL (5)
        }
    }
    ```

    1.  `pre_solve` is not allowed in a component. Use `init_down` or `init_up`.
    2.  `init_down` and `init_up` are allowed only in a component.
    3.  `init_down`, `init_up`, `pre_solve`, `post_solve` and `pre_body` cannot be a target template.
    4.  `header` and `declaration` must be a target template.
    5.  An action cannot change a component field, unless it is `mutable`.

!!! info "PSSGen"
    Before v3.1.0, only (1) and (2) are reported.

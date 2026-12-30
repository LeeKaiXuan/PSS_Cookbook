---
title: Exec Block
description: LRM 3.1 §20.1 Exec blocks
source: defe470f09c1
---

# Exec Block {#exec}

`exec` block 裡的程式碼，會在指定的階段執行 (LRM 3.1 §20.1.2)：

<div class="flow">
<p>1. 建立 component</p>
<ol>
<li><a href="#exec-init"><code>init_down</code></a><small>上層先執行</small></li>
<li><a href="#exec-init"><code>init_up</code></a><small>上層最後執行</small></li>
</ol>
<p>2. 求解，每個 action 各一次</p>
<ol>
<li><a href="#exec-solve"><code>pre_solve</code></a><small>準備</small></li>
<li class="flow-tool">solver<small>選擇隨機值</small></li>
<li><a href="#exec-solve"><code>post_solve</code></a><small>計算</small></li>
<li><a href="#exec-pre-body"><code>pre_body</code></a><small>位址已決定</small></li>
</ol>
<p>3. 產生的測試，由上往下</p>
<ol>
<li><a href="#exec-header"><code>header</code></a></li>
<li><a href="#exec-header"><code>declaration</code></a></li>
<li><a href="#exec-run"><code>run_start</code></a><small>全部之前</small></li>
<li><a href="#exec-body"><code>body</code></a><small>每個 action</small></li>
<li><a href="#exec-run"><code>run_end</code></a><small>全部之後</small></li>
</ol>
</div>

| 種類 | 可以寫在 | 執行時機 |
| :--- | :--------- | :--- |
| [`init_down`](#exec-init) | component | 建立 component 時，上層先執行 |
| [`init_up`](#exec-init) | component | 建立 component 時，上層最後執行 |
| [`pre_solve`](#exec-solve) | action、struct | 選擇隨機值之前 |
| [`post_solve`](#exec-solve) | action、struct | 選擇隨機值之後 |
| [`pre_body`](#exec-pre-body) | action、struct | 產生 `body` 的程式碼之前 |
| [`header`、`declaration`](#exec-header) | 全部 | 在產生的程式碼最前面 |
| [`run_start`](#exec-run) | 全部 | 在測試裡，第一個 `body` 之前 |
| [`body`](#exec-body) | action | 在測試裡，輪到這個 action 時 |
| [`run_end`](#exec-run) | 全部 | 在測試裡，最後一個 `body` 之後 |

buffer、stream、state 和 resource object 可以用的種類和 struct 相同。多個同種類的區塊會合成一個，依原始碼的順序執行。

## `init_down`、`init_up` {#exec-init}
<!-- md:pssgen 3.0.0 -->

設定 component 的欄位。上層可以在 `init_down` 把值往下傳，也可以在 `init_up` 蓋過下層 component 的值。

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

action 用 [`comp`](../actions/index.md#action-comp) 讀取這些欄位，但不能修改。

## `pre_solve`、`post_solve` {#exec-solve}
<!-- md:pssgen 1.0.0 -->

`pre_solve` 準備 constraint 要用的欄位，`post_solve` 用隨機值來計算。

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

可以使用任何[程序式敘述](../procedural/index.md)：

```sv linenums="1"
exec post_solve {
    int step = 1;
    repeat (3) { sum += step; step += 1; }    //  sum: 0 -> 6
    if (sum > 5) { big = true; }
}
```

在 compound action 裡，兩者都在 sub-action 求解之前執行，所以 sub-action 可以使用計算的結果：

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
    struct 裡的 `exec` block

!!! Warning
    `pre_solve` 寫進 `rand` 欄位的值會消失，因為 solver 會重新選擇 (LRM 3.1 §13.4.12)。

## `pre_body` {#exec-pre-body}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

在 `post_solve` 之後執行，這時 executor 和記憶體位址都已經決定。

```sv linenums="1"
exec pre_body { addr = addr_value_solve(make_handle_from_claim(claim)); }
```

## `body` {#exec-body}
<!-- md:pssgen 1.0.0 -->

atomic action 的程式碼。使用 target template 時，文字會複製到測試裡，每個 `{{expression}}` 會換成它的值 (LRM 3.1 §20.5)：

```sv linenums="1"
exec body ASM = """
    li a0, {{size}}
""";                         //  li a0, 6
```

換行和縮排會原樣複製。

`ASM` 是目標語言。LRM 列出 `C`、`CPP` 和 `SV`，工具可以支援其他語言。`{% if %}` 等指令請看[流程控制指令](../literals/string.md#control-flow-directives)。

使用程序式敘述時：

```sv linenums="1"
exec body {
    int cmd = 0;
    if (size > 5) cmd = 10;
    send_cmd(cmd);           //  an imported function
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    `exec body { ... }` 裡的程序式敘述。v3.1.0 以前會被忽略，而且不會報錯。

!!! info "PSSGen"
    任何語言名稱都接受，而且所有語言都寫進同一個檔案。

## `run_start`、`run_end` {#exec-run}
<!-- md:pssgen-unsupported -->

在測試的第一個 `body` 之前和最後一個 `body` 之後執行，例如用來設定和檢查。

```sv linenums="1"
component pss_top {
    exec run_start SV = """ init(); """;
    exec run_end   SV = """ check(); """;
}
```

!!! info "PSSGen"
    v3.1.0 以前，action 裡的 `run_start`、`run_end` 和 `exec file` 會被忽略，而且不會報錯。

## `header`、`declaration` {#exec-header}
<!-- md:pssgen 1.0.0 -->

在產生的檔案最前面加入程式碼：先是所有 `header`，再來是所有 `declaration`，最後是 `body`。只能使用 target template。

```sv linenums="1"
action send {
    exec header      C = """ #include "uart.h" """;
    exec declaration C = """ static int count; """;
    exec body        C = """ count++; """;
}
```

!!! Warning
    執行兩次的 action，它的 `header` 和 `declaration` 也會加入兩次。在 C 裡，重複的 `static int count = 0;` 是錯誤。

!!! Failure "<!-- md:pssgen-unsupported -->"
    component 或 struct 裡的 `header` 和 `declaration`

### 用 tag 只加入一次 {#exec-tag}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

tag 相等的區塊只會加入一次 (LRM 3.1 §20.5.4)。tag 是一個 struct，有欄位時用 [literal](../data-types/struct.md#struct-literal) 指定：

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

寫到另一個檔案 (LRM 3.1 §20.5.2)。檔名相同的區塊會接在一起。

```sv linenums="1"
exec file "sizes.txt"              = """size: {{size}}""";
exec file """data_{{id}}.txt"""    = """id: {{id}}""";       //  data_1.txt, ...
```

## 不合法的區塊 {#exec-illegal}

???+ failure "不合法的 exec"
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

    1.  component 不能有 `pre_solve`。請用 `init_down` 或 `init_up`。
    2.  `init_down` 和 `init_up` 只能寫在 component。
    3.  `init_down`、`init_up`、`pre_solve`、`post_solve` 和 `pre_body` 不能使用 target template。
    4.  `header` 和 `declaration` 必須使用 target template。
    5.  action 不能修改 component 的欄位，除非欄位是 `mutable`。

!!! info "PSSGen"
    v3.1.0 以前，只會回報 (1) 和 (2)。

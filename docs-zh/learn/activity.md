---
title: Activity
description: PSS 入門：執行多個 action
source: 7d5cad09b63f
---

# Activity

一個 action 可以用 `exec body` 做一個步驟，也可以用 `activity` 執行其他 action。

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

- `do send`：執行這個 action。步驟由上往下執行。
- `with { ... }`：額外的 constraint，只對這一次執行有效。
- `repeat (3)`：每一輪都有新的隨機值。
- `select`：從這幾行隨機選一行執行。

## 試試看 {#try-it}

- 改用 `-seed 2000000`。現在 `select` 會選到 `send`。在 PSSGen 裡，數字接近的 seed（例如 1 和 2）常常會做出相同的選擇。
- 改寫成 `[9]: do wait_idle;` 和 `[1]: do send;`。現在 10 次裡有 9 次會選到 `wait_idle`。

延伸閱讀：[Actions](../reference/actions/index.md)、[Activity Control Flow](../reference/activities/control-flow.md)、[Action Scheduling](../reference/activities/scheduling.md)

**下一頁：**使用兩個 UART，請看 [Component](components.md)。

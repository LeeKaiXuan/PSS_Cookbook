---
title: 函式
description: PSS 入門：function 和 post_solve
source: d82386f052cc
---

# 函式

有些值不是隨機的，而是用隨機值算出來的，例如 checksum。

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

每個 action 分成三個步驟：

1. 工具選擇 `rand` 欄位的值。
2. `exec post_solve` 計算其他欄位。這段程式在工具裡執行，不在測試裡。
3. `exec body` 寫出測試。

`comp.checksum(...)` 呼叫 component 裡的函式。在 action 裡一定要寫 `comp.`。

`array<bit [8], 4>` 是四個 byte，`foreach` 會逐一處理每個 byte。

## 試試看 {#try-it}

- 把 checksum 改成所有 byte 的 XOR：`sum = sum ^ b;`。
- 讓錯誤的封包變少：把兩行 `do send_packet` 放進 `select`，權重設為 `[9]:` 和 `[1]:`。

延伸閱讀：[Functions](../reference/functions/index.md)、[Exec Blocks](../reference/exec/index.md)、[Procedural Constructs](../reference/procedural/index.md)、[Arrays](../reference/data-types/collections/arrays.md)

**下一頁：**把一個 action 的資料交給另一個 action，請看[傳遞資料](data.md)。

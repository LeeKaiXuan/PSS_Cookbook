---
title: 傳遞資料
description: PSS 入門：用 buffer 把資料從一個 action 交給另一個 action
source: b5e366b4f6f8
---

# 傳遞資料

一個 action 送出一個 byte，另一個 action 必須預期收到同一個 byte。這個 byte 用 `buffer` 來傳遞。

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

- `output`：這個 action 寫入 buffer。
- `input`：這個 action 讀取 buffer，內容由較早執行的 action 寫入。
- `send s;`：替 action 取名字，讓其他行可以使用。`s;` 會執行它。
- `bind s.sent c.expected;`：`c` 讀取 `s` 寫入的 buffer。沒有這一行時，`c` 可能會讀到更早的 `send` 的 buffer。
- `pool` 和 `bind byte_p *`：說明哪些 action 可以交換資料。PSS 規定要寫這兩行，但 PSSGen 尚未支援，所以先註解掉。用其他 PSS 工具時請拿掉 `//`。

## 試試看 {#try-it}

- 把 `transfer` 的 `activity` 裡那三行換成 `do check;`。測試仍然會先出現一個 `uart_send`：`check` 需要資料，所以工具會補上缺少的 action。

延伸閱讀：[Flow Objects](../reference/flow-objects/index.md)

**下一頁：**把學到的全部組合起來，請看[完整範例](complete.md)。

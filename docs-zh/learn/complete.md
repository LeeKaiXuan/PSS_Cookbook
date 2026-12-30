---
title: 完整範例
description: PSS 入門：兩個相連的 UART，用上前面每一頁的內容
source: 271c2e6547c6
---

# 完整範例

`uart0` 連接到 `uart1`。測試會送出帶有 checksum 的封包，並檢查封包有沒有送達，中間穿插一些閒置時間。

```sv linenums="1" title="uart.pss"
struct uart_cfg_s {
    int id;
    int baud;
}

buffer packet_b {
    rand array<bit [8], 2> payload;
    rand bit [8] sum;

    constraint sum == payload[0] + payload[1];
}

component uart_c {
    uart_cfg_s cfg;

    action setup {
        exec body SV = """uart_init({{comp.cfg.id}}, {{comp.cfg.baud}});""";
    }

    action send {
        output packet_b pkt;

        exec body SV = """
uart_send({{comp.cfg.id}}, {{pkt.payload[0]}});
uart_send({{comp.cfg.id}}, {{pkt.payload[1]}});
uart_send({{comp.cfg.id}}, {{pkt.sum}});""";
    }

    action receive {
        input packet_b pkt;

        exec body SV = """
uart_expect({{comp.cfg.id}}, {{pkt.payload[0]}});
uart_expect({{comp.cfg.id}}, {{pkt.payload[1]}});
uart_expect({{comp.cfg.id}}, {{pkt.sum}});""";
    }

    action idle {
        rand int in [1..9] cycles;

        exec body SV = """uart_idle({{comp.cfg.id}}, {{cycles}});""";
    }
}

component pss_top {
    uart_c uart0, uart1;

    // For other PSS tools:
    // pool packet_b packet_p;
    // bind packet_p *;

    exec init_down {
        uart0.cfg.id   = 0;
        uart0.cfg.baud = 9600;
        uart1.cfg.id   = 1;
        uart1.cfg.baud = 9600;
    }

    action transfer {
        uart_c::send    s;
        uart_c::receive r;

        activity {
            s with { comp == this.comp.uart0; };
            r with { comp == this.comp.uart1; };
            bind s.pkt r.pkt;
        }
    }

    action root_a {
        rand int in [2..4] count;

        activity {
            do uart_c::setup with { comp == this.comp.uart0; };
            do uart_c::setup with { comp == this.comp.uart1; };
            repeat (count) {
                select {
                    [3]: do transfer;
                    [1]: do uart_c::idle;
                }
            }
        }
    }
}
```

```bash
pssgen uart.pss -o test.sv -seed 2
```

```text title="test.sv"
uart_init(0, 9600);
uart_init(1, 9600);
uart_send(0, 95);
uart_send(0, 14);
uart_send(0, 109);
uart_expect(1, 95);
uart_expect(1, 14);
uart_expect(1, 109);
uart_idle(1, 9);
uart_send(0, 121);
uart_send(0, 57);
uart_send(0, 178);
uart_expect(1, 121);
uart_expect(1, 57);
uart_expect(1, 178);
```

新的部分：

- `transfer` 執行兩個 action，`root_a` 再執行 `transfer`。用這種方式，就能用小測試組出大測試。
- `constraint sum == ...` 寫在封包裡，所以每個封包的 checksum 都是對的，不需要 `post_solve`。
- `count` 是隨機的，所以測試的長度也會改變。
- `send` 和 `receive` 在不同的 UART 上執行，但使用同一個封包。

現在你有了一個 model，每個 seed 都會產生不同的測試。

## 接下來呢？ {#what-next}

| 你想要 | 請看 |
| :---------- | :---- |
| 查某個語法 | [語法參考](../reference/index.md) |
| 解決常見的問題 | [實用範例](../recipes/index.md) |
| 知道 PSSGen 支援什麼 | [Support Matrix](../support-matrix.md) |
| 把 model 拆成多個檔案 | [Packages](../reference/packages/index.md) |

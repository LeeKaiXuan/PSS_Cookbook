---
title: 隨機值
description: PSS 入門：rand 欄位和 constraint
source: a530d61c0ad1
---

# 隨機值

你說明哪些值可以用，工具負責選。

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

- `rand`：由工具選擇數值。`bit [8]` 是 0 到 255，`bit [4]` 是 0 到 15。
- `constraint`：數值必須遵守的規則。規則的先後順序沒有影響。
- `{{data}}`：會換成 `data` 的值。

`uart_send` 是你的 testbench 裡的 task，PSS 不需要認識它。

## 換一個 seed，換一個測試 {#another-seed-another-test}

```bash
pssgen random.pss -o test.sv -seed 1
pssgen random.pss -o test.sv -seed 2
pssgen random.pss -o test.sv -seed 3
```

```text title="test.sv，seed 分別為 1、2、3"
uart_send(86, 6);
uart_send(79, 13);
uart_send(69, 8);
```

同一個 seed 每次都會產生同樣的測試。換了 PSSGen 版本，你得到的值可能會不同。

## 試試看 {#try-it}

- 加上 `constraint delay == 0;`。現在 `data` 不會超過 80。
- 加上 `constraint data == 0;`。沒有任何值可以選，PSSGen 會回報 `over-constrained`。

延伸閱讀：[Constraints](../reference/constraints/index.md)、[Integer Types](../reference/data-types/integer-types.md)

**下一頁：**執行多個 action，請看 [Activity](activity.md)。

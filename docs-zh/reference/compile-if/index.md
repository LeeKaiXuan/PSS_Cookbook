---
title: 條件編譯
description: LRM 3.1 §19 Conditional code processing
source: cb0ddcbd1715
---

# 條件編譯 {#compile}

## `compile if` {#compile-if}
<!-- md:pssgen-unsupported -->

兩個區塊只會編譯其中一個。條件使用 package 的常數 (LRM 3.1 §19.2)：

```sv linenums="1"
package cfg_pkg {
    const bool DEBUG = true;
    const int  VER   = 2;
}

component pss_top {
    compile if (cfg_pkg::VER >= 2) {
        action start { rand bit [8] mode; }
    } else {
        action start { }
    }
}
```

=== "Action"
    ```sv linenums="1"
    action write {
        rand bit [32] addr;

        compile if (cfg_pkg::VER >= 2) {
            rand bit [4] burst;
        }
    }
    ```

=== "Struct"
    ```sv linenums="1"
    struct packet_s {
        rand bit [8] len;

        compile if (cfg_pkg::DEBUG) {
            int id;
        }
    }
    ```

=== "Constraint"
    ```sv linenums="1"
    constraint {
        compile if (cfg_pkg::DEBUG) {
            len == 1;
        } else {
            len in [1..64];
        }
    }
    ```

=== "Exec block"
    ```sv linenums="1"
    exec post_solve {
        compile if (cfg_pkg::DEBUG) {
            len = 1;
        }
    }
    ```

=== "Package"
    ```sv linenums="1"
    compile if (cfg_pkg::DEBUG) {
        const int LOOPS = 1;
    } else {
        const int LOOPS = 100;
    }
    ```

!!! info "PSSGen"
    從 v3.1.0 開始，`compile if` 是錯誤。在這之前，不管條件是什麼，兩個區塊都可能被編譯，而且沒有訊息。

### 超過兩種情況 {#compile-if-nested}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
compile if (cfg_pkg::VER == 1) {
    const int LANES = 1;
} else {
    compile if (cfg_pkg::VER == 2) {
        const int LANES = 4;
    } else {
        const int LANES = 8;
    }
}
```

## `compile has` {#compile-has}
<!-- md:pssgen-unsupported -->

如果常數或型別在這一行**之前**已經宣告，結果是 `true` (LRM 3.1 §19.3)。

=== "預設值"
    ```sv linenums="1"
    compile if (!(compile has (LANES))) {
        const int LANES = 4;      //  only if no file before sets LANES
    }
    ```

=== "可有可無的常數"
    ```sv linenums="1"
    compile if (compile has (cfg_pkg::FAST) && cfg_pkg::FAST) {
        const int LOOPS = 1;
    } else {
        const int LOOPS = 100;    //  also if cfg_pkg has no FAST
    }
    ```

=== "型別"
    ```sv linenums="1"
    compile if (compile has (dma_pkg::desc_s)) {
        const bool HAS_DMA = true;
    } else {
        const bool HAS_DMA = false;
    }
    ```

## `compile assert` {#compile-assert}
<!-- md:pssgen-unsupported -->

條件是 `false` 時，以錯誤停止。訊息可以省略 (LRM 3.1 §19.4)：

```sv linenums="1"
compile assert (cfg_pkg::VER >= 2, "VER must be 2 or more");
compile assert (compile has (cfg_pkg::DEBUG));
```

!!! info "PSSGen"
    不會檢查條件：`compile assert (false);` 不會報錯。

## 不合法的條件編譯 {#compile-illegal}

???+ failure "不合法的條件編譯"
    ```sv linenums="1"
    struct limit_s { static const int MAX = 8; }

    compile if (limit_s::MAX == 8) {            //  ILLEGAL (1)
        const int A = 1;
    }

    compile if (cfg_pkg::VER == 1) {
        const int B = 1;
    } else compile if (cfg_pkg::VER == 2) {     //  ILLEGAL (2)
        const int B = 2;
    }

    component pss_top {
        action step { }
        action top {
            activity {
                compile if (cfg_pkg::DEBUG) {   //  ILLEGAL (3)
                    do step;
                }
            }
        }
    }
    ```

    1.  只能用 package 的常數，不能用 struct、component 或 action 的。
    2.  `else` 需要 `{ }`。請看[超過兩種情況](#compile-if-nested)。
    3.  不能用在 activity。請用 `if`。

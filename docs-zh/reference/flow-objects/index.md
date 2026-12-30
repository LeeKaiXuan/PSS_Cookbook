---
title: Flow Object
description: LRM 3.1 §9.3 Flow objects
source: afd1543701a3
---

# Flow Object {#flow-object}

flow object 是一個 action 交給另一個 action 的資料。它的種類決定兩個 action 的順序 (LRM 3.1 §9.3)：

| 種類 | 順序 | 寫入端 | 讀取端 |
| :--- | :---- | :------ | :------ |
| [`buffer`](#buffer) | 寫入端結束後，讀取端才開始 | 1 個 | 不限 |
| [`stream`](#stream) | 兩個同時開始 | 1 個 | 1 個 |
| [`state`](#state) | 寫入端不會和其他寫入端或讀取端同時執行 | 一個接著一個 | 不限 |

## `buffer` {#buffer}
<!-- md:pssgen 3.1.0 -->

例如記憶體裡的資料。

```sv linenums="1"
buffer data_b {
    rand bit [8] size;
}

component pss_top {
    pool data_b data_p;    //  holds the objects
    bind data_p *;         //  for all the actions, also in sub-components

    action write { output data_b dst; }
    action read  { input  data_b src; }

    action top {
        activity {
            do write with { dst.size == 7; };
            do read;       //  src.size: 7
        }
    }
}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    - `pool`，以及 component 裡的 `bind`。拿掉第 6 行和第 7 行，這個範例就能執行。
    - 有繼承的 buffer，例如 `buffer data_b : base_s { }`

!!! info "PSSGen"
    v3.1.0 以前，`read` 不會拿到前面的 `write` 的 object。

一個 action 可以兩者都有：

```sv linenums="1"
action copy {
    input  data_b src;
    output data_b dst;
    constraint dst.size == src.size;
}
```

不是 `rand` 的欄位，在寫入端的 `post_solve` 裡設定：

```sv linenums="1"
action write {
    output data_b dst;
    exec post_solve { dst.addr = 100; }
}
```

### 選擇寫入端 {#flow-bind}
<!-- md:pssgen 3.1.0 -->

有多個寫入端時，讀取端可能拿到任何一個的 object。用 activity 裡的 `bind` 指定其中一個 (LRM 3.1 §11.9)：

```sv linenums="1"
action top {
    write w1, w2;
    read  r;

    activity {
        w1 with { dst.size == 1; };
        w2 with { dst.size == 2; };
        r;                     //  src.size: 1
        bind w1.dst r.src;
    }
}
```

!!! info "PSSGen"
    - 沒有 `bind` 時，讀取端通常拿到最後一個寫入端的 object。如果 activity 在迴圈裡執行同樣的 handle，可能會拿到更早的。
    - 在迴圈裡使用 `bind`，例如 `repeat (3) { w; r; bind w.dst r.src; }`，每一輪都會得到同樣的值，就算 `with` 在每一輪要求不同的值也一樣，而且不會報錯 (v3.1.1)。請把 `w`、`r` 和 `bind` 放進另一個 action，再重複執行那個 action。
    - 使用 `bind` 時，或寫入端是由工具加入時，object 的 `rand` 欄位會在寫入端的 `post_solve` 之後重新選擇。這時 `post_solve` 用它們算出來的值（例如 checksum）就會是錯的，而且不會報錯 (v3.1.1)。請改用 object 裡的 constraint：`constraint sum == a + b;`。
    - 讀取端的 constraint，例如 `do read with { src.size == 9; };`，不會改變前面的寫入端。如果值不符合，會再加入一個寫入端。請把 constraint 寫在寫入端。

### Input 陣列 {#flow-array}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
action merge {
    input data_b src[2];
}

action top {
    write w1, w2;
    merge m;

    activity {
        w1;
        w2;
        m;
        bind w1.dst m.src[0];
        bind w2.dst m.src[1];
    }
}
```

### Compound action 的 output {#flow-compound}
<!-- md:pssgen-unsupported -->

compound action 把 sub-action 的 object 傳出去 (LRM 3.1 §11.10)：

```sv linenums="1"
action wrap {
    output data_b dst;
    write w;

    activity {
        w;
        bind dst w.dst;
    }
}
```

## 補上缺少的 action {#flow-inference}
<!-- md:pssgen 3.1.0 -->

如果 activity 裡沒有寫入端可以提供 input，工具會加入一個負責寫入的 action (LRM 3.1 §14.1)：

```sv linenums="1"
action top {
    activity {
        do read;    //  runs write, then read
    }
}
```

## `stream` {#stream}
<!-- md:pssgen-unsupported -->

例如匯流排上的資料。

```sv linenums="1"
stream data_t {
    rand bit [8] size;
}

component pss_top {
    pool data_t data_p;
    bind data_p *;

    action send    { output data_t dst; }
    action receive { input  data_t src; }

    action top {
        activity {
            parallel {
                do send;
                do receive;
            }
        }
    }
}
```

## `state` {#state}
<!-- md:pssgen-unsupported -->

例如電源模式。pool 裡只有一個 object，也就是目前的狀態。action 用 `input` 讀取它，用 `output` 換成新的。

```sv linenums="1"
enum mode_e { OFF, ON };

state power_s {
    rand mode_e mode;
    constraint initial -> mode == OFF;    //  the first state
}

component pss_top {
    pool power_s power_p;
    bind power_p *;

    action turn_on {
        input  power_s cur;
        output power_s nxt;
        constraint cur.mode == OFF;
        constraint nxt.mode == ON;
    }

    action send {
        input power_s cur;
        constraint cur.mode == ON;
    }

    action top {
        activity { do send; }    //  runs turn_on, then send
    }
}
```

第一個 `output` 之前的狀態，`initial` 是 `true`。`prev` 是前一個狀態：

```sv linenums="1"
state power_s {
    rand mode_e mode;
    constraint !initial -> mode != prev.mode;
}
```

## `pool`、`bind` {#flow-pool}
<!-- md:pssgen-unsupported -->

兩邊的欄位都 bind 到同一個 pool，action 才能交換 object (LRM 3.1 §13.4.5)。

只給部分 sub-component 的 action 使用：

```sv linenums="1"
component pss_top {
    uart_c uart0, uart1, uart2;

    pool data_b data_p;
    bind data_p {uart0.*, uart1.*};    //  not uart2
}
```

只給 action 的一個欄位使用。它的優先順序高於 `*`：

```sv linenums="1"
component pss_top {
    pool data_b tx_p;
    pool data_b rx_p;

    bind tx_p {write.dst, send.src};
    bind rx_p {receive.dst, read.src};
}
```

如果 component 和它的 sub-component 都用 `*` 來 `bind`，以上層的 component 為準。

## 不合法的 flow object {#flow-illegal}

???+ failure "不合法的 flow object"
    ```sv linenums="1"
    action hold { data_b b; }        //  ILLEGAL (1)

    action late {
        write w;
        read  r;
        activity {
            r;
            w;
            bind w.dst r.src;        //  ILLEGAL (2)
        }
    }

    action twice {
        write w1, w2;
        read  r;
        activity {
            w1;
            w2;
            r;
            bind w1.dst r.src;
            bind w2.dst r.src;       //  ILLEGAL (3)
        }
    }

    action differ {
        write w;
        read  r;
        activity {
            w with { dst.size == 1; };
            r with { src.size == 2; };
            bind w.dst r.src;        //  ILLEGAL (4)
        }
    }
    ```

    1.  action 裡的 `buffer` 欄位必須寫 `input` 或 `output`。
    2.  寫入端必須在讀取端開始之前結束。
    3.  一個 buffer 只能有一個寫入端。
    4.  兩者拿到同一個 object，所以 `size` 不能同時是 1 和 2。

    其他不合法的情況：`bind` 兩個不同的型別、沒有任何 action 可以寫入的 input，以及沒有 [`pool`](#flow-pool) 就交換 object。

!!! info "PSSGen"
    - 沒有 `pool` 就交換 object，不會報錯。
    - v3.1.0 以前，(1) 到 (4) 也不會報錯。

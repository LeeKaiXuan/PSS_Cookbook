---
title: Resource Object
description: LRM 3.1 §9.4 Resource objects
source: 49c3d6512ceb
---

# Resource Object {#resource-object}

resource 是 action 執行時要使用的東西，例如一個 DMA channel 或一個 CPU core。它決定哪些 action 可以同時執行 (LRM 3.1 §9.4)：

| 取得方式 | 同時執行的其他 action |
| :---- | :----------------------------- |
| [`lock`](#resource-lock) | 不能使用同一個 resource |
| [`share`](#resource-share) | 可以 `share` 它，但不能 `lock` 它 |

!!! info "PSSGen"
    - 只支援宣告：`resource chan_r { }`。
    - v3.1.0 以前，`lock` 和 `share` 不會報錯，但沒有作用。

## `lock` {#resource-lock}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
resource chan_r {
    rand bit [4] prio;
}

component pss_top {
    pool [2] chan_r chan_p;    //  2 channels
    bind chan_p *;             //  for all the actions, also in sub-components

    action copy { lock chan_r chan; }

    action top {
        activity {
            parallel {
                do copy;       //  one channel
                do copy;       //  the other channel
            }
        }
    }
}
```

只有一個 channel 時，`schedule` 會讓兩個 action 一個接著一個執行：

```sv linenums="1"
component pss_top {
    pool chan_r chan_p;        //  1 channel, the default
    bind chan_p *;

    action copy { lock chan_r chan; }

    action top {
        activity {
            schedule {
                do copy;
                do copy;
            }
        }
    }
}
```

## `share` {#resource-share}
<!-- md:pssgen-unsupported -->

```sv linenums="1"
component pss_top {
    pool chan_r chan_p;
    bind chan_p *;

    action watch { share chan_r chan; }

    action top {
        activity {
            parallel {
                do watch;      //  the same channel
                do watch;
            }
        }
    }
}
```

## 選擇 resource {#resource-choose}
<!-- md:pssgen-unsupported -->

`instance_id` 是 resource 在 pool 裡的編號，從 0 開始 (LRM 3.1 §12.4)：

```sv linenums="1"
action top {
    activity {
        do copy with { chan.instance_id == 1; };
    }
}
```

兩個 action 使用同一個 resource：

```sv linenums="1"
action top {
    copy c1, c2;
    constraint c1.chan == c2.chan;

    activity {
        c1;
        c2;
    }
}
```

## Resource 陣列 {#resource-array}
<!-- md:pssgen-unsupported -->

所有 element 都是不同的 resource：

```sv linenums="1"
action burst {
    lock chan_r chan[2];
}
```

## Compound action 的 resource {#resource-compound}
<!-- md:pssgen-unsupported -->

compound action 在整個 activity 期間都持有這個 resource，並用 `bind` 交給 sub-action (LRM 3.1 §11.11)：

```sv linenums="1"
action job {
    lock chan_r chan;
    copy c1, c2;

    activity {
        c1;
        c2;
        bind chan {c1.chan, c2.chan};
    }
}
```

## 給 sub-component 的 pool {#resource-pool}
<!-- md:pssgen-unsupported -->

可以讓每個 sub-component 各有一個 pool，也可以全部共用一個。也請看 [`pool`、`bind`](../flow-objects/index.md#flow-pool)。

```sv linenums="1"
component dma_c {
    pool [2] chan_r chan_p;        //  2 channels in each DMA
    bind chan_p *;

    action copy {
        lock chan_r chan;
        lock core_r core;
    }
}

component pss_top {
    dma_c dma0, dma1;

    pool [4] core_r core_p;        //  4 cores for both DMAs
    bind core_p {dma0.*, dma1.*};
}
```

## 不合法的 resource object {#resource-illegal}

???+ failure "不合法的 resource object"
    ```sv linenums="1"
    component pss_top {
        pool [2] chan_r chan_p;
        bind chan_p *;

        action copy  { lock chan_r chan; }
        action hold  { chan_r chan; }            //  ILLEGAL (1)
        action burst { lock chan_r chan[4]; }    //  ILLEGAL (2)

        action busy {
            activity {
                parallel {                       //  ILLEGAL (3)
                    do copy;
                    do copy;
                    do copy;
                }
            }
        }

        action job {
            share chan_r chan;
            copy c;
            activity {
                c;
                bind chan c.chan;                //  ILLEGAL (4)
            }
        }
    }
    ```

    1.  action 裡的 `resource` 欄位必須寫 `lock` 或 `share`。
    2.  pool 只有 2 個 resource。
    3.  三個 action 同時 `lock`，但 pool 只有 2 個 resource。
    4.  用 share 取得的 resource，不能交給要 lock 它的 sub-action。

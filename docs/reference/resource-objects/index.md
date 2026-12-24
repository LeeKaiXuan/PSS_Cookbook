---
title: Resource Objects
description: LRM 3.1 §9.4 Resource objects
---

# Resource Objects {#resource-object}

A resource is something that an action uses while it runs, e.g., a DMA channel or a CPU core. It
decides which actions can run at the same time (LRM 3.1 §9.4):

| Claim | Other actions at the same time |
| :---- | :----------------------------- |
| [`lock`](#resource-lock) | Cannot use the same resource |
| [`share`](#resource-share) | Can `share` it, but cannot `lock` it |

!!! info "PSSGen"
    - Only the declaration, `resource chan_r { }`, is supported.
    - Before v3.1.0, `lock` and `share` are accepted, but have no effect.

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

With one channel, `schedule` runs the two actions one after the other:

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

## Choose the resource {#resource-choose}
<!-- md:pssgen-unsupported -->

`instance_id` is the number of the resource in its pool, from 0 (LRM 3.1 §12.4):

```sv linenums="1"
action top {
    activity {
        do copy with { chan.instance_id == 1; };
    }
}
```

The same resource for two actions:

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

## Array of resources {#resource-array}
<!-- md:pssgen-unsupported -->

All the elements are different resources:

```sv linenums="1"
action burst {
    lock chan_r chan[2];
}
```

## Resource of a compound action {#resource-compound}
<!-- md:pssgen-unsupported -->

The compound action keeps the resource for its whole activity. `bind` gives it to the sub-actions
(LRM 3.1 §11.11):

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

## Pool for sub-components {#resource-pool}
<!-- md:pssgen-unsupported -->

One pool in each sub-component, or one pool for all of them. See also
[`pool`, `bind`](../flow-objects/index.md#flow-pool).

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

## Illegal resource objects {#resource-illegal}

???+ failure "Illegal resource object"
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

    1.  A `resource` field in an action needs `lock` or `share`.
    2.  The pool has only 2 resources.
    3.  Three actions `lock` at the same time, but the pool has only 2 resources.
    4.  A shared resource cannot be given to a sub-action that locks it.

---
title: Typedef
description: LRM 3.1 §7.11 User-defined data types
---

# Typedef {#typedef}
<!-- md:pssgen-unsupported -->

A new name for a type:

```sv linenums="1"
typedef bit [32] addr_t;

component pss_top {
    action write {
        addr_t addr = 0x1000;
    }
}
```

=== "Value domain"
    ```sv linenums="1"
    typedef bit [8] in [1..64] len_t;

    action write {
        rand len_t len;               //  1 to 64
    }
    ```

=== "Array"
    ```sv linenums="1"
    typedef array<bit [8], 4> word_t;

    word_t w = {1, 2, 3, 4};
    ```

=== "List"
    ```sv linenums="1"
    typedef list<bit [32]> addrs_t;

    addrs_t q = {0x1000, 0x2000};
    ```

=== "Cast"
    ```sv linenums="1"
    typedef bit [4] nibble_t;

    int v = (nibble_t) 0x1F;          //  v: 15
    ```

## Where to declare {#typedef-scope}
<!-- md:pssgen-unsupported -->

=== "Package"
    ```sv linenums="1"
    package dma_pkg {
        typedef bit [32] addr_t;
    }

    component pss_top {
        dma_pkg::addr_t base;
    }
    ```

=== "Component"
    ```sv linenums="1"
    component dma_c {
        typedef bit [32] addr_t;

        action copy {
            rand addr_t src;
            rand addr_t dst;
        }
    }
    ```

=== "Struct"
    ```sv linenums="1"
    struct packet_s {
        typedef bit [8] byte_t;

        rand byte_t header;
        rand byte_t len;
    }
    ```

## Illegal typedefs {#typedef-illegal}

???+ failure "Illegal typedef"
    ```sv linenums="1"
    typedef bit [8] word_t [4];           //  ILLEGAL (1)

    component pss_top {
        action write {
            typedef bit [32] addr_t;      //  ILLEGAL (2)

            exec post_solve {
                typedef bit [8] byte_t;   //  ILLEGAL (2)
            }
        }
    }
    ```

    1.  Use `typedef array<bit [8], 4> word_t;`.
    2.  Not in an action or an exec block.

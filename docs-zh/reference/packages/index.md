---
title: Package
description: LRM 3.1 §18.1 Packages
source: 2a83b95c6164
---

# Package {#package}
<!-- md:pssgen 3.0.0 -->

package 把型別、常數、函式和 component 放在同一個名字底下。

```sv linenums="1"
package my_pkg {
    const int MAX = 8;
    enum      mode_e { SLOW, FAST };
    struct    cfg_s { int speed; }

    function int twice(int x) { return x * 2; }
}
```

同一個 package 可以在多個地方宣告，例如分散在多個檔案。它會包含所有地方的成員：

```sv linenums="1"
package my_pkg { const int MIN = 1; }
package my_pkg { const int MAX = 8; }
```

不在任何 package 裡的程式碼屬於全域 package，到處都看得到。

!!! info "PSSGen"
    只有 component 的 package 從 v1.0.0 開始可以使用，有 struct 和函式的從 v2.0.0 開始。

## 使用成員 {#package-member}

### 寫出 package 的名字 {#package-qualified}
<!-- md:pssgen 3.0.0 -->

```sv linenums="1"
component pss_top {
    action send {
        my_pkg::cfg_s  cfg;
        my_pkg::mode_e mode;
        int            size;

        exec post_solve {
            size = my_pkg::MAX;
            mode = my_pkg::mode_e::FAST;
        }
    }
}
```

### `import` 一個成員 {#import-member}
<!-- md:pssgen 3.1.0 -->

```sv linenums="1"
component pss_top {
    import my_pkg::cfg_s;

    action send {
        cfg_s cfg;
    }
}
```

### `import` 所有成員 {#import-all}
<!-- md:pssgen 3.1.0 -->

```sv linenums="1"
component pss_top {
    import my_pkg::*;

    action send {
        cfg_s cfg;
        int   size;
        exec post_solve { size = MAX; }
    }
}
```

## `import` 的位置 {#import-scope}
<!-- md:pssgen 3.1.0 -->

`import` 要寫在檔案、package 或 component 的最前面，而且只在那裡面有效 (LRM 3.1 §18.1.3)。

整個檔案有效：

```sv linenums="1"
import my_pkg::*;

component pss_top { ... }
```

寫在另一個 package 裡。使用 `b_pkg` 的人，不會得到 `a_pkg` 的成員：

```sv linenums="1"
package a_pkg { const int A = 4; }

package b_pkg {
    import a_pkg::*;
    const int B = A + 1;    //  B: 5
}
```

## 名字相同 {#name-conflict}
<!-- md:pssgen 3.1.0 -->

搜尋順序由內往外。在每一層，先符合的優先 (LRM 3.1 §18.3)：

1. 同一個 component 或 package 裡的宣告
2. `import my_pkg::MAX`
3. `import my_pkg::*`

```sv linenums="1"
package a_pkg { const int MAX = 1; }
package b_pkg { const int MAX = 2; }

component pss_top {
    import a_pkg::*;
    import b_pkg::MAX;

    action send {
        int valA, valB;
        exec post_solve {
            valA = MAX;           //  valA: 0 -> 2
            valB = a_pkg::MAX;    //  valB: 0 -> 1
        }
    }
}
```

component 裡的 `import`，會比外層的 package 先找到：

```sv linenums="1"
package a_pkg { const int MAX = 1; }

package b_pkg {
    const int MAX = 2;

    component uart_c {
        import a_pkg::*;

        action send {
            int val;
            exec post_solve { val = MAX; }    //  val: 0 -> 1
        }
    }
}
```

`::` 指定全域的那一個：

```sv linenums="1"
struct cfg_s { int num; }

component pss_top {
    import my_pkg::*;

    action send {
        cfg_s   cfgA;    //  my_pkg::cfg_s
        ::cfg_s cfgB;    //  the global cfg_s
    }
}
```

## 巢狀 package {#nested-package}
<!-- md:pssgen 3.0.0 -->

這兩種寫法相同：

```sv linenums="1"
package my_lib {
    package util { const int MAX = 8; }
}
```

```sv linenums="1"
package my_lib::util { const int MAX = 8; }
```

```sv linenums="1"
exec post_solve { size = my_lib::util::MAX; }
```

`import my_lib::*;` 不會匯入 `util` 的成員，只會匯入它的名字：`util::MAX`。

### 別名 {#package-alias}
<!-- md:pssgen 3.1.0 -->

替 package 取一個簡短的名字 (LRM 3.1 §18.1.4)：

```sv linenums="1"
component pss_top {
    import my_lib::util as ut;

    action send {
        int size;
        exec post_solve { size = ut::MAX; }
    }
}
```

## Core library {#core-library}
<!-- md:pssgen-unsupported -->

`std_pkg` 是 PSS 內建的 package (LRM 3.1 §21)：

```sv linenums="1"
component pss_top {
    import std_pkg::*;
}
```

## 不合法的 package {#package-illegal}

???+ failure "不合法的 package"
    ```sv linenums="1"
    package my_pkg {
        const int A = B;           //  ILLEGAL (1)
        const int B = 1;
        int       num;             //  ILLEGAL (2)
        action send { }            //  ILLEGAL (3)
    }

    component pss_top {
        int id;
        import my_pkg::*;          //  ILLEGAL (4)
    }
    ```

    1.  常數只能使用在它之前宣告的常數。
    2.  package 裡的資料必須是 `const`。
    3.  package 裡只能放 [`abstract`](../actions/index.md#abstract-action) action。
    4.  `import` 必須寫在最前面。

???+ failure "不合法的名字"
    ```sv linenums="1"
    package a_pkg { const int MAX = 1; }
    package b_pkg { const int MAX = 2; }
    package c_pkg { import a_pkg::*; }

    component uart_c {
        import a_pkg::MAX;
        import b_pkg::MAX;                      //  ILLEGAL (1)
    }

    component spi_c {
        import a_pkg::MAX;                      //  ILLEGAL (2)
        static const int MAX = 3;
    }

    component i2c_c {
        import a_pkg::*;
        import b_pkg::*;
        action send {
            int val;
            exec post_solve { val = MAX; }      //  ILLEGAL (3)
        }
    }

    component gpio_c {
        import c_pkg::*;
        action send {
            int val;
            exec post_solve { val = MAX; }      //  ILLEGAL (4)
        }
    }
    ```

    1.  不能從兩個 package 匯入相同的名字。
    2.  component 已經有這個名字。
    3.  用兩個 `*` 時，兩個 `MAX` 都不會匯入。請用 `a_pkg::MAX`。
    4.  `c_pkg` 只是匯入 `MAX`，所以它不是 `c_pkg` 的成員。

!!! info "PSSGen"
    v3.0.0 接受*不合法的 package* (1) 和*不合法的名字* (2)。

---
title: 函式
description: LRM 3.1 §20.2 Functions
source: c84a8a296bc8
---

# 函式 {#function}
<!-- md:pssgen 2.0.0 -->

```sv linenums="1"
function int twice(int x) {
    return x * 2;
}

action send {
    int size;
    exec post_solve { size = twice(3); }    //  size: 0 -> 6
}
```

函式可以從 [`exec` block](../exec/index.md) 或另一個函式呼叫。函式裡可以用的敘述請看[程序式敘述](../procedural/index.md)。

沒有回傳值時寫 `void`：

```sv linenums="1"
function void add(list<int> vals, int x) {
    vals.push_back(x);
}

exec post_solve { add(vals, 7); }           //  vals: {} -> {7}
```

不需要回傳值時，用 `(void)` 捨棄：

```sv linenums="1"
exec post_solve { (void)twice(3); }
```

函式可以呼叫自己：

```sv linenums="1"
function int fact(int n) {
    if (n <= 1) return 1;
    return n * fact(n - 1);
}

exec post_solve { val = fact(5); }          //  val: 0 -> 120
```

## 可以宣告的位置 {#function-scope}

| 宣告在 | 呼叫方式 |
| :---------- | :---------- |
| 最外層 | `twice(3)` |
| [Package](#package-function) | `my_pkg::twice(3)` |
| [Component](#instance-function) | `comp.next(3)` |
| [Component，`static`](#static-function) | `uart_c::twice(3)` |

### 在 package 裡 {#package-function}
<!-- md:pssgen 2.0.0 -->

請看 [Package](../packages/index.md)。

```sv linenums="1"
package my_pkg {
    function int twice(int x) { return x * 2; }
}

component pss_top {
    action send {
        int size;
        exec post_solve { size = my_pkg::twice(3); }
    }
}
```

`import my_pkg::*;` 之後，就不用寫 package 的名字。

### 在 component 裡 {#instance-function}
<!-- md:pssgen 3.0.0 -->

函式屬於某個 instance，可以使用它的欄位：

```sv linenums="1"
component uart_c {
    int base;

    function int next(int x) { return base + x; }

    action send {
        int addr;
        exec post_solve { addr = comp.next(1); }
    }
}
```

### `static` {#static-function}
<!-- md:pssgen-unsupported -->

函式屬於 component 型別。不需要 instance，也不能使用欄位：

```sv linenums="1"
component uart_c {
    static function int twice(int x) { return x * 2; }

    action send {
        int size;
        exec post_solve { size = twice(3); }
    }
}

component pss_top {
    action top {
        int size;
        exec post_solve { size = uart_c::twice(3); }
    }
}
```

## 參數 {#function-parameter}
<!-- md:pssgen 2.0.0 -->

數字、`bool`、`string` 和 enum 會複製一份。struct 和 collection 不會複製，所以函式會改到原本的資料 (LRM 3.1 §20.3.2)：

```sv linenums="1"
function void put(cfg_s cfg, int x) {
    cfg.speed = x;
    x = 0;
}

exec post_solve {
    int num = 5;
    put(cfg, num);    //  cfg.speed: 0 -> 5, num: 5
}
```

### 預設值 {#default-parameter}
<!-- md:pssgen 2.0.0 -->

```sv linenums="1"
function int add(int x, int y = 100) { return x + y; }

exec post_solve {
    valA = add(3, 200);    //  valA: 0 -> 203
    valB = add(3);         //  valB: 0 -> 103
}
```

### `const` {#const-parameter}
<!-- md:lrm 3.0 -->
<!-- md:pssgen 3.1.0 -->

函式不能修改這個參數。要傳入 struct 或 collection 的常數或 literal 時，必須加上 `const` (LRM 3.1 §20.2.3)：

```sv linenums="1"
function int total(const array<int, 3> vals) { return vals.sum(); }

exec post_solve { val = total({4, 5, 6}); }    //  val: 0 -> 15
```

## 回傳型別 {#return-type}
<!-- md:pssgen 2.0.0 -->

list：

```sv linenums="1"
function list<int> count_to(int num) {
    list<int> vals;
    repeat (i : num) vals.push_back(i);
    return vals;
}

exec post_solve { vals = count_to(3); }     //  vals: {} -> {0, 1, 2}
```

struct：

```sv linenums="1"
function cfg_s make_cfg(int speed) {
    cfg_s cfg;
    cfg.speed = speed;
    return cfg;
}

exec post_solve { cfg = make_cfg(4); }      //  cfg.speed: 0 -> 4
```

component 的 instance，用 [`ref`](../components/index.md#component-ref) 回傳：

```sv linenums="1"
component pss_top {
    uart_c uart0, uart1;

    function ref uart_c choose(int num) {
        if (num == 0) return uart0;
        return uart1;
    }

    action send {
        int id;
        exec post_solve { id = comp.choose(1).id; }    //  the id of uart1
    }
}
```

!!! info "PSSGen"
    回傳 struct 需要 v2.4.0，回傳 `ref` 需要 v3.1.0。

## `solve`、`target` {#solve-target}
<!-- md:pssgen 3.1.0 -->

限制函式可以在哪裡呼叫。沒有寫時，到處都可以呼叫 (LRM 3.1 §20.2.1.3)。

| | 可以呼叫的位置 |
| :- | :---------- |
| `solve` | `init_down`, `init_up`, `pre_solve`, `post_solve`, `pre_body` |
| `target` | `run_start`, `body`, `run_end` |

```sv linenums="1"
solve  function int  alloc(int size) { return size * 4; }
target function void start(int addr) { write_reg(addr, 1); }
```

## `pure` {#pure-function}
<!-- md:pssgen 3.1.0 -->

結果只由參數決定，所以工具可以省略重複的呼叫 (LRM 3.1 §20.2.6)。

```sv linenums="1"
pure function int twice(int x) { return x * 2; }
```

## 其他語言 {#foreign-function}

### `import` {#import-function}
<!-- md:pssgen-unsupported -->

呼叫用 C、C++ 或 SystemVerilog 寫的函式。只有這種函式的參數可以是 `output` 或 `inout` (LRM 3.1 §20.4.1)。

```sv linenums="1"
import target C function int  read_reg(int addr);
import target C function void get_status(int addr, output int val);
```

!!! info "PSSGen"
    宣告不會報錯，但不能呼叫這個函式。

### Target template {#template-function}
<!-- md:pssgen-unsupported -->

直接寫出程式碼，例如組合語言。函式必須是 `void` (LRM 3.1 §20.6)。

```sv linenums="1"
target ASM function void store(bit [32] val, bit [32] addr) = """
    li t0, {{val}}
    li t1, {{addr}}
    sw t0, 0(t1)
""";
```

### `export` {#export-function}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

讓其他語言的程式碼呼叫 PSS 函式 (LRM 3.1 §20.4.2)。

```sv linenums="1"
package my_pkg {
    target function void on_irq(int id) { count_irq(id); }
    export target function on_irq;
}
```

## 不合法的函式 {#function-illegal}

???+ failure "不合法的函式"
    ```sv linenums="1"
    function int  add(int x = 1, int y) { return x + y; }     //  ILLEGAL (1)
    function int  inc(int x, int y = x) { return x + y; }     //  ILLEGAL (2)
    function void get(output int x) { x = 1; }                //  ILLEGAL (3)
    function void clr(const list<int> v) { v.clear(); }       //  ILLEGAL (4)
    ```

    1.  有預設值的參數後面，其他參數也都要有預設值。
    2.  預設值必須是常數。
    3.  只有 `import` 函式可以使用 `output` 和 `inout`。
    4.  不能修改 `const` 參數。

???+ failure "不合法的呼叫"
    ```sv linenums="1"
    function int  twice(int x) { return x * 2; }
    function void nop(int x) { }
    function int  first(array<int, 2> v) { return v[0]; }
    target function int read(int x) { return x; }
    function int  half(int x) { if (x > 1) return x / 2; }

    exec post_solve {
        val = twice();          //  ILLEGAL (1)
        val = nop(1);           //  ILLEGAL (2)
        val = first({4, 5});    //  ILLEGAL (3)
        val = read(1);          //  ILLEGAL (4)
        val = half(0);          //  ILLEGAL (5)
    }
    ```

    1.  沒有預設值的參數必須給值。
    2.  `void` 函式沒有值。
    3.  傳入 literal 需要 `const` 參數。
    4.  `target` 函式不能從 `post_solve` 呼叫。
    5.  這次呼叫沒有執行到 `return` 就結束，所以沒有值 (LRM 3.1 §20.7.5)。

!!! info "PSSGen"
    - *不合法的呼叫* (2) 會以 `NullPointerException` 停止。
    - *不合法的呼叫* (5) 不會報錯，而且回傳 `0`。
    - v3.1.0 以前，*不合法的呼叫* (3) 和 (4) 也不會報錯。

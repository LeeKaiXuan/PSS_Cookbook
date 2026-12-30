---
title: Action 屬性初始化
description: LRM 3.1 §11.3.1.2 Action attribute initialization
source: c440b6f2b8d1
---

# Action 屬性初始化 {#action-attribute-initialization}
<!-- md:lrm 3.1 --> <!-- md:pssgen 3.1.0 -->

執行 sub-action 時，用 `{.<attribute> = <expression>, ...}` 設定它的屬性 (attribute)：

```sv linenums="1"
action sub {
    int val = 1;
}

action top {
    sub s1;

    activity {
        s1 {.val = 3};                  //  by handle, val: 1 -> 3
        do sub {.val = 4};              //  by type,   val: 1 -> 4
        do sub;                         //  val: 1
        repeat (i : 3) {
            do sub {.val = i};          //  val: 0, then 1, then 2
        }
    }
}
```

## 寫在宣告 {#initialize-at-the-declaration}
<!-- md:pssgen 3.1.0 -->

先套用 handle 宣告上的設定，再套用執行時的設定：

```sv linenums="1"
action sub {
    int a;
    int b;
}

action top {
    sub s1 {.a = 1, .b = 2};

    activity {
        s1 {.a = 3};    //  a: 1 -> 3, b: 2
    }
}
```

## 搭配 constraint {#initialize-with-a-constraint}
<!-- md:pssgen 3.1.0 -->

設定會在 `pre_solve` 和隨機化之前套用，所以 constraint 看到的是新的值。它要寫在 `with` 前面：

```sv linenums="1"
action sub {
    int          max;
    rand bit [8] size;
    constraint size <= max;
}

action top {
    activity {
        do sub {.max = 4} with { size > 2; };    //  size: 3 or 4
    }
}
```

!!! Warning "`rand` 屬性不會保留初始值"
    solver 會蓋掉它 (LRM 3.1 §13.4.12)。請改用 `with { size == 4; }`。

## 屬性的路徑 {#initialize-attribute-paths}
<!-- md:pssgen 3.1.0 -->

- 左邊可以是 struct 裡面的路徑，例如 `.cfg.size = 4`。
- 右邊可以使用外層 action 的屬性，包括 `rand` 屬性。如果 sub-action 有同名的屬性，請在前面加上 `this.`。

```sv linenums="1"
action sub {
    int val = 1;
}

action top {
    rand bit [4] val;

    activity {
        do sub {.val = this.val};    //  val of top
    }
}
```

???+ failure "不合法的初始化"
    ```sv linenums="1"
    action top {
        rand bit [4] val;
        sub s1, s2;
        sub arr[2];

        activity {
            do sub {.val = val};      //  ILLEGAL (1)
            s1;
            s2 {.val = s1.val};       //  ILLEGAL (2)
            arr {.val = 3};           //  ILLEGAL (3)
        }
    }
    ```

    1.  `val` 會先在 `sub` 裡找到，但右邊不能使用 sub-action 的屬性。請寫 `this.val`。
    2.  也不能使用另一個 sub-action 的屬性。請把 `sub` 的 `val` 宣告成 `rand`，再用 `s2 with { val == s1.val; };`。
    3.  不能初始化整個陣列，只能初始化它的 element，例如 `arr[0] {.val = 3};`。

!!! Failure "<!-- md:pssgen-unsupported -->"
    [action handle 陣列](action-handle-array-traversal.md)的 element，例如 `arr[0] {.val = 3};`

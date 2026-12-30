---
title: Struct
description: LRM 3.1 §7.8 Structs
source: 424b1135fbdd
---

# Struct {#struct}
<!-- md:pssgen 1.0.0 -->

`struct` 把多個資料欄位放在一起。沒有初始化的欄位，會是它自己型別的預設值。

```sv linenums="1"
struct cfg_s {
    int size;
    int gap = 7;
}

cfg_s cfg;         //  cfg.size: 0, cfg.gap: 7
cfg.size = 3;      //  cfg.size: 0 -> 3
```

???+ failure "不合法的 struct"
    ```sv linenums="1"
    action sub { }

    struct pkt_s {
        sub s1;          //  ILLEGAL (1)
        exec body { }    //  ILLEGAL (2)
    }
    ```

    1.  欄位必須是資料型別，不能是 action 或 component。
    2.  struct 不能有 `body`、`init_down` 和 `init_up` 這幾種 `exec`。

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> 欄位，有沒有初始值都可以
    - <!-- md:pssgen 3.0.0 --> 沒有初始值的欄位的預設值

!!! info "PSSGen"
    欄位是 action 或 component 型別時，不會報錯。

## Struct literal {#struct-literal}
<!-- md:pssgen-unsupported -->

`{.<field> = <expression>, ...}` 用名字設定欄位，順序不限。沒有列出的欄位會是它的預設值。

```sv linenums="1"
struct point_s { int x; int y; }
struct shape_s { point_s pos; int size; }

point_s pA = {.x = 1, .y = 2};                    //  pA:   {.x = 1, .y = 2}
point_s pB = {.y = 2};                            //  pB:   {.x = 0, .y = 2}
shape_s box = {.pos = {.x = 1, .y = 2}, .size = 3};
bool    same = pB == {.x = 0, .y = 2};            //  same: true
```

!!! Warning "有初始值的欄位都要列出來"
    像 `int gap = 7` 這種欄位，如果 literal 沒有列出它，LRM 沒有說清楚它的值是 `7` (LRM 3.1 §4.8.4) 還是 `0` (LRM 3.1 §8.4.2)。

???+ failure "不合法的 literal"
    ```sv linenums="1"
    point_s pA = {.x = 1, .x = 2};    //  ILLEGAL (1)
    point_s pB = {.z = 1};            //  ILLEGAL (2)
    ```

    1.  同一個欄位列出兩次。
    2.  `point_s` 沒有 `z` 這個欄位。

## 指定和比較 {#struct-assign-and-compare}
<!-- md:pssgen 2.4.0 -->

`=` 會複製所有欄位，`==` 會比較所有欄位。兩邊必須是同一個 struct 型別，唯一的例外是 `=` 的右邊也可以是 [derived struct](#struct-inheritance)。

```sv linenums="1"
point_s pA;
point_s pB;
bool    same;

exec post_solve {
    pA.x = 1;
    pB   = pA;            //  pB.x: 0 -> 1
    pB.x = 9;             //  pB.x: 1 -> 9, pA.x: 1
    same = (pA == pB);    //  same: false
}
```

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 2.4.0 --> `=`
    - <!-- md:pssgen 3.0.0 --> `==`, `!=`

!!! info "PSSGen"
    兩個不同的 struct 型別不會報錯：`=` 會複製名字相同的欄位，`==` 的結果是 `false`。

## 隨機 {#struct-random}
<!-- md:pssgen 1.0.0 -->

只有 `rand` struct 裡的 `rand` 欄位會隨機化 (LRM 3.1 §13.4.1)。constraint 可以寫在 struct 裡，也可以寫在使用 struct 的地方。

```sv linenums="1"
struct pkt_s {
    rand bit [4] len;
    rand bit [4] pad;
    bit [4]      id;
    constraint len + pad == 12;
}

action send {
    rand pkt_s pktA;                    //  pktA.len, pktA.pad: random, pktA.id: 0
    pkt_s      pktB;                    //  pktB: nothing is random
    constraint pktA.len in [3, 5];      //  (len, pad): (3, 9) or (5, 7)
}
```

struct 也可以有 `pre_solve` 和 `post_solve` 區塊，用法和 action 一樣。

!!! Failure "<!-- md:pssgen-unsupported -->"
    struct 裡的 `exec` block

## 繼承 {#struct-inheritance}
<!-- md:pssgen-unsupported -->

`struct <name> : <base>` 會繼承 base struct 的成員 (LRM 3.1 §17.1)：

| 兩邊有相同的名字 | 結果 |
| :---------------- | :----- |
| 欄位、有名字的 `constraint` | derived 的會遮住 base 的。被遮住的欄位寫成 `super.<field>`。 |
| 同一種 `exec` block | derived 的會取代 base 的。`super;` 會執行 base 的。 |
| 沒有名字的 `constraint` | 兩個都有效。 |

```sv linenums="1"
struct base_s {
    rand bit [4] len;
    int          sum;
    constraint len_c { len < 4; }
    constraint len != 0;
    exec post_solve { sum = len; }
}

struct derived_s : base_s {
    rand bit [4] pad;
    constraint len_c { len > 10; }                //  len: 11..15
    exec post_solve { super; sum = sum + pad; }   //  sum: len + pad
}
```

derived struct 可以指定給 base struct，但只會複製 base 的欄位。反過來則不合法。

## 擴充 {#struct-extend}
<!-- md:pssgen-unsupported -->

`extend struct` 可以在已經宣告的 struct 加入成員 (LRM 3.1 §17.2.3)：

```sv linenums="1"
struct pkt_s { rand bit [4] len; }

extend struct pkt_s {
    rand bit [4] pad;
    constraint pad == len;
}
```

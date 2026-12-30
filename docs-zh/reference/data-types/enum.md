---
title: Enum
description: LRM 3.1 §7.5 Enumeration types
source: 89e0495def98
---

# Enum {#enum}
<!-- md:pssgen 1.0.0 -->

`enum` 這種型別的值，是一組有名字的整數常數 (item)。

- 沒有指定值的 item，等於前一個 item + 1。第一個 item 預設是 `0`。
- 值不需要連續或遞增，也可以是負數。兩個 item 不能有相同的值。
- 沒有初始化的變數，會是第一個宣告的 item，而不是值為 `0` 的 item。

```sv linenums="1"
enum color_e  { RED, GREEN, BLUE };          //  RED: 0, GREEN: 1, BLUE: 2
enum gap_e    { A, B = 5, C, D = -2 };       //  A: 0, B: 5, C: 6, D: -2
enum mode_e   { HIGH = 5, LOW = 0 };

mode_e mode;                                 //  mode: HIGH
```

???+ failure "不合法的 enum"
    ```sv linenums="1"
    enum dup_e { A = 1, B = 1 };  //  ILLEGAL (1)
    ```

    1.  兩個 item 的值相同。

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> 宣告、自動給值和指定值
    - <!-- md:pssgen 3.0.0 --> 以第一個 item 為預設值

!!! info "PSSGen"
    - v3.0.0 以前，沒有初始化的 enum 變數是錯誤 (`INTVAR-0001`)。
    - 從 v3.0.0 開始，重複的值不會報錯。自動給的值和別的 item 重複時 (`{ A = 1, B = 0, C }`)，從 v2.4.0 開始就不會報錯。這兩個 item 比較起來會相等。

## 基底型別 {#enum-base-type}
<!-- md:lrm 2.1 --> <!-- md:pssgen-unsupported -->

名字後面的 `: <integer type>` 用來指定 item 值的寬度和正負號。

```sv linenums="1"
enum opcode_e : bit [2] { NOP, LD, ST, JMP };          //  JMP: 3
enum level_e  : int [4] { NEG = -8, ZERO = 0, POS = 7 };
```

???+ failure "不合法的基底型別"
    ```sv linenums="1"
    enum small_e : bit [2] { A = 3, B };         //  ILLEGAL (1)
    enum small_e : bit [2] { A = -1 };           //  ILLEGAL (2)
    enum small_e : int in [1..10] { A = 1 };     //  ILLEGAL (3)
    ```

    1.  `A` 已經是 `bit [2]` 的最大值，`B` 沒有值可以用。
    2.  無號的基底型別不能有負數。
    3.  基底型別不能有值域。

## 使用和轉型 {#enum-reference-and-cast}
<!-- md:pssgen 2.4.0 -->

item 的寫法是 `<type>::<item>`。如果那個位置本來就預期是這個 enum 型別，例如在指定敘述的右邊或 `==` 裡，只寫 item 的名字就可以。enum 可以和 `int`、`bit`、`bool` 或其他 enum 互相轉型 (LRM 3.1 §7.12)。

```sv linenums="1"
enum config_modes_e { UNKNOWN, MODE_A = 10, MODE_B = 20 };

config_modes_e m;
config_modes_e n = config_modes_e::MODE_B;   //  n: MODE_B
m = MODE_A;                                  //  m: UNKNOWN -> MODE_A
int  v  = (int) m;                           //  v: 10
m = (config_modes_e) 20;                     //  m: MODE_A -> MODE_B
bool nz = (bool) config_modes_e::UNKNOWN;    //  nz: false
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    把值轉成 enum 或 `bool`，例如 `(config_modes_e) 20`、`(bool) config_modes_e::UNKNOWN`

## 隨機 {#enum-random}
<!-- md:pssgen 3.0.0 -->

`rand` enum 只會是它的 item 之一，constraint 可以再縮小範圍。

```sv linenums="1"
enum config_modes_e { UNKNOWN, MODE_A = 10, MODE_B = 20, MODE_C = 35, MODE_D = 40 };

rand config_modes_e mode;
constraint mode != UNKNOWN;    //  MODE_A, MODE_B, MODE_C or MODE_D
```

!!! info "PSSGen"
    v3.0.0 以前，`rand` enum 可能是任何整數值，不限於它的 item。

## 值域 {#enum-value-domain}
<!-- md:pssgen-unsupported -->

型別名字後面的 `in [...]` 會限制變數只能是某些 item。隨機化時，值域的作用和 constraint 一樣。沒有初始化的變數，是值域裡第一個宣告的 item。

```sv linenums="1"
rand config_modes_e in [MODE_A..MODE_C] modeAC;   //  MODE_A, MODE_B or MODE_C
rand config_modes_e in [..MODE_B]       modeUB;   //  UNKNOWN, MODE_A or MODE_B
rand config_modes_e in [MODE_B..]       modeBD;   //  MODE_B, MODE_C or MODE_D
     config_modes_e in [MODE_C, MODE_A] modeCA;   //  modeCA: MODE_A
```

!!! info "預設值"
    以值域裡的第一個 item 為預設值，是 LRM 3.1 新增的規則。

## 擴充 {#enum-extend}
<!-- md:pssgen-unsupported -->

`extend enum` 可以加入新的 item。它們的值遵守同樣的規則，就像接在原本的宣告後面一樣 (LRM 3.1 §17.2.4)。

```sv linenums="1"
enum color_e { RED, GREEN };
extend enum color_e { BLUE };   //  BLUE: 2
```

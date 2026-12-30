---
title: 整數型別
description: LRM 3.1 §7.2 Integer types
source: a595661964ff
---

# 整數型別

## Bit {#datatypes_integertypes_bit}
<!-- md:pssgen 1.0.0 -->

`bit` 是整數型別，預設是**無號**、寬度 **1 位元**、值域 **{0, 1}**。

### 宣告 bit {#declare-a-bit}
```sv linenums="1"
bit singleBit;
```

### 宣告 **8 位元**寬的 `bit` {#declare-8-bits-wide-bit-type}
位元寬度決定可以用的值：**{0..(2^width^-1)}**
=== "單一邊界"
    ```sv linenums="1"
    bit [8] singleByte;     //  possible values: {0..255};
    ```

=== "雙邊界"
    ```sv linenums="1"
    bit [7:0] singleByte;   //  possible values: {0..255};
    ```

    !!! note "下界必須是 `0`"
    !!! warning "**雙邊界**從 LRM 2.0 開始不建議使用，並在 LRM 3.1 移除 (§7.2.1)"
        請用單一邊界的寫法：`bit [8]`。
    !!! info "PSSGen"
        從 v3.1.0 開始，雙邊界是錯誤。單一邊界的寫法在所有版本都可以用。


### 宣告時指定值域 {#declared-with-specified-value-domain}
<!-- md:pssgen 2.4.0 -->

變數可以用的值，是位元寬度允許的值和值域的交集。
```sv linenums="1"
bit [8] in [0, 1, 5]             singleByte;    //  value domain: {0, 1, 5}
bit [8] in [..2]                 singleByte;    //  value domain: {0, 1, 2}
bit [8] in [6..8]                singleByte;    //  value domain: {6, 7, 8}
bit [8] in [254..]               singleByte;    //  value domain: {254, 255}
bit [8] in [5, ..2, 6..8, 254..] singleByte;    //  value domain: {0, 1, 2, 5, 6, 7, 8, 254, 255}
```

!!! info "預設值"
    沒有初始化的變數是 `0`。從 LRM 3.1 開始，如果值域不包含 `0`，變數會改用值域裡最小的值 (LRM 3.1 §7.2.1)：`bit [8] in [6..8] singleByte;` 的初始值是 `6`。LRM 3.0 以前，不管值域是什麼，預設值都是 `0`。

!!! tip
    指定值域對隨機變數很有用。下面的兩種寫法效果相同：
    === "值域寫在宣告裡"
        ```sv linenums="1"
        rand bit [8] in [5, ..2, 6..8, 253..] singleByte;
        ```

    === "值域寫在 `constraint` 裡"
        ```sv linenums="1"
        rand bit [8] singleByte;
        constraint {
            singleByte in [0..2, 5..8, 253..255];
        }
        ```

    沒有寫出一端的範圍（例如 `..2` 或 `253..`）可以用在值域，但不能用在 `in` 運算子的範圍裡，那裡兩端都要寫 (LRM 3.1 §8.5.9)。

!!! Success "PSSGen：支援的值域寫法"
    - <!-- md:pssgen 2.4.0 --> 範圍，例如 `[..2]`、`[6..8]`、`[254..]`
    - <!-- md:pssgen 3.1.0 --> 單一值，可以單獨使用或和範圍一起使用，例如 `[0, 1, 5]`、`[5, ..2, 6..8, 254..]`

!!! info "PSSGen"
    從 v3.1.0 開始，以值域裡最小的值為預設值。

## Integer {#datatypes_integertypes_integer}
<!-- md:pssgen 1.0.0 -->

`int` 是整數型別，預設是**有號**、寬度 **32 位元**、值域 **{-2^31^..(2^31^-1)}**。

### 宣告 integer {#declare-an-integer}
```sv linenums="1"
int int32;
```

!!! info "PSSGen"
    從 v3.1.0 開始，單純的 `int` 是 32 位元寬。較早的版本會保留更大的值，所以超過 32 位元的結果（例如 `1 << 31`）在不同版本會不一樣。

### 宣告 **8 位元**寬的 `int` {#declare-8-bits-wide-int-type}
位元寬度決定可以用的值：**{-2^width-1^..(2^width-1^-1)}**
=== "單一邊界"
    ```sv linenums="1"
    int [8] int8;       //  possible values: {-128..127}
    ```

=== "雙邊界"
    ```sv linenums="1"
    int [7:0] int8;     //  possible values: {-128..127}
    ```

    !!! note "下界必須是 `0`"
    !!! warning "**雙邊界**從 LRM 2.0 開始不建議使用，並在 LRM 3.1 移除 (§7.2.1)"
        請用單一邊界的寫法：`int [8]`。
    !!! info "PSSGen"
        從 v3.1.0 開始，雙邊界是錯誤。單一邊界的寫法在所有版本都可以用。

### 宣告時指定值域 {#declared-with-specified-value-domain_1}
<!-- md:pssgen 2.4.0 -->

變數可以用的值，是位元寬度允許的值和值域的交集。
```sv linenums="1"
int [8] in [0, 1, 5]                  int8; //  value domain: {0, 1, 5}
int [8] in [..(-127)]                 int8; //  value domain: {-128, -127}
int [8] in [6..8]                     int8; //  value domain: {6, 7, 8}
int [8] in [126..]                    int8; //  value domain: {126, 127}
int [8] in [5, ..(-127), 6..8, 126..] int8; //  value domain: {-128, -127, 5, 6, 7, 8, 126, 127}
```

!!! info "預設值"
    沒有初始化的變數是 `0`。從 LRM 3.1 開始，如果值域不包含 `0`，變數會改用值域裡最小的值 (LRM 3.1 §7.2.1)：`int [8] in [6..8] int8;` 的初始值是 `6`。LRM 3.0 以前，不管值域是什麼，預設值都是 `0`。

!!! tip
    指定值域對隨機變數很有用。下面的兩種寫法效果相同：
    === "值域寫在宣告裡"
        ```sv linenums="1"
        rand int [8] in [5, ..(-127), 6..8, 126..] int8;
        ```

    === "值域寫在 `constraint` 裡"
        ```sv linenums="1"
        rand int [8] int8;
        constraint {
            int8 in [-128..-127, 5..8, 126..127];
        }
        ```

    沒有寫出一端的範圍（例如 `..(-127)` 或 `126..`）可以用在值域，但不能用在 `in` 運算子的範圍裡，那裡兩端都要寫 (LRM 3.1 §8.5.9)。

!!! Success "PSSGen：支援的值域寫法"
    - <!-- md:pssgen 2.4.0 --> 範圍，例如 `[..(-127)]`、`[6..8]`、`[126..]`
    - <!-- md:pssgen 3.1.0 --> 單一值，可以單獨使用或和範圍一起使用，例如 `[0, 1, 5]`、`[5, ..(-127), 6..8, 126..]`

!!! info "PSSGen"
    從 v3.1.0 開始，以值域裡最小的值為預設值。

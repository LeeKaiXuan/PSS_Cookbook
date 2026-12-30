---
title: 整數
description: LRM 3.1 §4.6.1 Integer constants
source: 697910f20a69
---

# 整數 {#integer}

| 進位 | 不指定寬度 | 指定進位：`[size]'[s]<base><digits>` |
| :--- | :------ | :-------------------------------- |
| [十進位](#decimal) | `123`（有號） | `8'd200`, `8'sd5` |
| [十六進位](#hexadecimal) | `0xFF`（無號） | `8'hFF`, `8'shF` |
| [八進位](#octal) | `017`（有號） | `8'o17`, `8'so17` |
| [二進位](#binary) | `0b1010`（無號） | `4'b1010`, `4'sb1010` |

- 指定進位的數字是無號數，除非單引號後面有 `s`。`s`、進位字母和數字都不分大小寫。
- 數字比 size 寬時，會從左邊截斷。比 size 窄時會補 `0`；如果是有號數，則補自己最左邊的位元。
- 沒有 size 的數字至少 32 位元寬，數值需要時會更寬。
- `_` 可以放在數字中的任何位置，但不能在最前面，只用來分組。

## 十進位 {#decimal}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
int      intA = 123;         //  intA: 0 -> 123
int      intB = 1_000_000;   //  intB: 0 -> 1000000
bit [64] bigA = 4294967296;  //  bigA: 0 -> 4294967296 (34 bits)
bit [16] decA = 8'd200;      //  decA: 0 -> 200
bit [16] decB = 4'd17;       //  decB: 0 -> 1 (truncated to 4 bits)
int [16] decC = 8'sd5;       //  decC: 0 -> 5
```

負號會對後面的數字取負值，所以無號數會變成很大的正數：

```sv linenums="1"
int intA;
intA = -12 / 3;      //  intA: -4
intA = -'d12 / 3;    //  intA: 1431655761 ((2**32 - 12) / 3)
intA = -'sd12 / 3;   //  intA: -4
intA = -4'sd12 / 3;  //  intA: 1 (4'sd12 is -4)
```

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> `123`, `8'd200`
    - <!-- md:pssgen 2.1.0 --> `_`
    - <!-- md:pssgen 2.4.0 --> 依 size 截斷、超過 32 位元的值
    - <!-- md:pssgen 3.1.0 --> `s`

!!! info "PSSGen"
    - 沒有 size 的數字是 65 位元寬，所以 `-'d12 / 3` 的結果是 -1431655770。
    - 在 v2.1.0 到 v2.3.1_pre，超過 32 位元的十進位數字（例如 `4294967296`）會變成 `0`，而且沒有警告。

## 十六進位 {#hexadecimal}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
bit [32] hexA = 0xFF;           //  hexA: 0 -> 255
bit [32] hexB = 0XfF;           //  hexB: 0 -> 255
bit [64] hexC = 0x7_0000_0000;  //  hexC: 0 -> 30064771072 (35 bits)
bit [32] hexD = 32'hDEAD_BEEF;  //  hexD: 0 -> 3735928559
bit [16] hexE = 4'hFF;          //  hexE: 0 -> 15 (truncated to 4'hF)
bit [16] hexF = 8'h FF;         //  hexF: 0 -> 255
int [16] hexG = 8'shF;          //  hexG: 0 -> -1 (padded with 1s to 8'hFF)
int [16] hexH = 8'hF;           //  hexH: 0 -> 15 (padded with 0s to 8'h0F)
```

!!! warning "`8'shF` 是 -1"
    有號數會用自己最左邊的位元來補，所以 15 要寫成 `8'sh0F`。LRM 3.0 以前，有號數補的是 `0`，`8'shF` 是 15。

???+ failure "不合法"
    ```sv linenums="1"
    bit [8] hexA = 8' hFF;  //  ILLEGAL SYNTAX (1)
    bit [8] hexB = 0'hF;    //  ILLEGAL SYNTAX (2)
    bit [8] hexC = 'h_FF;   //  ILLEGAL SYNTAX (3)
    ```

    1.  單引號和進位字母之間不能有空白。
    2.  size 不能是 0。
    3.  數字不能以 `_` 開頭。

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> `0xFF`, `8'hFF`
    - <!-- md:pssgen 2.1.0 --> `0X`, `_`
    - <!-- md:pssgen 2.4.0 --> 依 size 截斷、超過 32 位元的值
    - <!-- md:pssgen 3.1.0 --> `s`、進位字母後面的空白

## 八進位 {#octal}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
int      octA = 017;    //  octA: 0 -> 15
int      octB = 010;    //  octB: 0 -> 8, not 10
bit [16] octC = 8'o17;  //  octC: 0 -> 15
```

???+ failure "不合法"
    ```sv linenums="1"
    int octA = 089;  //  ILLEGAL SYNTAX (1)
    ```

    1.  開頭的 `0` 表示八進位，而 `8` 和 `9` 不是八進位的數字。

## 二進位 {#binary}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
bit [8]  binA = 0b1010;    //  binA: 0 -> 10
bit [8]  binB = 0B1_0;     //  binB: 0 -> 2
bit [16] binC = 4'b1010;   //  binC: 0 -> 10
int [16] binD = 4'sb1010;  //  binD: 0 -> -6
```

`0b` 開頭的寫法需要 LRM 2.1 以上。

???+ failure "不合法"
    ```sv linenums="1"
    bit [8] binA = 0b102;  //  ILLEGAL SYNTAX (1)
    ```

    1.  `2` 不是二進位的數字。

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> `4'b1010`
    - <!-- md:pssgen 2.4.0 --> `0b`, `0B`
    - <!-- md:pssgen 3.1.0 --> `s`

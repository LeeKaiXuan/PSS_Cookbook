---
title: 避免左移溢位
description: 讓左移後的值不超出運算元的寬度
source: 3f294472b7a3
---

# 避免左移溢位

## 問題 {#problem}
移位運算子以左運算元的位元寬度計算。如果 RHS 的移位量大於或等於這個寬度，結果會溢位成 `0`，通常沒有意義。

```sv linenums="1"
bit [8] byteVal  = 8'h01;
bit [8] byteShift = byteVal << 9; //  byteShift: 0 -> 8'h00 (overflowed to zero)
```

!!! info "LRM 3.1：較寬的目標會讓移位變寬"
    LRM 3.1 規定了數值運算式的寬度如何決定 (§8.7)。在指定敘述裡，如果目標比運算式寬，這個寬度會傳進運算式，移位再把它傳給左運算元。所以 `bit [16] r = byteVal << 9;` 會用 16 位元移位，結果是 `16'h0200`。上面會溢位，是因為目標和運算元一樣窄。如果移位的寬度由自己決定（沒有更寬的目標傳進來），也會溢位。下面的解法不依賴這些規則，所以在任何工具上結果都一樣。

## 解法 {#solution}
確認移位時的寬度足以容納結果。以下任一種做法都可以。

=== ":fontawesome-regular-face-smile:{.green} 解法 1"
    把運算元宣告得夠寬，讓移位量不超過它的位元寬度。
    ```sv linenums="1"
    bit [16] wideVal   = 16'h0001;
    bit [16] wideShift = wideVal << 9; //  wideShift: 0 -> 16'h0200 (fits without overflow)
    ```

=== ":fontawesome-regular-face-smile:{.green} 解法 2"
    移位之前，先把較窄的值指定給較寬的變數。
    ```sv linenums="1"
    bit [8 ] narrowVal = 8'h01;
    bit [16] dstVal    = narrowVal;   //  extend to 16 bits first
    dstVal = dstVal << 9;             //  dstVal: 0 -> 16'h0200
    ```

=== ":fontawesome-regular-face-smile:{.green} 解法 3"
    移位之前，先把運算元轉型成較寬的型別。
    ```sv linenums="1"
    bit [8]  byteVal   = 8'h01;
    bit [16] castShift = ((bit [16]) byteVal) << 9; //  castShift: 0 -> 16'h0200
    ```

!!! info "PSSGen"
    - 從 v3.0.0 開始，較寬的目標會讓移位變寬。在 v2.4.0 和 v2.4.1，`bit [16] r = byteVal << 9;` 的結果是 `0`。
    - 解法 3 的轉型從 v2.4.0 開始支援。

## 延伸閱讀 {#see-also}
- [運算子與運算式](../reference/operators/index.md)

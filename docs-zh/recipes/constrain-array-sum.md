---
title: 限制陣列的總和
description: 在 constraint 裡使用 array 的 sum()
source: 3b82b5f16f55
---

# 限制陣列的總和

## 問題 {#problem}
隨機陣列的每個 element 可以自由變化，但總和必須等於指定的值，例如一組 size 加起來要等於 buffer 的長度。

## 解法 {#solution}
在 `constraint` 裡對陣列呼叫 `sum()`。可以同時限制每個 element，例如限制範圍。

```sv linenums="1"
rand array<int, 4> sizes;

constraint {
    sizes.sum() == 64;
    foreach (sizes[i]) sizes[i] in [1..32];
}
//  e.g., sizes: {0, 0, 0, 0} -> {9, 30, 4, 21}
```

!!! note
    - `sum()` constraint 適用於 *element* 是隨機 `bit` 或 `int` 的陣列 (LRM 3.1 §7.9.2.2)。在 constraint 以外，[`sum()`](../reference/data-types/collections/arrays.md#sum_float) 也可以用在浮點數 *element*。
    - 用方括號宣告的陣列 (`rand int intArray [2];`) 也可以用同樣的 constraint。

!!! info "PSSGen"
    請給每個 element 一個小範圍。PSSGen 以嘗試隨機值的方式找出 `sum()` constraint 的 element，所以如果 element 沒有範圍（例如單純的 `int`）或範圍很大（例如四個 element 都在 `[1..4096]`），求解會因為 `randomize fail` 錯誤而停止。

## 延伸閱讀 {#see-also}
- [Array：function int `sum()`](../reference/data-types/collections/arrays.md#sum_int)

---
title: 運算子與運算式
description: LRM 3.1 §8 Operators and expressions
source: 7a45f870d570
---

# 運算子與運算式

## 運算子和資料型別 {#expression-operators-and-data-types}
每個運算子的作用，以及可以使用的型別 (LRM 3.1 §8.4)：

<div class="operators" markdown>

| 寫法 | 作用 | 運算元 | 結果 | PSSGen |
| :--- | :--- | :--- | :--- | :--- |
| `a + b` `a - b`<br>`a * b` `a / b`<br>`a ** b` | 四則運算、次方 | 數值 | 數值 | <!-- md:pssgen 2.0.0 --><br>`**`：<!-- md:pssgen-unsupported --> |
| `a % b` | 餘數 | 整數 | 整數 | <!-- md:pssgen 1.0.0 --> |
| `-a` | 改變正負號 | 數值 | 和 `a` 相同 | <!-- md:pssgen 1.0.0 --> |
| `a < b` `a <= b`<br>`a > b` `a >= b` | 比較大小 | 數值 | 布林值 | <!-- md:pssgen 2.0.0 --> |
| `a == b` `a != b` | 比較是否相等 | 任何 plain-data 或 reference 型別 | 布林值 | <!-- md:pssgen 2.0.0 --> |
| `a in [1..5]` | 檢查值是否在集合裡 | 任何 plain-data 型別 | 布林值 | <!-- md:pssgen 1.0.0 --> |
| `a && b` `a || b` | 邏輯 AND、OR | 布林值 | 布林值 | <!-- md:pssgen 2.0.0 --> |
| `!a` | 邏輯 NOT | 布林值 | 布林值 | <!-- md:pssgen 1.0.0 --> |
| `c ? a : b` | `c` 是 true 時選 `a`，否則選 `b` | `c`：布林值<br>`a`、`b`：任何 plain-data 或 reference 型別 | 和 `a`、`b` 相同 | <!-- md:pssgen 3.1.0 --> |
| [`a & b` `a | b`<br>`a ^ b`](bitwise-operators.md#operator_binarybitwise_binary_bitwise_operators "AND OR XOR") | 每個位元的 AND、OR、XOR | 整數 | 整數 | <!-- md:pssgen 2.1.0 --> |
| `~a` | 每個位元反相 | 整數 | 和 `a` 相同 | <!-- md:pssgen 2.4.0 --> |
| `&a` `|a` `^a` | 把所有位元縮減 (reduction) 成一個 | 整數 | 一個位元 | <!-- md:pssgen-unsupported --> |
| `a << n` `a >> n` | 左移、右移 | 整數 | 整數 | <!-- md:pssgen 1.0.0 --> |
| `a[i]` | 選取一個位元 (bit-select) | 整數 | 整數 | <!-- md:pssgen 2.2.0 --> |
| `a[7:4]` | 選取一段位元 (part-select) | 整數 | 整數 | <!-- md:pssgen 2.4.0 --> |
| `a[i]` | 選取一個 element | `a`：array、list 或 map | `a` 的 *element* 型別 | <!-- md:pssgen 2.2.0 --> |
| `(int) a` | 轉換型別 (`cast`) | 數值、布林值或 enum | `()` 裡的型別 | <!-- md:pssgen 2.4.0 --> |

</div>

!!! info "結果的寬度"
    上面的型別說明運算子回傳*哪一種*值。位元寬度和正負號則依照數值運算式的計算規則 (LRM 3.1 §8.7)：在 `bit [16] z = x + y;` 裡，16 位元的目標寬度會傳進 `x + y`，所以總和不會以運算元的寬度溢位。

!!! tip "範例：[避免左移溢位](../../recipes/avoid-shift-overflow.md)"

!!! info "PSSGen"
    - `cast` 只能轉成整數型別。
    - 從 v3.1.0 開始，結果的寬度遵守這些規則，但有兩個例外：
        - 在 `constraint` 裡，運算式用無限大小的整數計算，所以中間結果永遠不會溢位。
        - 沒有 size 的數字（例如 `1`）是 65 位元寬。LRM 要求至少 32 位元，所以 `(0xFFFFFFFF + 1) == 0` 在 PSSGen 是 false，但依 LRM 是 true。

## 優先順序和結合方向 {#operator-precedence-and-associativity}
沒有括號時，層級數字小的運算子先計算 (LRM 3.1 §8.4.1)：

| 層級 | 運算子 |
| :---: | :--- |
| 1 | `()` `[]` |
| 2 | `cast`、一元 `-` `!` `~` `&` `|` `^` |
| 3 | `**` |
| 4 | `*` `/` `%` |
| 5 | 二元 `+` `-` |
| 6 | `<<` `>>` |
| 7 | `<` `<=` `>` `>=` `in` |
| 8 | `==` `!=` |
| 9 | 二元 `&` |
| 10 | 二元 `^` |
| 11 | 二元 `|` |
| 12 | `&&` |
| 13 | `||` |
| 14 | `?:` |

同一層級由左到右計算：`a - b + c` 就是 `(a - b) + c`。只有 `cast` 和 `?:` 由右到左：`a ? b : c ? d : e` 就是 `a ? b : (c ? d : e)`。

---
title: 位元運算子
description: LRM 3.1 §8.5.5 Bitwise operators
source: 402fed09ce9d
---

# 位元運算子 {#operator_binarybitwise_binary_bitwise_operators}
<!-- md:pssgen 2.1.0 -->

PSS 支援 3 種基本的位元運算子：

1. 位元 AND `&`
2. 位元 OR `|`
3. 位元 XOR `^`

## 常數 **op** 常數 {#constant-op-constant}
```sv linenums="1"
bit [8] byteAND = 8'b0110_1001 & 8'b0000_1111;  //  byteAND: 0 -> 8'b0000_1001
bit [8] byteOR  = 8'b0110_1001 | 8'b0000_1111;  //  byteOR : 0 -> 8'b0110_1111
bit [8] byteXOR = 8'b0110_1001 ^ 8'b0000_1111;  //  byteXOR: 0 -> 8'b0110_0110
```

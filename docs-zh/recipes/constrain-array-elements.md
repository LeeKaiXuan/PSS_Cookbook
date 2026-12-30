---
title: 限制陣列的每個 element
description: 用 foreach 對隨機陣列的每個 element 套用同一個 constraint
source: bbfbbf1ab480
---

# 限制陣列的每個 element

## 問題 {#problem}
隨機陣列的每個 element 都要符合同一個 constraint。如果每個 index 各寫一個，陣列一大就寫不完。

## 解法 {#solution}
用 `foreach` constraint 搭配 *index_identifier*。裡面的 constraint 會依序套用到每個 element。

=== ":fontawesome-regular-face-frown:{.red} 逐一列出 *element*"
    ```sv linenums="1"
    rand array<bit [4], 4> nibbleArray;
    constraint {
        nibbleArray[0] in [2..3];
        nibbleArray[1] in [2..3];
        nibbleArray[2] in [2..3];
        nibbleArray[3] in [2..3];
    }
    ...
    //  do something with solved nibbleArray
    ```

=== ":fontawesome-regular-face-smile:{.green} 使用 `foreach`"
    ```sv linenums="1"
    rand array<bit [4], 4> nibbleArray;
    constraint {
        foreach(nibbleArray[i]) nibbleArray[i] in [2..3];   // (1)!
    }
    ...
    //  do something with solved nibbleArray
    ```

    1. 用 *iterator_identifier* 的寫法 `foreach (i : nibbleArray) i in [2..3];` 意思相同，因為 iterator 就是 *element* 的別名 (LRM 3.1 §13.1.8)。

!!! info "PSSGen"
    *iterator_identifier* 的寫法從 v3.1.0 開始可以正常使用。較早的版本接受這種寫法，但求解時常常因為 `randomize fail` 錯誤而停止，請改用 *index_identifier* 的寫法。

## 延伸閱讀 {#see-also}
- [Array：`foreach` 敘述](../reference/data-types/collections/arrays.md#foreach)
- [Procedural：`foreach` 敘述](../reference/procedural/index.md#foreach)

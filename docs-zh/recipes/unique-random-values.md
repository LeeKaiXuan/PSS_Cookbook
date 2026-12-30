---
title: 用 shuffle() 產生不重複的隨機值
description: 從一組候選值中抽出不重複的隨機值，不必求解大型的 unique constraint
source: 9585d7cf389e
---

# 用 `shuffle()` 產生不重複的隨機值

## 問題 {#problem}
多個變數的隨機值必須兩兩不同。`unique` constraint 可以直接表達這件事，但 solver 必須搜尋這些值；變數用掉越多候選值，搜尋就越困難。

## 解法 {#solution}
把所有候選值放進 `list`，用 `shuffle()` 打亂，再從 list 前面依序取值。每個值最多用一次，所以不需要 solver 就能保證不重複。

=== ":fontawesome-regular-face-frown:{.red} 使用 `unique`"
    ```sv linenums="1"
    rand array<bit [4], 4> nibbleArray;
    constraint {
        unique {nibbleArray[0], nibbleArray[1], nibbleArray[2], nibbleArray[3]};
    }
    ...
    //  do something with solved nibbleArray
    ```

=== ":fontawesome-regular-face-smile:{.green} 使用 `shuffle`"
    ```sv linenums="1"
    array<bit [4], 4> nibbleArray;
    list <bit [4]   > element_pool;
    exec pre_solve {
        repeat (i : 16) element_pool.push_back(i);  //  element_pool: {} -> {0..15}
        element_pool.shuffle();
        foreach(nibbleArray[i]) nibbleArray[i] = element_pool.pop_front();
    }
    ...
    //  do something with solved nibbleArray
    ```

!!! note "LRM 3.1：`unique` 用在整個陣列"
    從 LRM 3.1 開始，`unique` 也可以直接接 array、list 或它們的 slice，不用大括號 (LRM 3.1 §13.1.10)：
    ```sv linenums="1"
    constraint {
        unique nibbleArray;         //  all elements differ
        unique nibbleArray[0..2];   //  nibbleArray[0], nibbleArray[1] and nibbleArray[2] differ
    }
    ```
    LRM 3.0 以前，要像上面的範例一樣，在大括號裡列出每個 *element*。

!!! info "PSSGen"
    - `unique nibbleArray;` 和 slice 的寫法從 v3.1.0 開始支援。
    - 從 v3.1.0 開始，就算所有候選值都用完（例如 16 個不重複的 `bit [4]` 值），`unique` 也能求解。較早的版本在這種情況會因為 `randomize fail` 錯誤而停止，請改用 `shuffle()`。

## 延伸閱讀 {#see-also}
- [List：function void `shuffle()`](../reference/data-types/collections/lists.md#shuffle)
- [List：function `pop_front()`](../reference/data-types/collections/lists.md#pop_front)

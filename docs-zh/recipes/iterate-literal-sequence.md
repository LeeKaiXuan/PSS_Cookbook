---
title: 逐一處理寫死的一串值
description: 直接把 aggregate literal 當成 foreach 的 collection
source: d87d20658659
---

# 逐一處理寫死的一串值

## 問題 {#problem}
迴圈要逐一處理一串固定的值。只為了跑一次迴圈而宣告 collection 變數，會讓程式變得雜亂。

## 解法 {#solution}
把這串值寫成 aggregate literal，直接放在 `foreach` 的括號裡。也可以用 map 的 literal，它的 key 會對應到 *index_identifier*。

=== ":fontawesome-regular-face-frown:{.red} 在外面定義"
    ```sv linenums="1"
    list<int> values;
    array<int, 4> sequenceArray = {2, 4, 6, 8};
    foreach (i : sequenceArray) {
        values.push_back(i);    //  i: 2 -> 4 -> 6 -> 8
    }
    ```

=== ":fontawesome-regular-face-smile:{.green} 直接寫在裡面"
    ```sv linenums="1"
    list<int> values;
    list<int> indexes;
    foreach (i : {2, 4, 6, 8}[j]) {
        values.push_back(i);    //  i: 2 -> 4 -> 6 -> 8
        indexes.push_back(j);   //  j: 0 -> 1 -> 2 -> 3
    }
    ```

=== ":cloud_tornado: 在裡面寫成 collection"
    ```sv linenums="1"
    list<int> values;
    list<string> keys;
    foreach (i : {"A":10, "B":11, "C":12, "D":13, "E":14, "F":15}[j]) {
        values.push_back(i);    //  i: 10  -> 11  -> 12  -> 13  -> 14  -> 15 (1)
        keys.push_back(j);      //  j: "A" -> "B" -> "C" -> "D" -> "E" -> "F"
    }
    ```

    1. LRM 沒有規定 map 的 *key* 順序，所以不要依賴這個順序。

## 延伸閱讀 {#see-also}
- [Procedural：`foreach` 敘述](../reference/procedural/index.md#foreach)

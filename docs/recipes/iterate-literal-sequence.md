---
title: Iterate over a Literal Sequence
description: Use an aggregate literal directly as the foreach collection
---

# Iterate over a Literal Sequence

## Problem
A loop needs to visit a fixed sequence of values, and declaring a collection variable
only to iterate over it once adds noise.

## Solution
Write the sequence as an aggregate literal directly in the `foreach` header. A map
literal works as well; its keys are bound to the *index_identifier*.

=== ":fontawesome-regular-face-frown:{.red} Defined outside"
    ```sv linenums="1"
    list<int> values;
    array<int, 4> sequenceArray = {2, 4, 6, 8};
    foreach (i : sequenceArray) {
        values.push_back(i);    //  i: 2 -> 4 -> 6 -> 8
    }
    ```

=== ":fontawesome-regular-face-smile:{.green} Defined inside"
    ```sv linenums="1"
    list<int> values;
    list<int> indexes;
    foreach (i : {2, 4, 6, 8}[j]) {
        values.push_back(i);    //  i: 2 -> 4 -> 6 -> 8
        indexes.push_back(j);   //  j: 0 -> 1 -> 2 -> 3
    }
    ```

=== ":cloud_tornado: Defined as a collection inside"
    ```sv linenums="1"
    list<int> values;
    list<string> keys;
    foreach (i : {"A":10, "B":11, "C":12, "D":13, "E":14, "F":15}[j]) {
        values.push_back(i);    //  i: 10  -> 11  -> 12  -> 13  -> 14  -> 15 (1)
        keys.push_back(j);      //  j: "A" -> "B" -> "C" -> "D" -> "E" -> "F"
    }
    ```

    1. The LRM leaves the order of a map's *key*s undetermined, so do not rely on this order.

## See also
- [Procedural: `foreach` statement](../reference/procedural/index.md#foreach)

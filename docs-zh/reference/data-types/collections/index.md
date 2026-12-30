---
title: Collection
description: LRM 3.1 §7.9 Collections
source: 4710c6ac797f
---

# Collection {#collections}

一個 collection 可以存放多個同型別的 element。

| Collection | 存放的內容 | 大小 | `[]` 裡面放 | `rand` |
| :--------- | :---- | :--- | :--------- | :----: |
| [`array`](arrays.md) | 有順序的 element | 固定 | index，從 `0` 開始 | :material-check: |
| [`list`](lists.md) | 有順序的 element | 可以改變 | index，從 `0` 開始 | :material-check: |
| [`map`](maps.md) | key 和 element 的配對，沒有順序 | 可以改變 | key | |
| [`set`](sets.md) | 不重複的 element，沒有順序 | 可以改變 | | |

element 的型別可以是 `rand` 時，array 或 list 才可以是 `rand`。list 的大小永遠不是隨機的。

## Literal {#collections-literal}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3>    arr  = {1, 2, 3};           //  arr : {1, 2, 3}
list<int>        vals = {1, 2, 2};           //  vals: {1, 2, 2}
set<int>         used = {1, 2, 2};           //  used: {1, 2}
map<string, int> ids  = {"a": 1, "b": 2};    //  ids : {"a": 1, "b": 2}
```

`{}` 是空的 list、map 或 set，也是它們的初始值。

## 複製 {#collections-copy}
<!-- md:pssgen 2.2.0 -->

`=` 會複製所有 element。之後修改複本，不會影響原本的 collection：

```sv linenums="1"
list<int> valsA = {1, 2};
list<int> valsB = valsA;    //  valsB: {1, 2}

valsB.push_back(3);         //  valsB: {1, 2} -> {1, 2, 3}, valsA: {1, 2}
```

### Element {#collections-copy-element}
<!-- md:pssgen 3.0.0 -->

取出來的 element 也是複本：

```sv linenums="1"
struct cfg_s { int size; }

cfg_s cfg;
list<cfg_s> cfgs;

cfgs.push_back(cfg);
cfgs[0].size = 9;           //  cfgs[0].size: 0 -> 9, cfg.size: 0
```

只有函式的參數不是複本，請看[參數](../../functions/index.md#function-parameter)。

## 巢狀 collection {#collections-nested}
<!-- md:pssgen 3.1.0 -->

element 也可以是 collection。每個 `[]` 往內一層：

```sv linenums="1"
list<array<int, 2>>    pairs = {{1, 2}, {3, 4}};
map<string, list<int>> ports = {"in": {1, 2}, "out": {3}};

int num = pairs[1][0];      //  num: 3

pairs[0][1] = 9;            //  pairs: {{1, 2}, {3, 4}} -> {{1, 9}, {3, 4}}
ports["out"].push_back(4);  //  ports["out"]: {3} -> {3, 4}
```

!!! info "PSSGen"
    - v3.1.0 以前，要先複製內層的 collection：`array<int, 2> pair = pairs[1];`，再讀取 `pair[0]`。
    - 不能把 set 的 literal 直接加進 set 的 list 或 set，例如 `sets.push_back({3})`。請加入 set 變數。

## 用在 constraint 和 activity {#collections-read-only}
<!-- md:pssgen 2.2.0 -->

constraint 和 activity 可以讀取 collection。只有 `exec` block 和函式可以修改它。

```sv linenums="1"
component pss_top {
    list<int> sizes = {2, 4, 8};

    action A {
        rand bit [4] size, num;

        constraint size in comp.sizes;            //  size: 2, 4 or 8
        constraint num == comp.sizes.size();      //  num : 3
    }
}
```

???+ failure "不合法的修改"
    ```sv linenums="1"
    constraint size == comp.sizes.pop_back();     //  ILLEGAL (1)
    ```

    1.  `pop_back()` 會修改 list。

## 常數 collection {#collections-const}
<!-- md:pssgen 3.0.0 -->

```sv linenums="1"
component pss_top {
    static const list<int> SIZES = {2, 4, 8};

    action A {
        rand int size;
        constraint size in SIZES;                 //  size: 2, 4 or 8
    }
}
```

???+ failure "不合法的修改"
    ```sv linenums="1"
    exec post_solve {
        SIZES[0] = 1;                             //  ILLEGAL (1)
        SIZES.push_back(16);                      //  ILLEGAL (1)
    }
    ```

    1.  collection 和它的 element 都不能修改。

## 運算子 {#operators}

| 運算子 | `array` | `list` | `map` | `set` |
| :------- | :-----: | :----: | :---: | :---: |
| `[]` | [:material-check:](arrays.md#index) | [:material-check:](lists.md#index) | [:material-check:](maps.md#index) | |
| `=` | [:material-check:](arrays.md#assignment) | [:material-check:](lists.md#assignment) | [:material-check:](maps.md#assignment) | [:material-check:](sets.md#assignment) |
| `==`, `!=` | [:material-check:](arrays.md#equality) | [:material-check:](lists.md#equality) | [:material-check:](maps.md#equality) | [:material-check:](sets.md#equality) |
| `in` | [:material-check:](arrays.md#in) | [:material-check:](lists.md#in) | [用在 key 或 value](maps.md#has-key) | [:material-check:](sets.md#in) |
| `foreach` | [:material-check:](arrays.md#foreach) | [:material-check:](lists.md#foreach) | [:material-check:](maps.md#foreach) | [:material-check:](sets.md#foreach) |

## Method {#methods}

| Method | `array` | `list` | `map` | `set` |
| :----- | :-----: | :----: | :---: | :---: |
| `size()` | [:material-check:](arrays.md#size) | [:material-check:](lists.md#size) | [:material-check:](maps.md#size) | [:material-check:](sets.md#size) |
| `insert()` | | [:material-check:](lists.md#insert) | [:material-check:](maps.md#insert) | [:material-check:](sets.md#insert) |
| `push_front()`, `push_back()` | | [:material-check:](lists.md#push_back) | | |
| `delete()` | | [:material-check:](lists.md#delete) | [:material-check:](maps.md#delete) | [:material-check:](sets.md#delete) |
| `pop_front()`, `pop_back()` | | [:material-check:](lists.md#pop_front) | | |
| `clear()` | | [:material-check:](lists.md#clear) | [:material-check:](maps.md#clear) | [:material-check:](sets.md#clear) |
| `shuffle()` | | [:material-check:](lists.md#shuffle) | | |
| `sum()` | [:material-check:](arrays.md#sum_int) | | | |
| `join()` | [:material-check:](arrays.md#join) | [:material-check:](lists.md#join) | | |
| `str_from_chars()` | [:material-check:](arrays.md#str_from_chars) | [:material-check:](lists.md#str_from_chars) | | |
| `keys()`, `values()` | | | [:material-check:](maps.md#keys) | |
| `to_list()` | [:material-check:](arrays.md#to_list) | | | [:material-check:](sets.md#to_list) |
| `to_set()` | [:material-check:](arrays.md#to_set) | [:material-check:](lists.md#to_set) | | |

## 不合法的 collection {#collections-illegal}

???+ failure "不合法"
    ```sv linenums="1"
    list<int>        vals  = {1};
    list<string>     names = {"1"};
    array<int, 1>    arr   = {1};
    bool             same;

    same = (vals == names);                       //  ILLEGAL (1)
    same = (vals == arr);                         //  ILLEGAL (1)
    foreach (e : vals) { vals.push_back(e); }     //  ILLEGAL (2)
    foreach (e : vals) { e = 0; }                 //  ILLEGAL (3)
    ```

    1.  兩邊的型別必須相同 (LRM 3.1 §8.5.3)。
    2.  `foreach` 的內容不能修改正在處理的 collection (LRM 3.1 §20.7.8)。
    3.  `e` 是唯讀的。

???+ failure "不合法的隨機"
    ```sv linenums="1"
    rand map<string, int> ids;                    //  ILLEGAL (1)
    rand set<int> used;                           //  ILLEGAL (1)
    ```

    1.  map 和 set 不能是隨機的 (LRM 3.1 §7.1)。

!!! info "PSSGen"
    比較兩個不同型別的 collection 時，不會報錯。

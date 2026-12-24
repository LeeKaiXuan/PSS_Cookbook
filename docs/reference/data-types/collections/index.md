---
title: Collections
description: LRM 3.1 §7.9 Collections
---

# Collections {#collections}

A collection holds many elements of one type.

| Collection | Holds | Size | `[]` takes | `rand` |
| :--------- | :---- | :--- | :--------- | :----: |
| [`array`](arrays.md) | Elements in order | Fixed | An index, from `0` | :material-check: |
| [`list`](lists.md) | Elements in order | Changes | An index, from `0` | :material-check: |
| [`map`](maps.md) | Pairs of a key and an element, no order | Changes | A key | |
| [`set`](sets.md) | Different elements, no order | Changes | | |

An array or a list can be `rand` when its element type can be. The size of a list is never random.

## Literals {#collections-literal}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3>    arr  = {1, 2, 3};           //  arr : {1, 2, 3}
list<int>        vals = {1, 2, 2};           //  vals: {1, 2, 2}
set<int>         used = {1, 2, 2};           //  used: {1, 2}
map<string, int> ids  = {"a": 1, "b": 2};    //  ids : {"a": 1, "b": 2}
```

`{}` is an empty list, map or set, which is also the initial value.

## Copy {#collections-copy}
<!-- md:pssgen 2.2.0 -->

`=` copies all the elements. A later change of the copy does not change the original:

```sv linenums="1"
list<int> valsA = {1, 2};
list<int> valsB = valsA;    //  valsB: {1, 2}

valsB.push_back(3);         //  valsB: {1, 2} -> {1, 2, 3}, valsA: {1, 2}
```

### Elements {#collections-copy-element}
<!-- md:pssgen 3.0.0 -->

An element is a copy too:

```sv linenums="1"
struct cfg_s { int size; }

cfg_s cfg;
list<cfg_s> cfgs;

cfgs.push_back(cfg);
cfgs[0].size = 9;           //  cfgs[0].size: 0 -> 9, cfg.size: 0
```

Only a function parameter is not a copy. See [Parameters](../../functions/index.md#function-parameter).

## Nested collections {#collections-nested}
<!-- md:pssgen 3.1.0 -->

An element can be a collection. Each `[]` goes one level deeper:

```sv linenums="1"
list<array<int, 2>>    pairs = {{1, 2}, {3, 4}};
map<string, list<int>> ports = {"in": {1, 2}, "out": {3}};

int num = pairs[1][0];      //  num: 3

pairs[0][1] = 9;            //  pairs: {{1, 2}, {3, 4}} -> {{1, 9}, {3, 4}}
ports["out"].push_back(4);  //  ports["out"]: {3} -> {3, 4}
```

!!! info "PSSGen"
    - Before v3.1.0, copy the inner collection first: `array<int, 2> pair = pairs[1];`, then read
      `pair[0]`.
    - A set literal cannot be added to a list or a set of sets, e.g., `sets.push_back({3})`. Add a set
      variable.

## In constraints and activities {#collections-read-only}
<!-- md:pssgen 2.2.0 -->

A constraint or an activity can read a collection. Only an `exec` block or a function can change it.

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

???+ failure "Illegal change"
    ```sv linenums="1"
    constraint size == comp.sizes.pop_back();     //  ILLEGAL (1)
    ```

    1.  `pop_back()` changes the list.

## Constant collections {#collections-const}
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

???+ failure "Illegal change"
    ```sv linenums="1"
    exec post_solve {
        SIZES[0] = 1;                             //  ILLEGAL (1)
        SIZES.push_back(16);                      //  ILLEGAL (1)
    }
    ```

    1.  Neither the collection nor its elements can change.

## Operators {#operators}

| Operator | `array` | `list` | `map` | `set` |
| :------- | :-----: | :----: | :---: | :---: |
| `[]` | [:material-check:](arrays.md#index) | [:material-check:](lists.md#index) | [:material-check:](maps.md#index) | |
| `=` | [:material-check:](arrays.md#assignment) | [:material-check:](lists.md#assignment) | [:material-check:](maps.md#assignment) | [:material-check:](sets.md#assignment) |
| `==`, `!=` | [:material-check:](arrays.md#equality) | [:material-check:](lists.md#equality) | [:material-check:](maps.md#equality) | [:material-check:](sets.md#equality) |
| `in` | [:material-check:](arrays.md#in) | [:material-check:](lists.md#in) | [Its keys or values](maps.md#has-key) | [:material-check:](sets.md#in) |
| `foreach` | [:material-check:](arrays.md#foreach) | [:material-check:](lists.md#foreach) | [:material-check:](maps.md#foreach) | [:material-check:](sets.md#foreach) |

## Methods {#methods}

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

## Illegal collections {#collections-illegal}

???+ failure "Illegal"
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

    1.  Both sides must have the same type (LRM 3.1 §8.5.3).
    2.  The body of a `foreach` cannot change the collection (LRM 3.1 §20.7.8).
    3.  `e` is read-only.

???+ failure "Illegal random"
    ```sv linenums="1"
    rand map<string, int> ids;                    //  ILLEGAL (1)
    rand set<int> used;                           //  ILLEGAL (1)
    ```

    1.  A map or a set cannot be random (LRM 3.1 §7.1).

!!! info "PSSGen"
    Comparing two collections of different types is not reported.

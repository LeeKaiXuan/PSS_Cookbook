---
title: Set
description: LRM 3.1 §7.9.5 Sets
---

# Set {#set}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

Holds each element only once. The elements have no order and no index.

<a id="initialization-assignment"></a>

## Declaration {#declarations}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
set<int>    usedA;                        //  usedA: {}
set<int>    usedB = {1, 2, 2};            //  usedB: {1, 2}
set<string> names = {"a", "b"};           //  names: {"a", "b"}
```

<a id="set-operators"></a>

## Contains `in` {#in}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
set<int> used = {1, 2};
bool hasTwo, hasFive;

hasTwo  = (2 in used);                    //  hasTwo : false -> true
hasFive = (5 in used);                    //  hasFive: false
```

Choose a random value that is not in the set:

```sv linenums="1"
set<int> used = {1, 2};
rand bit [2] id;

constraint !(id in used);                 //  id: 0 or 3
```

!!! info "PSSGen"
    `!(x in set)` in a constraint works since v3.1.0.

## Assign `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
set<int> usedA = {1, 2};
set<int> usedB;

usedB = usedA;                            //  usedB: {} -> {1, 2}
usedA = {3, 3, 4};                        //  usedA: {1, 2} -> {3, 4}
```

<a id="inequality"></a>

## Compare `==`, `!=` {#equality}
<!-- md:pssgen 2.2.0 -->

Equal when both have the same elements. The order does not matter.

```sv linenums="1"
set<int> usedA = {1, 2};
set<int> usedB = {2, 1};
set<int> usedC = {1, 2, 3};
bool same, diff;

same = (usedA == usedB);                  //  same: false -> true
diff = (usedA != usedC);                  //  diff: false -> true
```

## `foreach` {#foreach}
<!-- md:pssgen 2.2.0 -->

By element only. The order is not defined.

```sv linenums="1"
set<int> used = {3, 4};
int sum;

foreach (e : used) { sum += e; }          //  sum: 0 -> 7
```

???+ failure "Illegal index"
    ```sv linenums="1"
    set<int> used = {3, 4};
    int num, sum;

    num = used[0];                        //  ILLEGAL (1)
    foreach (used[i]) { sum += i; }       //  ILLEGAL (1)
    ```

    1.  A set has no index. Use `to_list()` to get a list.

---

<a id="set-methods"></a>

## `int size()` {#size}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
set<int> used = {1, 2};

int num = used.size();                    //  num: 2
```

## `void insert(T element)` {#insert}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
set<int> used = {1, 2};

used.insert(3);                           //  used: {1, 2} -> {1, 2, 3}
used.insert(2);                           //  used: {1, 2, 3} (1)
```

1.  `2` is already there, so nothing changes.

???+ failure "Illegal insert"
    ```sv linenums="1"
    set<int> used;

    used.insert("4");                     //  ILLEGAL (1)
    ```

    1.  The type of the element is wrong.

## `void delete(T element)` {#delete}
<!-- md:pssgen 2.2.0 -->

Takes the element, not an index, and returns nothing:

```sv linenums="1"
set<int> used = {1, 2};

used.delete(2);                           //  used: {1, 2} -> {1}
```

???+ failure "Illegal delete"
    ```sv linenums="1"
    set<int> used = {1, 2};

    used.delete(3);                       //  ILLEGAL (1)
    ```

    1.  The element must be in the set.

## `void clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
set<int> used = {1, 2};

used.clear();                             //  used: {1, 2} -> {}
```

## `list<T> to_list()` {#to_list}
<!-- md:pssgen 2.2.0 -->

The order is not defined:

```sv linenums="1"
set<int> used = {1, 2};

list<int> vals = used.to_list();          //  vals: {1, 2} or {2, 1}
```

---

## Element types {#element-types}

An element can be a scalar, a struct or another [collection](index.md#collections-nested).

!!! Success "PSSGen: supported element types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`, `struct`
    - <!-- md:pssgen 3.1.0 --> `enum`, collections

!!! Failure "<!-- md:pssgen-unsupported -->"
    `float32`, `float64`, `chandle`

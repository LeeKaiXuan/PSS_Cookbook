---
title: Map
description: LRM 3.1 §7.9.4 Maps
---

# Map {#map}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

Finds an element by its key. Each key is there only once, and the keys have no order.

<a id="initialization-assignment"></a>

## Declaration {#declarations}
<!-- md:pssgen 2.2.0 -->

The key type comes first, then the element type:

```sv linenums="1"
map<string, int> idsA;                    //  idsA : {}
map<string, int> idsB  = {"a": 1, "b": 2};
map<int, string> names = {1: "a", 2: "b"};
map<string, int> twice = {"a": 1, "a": 5};    //  twice: {"a": 5}
```

If a key is given twice, the last element is used.

<a id="map-operators"></a>

## Element `[]` {#index}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

int num = ids["b"];        //  num: 2
ids["a"] = 9;              //  ids: {"a": 1, "b": 2} -> {"a": 9, "b": 2}
```

Assigning to a new key adds it:

```sv linenums="1"
map<string, int> ids = {"a": 1};

ids["c"] = 3;                             //  ids: {"a": 1} -> {"a": 1, "c": 3}
```

???+ failure "Illegal key"
    ```sv linenums="1"
    map<string, int> ids = {"a": 1};

    int numA = ids["z"];                  //  ILLEGAL (1)
    int numB = ids[1];                    //  ILLEGAL (2)
    ids["z"] += 1;                        //  ILLEGAL (1)
    ```

    1.  The key must exist to be read. `+=` reads it too.
    2.  The type of the key is wrong.

!!! info "PSSGen"
    Before v3.1.0, reading a missing key gives the default value of the element type, without an error.

## Check a key {#has-key}
<!-- md:pssgen 2.2.0 -->

`in` does not work on a map, but it works on [`keys()`](#keys) and [`values()`](#values):

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};
bool hasKey, hasVal;

hasKey = ("a" in ids.keys());             //  hasKey: false -> true
hasVal = (5 in ids.values());             //  hasVal: false
```

Count how often each name is in a list:

```sv linenums="1"
list<string> names = {"a", "b", "a"};
map<string, int> count;

foreach (n : names) {
    if (n in count.keys()) { count[n] += 1; }
    else                   { count[n]  = 1; }
}                                         //  count: {} -> {"a": 2, "b": 1}
```

???+ failure "Illegal in"
    ```sv linenums="1"
    map<string, int> ids = {"a": 1};
    bool hasKey;

    hasKey = ("a" in ids);                //  ILLEGAL (1)
    ```

    1.  Use `ids.keys()`.

## Assign `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> idsA = {"a": 1};
map<string, int> idsB;

idsB = idsA;                              //  idsB: {} -> {"a": 1}
idsA = {"c": 3, "d": 4};                  //  idsA: {"a": 1} -> {"c": 3, "d": 4}
```

<a id="inequality"></a>

## Compare `==`, `!=` {#equality}
<!-- md:pssgen 2.2.0 -->

Equal when both have the same keys, and the element of each key is equal:

```sv linenums="1"
map<string, int> idsA = {"a": 1, "b": 2};
map<string, int> idsB = {"b": 2, "a": 1};
map<string, int> idsC = {"a": 1, "b": 9};
map<string, int> idsD = {"a": 1, "z": 2};
bool sameB, sameC, sameD;

sameB = (idsA == idsB);                   //  sameB: false -> true (1)
sameC = (idsA == idsC);                   //  sameC: false (2)
sameD = (idsA == idsD);                   //  sameD: false (3)
```

1.  The order does not matter.
2.  The element of `"b"` differs.
3.  The keys differ.

## `foreach` {#foreach}
<!-- md:pssgen 2.2.0 -->

By element, by key, or both. The order is not defined.

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};
int sumA, sumB, sumC;

foreach (e : ids)    { sumA += e; }           //  sumA: 0 -> 3
foreach (ids[k])     { sumB += ids[k]; }      //  sumB: 0 -> 3
foreach (e : ids[k]) {
    if (k != "a") { sumC += e; }              //  sumC: 0 -> 2
}
```

---

<a id="map-methods"></a>

## `int size()` {#size}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

int num = ids.size();                     //  num: 2
```

## `void insert(K key, T element)` {#insert}
<!-- md:pssgen 2.2.0 -->

Adds a key, or replaces the element of an existing one. The same as `ids[key] = element`:

```sv linenums="1"
map<string, int> ids = {"a": 1};

ids.insert("b", 2);        //  ids: {"a": 1} -> {"a": 1, "b": 2}
ids.insert("a", 9);        //  ids: {"a": 1, "b": 2} -> {"a": 9, "b": 2}
```

???+ failure "Illegal insert"
    ```sv linenums="1"
    map<string, int> ids;

    ids.insert("b", "2");                 //  ILLEGAL (1)
    ids.insert(5, 5);                     //  ILLEGAL (2)
    ```

    1.  The type of the element is wrong.
    2.  The type of the key is wrong.

## `T delete(K key)` {#delete}
<!-- md:pssgen 2.2.0 -->

Removes a key, and returns its element:

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

int num = ids.delete("a");    //  num: 1, ids: {"a": 1, "b": 2} -> {"b": 2}
(void) ids.delete("b");       //  ids: {"b": 2} -> {}
```

???+ failure "Illegal delete"
    ```sv linenums="1"
    map<string, int> ids = {"a": 1};

    (void) ids.delete("z");               //  ILLEGAL (1)
    ```

    1.  The key must exist.

## `void clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

ids.clear();                              //  ids: {"a": 1, "b": 2} -> {}
```

## `set<K> keys()` {#keys}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

set<string> names = ids.keys();           //  names: {"a", "b"}
```

## `list<T> values()` {#values}
<!-- md:pssgen 2.2.0 -->

The order is not defined:

```sv linenums="1"
map<string, int> ids = {"a": 1, "b": 2};

list<int> nums = ids.values();            //  nums: {1, 2} or {2, 1}
```

---

## Key and element types {#element-types}

A key and an element can be a scalar, a struct or another [collection](index.md#collections-nested).

!!! Success "PSSGen: supported key and element types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`; `struct` as the element
    - <!-- md:pssgen 3.1.0 --> `enum`, collections

!!! Failure "<!-- md:pssgen-unsupported -->"
    - `float32`, `float64`, `chandle`
    - `struct` as the key
    - Comparing two maps with `struct` elements

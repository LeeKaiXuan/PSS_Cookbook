---
title: List
description: LRM 3.1 §7.9.3 Lists
---

# List {#list}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

Elements in order, numbered from `0`. The size can change.

<a id="initialization-assignment"></a>

## Declaration {#declarations}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int>    valsA;                       //  valsA: {}
list<int>    valsB = {1, 2};              //  valsB: {1, 2}
list<string> names = {"a", "b"};          //  names: {"a", "b"}
```

## Random {#declare-list-by-rand-keyword}
<!-- md:lrm 2.1 -->
<!-- md:pssgen 3.1.0 -->

The elements are random, but the size is not. Add the elements in `pre_solve`:

```sv linenums="1"
rand list<bit [8]> vals;

exec pre_solve {
    repeat (3) { vals.push_back(0); }     //  vals: {} -> {0, 0, 0}
}
constraint foreach (vals[i]) {
    vals[i] in [4..6];                    //  e.g., vals: {5, 4, 6}
}
```

For a random number of elements, make the list as long as the maximum, and add a `rand` count of the
elements to use:

```sv linenums="1"
rand list<bit [8]> vals;
rand int in [1..4] num;                   //  use vals[0] to vals[num-1]

exec pre_solve {
    repeat (4) { vals.push_back(0); }
}
```

???+ failure "Illegal size constraint"
    ```sv linenums="1"
    rand list<bit [8]> vals;

    constraint vals.size() in [1..4];     //  ILLEGAL (1)
    ```

    1.  Only a `foreach` constraint on the same list can read `size()` (LRM 3.1 §7.9.3.4).

<a id="list-operators"></a>

## Element `[]` {#index}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};

int num = vals[1];                        //  num : 2
vals[0] = 9;                              //  vals: {1, 2, 3} -> {9, 2, 3}
```

???+ failure "Illegal index"
    ```sv linenums="1"
    list<int> vals = {1, 2, 3};

    int num = vals[3];                    //  ILLEGAL (1)
    vals[3] = 4;                          //  ILLEGAL (1)
    ```

    1.  The index must be `0` to `size() - 1`. To add an element, use `push_back()`.

## Assign `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

The size can change too:

```sv linenums="1"
list<int> valsA = {1, 2, 3};
list<int> valsB;

valsB = valsA;                            //  valsB: {} -> {1, 2, 3}
valsA = {4};                              //  valsA: {1, 2, 3} -> {4}
```

<a id="inequality"></a>

## Compare `==`, `!=` {#equality}
<!-- md:pssgen 2.2.0 -->

Equal when the size and the elements at every index are equal:

```sv linenums="1"
list<int> valsA = {1, 2};
list<int> valsB = {1, 2, 3};
bool same, diff, isOne;

same  = (valsA == valsB);                 //  same : false
diff  = (valsA != valsB);                 //  diff : false -> true
isOne = (valsA == {1, 2});                //  isOne: false -> true
```

## Contains `in` {#in}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};
bool hasTwo, hasFive;

hasTwo  = (2 in vals);                    //  hasTwo : false -> true
hasFive = (5 in vals);                    //  hasFive: false
```

Choose a random value from a list:

```sv linenums="1"
list<int> sizes = {2, 4, 8};
rand int size;

constraint size in sizes;                 //  size: 2, 4 or 8
```

### In a part {#in_slice}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

`[left..right]` includes both ends. Either end can be left out.

```sv linenums="1"
list<int> vals = {1, 2, 3, 4};
bool inA, inB, inC;

inA = (2 in vals[1..2]);                  //  inA: false -> true ({2, 3})
inB = (1 in vals[1..]);                   //  inB: false ({2, 3, 4})
inC = (1 in vals[..1]);                   //  inC: false -> true ({1, 2})
```

## `foreach` {#foreach}
<!-- md:pssgen 2.2.0 -->

By element, by index, or both:

```sv linenums="1"
list<int> vals = {4, 5, 6};
int sumA, sumB, sumC;

foreach (e : vals)    { sumA += e; }        //  sumA: 0 -> 4 -> 9 -> 15
foreach (vals[i])     { sumB += vals[i]; }  //  sumB: 0 -> 4 -> 9 -> 15
foreach (e : vals[i]) { sumC += e * i; }    //  sumC: 0 -> 0 -> 5 -> 17
```

The body cannot change the list. Collect what to keep in a second list:

```sv linenums="1"
list<int> vals = {1, 2, 3, 4};
list<int> kept;

foreach (e : vals) {
    if (e != 2) { kept.push_back(e); }
}
vals = kept;                              //  vals: {1, 2, 3, 4} -> {1, 3, 4}
```

---

<a id="list-methods"></a>

## `int size()` {#size}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};

int num = vals.size();                    //  num: 3
```

<a id="push_front"></a>

## `void push_back(T element)`, `void push_front(T element)` {#push_back}
<!-- md:pssgen 2.2.0 -->

Adds an element at the end or at the beginning:

```sv linenums="1"
list<int> vals = {1, 2};

vals.push_back(3);                        //  vals: {1, 2} -> {1, 2, 3}
vals.push_front(0);                       //  vals: {1, 2, 3} -> {0, 1, 2, 3}
```

<a id="pop_back"></a>

## `T pop_front()`, `T pop_back()` {#pop_front}
<!-- md:pssgen 2.2.0 -->

Removes the first or the last element, and returns it:

```sv linenums="1"
list<int> vals = {1, 2, 3};

int first = vals.pop_front();             //  first: 1, vals: {1, 2, 3} -> {2, 3}
int last  = vals.pop_back();              //  last : 3, vals: {2, 3} -> {2}
```

???+ failure "Illegal pop"
    ```sv linenums="1"
    list<int> vals;

    int num = vals.pop_front();           //  ILLEGAL (1)
    ```

    1.  The list is empty. Check `size()` first.

## `void insert(int index, T element)` {#insert}
<!-- md:pssgen 2.2.0 -->

The elements from `index` on move back by one:

```sv linenums="1"
list<int> vals = {1, 2, 3};

vals.insert(1, 9);                        //  vals: {1, 2, 3} -> {1, 9, 2, 3}
vals.insert(4, 7);                        //  vals: {1, 9, 2, 3} -> {1, 9, 2, 3, 7}
```

???+ failure "Illegal insert"
    ```sv linenums="1"
    list<int> vals = {1, 2, 3};

    vals.insert(4, 9);                    //  ILLEGAL (1)
    vals.insert(0, "9");                  //  ILLEGAL (2)
    ```

    1.  The index must be `0` to `size()`.
    2.  The type of the element is wrong.

## `T delete(int index)` {#delete}
<!-- md:pssgen 2.2.0 -->

Removes the element at `index`, and returns it:

```sv linenums="1"
list<int> vals = {5, 6, 7};

int num = vals.delete(1);                 //  num : 6, vals: {5, 6, 7} -> {5, 7}
(void) vals.delete(0);                    //  vals: {5, 7} -> {7}
```

`(void)` says that the result is not needed. The LRM recommends it, but it can be left out.

???+ failure "Illegal delete"
    ```sv linenums="1"
    list<int> vals = {5, 6, 7};

    (void) vals.delete(3);                //  ILLEGAL (1)
    ```

    1.  The index must be `0` to `size() - 1`.

## `void clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};

vals.clear();                             //  vals: {1, 2, 3} -> {}
```

## `void shuffle()` {#shuffle}
<!-- md:lrm 2.1 -->
<!-- md:pssgen 2.3.0 -->

Puts the elements in a random order:

```sv linenums="1"
list<int> vals = {1, 2, 3};

vals.shuffle();                           //  e.g., vals: {1, 2, 3} -> {3, 1, 2}
```

More: [Unique Random Values with `shuffle()`](../../../recipes/unique-random-values.md).

## `string join(string connector)` {#join}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

Only for `string` elements. An empty list gives `""`.

```sv linenums="1"
list<string> names = {"a", "b", "c"};

string path = names.join("/");            //  path: "a/b/c"
string word = names.join("");             //  word: "abc"
```

## `string str_from_chars()` {#str_from_chars}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

Only for `int` and `bit` elements. Each one is the ASCII code of a character:

```sv linenums="1"
list<bit [8]> codes = {0x50, 0x53, 0x53};

string name = codes.str_from_chars();     //  name: "PSS"
```

## `set<T> to_set()` {#to_set}
<!-- md:pssgen 2.2.0 -->

Removes the duplicates:

```sv linenums="1"
list<int> vals = {1, 2, 1};

set<int> uniq = vals.to_set();            //  uniq: {1, 2}
```

---

<a id="index_nested"></a>

## Element types {#element-types}

An element can be a scalar, a struct or another [collection](index.md#collections-nested).

!!! Success "PSSGen: supported element types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`, `struct`
    - <!-- md:pssgen 3.1.0 --> `enum`, collections

!!! Failure "<!-- md:pssgen-unsupported -->"
    `float32`, `float64`, `chandle`

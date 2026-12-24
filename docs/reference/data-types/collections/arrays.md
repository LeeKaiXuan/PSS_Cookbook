---
title: Array
description: LRM 3.1 §7.9.2 Arrays
---

# Array {#array}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

A fixed number of elements, numbered from `0`.

## Declaration {#declarations}
<!-- md:pssgen 2.2.0 -->

Both forms declare the same type:

```sv linenums="1"
array<int, 3> valsA;              //  valsA: {0, 0, 0}
int           valsB[3];           //  valsB: {0, 0, 0}
```

A constant can give the size:

```sv linenums="1"
static const int NUM = 4;

array<bit [8], NUM> bytes;        //  bytes: {0, 0, 0, 0}
```

!!! info "PSSGen"
    The name of a constant as the size works since v3.1.0.

Only the first form can be used inside another type, e.g., `list<array<int, 3>>`, or as the return type
of a function.

### Multidimensional {#declarations_multidimensional}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

```sv linenums="1"
int gridA[2][3];                  //  gridA: {{0, 0, 0}, {0, 0, 0}}
int gridB[2][2] = {{1, 2}, {3, 4}};
```

`array<array<int, 3>, 2>` is the same type as `int [2][3]`, and works before LRM 3.1 too.

## Initial value {#initialization-assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3>    vals     = {1, 2, 3};    //  vals : {1, 2, 3}
array<string, 2> names    = {"a", "b"};   //  names: {"a", "b"}
bit [8]          bytes[2] = {0x10, 0x20}; //  bytes: {0x10, 0x20}
```

???+ failure "Illegal array"
    ```sv linenums="1"
    int num = 3;

    array<int, num> arrA;                 //  ILLEGAL (1)
    array<int, 0>   arrB;                 //  ILLEGAL (2)
    array<int, 3>   arrC = {1, 2};        //  ILLEGAL (3)
    array<int, 3>   arrD = {};            //  ILLEGAL (3)
    ```

    1.  The size must be a constant.
    2.  The size must be at least `1`.
    3.  The literal must have as many values as the array.

!!! info "PSSGen"
    A variable as the size is accepted without an error.

## Random {#declare-array-by-rand-keyword}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
rand array<bit [4], 3> valsA;
rand bit [4] valsB[3];
```

Constrain one element:

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint vals[0] == 5;                  //  vals[0]: 5
```

Constrain every element:

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint foreach (vals[i]) {
    vals[i] in [1..5];                    //  e.g., vals: {4, 1, 4}
}
```

Constrain the sum:

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint {
    vals.sum() == 10;                     //  e.g., vals: {2, 3, 5}
    foreach (vals[i]) { vals[i] in [1..5]; }
}
```

Make all elements differ:

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint unique {vals[0], vals[1], vals[2]};    //  e.g., vals: {7, 0, 12}
```

More: [`foreach`](../../constraints/index.md#constraint-foreach) and
[`unique`](../../constraints/index.md#constraint-unique) in constraints, and
[Constrain the Sum of an Array](../../../recipes/constrain-array-sum.md).

<a id="array-operators"></a>

## Element `[]` {#index}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals = {1, 2, 3};

int num = vals[2];                        //  num : 3
vals[0] = 9;                              //  vals: {1, 2, 3} -> {9, 2, 3}
```

???+ failure "Illegal index"
    ```sv linenums="1"
    array<int, 3> vals = {1, 2, 3};

    int numA = vals[3];                   //  ILLEGAL (1)
    int numB = vals[-1];                  //  ILLEGAL (1)
    ```

    1.  The index must be `0` to `size() - 1`.

## Assign `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> valsA = {1, 2, 3};
array<int, 3> valsB;

valsB = valsA;                            //  valsB: {0, 0, 0} -> {1, 2, 3}
valsA = {4, 5, 6};                        //  valsA: {1, 2, 3} -> {4, 5, 6}
```

???+ failure "Illegal assignment"
    ```sv linenums="1"
    array<int, 3> valsA;
    array<int, 2> valsB;

    valsA = valsB;                        //  ILLEGAL (1)
    valsA = {1, 2};                       //  ILLEGAL (1)
    ```

    1.  Both sides must have the same size.

<a id="inequality"></a>

## Compare `==`, `!=` {#equality}
<!-- md:pssgen 2.2.0 -->

Equal when every element equals the one at the same index:

```sv linenums="1"
array<int, 2> valsA = {1, 2};
array<int, 2> valsB = {2, 1};
bool same, diff, isOne;

same  = (valsA == valsB);                 //  same : false
diff  = (valsA != valsB);                 //  diff : false -> true
isOne = (valsA == {1, 2});                //  isOne: false -> true
```

???+ failure "Illegal comparison"
    ```sv linenums="1"
    array<int, 2> valsA = {1, 2};
    array<int, 3> valsB = {1, 2, 3};
    bool same;

    same = (valsA == valsB);              //  ILLEGAL (1)
    same = (valsA == {1, 2, 3});          //  ILLEGAL (1)
    ```

    1.  Both sides must have the same size.

## Contains `in` {#in}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals = {1, 2, 3};
bool hasTwo, hasFive;

hasTwo  = (2 in vals);                    //  hasTwo : false -> true
hasFive = (5 in vals);                    //  hasFive: false
```

### In a part {#in_slice}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

`[left..right]` includes both ends. Either end can be left out.

```sv linenums="1"
array<int, 4> vals = {1, 2, 3, 4};
bool inA, inB, inC, inD;

inA = (2 in vals[1..2]);                  //  inA: false -> true ({2, 3})
inB = (1 in vals[1..]);                   //  inB: false ({2, 3, 4})
inC = (1 in vals[..1]);                   //  inC: false -> true ({1, 2})
inD = (1 in vals[2..1]);                  //  inD: false (no element)
```

## `foreach` {#foreach}
<!-- md:pssgen 2.2.0 -->

By element, by index, or both:

```sv linenums="1"
array<int, 3> vals = {4, 5, 6};
int sumA, sumB, sumC;

foreach (e : vals)    { sumA += e; }        //  sumA: 0 -> 4 -> 9 -> 15
foreach (vals[i])     { sumB += vals[i]; }  //  sumB: 0 -> 4 -> 9 -> 15
foreach (e : vals[i]) { sumC += e * i; }    //  sumC: 0 -> 0 -> 5 -> 17
```

The same form works in [constraints](../../constraints/index.md#constraint-foreach) and
[activities](../../activities/control-flow.md#activity-foreach).

---

<a id="array-methods"></a>

## `int size()` {#size}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals;

int num = vals.size();                    //  num: 3
```

The result is a constant, so it can be the size of another array: `array<int, vals.size()> copy;`.

## `int sum()` {#sum_int}
<!-- md:pssgen 2.2.0 -->

Only for `int` and `bit` elements:

```sv linenums="1"
array<int, 3>     vals  = {1, 2, 3};
array<bit [8], 2> bytes = {200, 100};

int sumA = vals.sum();                    //  sumA: 6
int sumB = bytes.sum();                   //  sumB: 300
```

## `float64 sum()` {#sum_float}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

For `float32` and `float64` elements:

```sv linenums="1"
array<float32, 2> vals = {1.5, 2.0};

float64 total = vals.sum();               //  total: 3.5
```

## `string join(string connector)` {#join}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

Only for `string` elements:

```sv linenums="1"
array<string, 3> names = {"a", "b", "c"};

string path = names.join("/");            //  path: "a/b/c"
string word = names.join("");             //  word: "abc"
```

## `string str_from_chars()` {#str_from_chars}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

Only for `int` and `bit` elements. Each one is the ASCII code of a character:

```sv linenums="1"
array<bit [8], 3> codes = {0x50, 0x53, 0x53};

string name = codes.str_from_chars();     //  name: "PSS"
```

## `list<T> to_list()` {#to_list}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals = {2, 1, 2};

list<int> copy = vals.to_list();          //  copy: {2, 1, 2}
```

## `set<T> to_set()` {#to_set}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals = {2, 1, 2};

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
    - `float32`, `float64`, `chandle`
    - A literal with struct variables, e.g., `{cfgA, cfgB}`. Assign the elements one by one.

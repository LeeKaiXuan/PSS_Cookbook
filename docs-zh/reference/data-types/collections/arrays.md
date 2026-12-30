---
title: Array
description: LRM 3.1 §7.9.2 Arrays
source: c8bca6fe0f96
---

# Array {#array}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

固定數量的 element，從 `0` 開始編號。

## 宣告 {#declarations}
<!-- md:pssgen 2.2.0 -->

兩種寫法宣告的是同一種型別：

```sv linenums="1"
array<int, 3> valsA;              //  valsA: {0, 0, 0}
int           valsB[3];           //  valsB: {0, 0, 0}
```

大小可以用常數指定：

```sv linenums="1"
static const int NUM = 4;

array<bit [8], NUM> bytes;        //  bytes: {0, 0, 0, 0}
```

!!! info "PSSGen"
    用常數的名字指定大小，從 v3.1.0 開始可以使用。

只有第一種寫法可以放在其他型別裡面，例如 `list<array<int, 3>>`，或當作函式的回傳型別。

### 多維陣列 {#declarations_multidimensional}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

```sv linenums="1"
int gridA[2][3];                  //  gridA: {{0, 0, 0}, {0, 0, 0}}
int gridB[2][2] = {{1, 2}, {3, 4}};
```

`array<array<int, 3>, 2>` 和 `int [2][3]` 是同一種型別，而且在 LRM 3.1 以前也可以使用。

## 初始值 {#initialization-assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3>    vals     = {1, 2, 3};    //  vals : {1, 2, 3}
array<string, 2> names    = {"a", "b"};   //  names: {"a", "b"}
bit [8]          bytes[2] = {0x10, 0x20}; //  bytes: {0x10, 0x20}
```

???+ failure "不合法的 array"
    ```sv linenums="1"
    int num = 3;

    array<int, num> arrA;                 //  ILLEGAL (1)
    array<int, 0>   arrB;                 //  ILLEGAL (2)
    array<int, 3>   arrC = {1, 2};        //  ILLEGAL (3)
    array<int, 3>   arrD = {};            //  ILLEGAL (3)
    ```

    1.  大小必須是常數。
    2.  大小至少是 `1`。
    3.  literal 裡的值必須和 array 的大小一樣多。

!!! info "PSSGen"
    用變數當作大小時，不會報錯。

## 隨機 {#declare-array-by-rand-keyword}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
rand array<bit [4], 3> valsA;
rand bit [4] valsB[3];
```

限制一個 element：

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint vals[0] == 5;                  //  vals[0]: 5
```

限制每個 element：

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint foreach (vals[i]) {
    vals[i] in [1..5];                    //  e.g., vals: {4, 1, 4}
}
```

限制總和：

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint {
    vals.sum() == 10;                     //  e.g., vals: {2, 3, 5}
    foreach (vals[i]) { vals[i] in [1..5]; }
}
```

讓所有 element 都不同：

```sv linenums="1"
rand array<bit [4], 3> vals;
constraint unique {vals[0], vals[1], vals[2]};    //  e.g., vals: {7, 0, 12}
```

更多說明：constraint 的 [`foreach`](../../constraints/index.md#constraint-foreach) 和 [`unique`](../../constraints/index.md#constraint-unique)，以及[限制陣列的總和](../../../recipes/constrain-array-sum.md)。

<a id="array-operators"></a>

## Element `[]` {#index}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals = {1, 2, 3};

int num = vals[2];                        //  num : 3
vals[0] = 9;                              //  vals: {1, 2, 3} -> {9, 2, 3}
```

???+ failure "不合法的 index"
    ```sv linenums="1"
    array<int, 3> vals = {1, 2, 3};

    int numA = vals[3];                   //  ILLEGAL (1)
    int numB = vals[-1];                  //  ILLEGAL (1)
    ```

    1.  index 必須是 `0` 到 `size() - 1`。

## 指定 `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> valsA = {1, 2, 3};
array<int, 3> valsB;

valsB = valsA;                            //  valsB: {0, 0, 0} -> {1, 2, 3}
valsA = {4, 5, 6};                        //  valsA: {1, 2, 3} -> {4, 5, 6}
```

???+ failure "不合法的指定"
    ```sv linenums="1"
    array<int, 3> valsA;
    array<int, 2> valsB;

    valsA = valsB;                        //  ILLEGAL (1)
    valsA = {1, 2};                       //  ILLEGAL (1)
    ```

    1.  兩邊的大小必須相同。

<a id="inequality"></a>

## 比較 `==`、`!=` {#equality}
<!-- md:pssgen 2.2.0 -->

相同 index 的 element 全部相等時，兩個 array 才相等：

```sv linenums="1"
array<int, 2> valsA = {1, 2};
array<int, 2> valsB = {2, 1};
bool same, diff, isOne;

same  = (valsA == valsB);                 //  same : false
diff  = (valsA != valsB);                 //  diff : false -> true
isOne = (valsA == {1, 2});                //  isOne: false -> true
```

???+ failure "不合法的比較"
    ```sv linenums="1"
    array<int, 2> valsA = {1, 2};
    array<int, 3> valsB = {1, 2, 3};
    bool same;

    same = (valsA == valsB);              //  ILLEGAL (1)
    same = (valsA == {1, 2, 3});          //  ILLEGAL (1)
    ```

    1.  兩邊的大小必須相同。

## 包含 `in` {#in}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals = {1, 2, 3};
bool hasTwo, hasFive;

hasTwo  = (2 in vals);                    //  hasTwo : false -> true
hasFive = (5 in vals);                    //  hasFive: false
```

### 只看其中一段 {#in_slice}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

`[left..right]` 包含兩端，任一端都可以省略。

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

可以取得 element、index，或兩者都要：

```sv linenums="1"
array<int, 3> vals = {4, 5, 6};
int sumA, sumB, sumC;

foreach (e : vals)    { sumA += e; }        //  sumA: 0 -> 4 -> 9 -> 15
foreach (vals[i])     { sumB += vals[i]; }  //  sumB: 0 -> 4 -> 9 -> 15
foreach (e : vals[i]) { sumC += e * i; }    //  sumC: 0 -> 0 -> 5 -> 17
```

[constraint](../../constraints/index.md#constraint-foreach) 和 [activity](../../activities/control-flow.md#activity-foreach) 也可以用同樣的寫法。

---

<a id="array-methods"></a>

## `int size()` {#size}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
array<int, 3> vals;

int num = vals.size();                    //  num: 3
```

結果是常數，所以可以當作另一個 array 的大小：`array<int, vals.size()> copy;`。

## `int sum()` {#sum_int}
<!-- md:pssgen 2.2.0 -->

只能用在 `int` 和 `bit` 的 element：

```sv linenums="1"
array<int, 3>     vals  = {1, 2, 3};
array<bit [8], 2> bytes = {200, 100};

int sumA = vals.sum();                    //  sumA: 6
int sumB = bytes.sum();                   //  sumB: 300
```

## `float64 sum()` {#sum_float}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

用在 `float32` 和 `float64` 的 element：

```sv linenums="1"
array<float32, 2> vals = {1.5, 2.0};

float64 total = vals.sum();               //  total: 3.5
```

## `string join(string connector)` {#join}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

只能用在 `string` 的 element：

```sv linenums="1"
array<string, 3> names = {"a", "b", "c"};

string path = names.join("/");            //  path: "a/b/c"
string word = names.join("");             //  word: "abc"
```

## `string str_from_chars()` {#str_from_chars}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

只能用在 `int` 和 `bit` 的 element。每個 element 是一個字元的 ASCII 碼：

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

## Element 的型別 {#element-types}

element 可以是純量、struct 或另一個 [collection](index.md#collections-nested)。

!!! Success "PSSGen：支援的 element 型別"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`, `struct`
    - <!-- md:pssgen 3.1.0 --> `enum`、collection

!!! Failure "<!-- md:pssgen-unsupported -->"
    - `float32`, `float64`, `chandle`
    - 包含 struct 變數的 literal，例如 `{cfgA, cfgB}`。請逐一指定每個 element。

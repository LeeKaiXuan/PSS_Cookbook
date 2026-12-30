---
title: List
description: LRM 3.1 §7.9.3 Lists
source: 6dca7240102f
---

# List {#list}
<!-- md:pssgen 2.2.0 -->

<a id="properties"></a>

有順序的 element，從 `0` 開始編號。大小可以改變。

<a id="initialization-assignment"></a>

## 宣告 {#declarations}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int>    valsA;                       //  valsA: {}
list<int>    valsB = {1, 2};              //  valsB: {1, 2}
list<string> names = {"a", "b"};          //  names: {"a", "b"}
```

## 隨機 {#declare-list-by-rand-keyword}
<!-- md:lrm 2.1 -->
<!-- md:pssgen 3.1.0 -->

element 是隨機的，但大小不是。請在 `pre_solve` 裡加入 element：

```sv linenums="1"
rand list<bit [8]> vals;

exec pre_solve {
    repeat (3) { vals.push_back(0); }     //  vals: {} -> {0, 0, 0}
}
constraint foreach (vals[i]) {
    vals[i] in [4..6];                    //  e.g., vals: {5, 4, 6}
}
```

如果需要隨機數量的 element，請把 list 做成最大長度，再用一個 `rand` 欄位決定要用幾個：

```sv linenums="1"
rand list<bit [8]> vals;
rand int in [1..4] num;                   //  use vals[0] to vals[num-1]

exec pre_solve {
    repeat (4) { vals.push_back(0); }
}
```

???+ failure "不合法的大小 constraint"
    ```sv linenums="1"
    rand list<bit [8]> vals;

    constraint vals.size() in [1..4];     //  ILLEGAL (1)
    ```

    1.  只有同一個 list 的 `foreach` constraint 可以讀取 `size()` (LRM 3.1 §7.9.3.4)。

<a id="list-operators"></a>

## Element `[]` {#index}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};

int num = vals[1];                        //  num : 2
vals[0] = 9;                              //  vals: {1, 2, 3} -> {9, 2, 3}
```

???+ failure "不合法的 index"
    ```sv linenums="1"
    list<int> vals = {1, 2, 3};

    int num = vals[3];                    //  ILLEGAL (1)
    vals[3] = 4;                          //  ILLEGAL (1)
    ```

    1.  index 必須是 `0` 到 `size() - 1`。要加入 element 請用 `push_back()`。

## 指定 `=` {#assignment}
<!-- md:pssgen 2.2.0 -->

大小也可能跟著改變：

```sv linenums="1"
list<int> valsA = {1, 2, 3};
list<int> valsB;

valsB = valsA;                            //  valsB: {} -> {1, 2, 3}
valsA = {4};                              //  valsA: {1, 2, 3} -> {4}
```

<a id="inequality"></a>

## 比較 `==`、`!=` {#equality}
<!-- md:pssgen 2.2.0 -->

大小相同，而且相同 index 的 element 全部相等時，兩個 list 才相等：

```sv linenums="1"
list<int> valsA = {1, 2};
list<int> valsB = {1, 2, 3};
bool same, diff, isOne;

same  = (valsA == valsB);                 //  same : false
diff  = (valsA != valsB);                 //  diff : false -> true
isOne = (valsA == {1, 2});                //  isOne: false -> true
```

## 包含 `in` {#in}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};
bool hasTwo, hasFive;

hasTwo  = (2 in vals);                    //  hasTwo : false -> true
hasFive = (5 in vals);                    //  hasFive: false
```

從 list 隨機選一個值：

```sv linenums="1"
list<int> sizes = {2, 4, 8};
rand int size;

constraint size in sizes;                 //  size: 2, 4 or 8
```

### 只看其中一段 {#in_slice}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

`[left..right]` 包含兩端，任一端都可以省略。

```sv linenums="1"
list<int> vals = {1, 2, 3, 4};
bool inA, inB, inC;

inA = (2 in vals[1..2]);                  //  inA: false -> true ({2, 3})
inB = (1 in vals[1..]);                   //  inB: false ({2, 3, 4})
inC = (1 in vals[..1]);                   //  inC: false -> true ({1, 2})
```

## `foreach` {#foreach}
<!-- md:pssgen 2.2.0 -->

可以取得 element、index，或兩者都要：

```sv linenums="1"
list<int> vals = {4, 5, 6};
int sumA, sumB, sumC;

foreach (e : vals)    { sumA += e; }        //  sumA: 0 -> 4 -> 9 -> 15
foreach (vals[i])     { sumB += vals[i]; }  //  sumB: 0 -> 4 -> 9 -> 15
foreach (e : vals[i]) { sumC += e * i; }    //  sumC: 0 -> 0 -> 5 -> 17
```

迴圈裡不能修改這個 list。請把要保留的 element 收集到第二個 list：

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

## `void push_back(T element)`、`void push_front(T element)` {#push_back}
<!-- md:pssgen 2.2.0 -->

在最後面或最前面加入一個 element：

```sv linenums="1"
list<int> vals = {1, 2};

vals.push_back(3);                        //  vals: {1, 2} -> {1, 2, 3}
vals.push_front(0);                       //  vals: {1, 2, 3} -> {0, 1, 2, 3}
```

<a id="pop_back"></a>

## `T pop_front()`、`T pop_back()` {#pop_front}
<!-- md:pssgen 2.2.0 -->

移除第一個或最後一個 element，並回傳它：

```sv linenums="1"
list<int> vals = {1, 2, 3};

int first = vals.pop_front();             //  first: 1, vals: {1, 2, 3} -> {2, 3}
int last  = vals.pop_back();              //  last : 3, vals: {2, 3} -> {2}
```

???+ failure "不合法的 pop"
    ```sv linenums="1"
    list<int> vals;

    int num = vals.pop_front();           //  ILLEGAL (1)
    ```

    1.  list 是空的。請先檢查 `size()`。

## `void insert(int index, T element)` {#insert}
<!-- md:pssgen 2.2.0 -->

從 `index` 開始的 element 都往後移一格：

```sv linenums="1"
list<int> vals = {1, 2, 3};

vals.insert(1, 9);                        //  vals: {1, 2, 3} -> {1, 9, 2, 3}
vals.insert(4, 7);                        //  vals: {1, 9, 2, 3} -> {1, 9, 2, 3, 7}
```

???+ failure "不合法的 insert"
    ```sv linenums="1"
    list<int> vals = {1, 2, 3};

    vals.insert(4, 9);                    //  ILLEGAL (1)
    vals.insert(0, "9");                  //  ILLEGAL (2)
    ```

    1.  index 必須是 `0` 到 `size()`。
    2.  element 的型別錯誤。

## `T delete(int index)` {#delete}
<!-- md:pssgen 2.2.0 -->

移除在 `index` 的 element，並回傳它：

```sv linenums="1"
list<int> vals = {5, 6, 7};

int num = vals.delete(1);                 //  num : 6, vals: {5, 6, 7} -> {5, 7}
(void) vals.delete(0);                    //  vals: {5, 7} -> {7}
```

`(void)` 表示不需要結果。LRM 建議寫，但可以省略。

???+ failure "不合法的 delete"
    ```sv linenums="1"
    list<int> vals = {5, 6, 7};

    (void) vals.delete(3);                //  ILLEGAL (1)
    ```

    1.  index 必須是 `0` 到 `size() - 1`。

## `void clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

```sv linenums="1"
list<int> vals = {1, 2, 3};

vals.clear();                             //  vals: {1, 2, 3} -> {}
```

## `void shuffle()` {#shuffle}
<!-- md:lrm 2.1 -->
<!-- md:pssgen 2.3.0 -->

把 element 的順序隨機打亂：

```sv linenums="1"
list<int> vals = {1, 2, 3};

vals.shuffle();                           //  e.g., vals: {1, 2, 3} -> {3, 1, 2}
```

更多說明：[用 `shuffle()` 產生不重複的隨機值](../../../recipes/unique-random-values.md)。

## `string join(string connector)` {#join}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

只能用在 `string` 的 element。空的 list 會得到 `""`。

```sv linenums="1"
list<string> names = {"a", "b", "c"};

string path = names.join("/");            //  path: "a/b/c"
string word = names.join("");             //  word: "abc"
```

## `string str_from_chars()` {#str_from_chars}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

只能用在 `int` 和 `bit` 的 element。每個 element 是一個字元的 ASCII 碼：

```sv linenums="1"
list<bit [8]> codes = {0x50, 0x53, 0x53};

string name = codes.str_from_chars();     //  name: "PSS"
```

## `set<T> to_set()` {#to_set}
<!-- md:pssgen 2.2.0 -->

移除重複的 element：

```sv linenums="1"
list<int> vals = {1, 2, 1};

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
    `float32`, `float64`, `chandle`

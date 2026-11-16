---
title: List
description: PSSv3.1/7.9.3 Lists
---

# List {#list}
<!-- md:pssgen 2.2.0 -->

## Properties {#properties}
- Ordered by *index*.
- Randomizable when its *data_type* is randomizable (e.g., randomizable [*scalar*](../index.md#datatypes_scalar "e.g., `bit`, `int`, `bool`, `enum`, `string`") or [*aggregate*](../index.md#datatypes_aggregate "e.g., `array`, `list`, `struct`") of randomizable scalar).
- *Element* and *data_type* can be any [*scalar*](../index.md#datatypes_scalar "e.g., `bit`, `int`, `bool`, `enum`, `string`, `float32`, `float64`, `chandle`") or [*aggregate*](../index.md#datatypes_aggregate "e.g., `array`, `list`, `map`, `set`, `struct`") of scalar.
- *Index* must be non-negative integer.
- Can be nested by any collection types (e.g., `array`, `list`, `map` or `set`).

## Declarations {#declarations}
<!-- md:pssgen 2.2.0 -->

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `chandle` as *data_type*.

List can be declared by following syntax:<br>
> list&lt;*data_type*&gt; *identifier*

```sv linenums="1"
list<int     > intList   ;  //  intList   : {}
list<bit [8] > byteList  ;  //  byteList  : {}
list<bool    > boolList  ;  //  boolList  : {}
list<string  > stringList;  //  stringList: {}
list<eSTR2NUM> enumList  ;  //  enumList  : {} (1)
list<sSTR2NUM> structList;  //  structList: {} (2)
```

1. Assume defined enum type before
```sv linenums="1"
enum eSTR2NUM {
    ZERO, ONE, TWO
};
```

2. Assume defined struct type before
```sv linenums="1"
struct sSTR2NUM {
    string stringVal;
    int intVal;
};
```

## Declare list by `rand` keyword {#declare-list-by-rand-keyword}
<!-- md:pssgen-unsupported -->
<!-- md:lrm 2.1 -->

```sv linenums="1"
rand list<int    > intList   ;
rand list<bit [8]> byteList  ;
rand list<string > stringList;
```

## Initialization Assignment {#initialization-assignment}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* in initialization assignment.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* in initialization assignment.

List can be assigned at declaration; otherwise, it will be initialized to empty aggregate literal (`{}`).
```sv linenums="1"
list<int    > intList    = {1    , 2    };  //  intList   : {1    , 2    }
list<bit [8]> byteList   = {8'b01, 8'b10};  //  byteList  : {8'b01, 8'b10}
list<bool   > boolList   = {false, true };  //  boolList  : {false, true }
list<string > stringList = {"1"  , "2"  };  //  stringList: {"1"  , "2"  }
```

## List Operators {#list-operators}
| Operator  | Description   |
| :-------- | :------------ |
| [`[]`](lists.md#index "Index operator `[]`")              | Used to access a specific *element* of a list by given *index*, which must be a non-negative integer.                 |
| [`=`](lists.md#assignment "Assignment operator `=`")      | Creates a copy of the `list`-type expression on the RHS and assigns it to the list on the LHS.                         |
| [`==`](lists.md#equality "Equality operator `==`")        | Evaluates to **true** if both *size*s are equal and all *element*s with corresponding *index*es are equal.            |
| [`!=`](lists.md#inequality "Inequality operator `!=`")    | Evaluates to **true** whether both *size*s are not equal or if any *element* with corresponding *index* is not equal. |
| [`in`](lists.md#in "Set membership operator `in`")        | Evaluates to **true** if *element* on the LHS of `in` exists in the list.                                          |
| [`foreach`](lists.md#foreach "`foreach` statement")       | Iterates over the list's *element*s.                                                                                  |

## List Methods {#list-methods}
| Method    | Description   |
| :-------- | :------------ |
| [int `size()`](lists.md#size "function int `size()`")                                                             | Returns the number of *element*s in the list.                                                                 |
| [`clear()`](lists.md#clear "function void `clear()`")                                                             | Removes all *element*s from the list.                                                                         |
| [&lt;data_type&gt; `delete(int index)`](lists.md#delete "function &lt;data_type&gt; `delete(intindex)`")          | Moves out the *element* at the specified *index*, which must be a non-negative integer.                       |
| [`insert(int index, data_type element)`](lists.md#insert "function void `insert(int index, data_type element)`")  | Adds the *element* to the specified *index*, and all *element*s at and beyond the *index* are moved by one.   |
| [&lt;data_type&gt; `pop_front()`](lists.md#pop_front "function &lt;data_type&gt; `pop_front()`")                  | Moves out the first *element* from the list. Same as `delete(0)`.                                             |
| [`push_front(data_type element)`](lists.md#push_front "function void `push_front(data_type element)`")            | Adds the *element* to the beginning of the list. Same as `insert(0, element)`.                                |
| [&lt;data_type&gt; `pop_back()`](lists.md#pop_back "function &lt;data_type&gt; `pop_back()`")                     | Moves out the last *element* from the list. Same as `delete(size()-1)`.                                       |
| [`push_back(data_type element)`](lists.md#push_back "function void `push_back(data_type element)`")               | Adds the *element* to the end of the list. Same as `insert(size(), element)`.                               |
| [set&lt;data_type&gt; `to_set()`](lists.md#to_set "function set&lt;data_type&gt; `to_set()`")                     | Returns all *element*s to a `set`-type.                                                                       |
| [`shuffle()`](lists.md#shuffle "function void `shuffle()`")<br><!-- md:pssgen 2.3.0 --> <!-- md:lrm 2.1 -->    | Randomizes orders of *element*s.                                                                              |

---

## Index operator `[]` {#index}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* for index operator `[]`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* for index operator `[]`.

Used to access a specific *element* of a list by given *index*, which must be a non-negative integer.
```sv linenums="1"
list<int> intList = {1, 2, 3};

int intVal = intList[1];    //  intVal: 0 -> 2
int intVal = intList[9];    //  ILLEGAL (1)
```

1. The *index* is out of bounds.

!!! Warning
    *Index* should smaller than `size()` of the list.

## Assignment operator `=` {#assignment}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* for assignment operator `=`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* for assignment operator `=`.

Creates a copy of the `list`-type expression on the RHS and assigns it to the list on the LHS.
```sv linenums="1"
list<int> intList = {1, 2, 3};

intList = {2, 3, 4};        //  intList: {1, 2, 3} -> {2, 3, 4}
```

???+ Note
    Operators that modify contents can only be used within `exec` block or native `function`.

## Equality operator `==` {#equality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if both *size*s are equal and all *element*s with corresponding *index*es are equal.
```sv linenums="1"
list<int   > intList_0  = { 1 ,  2 ,  3      };
list<int   > intList_1  = { 1 ,  2 ,  3 ,  4 };
list<string> stringList = {"1", "2", "3"};

bit bitVal_0, bitVal_1, bitVal_2;
if (intList_0 == intList_0 ) bitVal_0 = 1;  //  bitVal_0: 0 -> 1; (1)
if (intList_0 == intList_1 ) bitVal_1 = 1;  //  bitVal_1: 0 -> 0; (2)
if (intList_0 == stringList) bitVal_2 = 1;  //  ILLEGAL (3)
```

1. Same *size*, and all *element*s at corresponding *index*es are equal.
2. Different *size*s.
3. Different *data_type* are incomparable.

!!! Warning
    Different *data_type* of two lists should **NOT** be compared.

## Inequality operator `!=` {#inequality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** whether both *size*s are not equal or if any *element* with corresponding *index* is not equal.
```sv linenums="1"
list<int   > intList_0  = { 1 ,  2 ,  3      };
list<int   > intList_1  = { 1 ,  2 ,  3 ,  4 };
list<string> stringList = {"1", "2", "3"};

bit bitVal_0, bitVal_1, bitVal_2;
if (intList_0 != intList_0 ) bitVal_0 = 1;  //  bitVal_0: 0 -> 0 (1)
if (intList_0 != intList_1 ) bitVal_1 = 1;  //  bitVal_1: 0 -> 1 (2)
if (intList_0 != stringList) bitVal_2 = 1;  //  ILLEGAL (3)
```

1. Same *size*, and all *element*s at corresponding *index*es are equal.
2. Different *size*s.
3. Different *data_type* are incomparable.

!!! Warning
    Different *data_type* of two lists should **NOT** be compared.

## Set membership operator `in` {#in}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if *element* on the LHS of `in` exists in the list.
```sv linenums="1"
list<int> intList = {1, 2, 3};

bit bitVal_0, bitVal_1, bitVal_2;
if ( 1  in intList) bitVal_0 = 1;           //  bitVal_0: 0 -> 1
if ( 0  in intList) bitVal_1 = 1;           //  bitVal_1: 0 -> 0
if ("1" in intList) bitVal_2 = 1;           //  ILLEGAL (1)
```

1. Different *data_type* between LHS of `in` and the list's *element* on RHS of `in`.

!!! Warning
    *Data_type* of *element* on LHS of `in` should be **SAME** as the list's *element* on RHS of `in`.

### Within a slice {#in_slice}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

`in` can test a slice of the list instead of the whole list: `[left..right]` (both
indexes inclusive), `[left..]` (to the last *element*) or `[..right]` (from the first
*element*).
```sv linenums="1"
list<int> intList = {1, 2, 3, 4};

bit bitVal_0, bitVal_1, bitVal_2, bitVal_3;
if (2 in intList[1..2]) bitVal_0 = 1;     //  bitVal_0: 0 -> 1 (slice: {2, 3})
if (1 in intList[1..] ) bitVal_1 = 1;     //  bitVal_1: 0 -> 0 (slice: {2, 3, 4})
if (1 in intList[..0] ) bitVal_2 = 1;     //  bitVal_2: 0 -> 1 (slice: {1})
if (1 in intList[2..1]) bitVal_3 = 1;     //  bitVal_3: 0 -> 0 (empty slice) (1)
```

1. The slice is empty when the left index is greater than the right index, the left index is
   not less than the size, or the right index is negative; `in` then evaluates to **false**.

The slice indexes may be random, so a constraint can restrict a value to part of the list,
e.g., `constraint v in intList[a..b];`. A slice applies only to `array` and `list` (not to
`set`, and not to a value list literal such as `{1, 2, 3}`).

## `foreach` statement {#foreach}
<!-- md:pssgen 2.2.0 -->

Iterates over the list's *element*s.

Look at [Procedural/`foreach`](../../procedural/index.md#foreach) for more information.
```sv linenums="1"
list<int> intList = {4, 5, 6};
int intVal_0 = 0;
int intVal_1 = 0;
int intVal_2 = 0;

foreach (i : intList[j]) {
    intVal_0 = i;           //  intVal_0: 0 -> 4 -> 5 -> 6
    intVal_1 = j;           //  intVal_1: 0 -> 0 -> 1 -> 2
    intVal_2 = intList[j];  //  intVal_2: 0 -> 4 -> 5 -> 6
}
```

---

## function int `size()` {#size}
<!-- md:pssgen 2.2.0 -->

Returns the number of *element*s in the list.
```sv linenums="1"
list<int> intList = {1, 2, 3};

int intVal = intList.size();        //  intVal: 0 -> 3
```

## function void `clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

Removes all *element*s from the list.
```sv linenums="1"
list<int> intList = {1, 2, 3};

intList.clear();                    //  intList: {1, 2, 3} -> {}
```

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function &lt;data_type&gt; `delete(index)` {#delete}
<!-- md:pssgen 2.2.0 -->

Moves out the *element* at the specified *index*, which must be a non-negative integer.
```sv linenums="1"
list<int> intList = {1, 2, 3};

int intVal = intList.delete(1);     //  intVal: 0 -> 2; intList: {1, 2, 3} -> {1, 3}
int intVal = intList.delete(5);     //  ILLEGAL (1)
```

1. The *index* is out of bounds.

!!! Warning
    The *index* must be smaller than `size()` of the list.

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function void `insert(index, element)` {#insert}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* of `insert()`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* of `insert()`.

Adds the *element* to the specified *index*, and all *element*s at and beyond the *index* are moved by one.
```sv linenums="1"
list<int> intList = {1, 2, 3};

intList.insert(1, 6);               //  intList: {1, 2, 3} -> {1, 6, 2, 3}
intList.insert(4, 7);               //  intList: {1, 6, 2, 3} -> {1, 6, 2, 3, 7}
intList.insert(9, 8);               //  ILLEGAL (1)
intList.insert(0, "1");             //  ILLEGAL (2)
```

1. The *index* is larger than `size()` of the list.
2. The *data_type* of *element*s are not the same.

!!! Warning
    The *index* should **NOT** larger than `size()` of the list.

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function &lt;data_type&gt; `pop_front()` {#pop_front}
<!-- md:pssgen 2.2.0 -->

Moves out the first *element* from the list. Same as `delete(0)`.
```sv linenums="1"
list<int> intList = {1, 2, 3};

int intVal = intList.pop_front();   //  intVal: 0 -> 1; intList: {1, 2, 3} -> {2, 3}
```

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function void `push_front(element)` {#push_front}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* of `push_front()`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* of `push_front()`.

Adds the *element* to the beginning of the list. Same as `insert(0, element)`.
```sv linenums="1"
list<int> intList = {1, 2, 3};

intList.push_front(4);              //  intList: {1, 2, 3} -> {4, 1, 2, 3}
```

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function &lt;data_type&gt; `pop_back()` {#pop_back}
<!-- md:pssgen 2.2.0 -->

Moves out the last *element* from the list. Same as `delete(size()-1)`.
```sv linenums="1"
list<int> intList = {1, 2, 3};

int intVal = intList.pop_back();    //  intVal: 0 -> 3; intList: {1, 2, 3} -> {1, 2}
```

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function void `push_back(element)` {#push_back}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* of `push_back()`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* of `push_back()`.

Adds the *element* to the end of the list. Same as `insert(size(), element)`.
```sv linenums="1"
list<int> intList = {1, 2, 3};

intList.push_back(4);               //  intList: {1, 2, 3} -> {1, 2, 3, 4}
```

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

## function set&lt;data_type&gt; `to_set()` {#to_set}
<!-- md:pssgen 2.2.0 -->

Returns all *element*s to a `set`-type.
```sv linenums="1"
list<int> intList = {1, 2, 1};

set<int> intSet = intList.to_set(); //  intSet: {} -> {1, 2}
```

## function void `shuffle()` {#shuffle}
<!-- md:pssgen 2.3.0 -->
<!-- md:lrm 2.1 -->

Randomizes orders of *element*s.
```sv linenums="1"
list<int> intList = {1, 2};

intList.shuffle();                  //  intList: {1, 2} -> {1, 2} or {2, 1}
```

???+ Note
    Methods that modify contents can only be used within `exec` block or native `function`.

!!! tip "Recipe: [Unique random values with `shuffle()`](../../../recipes/unique-random-values.md)"

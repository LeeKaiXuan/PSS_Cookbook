---
title: Array
description: PSSv3.1/7.9.2 Arrays
---

# Array {#array}
<!-- md:pssgen 1.0.0 -->

## Properties {#properties}
- Ordered by *index*.
- Randomizable when its *data_type* is randomizable (e.g., randomizable [*scalar*](../index.md#datatypes_scalar "e.g., `bit`, `int`, `bool`, `enum`, `string`") or [*aggregate*](../index.md#datatypes_aggregate "e.g., `array`, `list`, `struct`") of randomizable scalar).
- *Element* and *data_type* can be any [*scalar*](../index.md#datatypes_scalar "e.g., `bit`, `int`, `bool`, `enum`, `string`, `float32`, `float64`, `chandle`") or [*aggregate*](../index.md#datatypes_aggregate "e.g., `array`, `list`, `map`, `set`, `struct`") of scalar.
- *Index* must be a non-negative integer.
- *Size* must be a non-zero integer.
- Can be nested within any collection type (e.g., `array`, `list`, `map` or `set`).

## Declarations {#declarations}
<!-- md:pssgen 2.2.0 -->

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *data_type*.

An array has 2 declaration formats:

| Format        | Syntax                                        |
| :------------ | :-------------------------------------------- |
| `Template`    | array&lt;*data_type*, *size*&gt; *identifier* |
| `Square`      | *data_type* *identifier* [*size*]             |

=== "Template"
    ```sv linenums="1"
    array<int    , 3> intArray   ;          //  intArray   : {   0,    0,    0}
    array<bit [8], 3> byteArray  ;          //  byteArray  : {8'b0, 8'b0, 8'b0}
    array<string , 3> stringArray;          //  stringArray: {  "",   "",   ""}
    array<array<int, 3>, 2> nestedArray;    //  nestedArray: {{0, 0, 0}, {0, 0, 0}}
    ```

=== "Square"
    ```sv linenums="1"
    int     intArray    [3];                //  intArray   : {   0,    0,    0}
    bit [8] byteArray   [3];                //  byteArray  : {8'b0, 8'b0, 8'b0}
    string  stringArray [3];                //  stringArray: {  "",   "",   ""}
    int     nestedArray [2][3];             //  nestedArray: {{0, 0, 0}, {0, 0, 0}} (1)
    ```

    1. <!-- md:lrm 3.1 --> <!-- md:pssgen-unsupported --> A multidimensional square
       declaration: `int nestedArray [2][3]` declares the same array as
       `array<array<int, 3>, 2>`. Up to PSS 3.0 the square form takes a single dimension,
       so a nested array needs the template form.

???+ Note
    An array is a **fixed-size** collection whose *size* **must** be a non-zero integer and cannot be changed after declaration.

## Declare array by `rand` keyword {#declare-array-by-rand-keyword}
<!-- md:pssgen 2.2.0 -->

=== "Template"
    ```sv linenums="1"
    rand array<int, 3> intArray;    //  declare integer array with 3 random elements
    ```

=== "Square"
    ```sv linenums="1"
    rand int intArray [3];          //  declare integer array with 3 random elements
    ```

## Initialization Assignment {#initialization-assignment}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* in initialization assignment.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* in initialization assignment.

An array can be assigned at declaration; otherwise, each element will be initialized to the default initial value.
=== "Template"
    ```sv linenums="1"
    array<int    , 2> intArray    = {    1,     2};         //  intArray   : {    1,     2}
    array<bit [8], 2> byteArray   = {8'b01, 8'b10};         //  byteArray  : {8'b01, 8'b10}
    array<string , 2> stringArray = {  "A",   "B"};         //  stringArray: {  "A",   "B"}
    array<array<int, 2>, 2> nestedArray = {{1, 2}, {3, 4}}; //  nestedArray: {{1, 2}, {3, 4}}
    ```

=== "Square"
    ```sv linenums="1"
    int     intArray    [2] = {    1,     2};               //  intArray   : {    1,     2}
    bit [8] byteArray   [2] = {8'b01, 8'b10};               //  byteArray  : {8'b01, 8'b10}
    string  stringArray [2] = {  "A",   "B"};               //  stringArray: {  "A",   "B"}
    int     nestedArray [2][2] = {{1, 2}, {3, 4}};          //  nestedArray: {{1, 2}, {3, 4}} (1)
    ```

    1. <!-- md:lrm 3.1 --> <!-- md:pssgen-unsupported --> Multidimensional square
       declaration; up to PSS 3.0 use the template form.

!!! note "Declaration form used below"
    The rest of this page uses the template form (`array<data_type, size>`).
    Operators and methods behave the same on arrays declared in square form.

## Array Operators {#array-operators}
| Operator  | Description   |
| :-------- | :------------ |
| [`[]`](arrays.md#index "Index operator `[]`")             | Used to access a specific *element* of an array by a given *index*, which must be a non-negative integer.                   |
| [`=`](arrays.md#assignment "Assignment operator `=`")     | Creates a copy of the `array`-type expression on the RHS and assigns it to the array on the LHS.                      |
| [`==`](arrays.md#equality "Equality operator `==`")       | Evaluates to **true** if both *size*s are equal and all *element*s with corresponding *index*es are equal.            |
| [`!=`](arrays.md#inequality "Inequality operator `!=`")   | Evaluates to **true** if the *size*s are not equal or if any *element* with corresponding *index* is not equal. |
| [`in`](arrays.md#in "Set membership operator `in`")       | Evaluates to **true** if the *element* on the LHS of `in` exists in the array.                                             |
| [`foreach`](arrays.md#foreach "`foreach` statement")      | Iterates over the array's *element*s.                                                                                 |

## Array Methods {#array-methods}
| Method    | Description   |
| :-------- | :------------ |
| [int `size()`](arrays.md#size "function int `size()`")                                                | Returns the number of *element*s in the array.                                                    |
| [int `sum()`](arrays.md#sum_int "function int `sum()`")                                               | Returns the sum of all *element*s in the array, when the *data_type* of the *element* is `bit` or `int`.  |
| [float64 `sum()`](arrays.md#sum_float "function float64 `sum()`")<br><!-- md:pssgen-unsupported --> <!-- md:lrm 2.1 --> | Returns the sum of all *element*s in the array, when the *data_type* of the *element* is `float32` or `float64`.  |
| [list&lt;data_type&gt; `to_list()`](arrays.md#to_list "function list&lt;data_type&gt; `to_list()`")   | Returns all *element*s as a `list`-type value.                                                          |
| [set&lt;data_type&gt; `to_set()`](arrays.md#to_set "function set&lt;data_type&gt; `to_set()`")       | Returns all *element*s as a `set`-type value.                                                           |

---

## Index operator `[]` {#index}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* for index operator `[]`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* for index operator `[]`.

Used to access a specific *element* of an array by a given *index*, which must be a non-negative integer.
```sv linenums="1"
array<int, 3> intArray = {1, 2, 3};

int intVal = intArray[2];   //  intVal: 0 -> 3
```

## Assignment operator `=` {#assignment}
!!! Success "<!-- md:pssgen 2.2.0 -->"
    PSSGen: Supports `bit`, `int`, and `string` as *element* for assignment operator `=`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `bool`, `enum`, `float32`, `float64`, `chandle`, and `struct` as *element* for assignment operator `=`.

Creates a copy of the `array`-type expression on the RHS and assigns it to the array on the LHS.
```sv linenums="1"
array<int, 3> intArray = {1, 2, 3};

intArray = {3, 4, 5};       //  intArray: {1, 2, 3} -> {3, 4, 5}
```

???+ Note
    Operators that modify contents can only be used within an `exec` block or a native `function`.

## Equality operator `==` {#equality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if both *size*s are equal and all *element*s with corresponding *index*es are equal.
```sv linenums="1"
array<int   , 2> intArray_0  = {  1 ,  2      };
array<int   , 3> intArray_1  = {  1 ,  2 ,  3 };
array<string, 2> stringArray = { "1", "2"     };

bit bitVal_0, bitVal_1, bitVal_2;
if (intArray_0 == intArray_0 ) bitVal_0 = 1;    //  bitVal_0: 0 -> 1 (1)
if (intArray_0 == intArray_1 ) bitVal_1 = 1;    //  bitVal_1: 0 -> 0 (2)
if (intArray_0 == stringArray) bitVal_2 = 1;    //  ILLEGAL (3)
```

1. Same *size*, and all *element*s at corresponding *index*es are equal.
2. Different *size*s.
3. Arrays with different *data_type* are incomparable.

!!! Warning
    Two arrays with different *data_type* of *element* should **NOT** be compared.

## Inequality operator `!=` {#inequality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if the *size*s are not equal or if any *element* with corresponding *index* is not equal.
```sv linenums="1"
array<int   , 2> intArray_0  = {  1 ,  2      };
array<int   , 3> intArray_1  = {  1 ,  2 ,  3 };
array<string, 2> stringArray = { "1", "2"     };

bit bitVal_0, bitVal_1, bitVal_2;
if (intArray_0 != intArray_0 ) bitVal_0 = 1;    //  bitVal_0: 0 -> 0 (1)
if (intArray_0 != intArray_1 ) bitVal_1 = 1;    //  bitVal_1: 0 -> 1 (2)
if (intArray_0 != stringArray) bitVal_2 = 1;    //  ILLEGAL (3)
```

1. Same *size*, and all *element*s at corresponding *index*es are equal.
2. Different *size*s.
3. Arrays with different *data_type* are incomparable.

!!! Warning
    Two arrays with different *data_type* of *element* should **NOT** be compared.

## Set membership operator `in` {#in}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if the *element* on the LHS of `in` exists in the array.
```sv linenums="1"
array<int, 3> intArray = {1, 2, 3};

bit bitVal_0, bitVal_1, bitVal_2;
if ( 1  in intArray) bitVal_0 = 1;              //  bitVal_0: 0 -> 1
if ( 0  in intArray) bitVal_1 = 1;              //  bitVal_1: 0 -> 0
if ("1" in intArray) bitVal_2 = 1;              //  ILLEGAL (1)
```

1. The *data_type* of the LHS of `in` differs from that of the array's *element* on the RHS of `in`.

!!! Warning
    The *data_type* of the *element* on the LHS of `in` should be the **SAME** as that of the array's *element* on the RHS of `in`.

### Within a slice {#in_slice}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

`in` can test a slice of the array instead of the whole array: `[left..right]` (both
indexes inclusive), `[left..]` (to the last *element*) or `[..right]` (from the first
*element*).
```sv linenums="1"
array<int, 4> intArray = {1, 2, 3, 4};

bit bitVal_0, bitVal_1, bitVal_2, bitVal_3;
if (2 in intArray[1..2]) bitVal_0 = 1;     //  bitVal_0: 0 -> 1 (slice: {2, 3})
if (1 in intArray[1..] ) bitVal_1 = 1;     //  bitVal_1: 0 -> 0 (slice: {2, 3, 4})
if (1 in intArray[..0] ) bitVal_2 = 1;     //  bitVal_2: 0 -> 1 (slice: {1})
if (1 in intArray[2..1]) bitVal_3 = 1;     //  bitVal_3: 0 -> 0 (empty slice) (1)
```

1. The slice is empty when the left index is greater than the right index, the left index is
   not less than the size, or the right index is negative; `in` then evaluates to **false**.

The slice indexes may be random, so a constraint can restrict a value to part of the array,
e.g., `constraint v in intArray[a..b];`. A slice applies only to `array` and `list` (not to
`set`, and not to a value list literal such as `{1, 2, 3}`).

## `foreach` statement {#foreach}
<!-- md:pssgen 2.2.0 -->

Iterates over the array's *element*s.

See [Procedural/`foreach`](../../procedural/index.md#foreach) for more information.
```sv linenums="1"
array<int, 3> intArray = {4, 5, 6};
int intVal_0 = 0;
int intVal_1 = 0;
int intVal_2 = 0;

foreach (i : intArray[j]) {
    intVal_0 = i;               //  intVal_0: 0 -> 4 -> 5 -> 6
    intVal_1 = j;               //  intVal_1: 0 -> 0 -> 1 -> 2
    intVal_2 = intArray[j];     //  intVal_2: 0 -> 4 -> 5 -> 6
}
```

!!! tip "Recipe: [Constrain every array element](../../../recipes/constrain-array-elements.md)"

---

## function int `size()` {#size}
<!-- md:pssgen 2.2.0 -->

Returns the number of *element*s in the array.
```sv linenums="1"
array<int, 2> intArray;

int intVal = intArray.size();       //  intVal: 0 -> 2
```

???+ note
    Considered a **constant** expression.

## function int `sum()` {#sum_int}
<!-- md:pssgen 2.2.0 -->

Returns the sum of all *element*s in the array, when the *data_type* of the *element* is `bit` or `int`.
```sv linenums="1"
array<int    , 2> intArray    = {  1   ,  2    };
array<bit [2], 2> bitArray    = { 2'b01, 2'b10 };
array<string , 2> stringArray = { "1"  , "2"   };

int intVal_0 = intArray.sum()   ;   //  intVal_0: 0 -> 3
int intVal_1 = bitArray.sum()   ;   //  intVal_1: 0 -> 3
int intVal_2 = stringArray.sum();   //  ILLEGAL (1)
```

1. A `string` cannot be summed.

!!! Warning
    The *data_type* of the *element* should be an integer type (e.g., `int` or `bit`).

!!! tip "Recipe: [Constrain the sum of an array](../../../recipes/constrain-array-sum.md)"

## function float64 `sum()` {#sum_float}
<!-- md:pssgen-unsupported -->
<!-- md:lrm 2.1 -->

Returns the sum of all *element*s in the array, when the *data_type* of the *element* is `float32` or `float64`.
```sv linenums="1"
array<float32, 2> float32Array = {1.0, 2.0};
array<float64, 2> float64Array = {1.0, 2.0};
array<string , 2> stringArray  = {"1", "2"};

float64 fVal_0 = float32Array.sum(); //  fVal_0: 0.0 -> 3.0
float64 fVal_1 = float64Array.sum(); //  fVal_1: 0.0 -> 3.0
float64 fVal_2 = stringArray.sum(); //  ILLEGAL (1)
```

1. A `string` cannot be summed.

!!! Warning
    The *data_type* of the *element* should be a floating-point type (e.g., `float32` or `float64`).

## function list&lt;data_type&gt; `to_list()` {#to_list}
<!-- md:pssgen 2.2.0 -->

Returns all *element*s as a `list`-type value.
```sv linenums="1"
array<int   , 3> intArray    = {  2 ,  1 ,  2  };
array<string, 3> stringArray = { "2", "1", "2" };

list<int   > intList    = intArray.to_list()   ;    //  intList: {} -> {2, 1, 2}
list<string> stringList = stringArray.to_list();    //  stringList: {} -> {"2", "1", "2"};
```

## function set&lt;data_type&gt; `to_set()` {#to_set}
<!-- md:pssgen 2.2.0 -->

Returns all *element*s as a `set`-type value.
```sv linenums="1"
array<int   , 3> intArray    = {  2 ,  1 ,  2  };
array<string, 3> stringArray = { "2", "1", "2" };

set<int   > intSet    = intArray.to_set()   ;       //  intSet: {} -> {2, 1}
set<string> stringSet = stringArray.to_set();       //  stringSet: {} -> {"2", "1"}
```

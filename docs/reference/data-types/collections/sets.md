---
title: Set
description: LRM 3.1 §7.9.5 Sets
---

# Set {#set}
<!-- md:pssgen 2.2.0 -->

## Properties {#properties}
- Unordered.
- Non-randomizable.
- *Element* can be any [*scalar*](../index.md#datatypes_scalar "e.g., `bit`, `int`, `bool`, `enum`, `string`, `float32`, `float64`, `chandle`") or [*aggregate*](../index.md#datatypes_aggregate "e.g., `array`, `list`, `map`, `set`, `struct`") of scalars.
- Each *element* must be unique.
- Can be nested within any collection type (e.g., `array`, `list`, `map` or `set`).

## Declarations {#declarations}
<!-- md:pssgen 2.2.0 -->

A set can be declared with the following syntax:<br>
> set&lt;*data_type*&gt; *identifier*

```sv linenums="1"
set<bit [4] > nibbleSet;    //  nibbleSet: {}
set<int     > intSet   ;    //  intSet   : {}
set<bool    > boolSet  ;    //  boolSet  : {}
set<string  > stringSet;    //  stringSet: {}
set<float32 > floatSet ;    //  floatSet : {}
set<eSTR2NUM> enumSet  ;    //  enumSet  : {} (1)
```

1. Assume the enum type is defined before
```sv linenums="1"
enum eSTR2NUM {
    ZERO, ONE, TWO
};
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `chandle` as *data_type*. A set of `float32` or `float64` can be declared, but adding an *element* to it is an error.

## Initialization Assignment {#initialization-assignment}
A set can be assigned at declaration; otherwise, it will be initialized to an empty aggregate literal (`{}`).
```sv linenums="1"
set<bit [4] > nibbleSet = {4'b0001, 4'b0010};
set<int     > intSet    = {      1, 2      };
set<bool    > boolSet   = {  false, true   };
set<string  > stringSet = {    "1", "2"    };
set<float32 > floatSet  = {    1.0, 2.0    };
set<eSTR2NUM> enumSet   = {    ONE, TWO    };   // (1)!
```

1. Assume the enum type is defined before
```sv linenums="1"
enum eSTR2NUM {
    ZERO, ONE, TWO
};
```

!!! Success "PSSGen: supported *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`, `struct`
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *element*.

## Set Operators {#set-operators}
| Operator                                              | Description                                                                                       |
| :---------------------------------------------------- | :------------------------------------------------------------------------------------------------ |
| [`=`](sets.md#assignment "Assignment operator `=`")   | Creates a copy of the `set`-type expression on the RHS and assigns it to the set on the LHS.       |
| [`==`](sets.md#equality "Equality operator `==`")     | Evaluates to **true** if both *size*s are equal and have exactly the same *element*s.                 |
| [`!=`](sets.md#inequality "Inequality operator `!=`") | Evaluates to **true** if the *size*s are not equal or the sets do not have exactly the same *element*s.  |
| [`in`](sets.md#in "Set membership operator `in`")     | Evaluates to **true** if the *element* on the LHS of `in` exists in the set.                           |
| [`foreach`](sets.md#foreach "`foreach` statement")    | Iterates over the set's *element*s.                                                               |

## Set Methods {#set-methods}
| Method                                                                                            | Description                                       |
| :------------------------------------------------------------------------------------------------ | :------------------------------------------------ |
| [int `size()`](sets.md#size "function int `size()`")                                              | Returns the number of *element*s in the set.      |
| [`clear()`](sets.md#clear "function void `clear()`")                                              | Removes all *element*s from the set.              |
| [`delete(data_type element)`](sets.md#delete "function void `delete(data_type element)`")         | Removes the *element* from the set.               |
| [`insert(data_type element)`](sets.md#insert "function void `insert(data_type element)`")         | Adds the *element* to the set.                    |
| [list&lt;data_type&gt; `to_list()`](sets.md#to_list "function list&lt;data_type&gt; `to_list()`") | Returns all *element*s as a `list`-type value.          |

---

## Assignment operator `=` {#assignment}
Creates a copy of the `set`-type expression on the RHS and assigns it to the set on the LHS.
Duplicate *element*s in the RHS will be merged automatically and appear only once in the set.
```sv linenums="1"
set<int> intSet;

intSet = {1, 2};    //  intSet: {}     -> {1, 2}
intSet = {3, 3, 4}; //  intSet: {1, 2} -> {3, 4} (1)
```

1. A duplicate *element* will appear only once.

???+ Note
    Operators that modify contents can only be used within an `exec` block or a native `function`.

!!! Success "PSSGen: supported *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`, `struct`
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *element*.

## Equality operator `==` {#equality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if both *size*s are equal and have exactly the same *element*s.
```sv linenums="1"
set<int   > set_0 = { 1 ,  2      };
set<int   > set_1 = { 2 ,  1      };
set<int   > set_2 = { 1 ,  2 ,  3 };
set<string> set_3 = {"1", "2"     };

bit bitVal_0, bitVal_1, bitVal_2, bitVal_3;
if (set_0 == set_0) bitVal_0 = 1;   //  bitVal_0: 0 -> 1 (1)
if (set_0 == set_1) bitVal_1 = 1;   //  bitVal_1: 0 -> 1 (2)
if (set_0 == set_2) bitVal_2 = 1;   //  bitVal_2: 0 -> 0 (3)
if (set_0 == set_3) bitVal_3 = 1;   //  ILLEGAL (4)
```

1. Same *size* and the same *element*s.
2. Same *size* and the same *element*s, in a different order.
3. Different *size*s.
4. Sets with different *data_type* are incomparable.

!!! Warning
    Two sets with different *data_type* should **NOT** be compared.

## Inequality operator `!=` {#inequality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if the *size*s are not equal or the sets do not have exactly the same *element*s.
```sv linenums="1"
set<int   > set_0 = { 1 ,  2      };
set<int   > set_1 = { 2 ,  1      };
set<int   > set_2 = { 1 ,  2 ,  3 };
set<string> set_3 = {"1", "2"     };

bit bitVal_0, bitVal_1, bitVal_2, bitVal_3;
if (set_0 != set_0) bitVal_0 = 1;   //  bitVal_0: 0 -> 0 (1)
if (set_0 != set_1) bitVal_1 = 1;   //  bitVal_1: 0 -> 0 (2)
if (set_0 != set_2) bitVal_2 = 1;   //  bitVal_2: 0 -> 1 (3)
if (set_0 != set_3) bitVal_3 = 1;   //  ILLEGAL (4)
```

1. Same *size* and the same *element*s.
2. Same *size* and the same *element*s, in a different order.
3. Different *size*s.
4. Sets with different *data_type* are incomparable.

!!! Warning
    Two sets with different *data_type* should **NOT** be compared.

## Set membership operator `in` {#in}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if the *element* on the LHS of `in` exists in the set.
```sv linenums="1"
set<int> intSet = {1, 2};

bit bitVal_0, bitVal_1, bitVal_2;
if ( 1  in intSet) bitVal_0 = 1;    //  bitVal_0: 0 -> 1
if ( 3  in intSet) bitVal_1 = 1;    //  bitVal_1: 0 -> 0
if ("1" in intSet) bitVal_2 = 1;    //  ILLEGAL (1)
```

1. The *data_type* of the LHS of `in` differs from that of the set's *element* on the RHS of `in`.

!!! Warning
    The *data_type* of the *element* on the LHS of `in` should be the **SAME** as that of the set's *element* on the RHS of `in`.

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *element*.

## `foreach` statement {#foreach}
<!-- md:pssgen 2.2.0 -->

Iterates over the set's *element*s.

See [Procedural/`foreach`](../../procedural/index.md#foreach) for more information.
```sv linenums="1"
set<int> intSet = {3, 4};
int intVal = 0;

foreach (i : intSet) {
    intVal = i;     //  intVal: 0 -> 3 -> 4 or 0 -> 4 -> 3
}
```

???+ Warning
    For `set`-type, the *index variable* of a `foreach` statement should **NOT** be used to specify `set` *element*s.
    ```sv linenums="1"
    foreach (intSet[i]) {}  //  ILLEGAL
    ```

---

## function int `size()` {#size}
<!-- md:pssgen 2.2.0 -->

Returns the number of *element*s in the set.
```sv linenums="1"
set<int> intSet = {1, 2};

int intVal = intSet.size(); //  intVal: 0 -> 2
```

## function void `clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

Removes all *element*s from the set.
```sv linenums="1"
set<int> intSet = {1, 2};

intSet.clear(); // intSet: {1, 2} -> {}
```

???+ Note
    Methods that modify contents can only be used within an `exec` block or a native `function`.

## function void `delete(data_type element)` {#delete}
<!-- md:pssgen 2.2.0 -->

Removes the *element* from the set.
```sv linenums="1"
set<int> intSet = {1, 2};

intSet.delete( 2 ); //  intSet: {1, 2} -> {1}
intSet.delete( 3 ); //  ILLEGAL (1)
intSet.delete("1"); //  ILLEGAL (2)
```

1. The *element* does not exist in the set.
2. The *data_type* of the *element* is not the same as that of the set.

!!! Warning
    The *element* to be deleted should exist in the set.

???+ Note
    Unlike `list`-type or `map`-type, `delete(data_type element)` of `set`-type will not return the *element*.

???+ Note
    Methods that modify contents can only be used within an `exec` block or a native `function`.

## function void `insert(data_type element)` {#insert}
Adds the *element* to the set.
```sv linenums="1"
set<int> intSet = {1, 2};

intSet.insert( 3 ); //  intSet: {1, 2}    -> {1, 2, 3}
intSet.insert( 2 ); //  intSet: {1, 2, 3} -> {1, 2, 3}
intSet.insert("4"); //  ILLEGAL (1)
```

1. The *data_type* of the *element* is not the same as that of the set.

???+ Note
    Methods that modify contents can only be used within an `exec` block or a native `function`.

!!! Success "PSSGen: supported *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`, `struct`
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *element*.

## function list&lt;data_type&gt; `to_list()` {#to_list}
<!-- md:pssgen 2.2.0 -->

Returns all *element*s as a `list`-type value, in an arbitrary order.
```sv linenums="1"
set<int> intSet = {1, 2};

list<int> intList = intSet.to_list();   //  intList: {} -> {1, 2} or {2, 1}
```

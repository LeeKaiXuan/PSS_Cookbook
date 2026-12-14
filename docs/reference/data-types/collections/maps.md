---
title: Map
description: LRM 3.1 §7.9.4 Maps
---

# Map {#map}
<!-- md:pssgen 2.2.0 -->

## Properties {#properties}
- Unordered.
- Non-randomizable.
- *Key*, *element* and *data_type* can be any [*scalar*](../index.md#datatypes_scalar "e.g., `bit`, `int`, `bool`, `enum`, `string`, `float32`, `float64`, `chandle`") or [*aggregate*](../index.md#datatypes_aggregate "e.g., `array`, `list`, `map`, `set`, `struct`") of scalars.
- Each *key* must be unique.
- Can be nested within any collection type (e.g., `array`, `list`, `map` or `set`).

## Declarations {#declarations}
<!-- md:pssgen 2.2.0 -->

A map can be declared with the following syntax:<br>
> map&lt;*data_type*, *data_type*&gt; *identifier*

```sv linenums="1"
map<bit [4] , int    > nibble2int  ;    //  nibble2int  : {}
map<int     , bool   > int2bool    ;    //  int2bool    : {}
map<bool    , string > bool2string ;    //  bool2string : {}
map<string  , float32> string2float;    //  string2float: {}
map<float32 , int    > float2int   ;    //  float2int   : {}
map<eSTR2NUM, int    > enum2int    ;    //  enum2int    : {} (1)
```

1. Assume the enum type is defined before
```sv linenums="1"
enum eSTR2NUM {
    ZERO, ONE, TWO
};
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `chandle` as *data_type*. A map with `float32` or `float64` as *data_type* can be declared, but adding an *element* to it is an error.

## Initialization Assignment {#initialization-assignment}
A map can be assigned at declaration; otherwise, it will be initialized to an empty aggregate literal (`{}`).
```sv linenums="1"
map<bit [4] , int    > nibble2int   = {4'b1110:3      , 4'b0110:2     };
map<int     , bool   > int2bool     = {      4:true   ,       5:false };
map<bool    , string > bool2string  = {  false:"FALSE",    true:"TRUE"};
map<string  , float32> string2float = {  "2.1":2.1    ,   "2.2":2.2   };
map<float32 , int    > float2int    = {    2.4:2      ,     2.6:3     };
map<eSTR2NUM, int    > enum2int     = {    ONE:1      ,     TWO:2     }; // (1)!
```

1. Assume the enum type is defined before
```sv linenums="1"
enum eSTR2NUM {
    ZERO, ONE, TWO
};
```

!!! Success "PSSGen: supported *key* and *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`; `struct` as *element* only
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *key* or *element*, and `struct` as *key*.

## Map Operators {#map-operators}
| Operator                                              | Description                                                                                                           |
| :---------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------- |
| [`[]`](maps.md#index "Index operator `[]`")           | Used to access a specific *element* of a map by a given *key*.                                                          |
| [`=`](maps.md#assignment "Assignment operator `=`")   | Creates a copy of the `map`-type expression on the RHS and assigns it to the map on the LHS.                           |
| [`==`](maps.md#equality "Equality operator `==`")     | Evaluates to **true** if both *size*s are equal and all *element*s with corresponding *key*s are equal.               |
| [`!=`](maps.md#inequality "Inequality operator `!=`") | Evaluates to **true** if the *size*s are not equal or if any *element* with corresponding *key* is not equal.   |
| [`foreach`](maps.md#foreach "`foreach` statement")    | Iterates over the map's *element*s.                                                                                   |


## Map Methods {#map-methods}
| Method                                                                                            | Description                                                                   |
| :------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------- |
| [int `size()`](maps.md#size "function int `size()`")                                              | Returns the number of *element*s in the map.                                  |
| [`clear()`](maps.md#clear "function void `clear()`")                                              | Removes all *element*s from the map.                                          |
| [&lt;data_type&gt; `delete(key)`](maps.md#delete "function &lt;data_type&gt; `delete(key)`")      | Removes the *element* with the specified *key* and returns it; the *key* must exist in the map. |
| [`insert(key, element)`](maps.md#insert "function void `insert(key, element)`")                   | Adds the *element* with the specified *key*.                                  |
| [set&lt;data_type&gt; `keys()`](maps.md#keys "function set&lt;data_type&gt; `keys()`")            | Returns all *key*s as a `set`-type value.                                           |
| [list&lt;data_type&gt; `values()`](maps.md#values "function list&lt;data_type&gt; `values()`")    | Returns all *element*s as a `list`-type value.                                      |

---

## Index operator `[]` {#index}
Used to access a specific *element* of a map by a given *key*.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};

int intVal = string2int["2"];   //  intVal: 0 -> 2;
int intVal = string2int["3"];   //  ILLEGAL (1)
int intVal = string2int[ 1 ];   //  ILLEGAL (2)
```

1. The *key* `"3"` does not exist.
2. The *data_type*s of the *index* and the *key* are not the same.

!!! Warning
    When used to reference an *element* in the map, the *key* should exist.

???+ Note
    When used on the LHS of an assignment, the *key* will be added if it does not exist.
    ```sv linenums="1"
    map<string, int> string2int = {"1":1, "2":2};

    string2int["3"] = 3;    //  string2int: {"1":1, "2":2} -> {"1":1, "2":2, "3":3}
    ```
???+ Note
    Operators that modify contents can only be used within an `exec` block or a native `function`.

!!! Success "PSSGen: supported *key* and *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`; `struct` as *element* only
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *key* or *element*, and `struct` as *key*.

!!! info "PSSGen"
    Reading a *key* that does not exist is an error since v3.1.0, also in a compound
    assignment such as `string2int["3"] += 1`. Earlier versions silently read the default value of the *element* type.

## Assignment operator `=` {#assignment}
Creates a copy of the `map`-type expression on the RHS and assigns it to the map on the LHS.
The last *element* will be used if there are multiple *element*s with the same *key* in the expression.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};

string2int = {"3":3, "4":4};    //  string2int: {"1":1, "2":2} -> {"3":3, "4":4}
string2int = {3:"3", 4:"4"};    //  ILLEGAL (1)
```

1. The `data_type`s are not the same as in the declaration of the map.

???+ Note
    Operators that modify contents can only be used within an `exec` block or a native `function`.

!!! Success "PSSGen: supported *key* and *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`; `struct` as *element* only
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *key* or *element*, and `struct` as *key*.

## Equality operator `==` {#equality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if both *size*s are equal and all *element*s with corresponding *key*s are equal.
```sv linenums="1"
map<string, int   > map_0 = {"1":1  , "2":2  };
map<string, int   > map_1 = {"1":0  , "2":2  };
map<string, int   > map_2 = {"0":1  , "2":2  };
map<string, int   > map_3 = {"2":2  , "1":1  };
map<string, int   > map_4 = {"1":1           };
map<int   , string> map_5 = {  1:"1",   2:"2"};

bit bitVal_0, bitVal_1, bitVal_2, bitVal_3, bitVal_4, bitVal_5;
if (map_0 == map_0) bitVal_0 = 1;   //  bitVal_0: 0 -> 1 (1)
if (map_0 == map_1) bitVal_1 = 1;   //  bitVal_1: 0 -> 0 (2)
if (map_0 == map_2) bitVal_2 = 1;   //  bitVal_2: 0 -> 0 (3)
if (map_0 == map_3) bitVal_3 = 1;   //  bitVal_3: 0 -> 1 (4)
if (map_0 == map_4) bitVal_4 = 1;   //  bitVal_4: 0 -> 0 (5)
if (map_0 == map_5) bitVal_5 = 1;   //  ILLEGAL (6)
```

1. Same *size*, and all *element*s with corresponding *key*s are equal.
2. An *element* with a corresponding *key* differs.
3. An *element* with a corresponding *key* differs.
4. Same *size*, and all *element*s with corresponding *key*s are equal (order does not matter).
5. Different *size*s.
6. Maps with different *data_type* of *key* or *element* are incomparable.

!!! Warning
    Two maps with different *data_type* of *key* or *element* should **NOT** be compared.

## Inequality operator `!=` {#inequality}
<!-- md:pssgen 2.2.0 -->

Evaluates to **true** if the *size*s are not equal or if any *element* with corresponding *key* is not equal.
```sv linenums="1"
map<string, int   > map_0 = {"1":1  , "2":2  };
map<string, int   > map_1 = {"1":0  , "2":2  };
map<string, int   > map_2 = {"0":1  , "2":2  };
map<string, int   > map_3 = {"2":2  , "1":1  };
map<string, int   > map_4 = {"1":1           };
map<int   , string> map_5 = {  1:"1",   2:"2"};

bit bitVal_0, bitVal_1, bitVal_2, bitVal_3, bitVal_4, bitVal_5;
if (map_0 != map_0) bitVal_0 = 1;   //  bitVal_0: 0 -> 0 (1)
if (map_0 != map_1) bitVal_1 = 1;   //  bitVal_1: 0 -> 1 (2)
if (map_0 != map_2) bitVal_2 = 1;   //  bitVal_2: 0 -> 1 (3)
if (map_0 != map_3) bitVal_3 = 1;   //  bitVal_3: 0 -> 0 (4)
if (map_0 != map_4) bitVal_4 = 1;   //  bitVal_4: 0 -> 1 (5)
if (map_0 != map_5) bitVal_5 = 1;   //  ILLEGAL (6)
```

1. Same *size*, and all *element*s with corresponding *key*s are equal.
2. An *element* with a corresponding *key* differs.
3. An *element* with a corresponding *key* differs.
4. Same *size*, and all *element*s with corresponding *key*s are equal (order does not matter).
5. Different *size*s.
6. Maps with different *data_type* of *key* or *element* are incomparable.

!!! Warning
    Two maps with different *data_type* of *key* or *element* should **NOT** be compared.

## `foreach` statement {#foreach}
<!-- md:pssgen 2.2.0 -->

Iterates over the map's *element*s.

See [Procedural/`foreach`](../../procedural/index.md#foreach) for more information.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};
int    intVal_0 = 0;
string intVal_1 = "";
int    intVal_2 = 0;

foreach (i : string2int[j]) {
    intVal_0 = i;               //  intVal_0: 0  ->  1  ->  2
    intVal_1 = j;               //  intVal_1: "" -> "1" -> "2"
    intVal_2 = string2int[j];   //  intVal_2: 0  ->  1  ->  2
}
```

---

## function int `size()` {#size}
<!-- md:pssgen 2.2.0 -->

Returns the number of *element*s in the map.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};

int intVal = string2int.size(); //  intVal: 0 -> 2
```

## function void `clear()` {#clear}
<!-- md:pssgen 2.2.0 -->

Removes all *element*s from the map.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};

string2int.clear(); //  string2int: {"1":1, "2":2} -> {}
```

???+ Note
    Methods that modify contents can only be used within an `exec` block or a native `function`.

## function &lt;data_type&gt; `delete(data_type key)` {#delete}
<!-- md:pssgen 2.2.0 -->

Removes the *element* with the specified *key* and returns it; the *key* must exist in the map.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};

string2int.delete("1");    //  string2int: {"1":1, "2":2} -> {"2":2}
string2int.delete("3");    //  ILLEGAL (1)
```

1. The *key* `"3"` does not exist.

!!! Warning
    The *key* should exist in the map.

???+ Note
    Methods that modify contents can only be used within an `exec` block or a native `function`.

## function void `insert(data_type key, data_type element)` {#insert}
Adds the *element* with the specified *key*.
The *element* will be replaced if the *key* already exists.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2};

string2int.insert("1", 0  );    //  string2int: {"1":1, "2":2} -> {"1":0, "2":2}
string2int.insert("3", 3  );    //  string2int: {"1":0, "2":2} -> {"1":0, "2":2, "3":3}
string2int.insert("4", 4.0);    //  ILLEGAL (1)
string2int.insert(5  , 5  );    //  ILLEGAL (2)
```

1. The *data_type* of the *element* is not the same.
2. The *data_type* of the *key* is not the same.

!!! Warning
    The *data_type* of the *key* or *element* should be the same as in the map's declaration.

???+ Note
    Methods that modify contents can only be used within an `exec` block or a native `function`.

!!! Success "PSSGen: supported *key* and *element* types"
    - <!-- md:pssgen 2.2.0 --> `bit`, `int`, `string`
    - <!-- md:pssgen 3.0.0 --> `bool`; `struct` as *element* only
    - <!-- md:pssgen 3.1.0 --> `enum`

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *key* or *element*, and `struct` as *key*.

## function set&lt;data_type&gt; `keys()` {#keys}
<!-- md:pssgen 2.2.0 -->

Returns all *key*s as a `set`-type value.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2, "2.5":2};

set<string> stringSet = string2int.keys();  //  stringSet: {} -> {"1", "2", "2.5"}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *key* for `keys()` method.

## function list&lt;data_type&gt; `values()` {#values}
<!-- md:pssgen 2.2.0 -->

Returns all *element*s as a `list`-type value. The order of the *element*s is unspecified.
```sv linenums="1"
map<string, int> string2int = {"1":1, "2":2, "2.5":2};

list<int> intList = string2int.values();    //  intList: {} -> {1, 2, 2}
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support `float32`, `float64`, and `chandle` as *element* for `values()` method.

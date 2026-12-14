---
title: Primary Expressions
description: LRM 3.1 §8.6 Primary expressions
---

# Primary Expressions

## Bit-selects {#primary_expressions_bit-selects}
<!-- md:pssgen 2.2.0 -->

Used to select a particular bit from an integer variable or constant by specifying an *index*.

Get a bit of a variable:
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

bit bitVal = nibbleVal[1];      //  bitVal: 0 -> 1
```

Assign a bit of a variable:
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[1] = 0;               //  nibbleVal: 0b0011 -> 0b0001
```

Assign a value wider than one bit: only its lowest bit is used, because the value is truncated to the width of the target (LRM 3.1 §8.7.2):
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[2] = 2'b10;           //  nibbleVal: 0b0011 -> 0b0011 (2'b10 -> 1'b0)
nibbleVal[2] = 2'b11;           //  nibbleVal: 0b0011 -> 0b0111 (2'b11 -> 1'b1)
```

Operate on a bit of a variable with another bit:
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[2] |= nibbleVal[1];   //  nibbleVal: 0b0011 -> 0b0111
```

???+ failure "Illegal: Access out-of-bounds"
    ```sv linenums="1"
    bit [4] nibbleVal = 4'b0011;

    bit bitVal = nibbleVal[10];     //  ILLEGAL (1)
    nibbleVal[10] = 1;              //  ILLEGAL (2)
    nibbleVal[-1] = 1;              //  ILLEGAL (3)
    ```

    1. The *index* is not smaller than the bit-width of the variable.
    2. The *index* is not smaller than the bit-width of the variable.
    3. The *index* should **NOT** be negative.

!!! Warning
    The *index* should be a non-negative integer and should **NOT** access out-of-bounds.

!!! info "PSSGen"
    The value is truncated since v2.4.0. In v2.2.0 and v2.3.0, `nibbleVal[2] = 2'b10;` sets the bit to `1`.

---

## Part-selects {#primary_expressions_part-selects}
<!-- md:pssgen 2.4.0 -->

Used to select a fixed range of contiguous bits of a variable by specifying dual-bound *index*es.

Get 2 bits of a variable:
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

bit [2] bitVal = nibbleVal[1:0];    //  bitVal: 0b00 -> 0b11
bit [2] bitVal = nibbleVal[0:1];    //  ILLEGAL (1)
```

1. The MSB of the *index* shall be greater than or equal to the LSB.

Assign 2 bits of a variable:
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[1:0] = 2'b00;             //  nibbleVal: 0b0011 -> 0b0000
```

Operate on 2 bits of a variable with another 2 bits:
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[3:2] |= nibbleVal[1:0];   //  nibbleVal: 0b0011 -> 0b1111
```

???+ failure "Illegal: Access out-of-bounds"
    ```sv linenums="1"
    bit [4] nibbleVal = 4'b0011;

    bit [2] bitVal = nibbleVal[4:3];    //  ILLEGAL (1)
    nibbleVal[4:3] = 2'b01;             //  ILLEGAL (2)
    nibbleVal[0:-1] = 2'b01;            //  ILLEGAL (3)
    ```

    1. The MSB of the *index* is not smaller than the bit-width of the variable.
    2. The MSB of the *index* is not smaller than the bit-width of the variable.
    3. The LSB of the *index* should **NOT** be negative.

!!! Warning
    The *index*es should be non-negative integers and should **NOT** access out-of-bounds.<br>
    The MSB of the *index* should be greater than or equal to the LSB of the *index*.<br>
    Both *index*es should be constant expressions. Only a bit-select may use a variable as its *index*.

!!! info "PSSGen"
    An out-of-bounds part-select is an error since v3.1.0. Earlier versions do not report it.

---

## Selecting an element from a collection (indexing) {#primary_expressions_indexing}
<!-- md:pssgen 2.2.0 -->

Used as the index operator `[]` of `array`, `list`, and `map` collections.

Get an element of a collection (e.g., `array`, `list`, `map`):
```sv linenums="1"
array<bit [4], 2>      nibbleArray = {       4'b1100, 4'b0110};
list <bit [4]>         nibbleList  = {       4'b1100, 4'b0110};
map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100         };

bit [4] nibbleArrayVal = nibbleArray[0]  ;  //  nibbleArrayVal: 0 -> 0b1100
bit [4] nibbleListVal  = nibbleList[1]   ;  //  nibbleListVal : 0 -> 0b0110
bit [4] nibbleMapVal   = nibbleMap["ONE"];  //  nibbleMapVal  : 0 -> 0b1100
```

Assign an element of a collection (e.g., array, list, map):
```sv linenums="1"
array<bit [4], 2>      nibbleArray = {       4'b1100, 4'b0110};
list <bit [4]>         nibbleList  = {       4'b1100, 4'b0110};
map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100         };

nibbleArray[0]   = 4'b0011;  //  nibbleArray[0]  : 0b1100 -> 0b0011
nibbleList[0]    = 4'b0011;  //  nibbleList[0]   : 0b1100 -> 0b0011
nibbleMap["ONE"] = 4'b0001;  //  nibbleMap["ONE"]: 0b1100 -> 0b0001
nibbleMap["TWO"] = 4'b0110;  //  nibbleMap["TWO"]: {} -> 0b0110 (1)
```

1. `map` will add the element if it does not exist.

Operate on an element of a collection (e.g., array, list, map):
```sv linenums="1"
array<bit [4], 2>      nibbleArray = {       4'b1100,        4'b0110};
list <bit [4]>         nibbleList  = {       4'b1100,        4'b0110};
map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100, "TWO": 4'b0110};

nibbleArray[0]   |= nibbleArray[1]  ;  //  nibbleArray[0]  : 0b1100 -> 0b1110
nibbleList[0]    |= nibbleList[1]   ;  //  nibbleList[0]   : 0b1100 -> 0b1110
nibbleMap["ONE"] |= nibbleMap["TWO"];  //  nibbleMap["ONE"]: 0b1100 -> 0b1110
```

???+ failure "Illegal: Access out-of-bounds"
    ```sv linenums="1"
    array<bit [4], 2>      nibbleArray = {       4'b1100, 4'b0110};
    list <bit [4]>         nibbleList  = {       4'b1100, 4'b0110};
    map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100         };

    bit [4] nibbleArrayVal = nibbleArray[2]  ;  //  ILLEGAL (1)
    bit [4] nibbleListVal  = nibbleList[2]   ;  //  ILLEGAL (2)
    bit [4] nibbleMapVal   = nibbleMap["TWO"];  //  ILLEGAL (3)
    ```

    1. The *index* must be within the size.
    2. The *index* must be within the size.
    3. The element must exist in the `map`.

---

## Sub-string operator {#primary_expressions_sub-string}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

Used to select one character or a range of characters of a string. The first character is at position `0`, and both
bounds are included.
```sv linenums="1"
string strVal = "hello";

string subVal_0 = strVal[1];    //  subVal_0: "" -> "e"
string subVal_1 = strVal[1..2]; //  subVal_1: "" -> "el"
string subVal_2 = strVal[2..];  //  subVal_2: "" -> "llo"
string subVal_3 = strVal[..2];  //  subVal_3: "" -> "hel"
```

!!! Warning
    The positions should be within `0` and the string size less `1`, and the starting position should **NOT** be greater than the ending position.

---

## Chained selects {#usage}
<!-- md:pssgen 3.1.0 -->

Several selects can be chained: each one applies to the value that the selects before it return.

???+ Example "Access a bit of an array"
    ```sv linenums="1"
    array<bit [4], 2> nibbleArray = {4'b1100, 4'b0110};

    bit bitOnArray_0_2 = nibbleArray[0][2]; //  bitOnArray_0_2: 0 -> 1
    nibbleArray[1][0] = 1;                  //  nibbleArray[1]: 0b0110 -> 0b0111
    ```

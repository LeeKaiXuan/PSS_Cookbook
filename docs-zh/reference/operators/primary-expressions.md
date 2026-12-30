---
title: 基本運算式
description: LRM 3.1 §8.6 Primary expressions
source: 8d42388f8025
---

# 基本運算式

## 選取一個位元 (bit-select) {#primary_expressions_bit-selects}
<!-- md:pssgen 2.2.0 -->

用 *index* 從整數變數或常數選取一個位元。

讀取變數的一個位元：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

bit bitVal = nibbleVal[1];      //  bitVal: 0 -> 1
```

指定變數的一個位元：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[1] = 0;               //  nibbleVal: 0b0011 -> 0b0001
```

指定比一個位元寬的值時，只會用最低的位元，因為值會截斷成目標的寬度 (LRM 3.1 §8.7.2)：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[2] = 2'b10;           //  nibbleVal: 0b0011 -> 0b0011 (2'b10 -> 1'b0)
nibbleVal[2] = 2'b11;           //  nibbleVal: 0b0011 -> 0b0111 (2'b11 -> 1'b1)
```

用另一個位元對變數的一個位元做運算：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[2] |= nibbleVal[1];   //  nibbleVal: 0b0011 -> 0b0111
```

???+ failure "不合法：超出範圍"
    ```sv linenums="1"
    bit [4] nibbleVal = 4'b0011;

    bit bitVal = nibbleVal[10];     //  ILLEGAL (1)
    nibbleVal[10] = 1;              //  ILLEGAL (2)
    nibbleVal[-1] = 1;              //  ILLEGAL (3)
    ```

    1. *index* 沒有小於變數的位元寬度。
    2. *index* 沒有小於變數的位元寬度。
    3. *index* **不能**是負數。

!!! Warning
    *index* 必須是非負整數，而且**不能**超出範圍。

!!! info "PSSGen"
    從 v2.4.0 開始會截斷值。在 v2.2.0 和 v2.3.0，`nibbleVal[2] = 2'b10;` 會把該位元設成 `1`。

---

## 選取一段位元 (part-select) {#primary_expressions_part-selects}
<!-- md:pssgen 2.4.0 -->

用兩個 *index* 選取變數裡一段固定的連續位元。

讀取變數的 2 個位元：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

bit [2] bitVal = nibbleVal[1:0];    //  bitVal: 0b00 -> 0b11
bit [2] bitVal = nibbleVal[0:1];    //  ILLEGAL (1)
```

1. MSB 的 *index* 必須大於或等於 LSB。

指定變數的 2 個位元：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[1:0] = 2'b00;             //  nibbleVal: 0b0011 -> 0b0000
```

用另外 2 個位元對變數的 2 個位元做運算：
```sv linenums="1"
bit [4] nibbleVal = 4'b0011;

nibbleVal[3:2] |= nibbleVal[1:0];   //  nibbleVal: 0b0011 -> 0b1111
```

???+ failure "不合法：超出範圍"
    ```sv linenums="1"
    bit [4] nibbleVal = 4'b0011;

    bit [2] bitVal = nibbleVal[4:3];    //  ILLEGAL (1)
    nibbleVal[4:3] = 2'b01;             //  ILLEGAL (2)
    nibbleVal[0:-1] = 2'b01;            //  ILLEGAL (3)
    ```

    1. MSB 的 *index* 沒有小於變數的位元寬度。
    2. MSB 的 *index* 沒有小於變數的位元寬度。
    3. LSB 的 *index* **不能**是負數。

!!! Warning
    兩個 *index* 都必須是非負整數，而且**不能**超出範圍。<br>
    MSB 的 *index* 必須大於或等於 LSB 的 *index*。<br>
    兩個 *index* 都必須是常數運算式。只有選取一個位元時，才可以用變數當 *index*。

!!! info "PSSGen"
    從 v3.1.0 開始，part-select 超出範圍是錯誤。較早的版本不會回報。

---

## 選取 collection 的 element (indexing) {#primary_expressions_indexing}
<!-- md:pssgen 2.2.0 -->

用 `array`、`list` 和 `map` 的索引運算子 `[]`。

讀取 collection（例如 `array`、`list`、`map`）的 element：
```sv linenums="1"
array<bit [4], 2>      nibbleArray = {       4'b1100, 4'b0110};
list <bit [4]>         nibbleList  = {       4'b1100, 4'b0110};
map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100         };

bit [4] nibbleArrayVal = nibbleArray[0]  ;  //  nibbleArrayVal: 0 -> 0b1100
bit [4] nibbleListVal  = nibbleList[1]   ;  //  nibbleListVal : 0 -> 0b0110
bit [4] nibbleMapVal   = nibbleMap["ONE"];  //  nibbleMapVal  : 0 -> 0b1100
```

指定 collection（例如 array、list、map）的 element：
```sv linenums="1"
array<bit [4], 2>      nibbleArray = {       4'b1100, 4'b0110};
list <bit [4]>         nibbleList  = {       4'b1100, 4'b0110};
map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100         };

nibbleArray[0]   = 4'b0011;  //  nibbleArray[0]  : 0b1100 -> 0b0011
nibbleList[0]    = 4'b0011;  //  nibbleList[0]   : 0b1100 -> 0b0011
nibbleMap["ONE"] = 4'b0001;  //  nibbleMap["ONE"]: 0b1100 -> 0b0001
nibbleMap["TWO"] = 4'b0110;  //  nibbleMap["TWO"]: {} -> 0b0110 (1)
```

1. 如果 element 不存在，`map` 會加入它。

對 collection（例如 array、list、map）的 element 做運算：
```sv linenums="1"
array<bit [4], 2>      nibbleArray = {       4'b1100,        4'b0110};
list <bit [4]>         nibbleList  = {       4'b1100,        4'b0110};
map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100, "TWO": 4'b0110};

nibbleArray[0]   |= nibbleArray[1]  ;  //  nibbleArray[0]  : 0b1100 -> 0b1110
nibbleList[0]    |= nibbleList[1]   ;  //  nibbleList[0]   : 0b1100 -> 0b1110
nibbleMap["ONE"] |= nibbleMap["TWO"];  //  nibbleMap["ONE"]: 0b1100 -> 0b1110
```

???+ failure "不合法：超出範圍"
    ```sv linenums="1"
    array<bit [4], 2>      nibbleArray = {       4'b1100, 4'b0110};
    list <bit [4]>         nibbleList  = {       4'b1100, 4'b0110};
    map  <string, bit [4]> nibbleMap   = {"ONE": 4'b1100         };

    bit [4] nibbleArrayVal = nibbleArray[2]  ;  //  ILLEGAL (1)
    bit [4] nibbleListVal  = nibbleList[2]   ;  //  ILLEGAL (2)
    bit [4] nibbleMapVal   = nibbleMap["TWO"];  //  ILLEGAL (3)
    ```

    1. *index* 必須在 size 的範圍內。
    2. *index* 必須在 size 的範圍內。
    3. element 必須存在於 `map` 裡。

---

## 子字串運算子 {#primary_expressions_sub-string}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

選取字串的一個字元或一段字元。第一個字元的位置是 `0`，而且包含兩端。
```sv linenums="1"
string strVal = "hello";

string subVal_0 = strVal[1];    //  subVal_0: "" -> "e"
string subVal_1 = strVal[1..2]; //  subVal_1: "" -> "el"
string subVal_2 = strVal[2..];  //  subVal_2: "" -> "llo"
string subVal_3 = strVal[..2];  //  subVal_3: "" -> "hel"
```

!!! Warning
    位置必須在 `0` 到字串大小減 `1` 之間，而且起始位置**不能**大於結束位置。

---

## 連續選取 {#usage}
<!-- md:pssgen 3.1.0 -->

多個選取可以接在一起：每一個都作用在前面選取的結果上。

???+ Example "讀取 array 裡的一個位元"
    ```sv linenums="1"
    array<bit [4], 2> nibbleArray = {4'b1100, 4'b0110};

    bit bitOnArray_0_2 = nibbleArray[0][2]; //  bitOnArray_0_2: 0 -> 1
    nibbleArray[1][0] = 1;                  //  nibbleArray[1]: 0b0110 -> 0b0111
    ```

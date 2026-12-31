---
title: 程序式敘述
description: LRM 3.1 §20.7 Procedural constructs
source: c0a5958c3d66
---

# 程序式敘述

<a id="exec"></a>

這些敘述用在[函式](../functions/index.md)和 [`exec` block](../exec/index.md)。

## `return` 敘述 {#return}
<!-- md:pssgen 2.0.0 -->

結束函式或 `exec` block 的執行。在函式裡，也會回傳一個值給呼叫者。語法：
> return *expression* ;

- *expression*：要回傳給呼叫者的值。在 `void` 函式和 `exec` block 裡請省略。

```sv linenums="1"
function int double_it(int val) {
    return val * 2;
}

int intVal = double_it(4);  //  intVal: 0 -> 8
```

## `repeat` 敘述 {#repeat}
<!-- md:pssgen 1.0.0 -->

重複執行 *procedural_stmt*，次數由 *iteration* 決定。語法：
> repeat (*index_identifier* : *expression*) *procedural_stmt*

- *index_identifier*：**可省略**。index 變數的名字，從 `0` 數到 *iteration* - `1`。它是唯讀的，迴圈裡不能修改（LRM 3.1 開始明確規定）。
- *expression*：用非負整數（例如 `int` 或 `bit`）指定 *iteration*。
- *procedural_stmt*：重複執行 *iteration* 次。*iteration* 是 `0` 時不執行。

```sv linenums="1"
int intVal = 0;

repeat (i : 3) {
    intVal = i;     //  intVal: 0 -> 0 -> 1 -> 2
}
```

!!! info "PSSGen"
    從 v3.1.0 開始，修改 *index_identifier* 和負數的 *iteration* 都是錯誤。較早的版本接受修改；*iteration* 是負數時，迴圈會執行零次。

## `repeat`-`while` 敘述 {#repeat_while}
<!-- md:pssgen 2.2.0 -->

只要 *expression* 是 **true**，就重複執行 *procedural_stmt*。語法：
> repeat *procedural_stmt* while (*expression*);

- *procedural_stmt*：只要 *expression* 是 **true** 就重複執行。
- *expression*：每次執行 *procedural_stmt* **之後**，判斷是 **true** 或 **false**。

```sv linenums="1"
int intVal = 1;

repeat {
    intVal += 1;    //  intVal: 1 -> 2
} while (intVal < 1);
```

## `while` 敘述 {#while}
<!-- md:pssgen 2.2.0 -->

只要 *expression* 是 **true**，就重複執行 *procedural_stmt*。語法：
> while (*expression*) *procedural_stmt*

- *procedural_stmt*：只要 *expression* 是 **true** 就重複執行。
- *expression*：每次執行 *procedural_stmt* **之前**，判斷是 **true** 或 **false**。

```sv linenums="1"
int intVal = 0;

while (intVal < 3) {
    intVal += 1;    //  intVal: 0 -> 1 -> 2 -> 3
}
```

## `foreach` 敘述 {#foreach}
<!-- md:pssgen 2.2.0 -->

對 *expression* 的每個 *element* 執行 *procedural_stmt*。語法：
> foreach (*iterator_identifier* : *expression* [*index_identifier*]) *procedural_stmt*

- *iterator_identifier*：**可省略**。iterator 變數的名字，型別和 collection 的 *element* 相同，是目前 *element* 的別名。
- *index_identifier*：**可省略**。index 變數的名字。*expression* 是 `array` 或 `list` 時，從 `0` 到 `size() - 1`；是 `map` 時，依序是每個 *key*。
- *expression*：collection 型別，例如 `array`、`list`、`map` 或 `set`。
- *procedural_stmt*：執行的次數是 *expression* 的 `size()`。

!!! Warning
    - 用在 `set` 時，**不能**寫 *index_identifier*。
    - *iterator_identifier* 和 *index_identifier* 至少要寫一個。
    - 在 *procedural_stmt* 裡**不能**修改 *iterator_identifier* 和 *index_identifier*。
    - 在 *procedural_stmt* 裡**不能**修改正在處理的 collection (LRM 3.1 §20.7.8)，例如用 `push_back()` 或 `delete()`。至於透過 collection 寫入一個 *element*，例如 `intArray[i] = 5;`，LRM 前後矛盾：§20.7.8 禁止任何內容的修改，但範例 291 (§20.2.3) 卻這樣寫。

???+ Note
    - 有寫 *iterator_identifier* 時，後面必須加冒號 (`:`)。
    - 有寫 *index_identifier* 時，必須放在方括號 (`[]`) 裡。
    - *expression* 是 `map` 時，*key* 的順序沒有定義。

```sv linenums="1"
array<bit [4], 3> nibbleArray = {4'd4, 4'd5, 4'd6};
bit [4] nibbleVal = 0;
int intVal = 0;

foreach (i : nibbleArray[j]) {
    nibbleVal = i;  //  nibbleVal: 0 -> 4'd4 -> 4'd5 -> 4'd6
    intVal    = j;  //  intVal   : 0 ->   0  ->   1  ->   2
}
```

!!! tip "範例：[逐一處理寫死的一串值](../../recipes/iterate-literal-sequence.md)"

!!! info "PSSGen"
    從 v3.1.0 開始，在 *procedural_stmt* 裡修改 collection 是錯誤。透過 collection 寫入一個 *element*，例如 `intArray[i] = 5;`，則不會報錯。

## `if`-`else` 敘述 {#if_else}
<!-- md:pssgen 1.0.0 -->

*expression* 是 **true** 時，執行 *procedural_stmt_for_true*。語法：
> if (*expression*) *procedural_stmt_for_true* else *procedural_stmt_for_false*

- *expression*：判斷是 **true** 或 **false**。
- *procedural_stmt_for_true*：*expression* 是 **true** 時執行。
- *procedural_stmt_for_false*：**可省略**。*expression* 是 **false** 時執行。

```sv linenums="1"
int intVal = 3;
bit bitVal = 0;

if (intVal > 0) {
    bitVal = 1;     //  bitVal: 0 -> 1
}
else {
    bitVal = 0;
}
```

## `match` 敘述 {#match}
<!-- md:pssgen 2.2.0 -->

!!! Warning
    `constraint` 區塊裡沒有 `match` (LRM 3.1 §B.14)。有條件的 constraint 請用 `if`-`else` 或蘊含 (`->`)。

*expression* 符合某個 *range* 時，執行對應的 *procedural_stmt*。語法：
> match (*expression*) {<br>
>   [*range*] : *procedural_stmt*<br>
>   [*range*] : *procedural_stmt*<br>
>   ...<br>
>   default : *procedural_stmt*<br>
> }

- *expression*：要判斷的值。
- *range*：和 *expression* 比較的一組範圍 (open range list)。
- *procedural_stmt*：*expression* 符合對應的 *range* 其中之一時執行。
- default：**可省略**。沒有任何 *range* 符合時執行。

!!! Warning
    - 只能有一個 *range* 符合。超過一個符合是錯誤 (LRM 3.1 §20.7.10)。
    - 沒有 *range* 符合時，執行 `default`。沒有 *range* 符合，又沒有寫 `default`，就是錯誤。

```sv linenums="1"
int intVal = 3;
bit [4] nibbleVal = 0;

match (intVal) {
    [-100..-1]   : nibbleVal = 4'b0001;
    [0..9]       : nibbleVal = 4'b0010; //  nibbleVal: 0 -> 4'b0010
    [10, 12, 14] : nibbleVal = 4'b0100;
    [100..199]   : nibbleVal = 4'b1000;
    default      : nibbleVal = 4'b1111;
}
```

!!! info "PSSGen"
    - 到 v3.1.0 為止，超過一個 *range* 符合時不會回報，而是執行第一個符合的。
    - 有條件的 constraint 只支援 `if`-`else`，不支援蘊含 (`->`)。

## `break` 敘述 {#break}
<!-- md:pssgen 2.2.0 -->

離開最內層的迴圈，從迴圈後面繼續執行。語法：
> break;

!!! Warning
    `break` 只能用在迴圈裡（`repeat`、`repeat`-`while`、`while` 或 `foreach`）(LRM 3.1 §20.7.11)，所以不能用在 `constraint` 或 `activity` 區塊。

```sv linenums="1"
int intVal = 1;

while (intVal > 0) {
    intVal += 1;    //  intVal: 1 -> 2 -> 3
    if (intVal > 2) break;
}
```

## `continue` 敘述 {#continue}
<!-- md:pssgen 2.2.0 -->

直接進入迴圈的下一輪。語法：
> continue;

!!! Warning
    `continue` 只能用在迴圈裡（`repeat`、`repeat`-`while`、`while` 或 `foreach`）(LRM 3.1 §20.7.11)，所以不能用在 `constraint` 或 `activity` 區塊。

```sv linenums="1"
int intVal = 0;

repeat (i : 3) {
    if (i < 2) continue;
    intVal = i;     //  intVal: 0 -> 2
}
```

## `randomize` 敘述 {#randomize}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

隨機化指定的資料屬性或變數。

語法：
> randomize *variable*, .., *variable* ;<br>
> randomize *variable*, .., *variable* with *constraints*

- *variable*：要一起隨機化的變數，必須是 plain-data 型別。
- *constraints*：**可省略**。寫在大括號裡的 constraint。

```sv linenums="1"
bit [4] nibbleVal_0 = 0;
bit [4] nibbleVal_1 = 0;

exec post_solve {
    randomize nibbleVal_0, nibbleVal_1 with {nibbleVal_0 < nibbleVal_1;}
}
```

## `yield` 敘述 {#yield}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

暫停目前的 `exec` block，讓同一個 executor 上平行執行的其他 `exec` 程式碼，可以在下一個敘述之前執行。語法：
> yield;

!!! Warning
    `yield` 只能用在 target `exec` block 和函式 (LRM 3.1 §20.7.13)。如果沒有其他 `exec` 程式碼平行執行，就沒有作用。

```sv linenums="1"
exec body {
    while (!is_done()) {    //  is_done() is an imported function
        yield;
    }
}
```

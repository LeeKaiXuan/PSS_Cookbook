---
title: Cheat Sheet
description: 一頁看完 PSS 的語法和關鍵字
source: efef1e05031c
---

# Cheat Sheet

點連結可以看規則和更多範例，`...` 代表其他程式碼。版本標示的意思請看[符號](../index.md#symbol)。[關鍵字](#keywords)依 A 到 Z 列出所有關鍵字。

<div class="cheat-sheet" markdown>

## Model {#sheet-model}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [宣告 component](components/index.md#component) | `component uart_c { ... }` | <!-- md:support --> |
| [放入 instance](components/index.md#component-instance) | `uart_c u0, u1;`<br>`uart_c uarts[3];` | <!-- md:support --> |
| [在 component 加欄位](components/index.md#component-field) | `int id = 1;` | <!-- md:support --> |
| [宣告常數](components/index.md#component-static-const) | `static const int MAX = 8;` | <!-- md:support --> |
| [讓 action 可以修改欄位](components/index.md#component-mutable) | `mutable int count;` | <!-- md:support --> |
| [設定 instance](exec/index.md#exec-init) | `exec init_down { u0.id = 1; }` | <!-- md:support --> |
| [參照 instance](components/index.md#component-ref) | `ref uart_c main;` | <!-- md:support --> |
| [繼承 component](components/index.md#component-inheritance) | `component uart_c : base_c { ... }` | <!-- md:support --> |
| [宣告 package](packages/index.md#package) | `package my_pkg { ... }` | <!-- md:support --> |
| [使用 package 的成員](packages/index.md#package-qualified) | `my_pkg::MAX` | <!-- md:support --> |
| [匯入一個成員](packages/index.md#import-member) | `import my_pkg::MAX;` | <!-- md:support --> |
| [匯入所有成員](packages/index.md#import-all) | `import my_pkg::*;` | <!-- md:support --> |
| [替 package 取簡短的名字](packages/index.md#package-alias) | `import my_lib::util as ut;` | <!-- md:support --> |
| [只在某些情況下編譯](compile-if/index.md#compile-if) | `compile if (my_pkg::MAX > 4) { ... } else { ... }` | <!-- md:support --> |
| [檢查名字是否存在](compile-if/index.md#compile-has) | `compile has (my_pkg::MAX)` | <!-- md:support --> |

## Action {#sheet-action}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [宣告 action](actions/index.md#atomic-action) | `action send { rand bit [8] data; ... }` | <!-- md:support --> |
| [執行其他 action](actions/index.md#compound-action) | `action top { activity { do send; } }` | <!-- md:support --> |
| [讀取 component 的欄位](actions/index.md#action-comp) | `comp.id` | <!-- md:support --> |
| [繼承 action](actions/index.md#action-inheritance) | `action long_a : send { ... }` | <!-- md:support --> |
| [宣告 base action](actions/index.md#abstract-action) | `abstract action base_a { ... }` | <!-- md:support --> |
| [取代繼承來的 action](actions/index.md#override-action) | `override action send { ... }` | <!-- md:support --> |

## Activity {#sheet-activity}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [執行 action](activities/scheduling.md#traverse) | `do send;` | <!-- md:support --> |
| [用名字執行](activities/scheduling.md#traverse) | action 裡寫 `send s1;`，activity 裡寫 `s1;` | <!-- md:support --> |
| [執行時加上 constraint](constraints/index.md#constraint-with) | `do send with { data > 5; };` | <!-- md:support --> |
| [執行時指定數值](activities/action-attribute-initialization.md#action-attribute-initialization) | `do send {.len = 4};` | <!-- md:support --> |
| [在別的 component 上執行](actions/index.md#action-of-component) | `do uart_c::send;` | <!-- md:support --> |
| [指定 instance](actions/index.md#action-comp) | `do uart_c::send with { comp == this.comp.u0; };` | <!-- md:support --> |
| [依序執行](activities/scheduling.md#sequence) | `sequence { do A; do B; }` or `{ do A; do B; }` | <!-- md:support --> |
| [同時執行](activities/scheduling.md#parallel) | `parallel { do A; do B; }` | <!-- md:support --> |
| [以任意順序執行](activities/scheduling.md#schedule) | `schedule { do A; do B; }` | <!-- md:support --> |
| [不等全部完成就繼續](activities/scheduling.md#join) | `parallel join_first(1) { do A; do B; }`<br>還有 `join_none`、`join_branch(L1)`、`join_select(1)` | <!-- md:support --> |
| [中間不讓其他 action 插入](activities/scheduling.md#atomic) | `atomic { do A; do B; }` | <!-- md:support --> |
| [重複執行](activities/control-flow.md#activity-repeat) | `repeat (3) { do A; }`<br>`repeat (i : 3) { ... }` | <!-- md:support --> |
| [條件成立時重複](activities/control-flow.md#activity-repeat-while) | `repeat { s1; } while (s1.data != 0);` | <!-- md:support --> |
| [逐一處理 collection](activities/control-flow.md#activity-foreach) | `foreach (arr[i]) { ... }`<br>`foreach (e : arr) { ... }`<br>`foreach (e : arr[i]) { ... }` | <!-- md:support --> |
| [依條件選擇](activities/control-flow.md#activity-if-else) | `if (x > 5) { do A; } else { do B; }` | <!-- md:support --> |
| [從多個分支中選擇](activities/control-flow.md#activity-match) | `match (x) { [0..1]: do A; default: do B; }` | <!-- md:support --> |
| [隨機執行其中一個](activities/control-flow.md#activity-select) | `select { do A; do B; }`<br>`select { [1]: do A; [3]: do B; }` | <!-- md:support --> |
| [複製敘述](activities/control-flow.md#activity-replicate) | `schedule { replicate (i : 3) do A; }` | <!-- md:support --> |

## 資料和資源 {#sheet-objects}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [把資料交給後面的 action](flow-objects/index.md#buffer) | `buffer data_b { rand bit [8] size; }` | <!-- md:support --> |
| [在同時執行的 action 之間傳資料](flow-objects/index.md#stream) | `stream data_t { rand bit [8] size; }` | <!-- md:support --> |
| [保存狀態](flow-objects/index.md#state) | `state power_s { rand bool on; }` | <!-- md:support --> |
| [寫入和讀取 object](flow-objects/index.md#buffer) | `output data_b dst;`<br>`input data_b src;` | <!-- md:support --> |
| [連接寫入端和讀取端](flow-objects/index.md#flow-bind) | activity 裡寫 `bind w1.dst r1.src;` | <!-- md:support --> |
| [說明誰可以交換 object](flow-objects/index.md#flow-pool) | `pool data_b data_p;`<br>`bind data_p *;` | <!-- md:support --> |
| [獨占 resource](resource-objects/index.md#resource-lock) | `resource chan_r { ... }`<br>`pool [2] chan_r chan_p;`<br>`lock chan_r chan;` | <!-- md:support --> |
| [共用 resource](resource-objects/index.md#resource-share) | `share chan_r chan;` | <!-- md:support --> |

## Constraint {#sheet-constraint}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [限制數值](constraints/index.md#constraint) | `constraint a > 5;`<br>`constraint a in [1..3, 8];`<br>`constraint { a > 5; b < a; }` | <!-- md:support --> |
| [替 constraint 取名字](constraints/index.md#constraint) | `constraint a_c { a > 5; }` | <!-- md:support --> |
| [依條件選擇](constraints/index.md#constraint-if-else) | `constraint if (a > 5) { b == 1; } else { b == 0; }` | <!-- md:support --> |
| [蘊含（成立時才要求）](constraints/index.md#constraint-implication) | `constraint a > 5 -> b == 1;` | <!-- md:support --> |
| [限制每個 element](constraints/index.md#constraint-foreach) | `constraint foreach (e : arr) { e < 9; }` | <!-- md:support --> |
| [讓數值都不同](constraints/index.md#constraint-unique) | `constraint unique {a, b};` | <!-- md:support --> |
| [讓所有 element 都不同](constraints/index.md#constraint-unique-array) | `constraint unique arr;` | <!-- md:support --> |
| [給預設值，別處可以改](constraints/index.md#constraint-default) | `constraint default a == 1;` | <!-- md:support --> |
| [給優先度較低的值](constraints/index.md#constraint-soft) | `constraint soft a == 1;` | <!-- md:support --> |
| [設定權重](constraints/index.md#constraint-dist) | `constraint dist a in [0 := 1, 1 := 3];` | <!-- md:support --> |
| [限制某個型別的所有 action](constraints/index.md#constraint-forall) | `constraint forall (it : send) { it.data < 9; }` | <!-- md:support --> |

## Exec block 和函式 {#sheet-exec}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [產生程式碼](exec/index.md#exec-body) | `exec body SV = """send({{data}});""";` | <!-- md:support --> |
| [在 solver 之前或之後執行程式](exec/index.md#exec-solve) | `exec pre_solve { max = 5; }`<br>`exec post_solve { sum = a + b; }` | <!-- md:support --> |
| [在檔案開頭產生程式碼](exec/index.md#exec-header) | `exec header C = """#include "uart.h" """;` | <!-- md:support --> |
| [寫到另一個檔案](exec/index.md#exec-file) | `exec file "log.txt" = """data: {{data}}""";` | <!-- md:support --> |
| [宣告函式](functions/index.md#function) | `function int twice(int x) { return x * 2; }` | <!-- md:support --> |
| [呼叫 component 的函式](functions/index.md#instance-function) | `comp.twice(3)` | <!-- md:support --> |
| [呼叫 package 的函式](functions/index.md#package-function) | `my_pkg::twice(3)` | <!-- md:support --> |
| [給參數預設值](functions/index.md#default-parameter) | `function int add(int x, int y = 1) { ... }` | <!-- md:support --> |
| [使用 C 函式](functions/index.md#import-function) | `import target C function int read_reg(int addr);` | <!-- md:support --> |

### 敘述 {#sheet-statement}

用在函式或 `exec` block 裡：

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [重複執行](procedural/index.md#repeat) | `repeat (3) { ... }`<br>`repeat (i : 3) { ... }` | <!-- md:support --> |
| [條件成立時重複](procedural/index.md#while) | `while (x < 9) { ... }`<br>`repeat { ... } while (x < 9);` | <!-- md:support --> |
| [逐一處理 collection](procedural/index.md#foreach) | `foreach (e : arr) { ... }` | <!-- md:support --> |
| [依條件選擇](procedural/index.md#if_else) | `if (x > 5) { ... } else { ... }` | <!-- md:support --> |
| [從多個分支中選擇](procedural/index.md#match) | `match (x) { [0..1]: y = 1; default: y = 2; }` | <!-- md:support --> |
| [離開迴圈](procedural/index.md#break) | `break;` | <!-- md:support --> |
| [直接進入下一輪](procedural/index.md#continue) | `continue;` | <!-- md:support --> |
| [隨機化變數](procedural/index.md#randomize) | `randomize x with { x > 5; };` | <!-- md:support --> |

## 資料型別 {#sheet-type}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [宣告無號整數](data-types/integer-types.md#datatypes_integertypes_bit) | `bit [8] a;` | <!-- md:pssgen 1.0.0 --> |
| [宣告有號整數](data-types/integer-types.md#datatypes_integertypes_integer) | `int b;`<br>`int [8] c;` | <!-- md:pssgen 1.0.0 --> |
| [只允許某些值](data-types/integer-types.md#declared-with-specified-value-domain) | `rand int in [0..9] d;` | <!-- md:support --> |
| [宣告布林值](data-types/bool.md#bool) | `bool ok = true;` | <!-- md:support --> |
| [宣告字串](data-types/string-type.md#string-type) | `string name = "uart";` | <!-- md:support --> |
| [宣告浮點數](data-types/floating-point-types.md#float-type) | `float64 f = 1.5;` | <!-- md:support --> |
| [宣告 enum](data-types/enum.md#enum) | `enum mode_e { OFF, ON = 5 };` | <!-- md:support --> |
| [宣告 struct](data-types/struct.md#struct) | `struct cfg_s { int size; }` | <!-- md:support --> |
| [寫出 struct 的值](data-types/struct.md#struct-literal) | `cfg_s cfg = {.size = 3};` | <!-- md:support --> |
| [宣告 array](data-types/collections/arrays.md#declarations) | `array<int, 3> arr = {1, 2, 3};`<br>`int arr[3];` | <!-- md:support --> |
| [宣告 list](data-types/collections/lists.md#list) | `list<int> vals = {1, 2};` | <!-- md:support --> |
| [宣告 map](data-types/collections/maps.md#map) | `map<string, int> ids = {"a": 1};` | <!-- md:support --> |
| [宣告 set](data-types/collections/sets.md#set) | `set<int> used = {1, 2};` | <!-- md:support --> |
| [在 list 加入 element](data-types/collections/lists.md#push_back) | `vals.push_back(3);` | <!-- md:support --> |
| [檢查 map 有沒有某個 key](data-types/collections/maps.md#has-key) | `"a" in ids.keys()` | <!-- md:support --> |
| [替型別取名字](data-types/typedef.md#typedef) | `typedef bit [32] addr_t;` | <!-- md:support --> |
| [轉換數值](data-types/conversion.md#conversion-integer) | `(bit [16]) a` | <!-- md:support --> |

`size()`、`push_back()` 等 method 請看 [Collection](data-types/collections/index.md#methods)。

## 數值和運算子 {#sheet-value}

| 想要 | 寫法 | 支援 |
| :--- | :--- | :--- |
| [寫十進位數字](literals/integer.md#decimal) | `100`, `8'd100` | <!-- md:support --> |
| [寫十六進位數字](literals/integer.md#hexadecimal) | `0xFF`, `8'hFF` | <!-- md:support --> |
| [寫二進位數字](literals/integer.md#binary) | `4'b1010` | <!-- md:support --> |
| [寫字串](literals/string.md#quoted) | `"text"` | <!-- md:support --> |
| [寫多行字串](literals/string.md#triple-quoted) | `"""text"""` | <!-- md:support --> |
| [把數值放進產生的程式碼](literals/string.md#mustache) | `{{data}}` | <!-- md:support --> |
| [選取一個 bit](operators/primary-expressions.md#primary_expressions_bit-selects) | `a[0]` | <!-- md:support --> |
| [選取多個 bit](operators/primary-expressions.md#primary_expressions_part-selects) | `a[7:4]` | <!-- md:support --> |

所有運算子請看[運算子](operators/index.md#expression-operators-and-data-types)和[優先順序](operators/index.md#operator-precedence-and-associativity)。

## 關鍵字 {#keywords}

這些名字是保留字 (LRM 3.1 §4.4)。只寫章節編號的關鍵字，這份 Cookbook 還沒有介紹。

| | 關鍵字 |
| :--- | :--- |
| **A** | [`abstract`](actions/index.md#abstract-action) · [`action`](actions/index.md#atomic-action) · [`activity`](actions/index.md#compound-action) · `annotation` (§7.13) · [`array`](data-types/collections/arrays.md#array) · [`as`](packages/index.md#package-alias) · [`assert`](compile-if/index.md#compile-assert) · [`atomic`](activities/scheduling.md#atomic) |
| **B** | `bind` ([object](flow-objects/index.md#flow-bind), [pool](flow-objects/index.md#flow-pool)) · `bins` (§15.3) · [`bit`](data-types/integer-types.md#datatypes_integertypes_bit) · [`body`](exec/index.md#exec-body) · [`bool`](data-types/bool.md#bool) · [`break`](procedural/index.md#break) · [`buffer`](flow-objects/index.md#buffer) |
| **C** | `chandle` (§7.7) · `class` (§20.4) · [`compile`](compile-if/index.md#compile-if) · [`component`](components/index.md#component) · `concat` (§16.3) · `const` ([欄位](components/index.md#component-static-const), [參數](functions/index.md#const-parameter)) · [`constraint`](constraints/index.md#constraint) · [`continue`](procedural/index.md#continue) · `cover` (§16.1) · `covergroup` (§15.1) · `coverpoint` (§15.3) · `cross` (§15.4) |
| **D** | [`declaration`](exec/index.md#exec-header) · `default` ([constraint](constraints/index.md#constraint-default), [match](activities/control-flow.md#activity-match)) · [`disable`](constraints/index.md#constraint-default) · [`dist`](constraints/index.md#constraint-dist) · [`do`](activities/scheduling.md#traverse) · `dynamic`（已淘汰，§13.1） |
| **E** | `else` ([activity](activities/control-flow.md#activity-if-else), [constraint](constraints/index.md#constraint-if-else), [exec](procedural/index.md#if_else)) · [`enum`](data-types/enum.md#enum) · `eventually` (§16.3) · [`exec`](exec/index.md#exec) · `export` ([函式](functions/index.md#export-function)) · `extend` ([enum](data-types/enum.md#enum-extend), [struct](data-types/struct.md#struct-extend)) |
| **F** | [`false`](data-types/bool.md#bool) · [`file`](exec/index.md#exec-file) · [`float32`](data-types/floating-point-types.md#float-type) · [`float64`](data-types/floating-point-types.md#float-type) · [`forall`](constraints/index.md#constraint-forall) · `foreach` ([activity](activities/control-flow.md#activity-foreach), [constraint](constraints/index.md#constraint-foreach), [exec](procedural/index.md#foreach)) · [`function`](functions/index.md#function) |
| **H** | [`has`](compile-if/index.md#compile-has) · [`header`](exec/index.md#exec-header) |
| **I** | `if` ([activity](activities/control-flow.md#activity-if-else), [constraint](constraints/index.md#constraint-if-else), [exec](procedural/index.md#if_else), [compile](compile-if/index.md#compile-if)) · `iff` (§15.3) · `ignore_bins` (§15.3) · `illegal_bins` (§15.3) · `import` ([package](packages/index.md#import-all), [函式](functions/index.md#import-function)) · `in` ([constraint](constraints/index.md#constraint), [型別](data-types/integer-types.md#declared-with-specified-value-domain)) · [`init_down`](exec/index.md#exec-init) · [`init_up`](exec/index.md#exec-init) · [`inout`](functions/index.md#import-function) · [`input`](flow-objects/index.md#buffer) · [`instance`](components/index.md#component-instance-ref) · [`int`](data-types/integer-types.md#datatypes_integertypes_integer) |
| **J** | [`join_branch`](activities/scheduling.md#join) · [`join_first`](activities/scheduling.md#join) · [`join_none`](activities/scheduling.md#join) · [`join_select`](activities/scheduling.md#join) |
| **L** | [`list`](data-types/collections/lists.md#list) · [`lock`](resource-objects/index.md#resource-lock) |
| **M** | [`map`](data-types/collections/maps.md#map) · `match` ([activity](activities/control-flow.md#activity-match), [exec](procedural/index.md#match)) · `monitor` (§16.1) · [`mutable`](components/index.md#component-mutable) |
| **N** | [`null`](data-types/conversion.md#conversion-ref) · [`numeric`](constraints/index.md#generic-constraint) |
| **O** | `output` ([object](flow-objects/index.md#buffer), [參數](functions/index.md#import-function)) · `overlap` (§16.3) · `override` ([action](actions/index.md#override-action), 型別, §17.5) |
| **P** | [`package`](packages/index.md#package) · [`parallel`](activities/scheduling.md#parallel) · [`pool`](flow-objects/index.md#flow-pool) · [`post_solve`](exec/index.md#exec-solve) · [`pre_body`](exec/index.md#exec-pre-body) · [`pre_solve`](exec/index.md#exec-solve) · `private` (§17.4) · `protected` (§17.4) · `public` (§17.4) · `pure` ([component](components/index.md#pure-component), [函式](functions/index.md#pure-function)) |
| **R** | [`rand`](actions/index.md#atomic-action) · [`randomize`](procedural/index.md#randomize) · [`ref`](components/index.md#component-ref) · `repeat` ([activity](activities/control-flow.md#activity-repeat), [exec](procedural/index.md#repeat)) · [`replicate`](activities/control-flow.md#activity-replicate) · [`resource`](resource-objects/index.md#resource-object) · [`return`](procedural/index.md#return) · [`run_end`](exec/index.md#exec-run) · [`run_start`](exec/index.md#exec-run) |
| **S** | [`schedule`](activities/scheduling.md#schedule) · [`select`](activities/control-flow.md#activity-select) · [`sequence`](activities/scheduling.md#sequence) · [`set`](data-types/collections/sets.md#set) · [`share`](resource-objects/index.md#resource-share) · [`soft`](constraints/index.md#constraint-soft) · [`solve`](functions/index.md#solve-target) · [`state`](flow-objects/index.md#state) · `static` ([欄位](components/index.md#component-static-const), [函式](functions/index.md#static-function)) · [`stream`](flow-objects/index.md#stream) · [`string`](data-types/string-type.md#string-type) · [`struct`](data-types/struct.md#struct) · `super` (§11.6, §17.1) · `symbol` (§11.7) |
| **T** | [`target`](functions/index.md#solve-target) · [`this`](constraints/index.md#constraint-with) · [`true`](data-types/bool.md#bool) · `type` (§10.3) · [`typedef`](data-types/typedef.md#typedef) |
| **U** | [`unique`](constraints/index.md#constraint-unique) |
| **V** | [`void`](functions/index.md#function) |
| **W** | `while` ([activity](activities/control-flow.md#activity-repeat-while), [exec](procedural/index.md#while)) · [`with`](constraints/index.md#constraint-with) |
| **Y** | [`yield`](procedural/index.md#yield) |

</div>

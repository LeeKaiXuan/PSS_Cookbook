---
title: Cheat Sheet
description: The syntax and the keywords of PSS on one page
---

# Cheat Sheet

Each link leads to the rules and more examples, and `...` stands for more code. For the badges, see
[Symbols](../index.md#symbol). [Keywords](#keywords) lists every keyword from A to Z.

<div class="cheat-sheet" markdown>

## Model {#sheet-model}

| To | Write | Support |
| :--- | :--- | :--- |
| [Declare a component](components/index.md#component) | `component uart_c { ... }` | <!-- md:support --> |
| [Place instances](components/index.md#component-instance) | `uart_c u0, u1;`<br>`uart_c uarts[3];` | <!-- md:support --> |
| [Give a component a field](components/index.md#component-field) | `int id = 1;` | <!-- md:support --> |
| [Declare a constant](components/index.md#component-static-const) | `static const int MAX = 8;` | <!-- md:support --> |
| [Let actions change a field](components/index.md#component-mutable) | `mutable int count;` | <!-- md:support --> |
| [Set up the instances](exec/index.md#exec-init) | `exec init_down { u0.id = 1; }` | <!-- md:support --> |
| [Refer to an instance](components/index.md#component-ref) | `ref uart_c main;` | <!-- md:support --> |
| [Inherit from a component](components/index.md#component-inheritance) | `component uart_c : base_c { ... }` | <!-- md:support --> |
| [Declare a package](packages/index.md#package) | `package my_pkg { ... }` | <!-- md:support --> |
| [Use a member of a package](packages/index.md#package-qualified) | `my_pkg::MAX` | <!-- md:support --> |
| [Import one member](packages/index.md#import-member) | `import my_pkg::MAX;` | <!-- md:support --> |
| [Import all the members](packages/index.md#import-all) | `import my_pkg::*;` | <!-- md:support --> |
| [Give a package a short name](packages/index.md#package-alias) | `import my_lib::util as ut;` | <!-- md:support --> |
| [Compile only in some cases](compile-if/index.md#compile-if) | `compile if (my_pkg::MAX > 4) { ... } else { ... }` | <!-- md:support --> |
| [Check if a name exists](compile-if/index.md#compile-has) | `compile has (my_pkg::MAX)` | <!-- md:support --> |

## Actions {#sheet-action}

| To | Write | Support |
| :--- | :--- | :--- |
| [Declare an action](actions/index.md#atomic-action) | `action send { rand bit [8] data; ... }` | <!-- md:support --> |
| [Run other actions](actions/index.md#compound-action) | `action top { activity { do send; } }` | <!-- md:support --> |
| [Read a field of the component](actions/index.md#action-comp) | `comp.id` | <!-- md:support --> |
| [Inherit from an action](actions/index.md#action-inheritance) | `action long_a : send { ... }` | <!-- md:support --> |
| [Declare a base action](actions/index.md#abstract-action) | `abstract action base_a { ... }` | <!-- md:support --> |
| [Replace an inherited action](actions/index.md#override-action) | `override action send { ... }` | <!-- md:support --> |

## Activities {#sheet-activity}

| To | Write | Support |
| :--- | :--- | :--- |
| [Run an action](activities/scheduling.md#traverse) | `do send;` | <!-- md:support --> |
| [Run it by name](activities/scheduling.md#traverse) | `send s1;` in the action, `s1;` in the activity | <!-- md:support --> |
| [Run it with a constraint](constraints/index.md#constraint-with) | `do send with { data > 5; };` | <!-- md:support --> |
| [Run it with a value](activities/action-attribute-initialization.md#action-attribute-initialization) | `do send {.len = 4};` | <!-- md:support --> |
| [Run it on another component](actions/index.md#action-of-component) | `do uart_c::send;` | <!-- md:support --> |
| [Choose the instance](actions/index.md#action-comp) | `do uart_c::send with { comp == this.comp.u0; };` | <!-- md:support --> |
| [Run one after the other](activities/scheduling.md#sequence) | `sequence { do A; do B; }` or `{ do A; do B; }` | <!-- md:support --> |
| [Run at the same time](activities/scheduling.md#parallel) | `parallel { do A; do B; }` | <!-- md:support --> |
| [Run in any order](activities/scheduling.md#schedule) | `schedule { do A; do B; }` | <!-- md:support --> |
| [Continue before all are complete](activities/scheduling.md#join) | `parallel join_first(1) { do A; do B; }`<br>also `join_none`, `join_branch(L1)`, `join_select(1)` | <!-- md:support --> |
| [Let nothing run in between](activities/scheduling.md#atomic) | `atomic { do A; do B; }` | <!-- md:support --> |
| [Repeat](activities/control-flow.md#activity-repeat) | `repeat (3) { do A; }`<br>`repeat (i : 3) { ... }` | <!-- md:support --> |
| [Repeat while true](activities/control-flow.md#activity-repeat-while) | `repeat { s1; } while (s1.data != 0);` | <!-- md:support --> |
| [Go through a collection](activities/control-flow.md#activity-foreach) | `foreach (arr[i]) { ... }`<br>`foreach (e : arr) { ... }`<br>`foreach (e : arr[i]) { ... }` | <!-- md:support --> |
| [Decide](activities/control-flow.md#activity-if-else) | `if (x > 5) { do A; } else { do B; }` | <!-- md:support --> |
| [Decide between many](activities/control-flow.md#activity-match) | `match (x) { [0..1]: do A; default: do B; }` | <!-- md:support --> |
| [Run one, at random](activities/control-flow.md#activity-select) | `select { do A; do B; }`<br>`select { [1]: do A; [3]: do B; }` | <!-- md:support --> |
| [Copy a statement](activities/control-flow.md#activity-replicate) | `schedule { replicate (i : 3) do A; }` | <!-- md:support --> |

## Data and resources {#sheet-objects}

| To | Write | Support |
| :--- | :--- | :--- |
| [Pass data to a later action](flow-objects/index.md#buffer) | `buffer data_b { rand bit [8] size; }` | <!-- md:support --> |
| [Pass data between parallel actions](flow-objects/index.md#stream) | `stream data_t { rand bit [8] size; }` | <!-- md:support --> |
| [Keep a state](flow-objects/index.md#state) | `state power_s { rand bool on; }` | <!-- md:support --> |
| [Write and read an object](flow-objects/index.md#buffer) | `output data_b dst;`<br>`input data_b src;` | <!-- md:support --> |
| [Connect a writer to a reader](flow-objects/index.md#flow-bind) | `bind w1.dst r1.src;` in the activity | <!-- md:support --> |
| [Say who can exchange objects](flow-objects/index.md#flow-pool) | `pool data_b data_p;`<br>`bind data_p *;` | <!-- md:support --> |
| [Reserve a resource](resource-objects/index.md#resource-lock) | `resource chan_r { ... }`<br>`pool [2] chan_r chan_p;`<br>`lock chan_r chan;` | <!-- md:support --> |
| [Share a resource](resource-objects/index.md#resource-share) | `share chan_r chan;` | <!-- md:support --> |

## Constraints {#sheet-constraint}

| To | Write | Support |
| :--- | :--- | :--- |
| [Limit a value](constraints/index.md#constraint) | `constraint a > 5;`<br>`constraint a in [1..3, 8];`<br>`constraint { a > 5; b < a; }` | <!-- md:support --> |
| [Name a constraint](constraints/index.md#constraint) | `constraint a_c { a > 5; }` | <!-- md:support --> |
| [Decide](constraints/index.md#constraint-if-else) | `constraint if (a > 5) { b == 1; } else { b == 0; }` | <!-- md:support --> |
| [Imply](constraints/index.md#constraint-implication) | `constraint a > 5 -> b == 1;` | <!-- md:support --> |
| [Constrain every element](constraints/index.md#constraint-foreach) | `constraint foreach (e : arr) { e < 9; }` | <!-- md:support --> |
| [Make values differ](constraints/index.md#constraint-unique) | `constraint unique {a, b};` | <!-- md:support --> |
| [Make all elements differ](constraints/index.md#constraint-unique-array) | `constraint unique arr;` | <!-- md:support --> |
| [Give a value that others can change](constraints/index.md#constraint-default) | `constraint default a == 1;` | <!-- md:support --> |
| [Give a value that gives way](constraints/index.md#constraint-soft) | `constraint soft a == 1;` | <!-- md:support --> |
| [Give weights](constraints/index.md#constraint-dist) | `constraint dist a in [0 := 1, 1 := 3];` | <!-- md:support --> |
| [Constrain all the actions of a type](constraints/index.md#constraint-forall) | `constraint forall (it : send) { it.data < 9; }` | <!-- md:support --> |

## Exec blocks and functions {#sheet-exec}

| To | Write | Support |
| :--- | :--- | :--- |
| [Generate code](exec/index.md#exec-body) | `exec body SV = """send({{data}});""";` | <!-- md:support --> |
| [Run code before or after the solver](exec/index.md#exec-solve) | `exec pre_solve { max = 5; }`<br>`exec post_solve { sum = a + b; }` | <!-- md:support --> |
| [Generate code at the top of the file](exec/index.md#exec-header) | `exec header C = """#include "uart.h" """;` | <!-- md:support --> |
| [Write another file](exec/index.md#exec-file) | `exec file "log.txt" = """data: {{data}}""";` | <!-- md:support --> |
| [Declare a function](functions/index.md#function) | `function int twice(int x) { return x * 2; }` | <!-- md:support --> |
| [Call a function of the component](functions/index.md#instance-function) | `comp.twice(3)` | <!-- md:support --> |
| [Call a function of a package](functions/index.md#package-function) | `my_pkg::twice(3)` | <!-- md:support --> |
| [Give a parameter a default value](functions/index.md#default-parameter) | `function int add(int x, int y = 1) { ... }` | <!-- md:support --> |
| [Use a C function](functions/index.md#import-function) | `import target C function int read_reg(int addr);` | <!-- md:support --> |

### Statements {#sheet-statement}

In a function or an `exec` block:

| To | Write | Support |
| :--- | :--- | :--- |
| [Repeat](procedural/index.md#repeat) | `repeat (3) { ... }`<br>`repeat (i : 3) { ... }` | <!-- md:support --> |
| [Repeat while true](procedural/index.md#while) | `while (x < 9) { ... }`<br>`repeat { ... } while (x < 9);` | <!-- md:support --> |
| [Go through a collection](procedural/index.md#foreach) | `foreach (e : arr) { ... }` | <!-- md:support --> |
| [Decide](procedural/index.md#if_else) | `if (x > 5) { ... } else { ... }` | <!-- md:support --> |
| [Decide between many](procedural/index.md#match) | `match (x) { [0..1]: y = 1; default: y = 2; }` | <!-- md:support --> |
| [Leave a loop](procedural/index.md#break) | `break;` | <!-- md:support --> |
| [Start the next round](procedural/index.md#continue) | `continue;` | <!-- md:support --> |
| [Randomize a variable](procedural/index.md#randomize) | `randomize x with { x > 5; };` | <!-- md:support --> |

## Data types {#sheet-type}

| To | Write | Support |
| :--- | :--- | :--- |
| [Declare an unsigned integer](data-types/integer-types.md#datatypes_integertypes_bit) | `bit [8] a;` | <!-- md:pssgen 1.0.0 --> |
| [Declare a signed integer](data-types/integer-types.md#datatypes_integertypes_integer) | `int b;`<br>`int [8] c;` | <!-- md:pssgen 1.0.0 --> |
| [Allow only some values](data-types/integer-types.md#declared-with-specified-value-domain) | `rand int in [0..9] d;` | <!-- md:support --> |
| [Declare a Boolean](data-types/bool.md#bool) | `bool ok = true;` | <!-- md:support --> |
| [Declare a string](data-types/string-type.md#string-type) | `string name = "uart";` | <!-- md:support --> |
| [Declare a floating-point value](data-types/floating-point-types.md#float-type) | `float64 f = 1.5;` | <!-- md:support --> |
| [Declare an enum](data-types/enum.md#enum) | `enum mode_e { OFF, ON = 5 };` | <!-- md:support --> |
| [Declare a struct](data-types/struct.md#struct) | `struct cfg_s { int size; }` | <!-- md:support --> |
| [Write a struct value](data-types/struct.md#struct-literal) | `cfg_s cfg = {.size = 3};` | <!-- md:support --> |
| [Declare an array](data-types/collections/arrays.md#declarations) | `array<int, 3> arr = {1, 2, 3};`<br>`int arr[3];` | <!-- md:support --> |
| [Declare a list](data-types/collections/lists.md#list) | `list<int> vals = {1, 2};` | <!-- md:support --> |
| [Declare a map](data-types/collections/maps.md#map) | `map<string, int> ids = {"a": 1};` | <!-- md:support --> |
| [Declare a set](data-types/collections/sets.md#set) | `set<int> used = {1, 2};` | <!-- md:support --> |
| [Add an element to a list](data-types/collections/lists.md#push_back) | `vals.push_back(3);` | <!-- md:support --> |
| [Check whether a map has a key](data-types/collections/maps.md#has-key) | `"a" in ids.keys()` | <!-- md:support --> |
| [Give a type a name](data-types/typedef.md#typedef) | `typedef bit [32] addr_t;` | <!-- md:support --> |
| [Convert a value](data-types/conversion.md#conversion-integer) | `(bit [16]) a` | <!-- md:support --> |

For the methods, e.g., `size()` and `push_back()`, see [Collections](data-types/collections/index.md#methods).

## Values and operators {#sheet-value}

| To | Write | Support |
| :--- | :--- | :--- |
| [Write a decimal number](literals/integer.md#decimal) | `100`, `8'd100` | <!-- md:support --> |
| [Write a hexadecimal number](literals/integer.md#hexadecimal) | `0xFF`, `8'hFF` | <!-- md:support --> |
| [Write a binary number](literals/integer.md#binary) | `4'b1010` | <!-- md:support --> |
| [Write a string](literals/string.md#quoted) | `"text"` | <!-- md:support --> |
| [Write a string with many lines](literals/string.md#triple-quoted) | `"""text"""` | <!-- md:support --> |
| [Put a value into generated code](literals/string.md#mustache) | `{{data}}` | <!-- md:support --> |
| [Select a bit](operators/primary-expressions.md#primary_expressions_bit-selects) | `a[0]` | <!-- md:support --> |
| [Select several bits](operators/primary-expressions.md#primary_expressions_part-selects) | `a[7:4]` | <!-- md:support --> |

For all the operators, see
[Operators](operators/index.md#expression-operators-and-data-types) and their
[precedence](operators/index.md#operator-precedence-and-associativity).

## Keywords {#keywords}

These names are reserved (LRM 3.1 §4.4). A keyword with only a section number is not covered yet.

| | Keywords |
| :--- | :--- |
| **A** | [`abstract`](actions/index.md#abstract-action) · [`action`](actions/index.md#atomic-action) · [`activity`](actions/index.md#compound-action) · `annotation` (§7.13) · [`array`](data-types/collections/arrays.md#array) · [`as`](packages/index.md#package-alias) · [`assert`](compile-if/index.md#compile-assert) · [`atomic`](activities/scheduling.md#atomic) |
| **B** | `bind` ([objects](flow-objects/index.md#flow-bind), [pool](flow-objects/index.md#flow-pool)) · `bins` (§15.3) · [`bit`](data-types/integer-types.md#datatypes_integertypes_bit) · [`body`](exec/index.md#exec-body) · [`bool`](data-types/bool.md#bool) · [`break`](procedural/index.md#break) · [`buffer`](flow-objects/index.md#buffer) |
| **C** | `chandle` (§7.7) · `class` (§20.4) · [`compile`](compile-if/index.md#compile-if) · [`component`](components/index.md#component) · `concat` (§16.3) · `const` ([field](components/index.md#component-static-const), [parameter](functions/index.md#const-parameter)) · [`constraint`](constraints/index.md#constraint) · [`continue`](procedural/index.md#continue) · `cover` (§16.1) · `covergroup` (§15.1) · `coverpoint` (§15.3) · `cross` (§15.4) |
| **D** | [`declaration`](exec/index.md#exec-header) · `default` ([constraint](constraints/index.md#constraint-default), [match](activities/control-flow.md#activity-match)) · [`disable`](constraints/index.md#constraint-default) · [`dist`](constraints/index.md#constraint-dist) · [`do`](activities/scheduling.md#traverse) · `dynamic` (deprecated, §13.1) |
| **E** | `else` ([activity](activities/control-flow.md#activity-if-else), [constraint](constraints/index.md#constraint-if-else), [exec](procedural/index.md#if_else)) · [`enum`](data-types/enum.md#enum) · `eventually` (§16.3) · [`exec`](exec/index.md#exec) · `export` ([function](functions/index.md#export-function)) · `extend` ([enum](data-types/enum.md#enum-extend), [struct](data-types/struct.md#struct-extend)) |
| **F** | [`false`](data-types/bool.md#bool) · [`file`](exec/index.md#exec-file) · [`float32`](data-types/floating-point-types.md#float-type) · [`float64`](data-types/floating-point-types.md#float-type) · [`forall`](constraints/index.md#constraint-forall) · `foreach` ([activity](activities/control-flow.md#activity-foreach), [constraint](constraints/index.md#constraint-foreach), [exec](procedural/index.md#foreach)) · [`function`](functions/index.md#function) |
| **H** | [`has`](compile-if/index.md#compile-has) · [`header`](exec/index.md#exec-header) |
| **I** | `if` ([activity](activities/control-flow.md#activity-if-else), [constraint](constraints/index.md#constraint-if-else), [exec](procedural/index.md#if_else), [compile](compile-if/index.md#compile-if)) · `iff` (§15.3) · `ignore_bins` (§15.3) · `illegal_bins` (§15.3) · `import` ([package](packages/index.md#import-all), [function](functions/index.md#import-function)) · `in` ([constraint](constraints/index.md#constraint), [type](data-types/integer-types.md#declared-with-specified-value-domain)) · [`init_down`](exec/index.md#exec-init) · [`init_up`](exec/index.md#exec-init) · [`inout`](functions/index.md#import-function) · [`input`](flow-objects/index.md#buffer) · [`instance`](components/index.md#component-instance-ref) · [`int`](data-types/integer-types.md#datatypes_integertypes_integer) |
| **J** | [`join_branch`](activities/scheduling.md#join) · [`join_first`](activities/scheduling.md#join) · [`join_none`](activities/scheduling.md#join) · [`join_select`](activities/scheduling.md#join) |
| **L** | [`list`](data-types/collections/lists.md#list) · [`lock`](resource-objects/index.md#resource-lock) |
| **M** | [`map`](data-types/collections/maps.md#map) · `match` ([activity](activities/control-flow.md#activity-match), [exec](procedural/index.md#match)) · `monitor` (§16.1) · [`mutable`](components/index.md#component-mutable) |
| **N** | [`null`](data-types/conversion.md#conversion-ref) · [`numeric`](constraints/index.md#generic-constraint) |
| **O** | `output` ([object](flow-objects/index.md#buffer), [parameter](functions/index.md#import-function)) · `overlap` (§16.3) · `override` ([action](actions/index.md#override-action), type, §17.5) |
| **P** | [`package`](packages/index.md#package) · [`parallel`](activities/scheduling.md#parallel) · [`pool`](flow-objects/index.md#flow-pool) · [`post_solve`](exec/index.md#exec-solve) · [`pre_body`](exec/index.md#exec-pre-body) · [`pre_solve`](exec/index.md#exec-solve) · `private` (§17.4) · `protected` (§17.4) · `public` (§17.4) · `pure` ([component](components/index.md#pure-component), [function](functions/index.md#pure-function)) |
| **R** | [`rand`](actions/index.md#atomic-action) · [`randomize`](procedural/index.md#randomize) · [`ref`](components/index.md#component-ref) · `repeat` ([activity](activities/control-flow.md#activity-repeat), [exec](procedural/index.md#repeat)) · [`replicate`](activities/control-flow.md#activity-replicate) · [`resource`](resource-objects/index.md#resource-object) · [`return`](procedural/index.md#return) · [`run_end`](exec/index.md#exec-run) · [`run_start`](exec/index.md#exec-run) |
| **S** | [`schedule`](activities/scheduling.md#schedule) · [`select`](activities/control-flow.md#activity-select) · [`sequence`](activities/scheduling.md#sequence) · [`set`](data-types/collections/sets.md#set) · [`share`](resource-objects/index.md#resource-share) · [`soft`](constraints/index.md#constraint-soft) · [`solve`](functions/index.md#solve-target) · [`state`](flow-objects/index.md#state) · `static` ([field](components/index.md#component-static-const), [function](functions/index.md#static-function)) · [`stream`](flow-objects/index.md#stream) · [`string`](data-types/string-type.md#string-type) · [`struct`](data-types/struct.md#struct) · `super` (§11.6, §17.1) · `symbol` (§11.7) |
| **T** | [`target`](functions/index.md#solve-target) · [`this`](constraints/index.md#constraint-with) · [`true`](data-types/bool.md#bool) · `type` (§10.3) · [`typedef`](data-types/typedef.md#typedef) |
| **U** | [`unique`](constraints/index.md#constraint-unique) |
| **V** | [`void`](functions/index.md#function) |
| **W** | `while` ([activity](activities/control-flow.md#activity-repeat-while), [exec](procedural/index.md#while)) · [`with`](constraints/index.md#constraint-with) |
| **Y** | [`yield`](procedural/index.md#yield) |

</div>

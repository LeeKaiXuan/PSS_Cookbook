---
title: Procedural Constructs
description: LRM 3.1 §20.7 Procedural constructs
---

# Procedural Constructs

## `return` Statement {#return}
<!-- md:pssgen 2.0.0 -->

Ends the execution of a function or an `exec` block. In a function, it also returns a value to the caller.
Syntax:
> return *expression* ;

- *expression* : The value to be returned to the caller. Omit it in a `void` function and in an `exec` block.

```sv linenums="1"
function int double_it(int val) {
    return val * 2;
}

int intVal = double_it(4);  //  intVal: 0 -> 8
```

## `repeat` Statement {#repeat}
<!-- md:pssgen 1.0.0 -->

Executes *procedural_stmt* repeatedly for the specified number of *iteration*.
Syntax:
> repeat (*index_identifier* : *expression*) *procedural_stmt*

- *index_identifier* : An **optional** index-variable identifier can be specified that ranges from `0` to *iteration* - `1`. It is read-only: the loop body must not change it (stated explicitly since LRM 3.1).
- *expression* : Specifies *iteration* by a non-negative integer (e.g., `int` or `bit`).
- *procedural_stmt* : Iterated by the number of *iteration*. Not executed if *iteration* is `0`.

```sv linenums="1"
int intVal = 0;

repeat (i : 3) {
    intVal = i;     //  intVal: 0 -> 0 -> 1 -> 2
}
```

!!! info "PSSGen"
    Writing to *index_identifier* and a negative *iteration* are errors since v3.1.0. Earlier
    versions accept the write, and run the loop zero times for a negative *iteration*.

## `repeat`-`while` Statement {#repeat_while}
<!-- md:pssgen 2.2.0 -->

Executes *procedural_stmt* repeatedly as long as the *expression* is **true**.
Syntax:
> repeat *procedural_stmt* while (*expression*);

- *procedural_stmt* : Iterated so long as the *expression* is **true**.
- *expression* : Evaluates **true** or **false** every time after *procedural_stmt*.

```sv linenums="1"
int intVal = 1;

repeat {
    intVal += 1;    //  intVal: 1 -> 2
} while (intVal < 1);
```

## `while` Statement {#while}
<!-- md:pssgen 2.2.0 -->

Executes *procedural_stmt* repeatedly as long as the *expression* is **true**.
Syntax:
> while (*expression*) *procedural_stmt*

- *procedural_stmt* : Iterated so long as the *expression* is **true**.
- *expression* : Evaluates **true** or **false** every time before *procedural_stmt*.

```sv linenums="1"
int intVal = 0;

while (intVal < 3) {
    intVal += 1;    //  intVal: 0 -> 1 -> 2 -> 3
}
```

## `foreach` Statement {#foreach}
<!-- md:pssgen 2.2.0 -->

Executes *procedural_stmt* for each *element* of the *expression*.
Syntax:
> foreach (*iterator_identifier* : *expression* [*index_identifier*]) *procedural_stmt*

- *iterator_identifier* : An **optional** iterator-variable identifier with the collection *element* type, and is an alias of the current *element*.
- *index_identifier* : An **optional** index-variable identifier can be specified that ranges from `0` to `size() - 1` when *expression* is `array`-type or `list`-type, or over all *key*s when *expression* is `map`-type.
- *expression* : A collection type (e.g., `array`, `list`, `map`, or `set`).
- *procedural_stmt* : Iterated for the number of `size()` of the *expression*.

!!! Warning
    - For `set`-type, *index_identifier* should **NOT** be specified.
    - At least one of *iterator_identifier* or *index_identifier* should be specified.
    - Both *iterator_identifier* and *index_identifier* should **NOT** be changed inside *procedural_stmt*.
    - The collection should **NOT** be changed inside *procedural_stmt* (LRM 3.1 §20.7.8), e.g., by `push_back()` or `delete()`. The LRM conflicts with itself on writing one *element* through the collection, `intArray[i] = 5;`: §20.7.8 forbids any change of the contents, but Example 291 (§20.2.3) does it.

???+ Note
    - A colon (`:`) must be appended after *iterator_identifier* if it is specified.
    - A pair of square brackets (`[]`) must be used to contain *index_identifier* if it is specified.
    - The order of *key*s is undetermined when *expression* is `map`-type.

```sv linenums="1"
array<bit [4], 3> nibbleArray = {4'd4, 4'd5, 4'd6};
bit [4] nibbleVal = 0;
int intVal = 0;

foreach (i : nibbleArray[j]) {
    nibbleVal = i;  //  nibbleVal: 0 -> 4'd4 -> 4'd5 -> 4'd6
    intVal    = j;  //  intVal   : 0 ->   0  ->   1  ->   2
}
```

!!! tip "Recipe: [Iterate over a literal sequence](../../recipes/iterate-literal-sequence.md)"

!!! info "PSSGen"
    Changing the collection inside *procedural_stmt* is an error since v3.1.0. Writing one
    *element* through the collection, `intArray[i] = 5;`, is accepted.

## `if`-`else` Statement {#if_else}
<!-- md:pssgen 1.0.0 -->

Executes *procedural_stmt_for_true* when *expression* is **true**.
Syntax:
> if (*expression*) *procedural_stmt_for_true* else *procedural_stmt_for_false*

- *expression* : Evaluates **true** or **false**.
- *procedural_stmt_for_true* : Executed when the *expression* is **true**.
- *procedural_stmt_for_false* : An **optional** procedural statement that will be executed when the *expression* is **false**.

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

## `match` Statement {#match}
<!-- md:pssgen 2.2.0 -->

!!! Warning
    There is no `match` form in a `constraint` block (LRM 3.1 §B.14). For a conditional constraint, use
    `if`-`else` or an implication (`->`).

Executes *procedural_stmt* when the corresponding *range* matches the *expression*.
Syntax:
> match (*expression*) {<br>
>   [*range*] : *procedural_stmt*<br>
>   [*range*] : *procedural_stmt*<br>
>   ...<br>
>   default : *procedural_stmt*<br>
> }

- *expression* : The item to be evaluated.
- *range* : An open range list is compared to the *expression*.
- *procedural_stmt* : Executed when *expression* matches any one in the corresponding *range*.
- default : An **optional** procedural statement that will be executed when no *range* was matched.

!!! Warning
    - Only one of *range*s should be matched. Matching more than one is an error (LRM 3.1 §20.7.10).
    - The `default` is executed if no *range* was matched. If no *range* was matched and `default` is not provided, it is an error.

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
    - Matching more than one *range* is not reported, up to and including v3.1.0; the first match
      is executed.
    - For a conditional constraint, only `if`-`else` is supported, not the implication (`->`).

## `break` Statement {#break}
<!-- md:pssgen 2.2.0 -->

Continues execution after the enclosing innermost loop construct.
Syntax:
> break;

!!! Warning
    The `break` statement may only appear within loop statements (`repeat`, `repeat`-`while`, `while`, or `foreach`) (LRM 3.1 §20.7.11), so it cannot be used in a `constraint` or `activity` block.

```sv linenums="1"
int intVal = 1;

while (intVal > 0) {
    intVal += 1;    //  intVal: 1 -> 2 -> 3
    if (intVal > 2) break;
}
```

## `continue` Statement {#continue}
<!-- md:pssgen 2.2.0 -->

Continues with the next loop iteration.
Syntax:
> continue;

!!! Warning
    The `continue` statement may only appear within loop statements (`repeat`, `repeat`-`while`, `while`, or `foreach`) (LRM 3.1 §20.7.11), so it cannot be used in a `constraint` or `activity` block.

```sv linenums="1"
int intVal = 0;

repeat (i : 3) {
    if (i < 2) continue;
    intVal = i;     //  intVal: 0 -> 2
}
```

## `randomize` Statement {#randomize}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

Randomizes the specified data attributes or variables.

Syntax:
> randomize *variable*, .., *variable* ;<br>
> randomize *variable*, .., *variable* with *constraints*

- *variable*: A set of variables of plain-data type to be randomized together.
- *constraints*: **Optional** constraint rules, in braces.

```sv linenums="1"
bit [4] nibbleVal_0 = 0;
bit [4] nibbleVal_1 = 0;

exec post_solve {
    randomize nibbleVal_0, nibbleVal_1 with {nibbleVal_0 < nibbleVal_1;}
}
```

## `yield` Statement {#yield}
<!-- md:lrm 3.0 -->
<!-- md:pssgen-unsupported -->

Suspends the current `exec` block, so that other `exec` code running in parallel on the same executor can execute before the next statement.
Syntax:
> yield;

!!! Warning
    The `yield` statement may only appear in target `exec` blocks and functions (LRM 3.1 §20.7.13). It has no effect if no other `exec` code is being executed in parallel.

```sv linenums="1"
exec body {
    while (!is_done()) {    //  is_done() is an imported function
        yield;
    }
}
```

## `exec` Block {#exec}
<!-- md:pssgen 1.0.0 -->

Contains the statements that run at a given stage of the action, e.g., before the solve (`pre_solve`), after the solve (`post_solve`), or on the target (`body`).
```sv linenums="1"
rand bit [4] nibbleVal;
int intVal;

constraint { nibbleVal == 3; }

exec post_solve {
    intVal = nibbleVal * 2; //  intVal: 0 -> 6
}

exec body {
    int cmd = 0;

    if (intVal > 5) cmd = 10;   //  cmd: 0 -> 10
    send_cmd(cmd);              //  send_cmd() is an imported function
}
```

Instead of statements, a target `exec` block can hold a target template: a string of code in the
target language, which is copied into the generated test. In a triple-quoted string, each
`{{expression}}` is replaced by its value (LRM 3.1 §20.5):
```sv linenums="1"
exec body ASM = """
    li a0, {{intVal}}
""";                            //  generates "li a0, 6"
```

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Does not support procedural statements in the target block `exec body { ... }`. v3.1.0 reports them, and earlier versions ignore them silently. Use a target-template block instead, `exec body ASM = """...""";`.

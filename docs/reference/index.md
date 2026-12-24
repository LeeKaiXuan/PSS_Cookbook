---
title: Reference
description: PSS language constructs, ordered by the LRM 3.1 chapters
---

# Reference

Each reference page covers one LRM section: what the standard defines, a worked
example, and how far PSSGen supports it (see [Symbols](../index.md#symbol)).
For the syntax of everything on one page, see the [Cheat Sheet](cheat-sheet.md).

Section numbers follow LRM 3.1; `§` marks a section, so `LRM 3.1 §7.9.3` is section
7.9.3 of LRM 3.1.

| LRM section | Page |
| :---------- | :--- |
| §4.6.1 Integer constants | [Integer](literals/integer.md) |
| §4.6.2 Floating-point constants | [Floating Point](literals/floating-point.md) |
| §4.7 String literals | [String](literals/string.md) |
| §7 Data types | [Data Types](data-types/index.md) |
| §7.2 Integer types | [Integer Types](data-types/integer-types.md) |
| §7.3 Floating-point types | [Floating-Point Types](data-types/floating-point-types.md) |
| §7.4 Booleans | [Bool](data-types/bool.md) |
| §7.5 Enumeration types | [Enum](data-types/enum.md) |
| §7.6 Strings | [String Type](data-types/string-type.md) |
| §7.8 Structs | [Struct](data-types/struct.md) |
| §7.9 Collections | [Collections](data-types/collections/index.md) |
| §7.9.2 Arrays | [Arrays](data-types/collections/arrays.md) |
| §7.9.3 Lists | [Lists](data-types/collections/lists.md) |
| §7.9.4 Maps | [Maps](data-types/collections/maps.md) |
| §7.9.5 Sets | [Sets](data-types/collections/sets.md) |
| §7.11 User-defined data types | [Typedef](data-types/typedef.md) |
| §7.12 Data type conversion | [Type Conversion](data-types/conversion.md) |
| §8 Operators and expressions | [Operators and Expressions](operators/index.md) |
| §8.5.5 Bitwise operators | [Bitwise Operators](operators/bitwise-operators.md) |
| §8.6 Primary expressions | [Primary Expressions](operators/primary-expressions.md) |
| §9.1 Components | [Components](components/index.md) |
| §9.2 Actions | [Actions](actions/index.md) |
| §9.3 Flow objects | [Flow Objects](flow-objects/index.md) |
| §9.4 Resource objects | [Resource Objects](resource-objects/index.md) |
| §11.3 Action scheduling statements | [Action Scheduling](activities/scheduling.md) |
| §11.3.1.2 Action attribute initialization | [Action Attribute Initialization](activities/action-attribute-initialization.md) |
| §11.3.2 Action handle array traversal | [Action Handle Array Traversal](activities/action-handle-array-traversal.md) |
| §11.4 Activity control flow constructs | [Activity Control Flow](activities/control-flow.md) |
| §13.1 Algebraic constraints | [Constraints](constraints/index.md) |
| §18.1 Packages | [Packages](packages/index.md) |
| §19 Conditional code processing | [Conditional Compilation](compile-if/index.md) |
| §20.1 Exec blocks | [Exec Blocks](exec/index.md) |
| §20.2 Functions | [Functions](functions/index.md) |
| §20.7 Procedural constructs | [Procedural Constructs](procedural/index.md) |

## Also covered {#also-covered}

These sections have no page of their own:

| LRM section | Where |
| :---------- | :---- |
| §7.10 Reference types | [Components](components/index.md#component-ref) |
| §11.5 Activity construction statements | [`replicate`](activities/control-flow.md#activity-replicate) |
| §11.9, §11.10 Binding flow objects in an activity | [Choose the writer](flow-objects/index.md#flow-bind), [Output of a compound action](flow-objects/index.md#flow-compound) |
| §11.11 Hierarchical resource object binding | [Resource of a compound action](resource-objects/index.md#resource-compound) |
| §12 Pools | [Flow Objects](flow-objects/index.md#flow-pool), [Resource Objects](resource-objects/index.md#resource-pool) |
| §13.3 Sequencing constraints on state objects | [`state`](flow-objects/index.md#state) |
| §14 Action inferencing | [Missing action](flow-objects/index.md#flow-inference) |
| §17.1 Type inheritance | [Components](components/index.md#component-inheritance), [Actions](actions/index.md#action-inheritance), [Struct](data-types/struct.md#struct-inheritance) |
| §17.2 Type extension | [Enum](data-types/enum.md#enum-extend), [Struct](data-types/struct.md#struct-extend) |
| §18.3 Name resolution | [Same name](packages/index.md#name-conflict) |
| §20.3 Native PSS functions | [Functions](functions/index.md#function) |
| §20.4 Foreign procedural interface | [Functions in other languages](functions/index.md#foreign-function) |
| §20.5 Target-template exec blocks | [Exec Blocks](exec/index.md#exec-body) |
| §20.6 Target-template functions | [Target template](functions/index.md#template-function) |

## Not covered yet {#not-covered}

For these sections, see the LRM:

| LRM section | What it is for |
| :---------- | :------------- |
| §7.7 Chandles | Pointers from a foreign language |
| §7.13, §21.6 Annotations | Extra information about a model, for tools |
| §8.7 Evaluation rules | The width and the sign of the result of an expression |
| §10 Template types | Types with parameters |
| §11.6 Activities with inheritance and extension | `super` |
| §11.7 Symbols | A name for a part of an activity |
| §11.8 Named sub-activities | Paths to an action inside another action |
| §13.2 Scheduling constraints | The order of actions, as a constraint |
| §13.4 Randomization process | When each value is chosen |
| §15 Data coverage | `covergroup` |
| §16 Behavioral coverage | `cover`, `monitor` |
| §17.2, §17.3 Extension of a component or an action | `extend` |
| §17.4 Access protection | `public`, `protected`, `private` |
| §17.5 Overriding types | `override` |
| §20.8 Blocking calls and concurrent execution | How target code runs in parallel |
| §20.10 Exported actions | Start an action from foreign code |
| §21.1–21.5 Core library: utilities | Print, files, errors, random numbers, math functions |
| §21.7–21.9 Core library: executors and synchronization | Which core runs the code, and how cores wait for each other |
| §21.10–21.13 Core library: memory | Address spaces, allocation, read and write |
| §21.14 Core library: registers | Register model |

For task-oriented examples, see [Recipes](../recipes/index.md). For PSSGen support
of every feature on one page, see the [Support Matrix](../support-matrix.md).

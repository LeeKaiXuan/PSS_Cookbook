---
title: 語法參考
description: PSS 的語法，依 LRM 3.1 的章節排列
source: df99a9c5dc15
---

# 語法參考

每一頁介紹一個 LRM 章節：標準怎麼定義、實際範例，以及 PSSGen 支援到什麼程度（請看[符號](../index.md#symbol)）。想在一頁裡看完所有語法，請看 [Cheat Sheet](cheat-sheet.md)。

章節編號依照 LRM 3.1；`§` 代表章節，所以 `LRM 3.1 §7.9.3` 是 LRM 3.1 的 7.9.3 節。

| LRM 章節 | 頁面 |
| :---------- | :--- |
| §4.6.1 Integer constants | [整數](literals/integer.md) |
| §4.6.2 Floating-point constants | [浮點數](literals/floating-point.md) |
| §4.7 String literals | [字串](literals/string.md) |
| §7 Data types | [資料型別](data-types/index.md) |
| §7.2 Integer types | [整數型別](data-types/integer-types.md) |
| §7.3 Floating-point types | [浮點數型別](data-types/floating-point-types.md) |
| §7.4 Booleans | [Bool](data-types/bool.md) |
| §7.5 Enumeration types | [Enum](data-types/enum.md) |
| §7.6 Strings | [字串型別](data-types/string-type.md) |
| §7.8 Structs | [Struct](data-types/struct.md) |
| §7.9 Collections | [Collection](data-types/collections/index.md) |
| §7.9.2 Arrays | [Array](data-types/collections/arrays.md) |
| §7.9.3 Lists | [List](data-types/collections/lists.md) |
| §7.9.4 Maps | [Map](data-types/collections/maps.md) |
| §7.9.5 Sets | [Set](data-types/collections/sets.md) |
| §7.11 User-defined data types | [Typedef](data-types/typedef.md) |
| §7.12 Data type conversion | [型別轉換](data-types/conversion.md) |
| §8 Operators and expressions | [運算子與運算式](operators/index.md) |
| §8.5.5 Bitwise operators | [位元運算子](operators/bitwise-operators.md) |
| §8.6 Primary expressions | [基本運算式](operators/primary-expressions.md) |
| §9.1 Components | [Component](components/index.md) |
| §9.2 Actions | [Action](actions/index.md) |
| §9.3 Flow objects | [Flow Object](flow-objects/index.md) |
| §9.4 Resource objects | [Resource Object](resource-objects/index.md) |
| §11.3 Action scheduling statements | [Action 排程](activities/scheduling.md) |
| §11.3.1.2 Action attribute initialization | [Action 屬性初始化](activities/action-attribute-initialization.md) |
| §11.3.2 Action handle array traversal | [Action handle 陣列](activities/action-handle-array-traversal.md) |
| §11.4 Activity control flow constructs | [Activity 流程控制](activities/control-flow.md) |
| §13.1 Algebraic constraints | [Constraint](constraints/index.md) |
| §18.1 Packages | [Package](packages/index.md) |
| §19 Conditional code processing | [條件編譯](compile-if/index.md) |
| §20.1 Exec blocks | [Exec Block](exec/index.md) |
| §20.2 Functions | [函式](functions/index.md) |
| §20.7 Procedural constructs | [程序式敘述](procedural/index.md) |

## 寫在其他頁的章節 {#also-covered}

這些章節沒有自己的頁面：

| LRM 章節 | 位置 |
| :---------- | :---- |
| §7.10 Reference types | [Component](components/index.md#component-ref) |
| §11.5 Activity construction statements | [`replicate`](activities/control-flow.md#activity-replicate) |
| §11.9, §11.10 Binding flow objects in an activity | [選擇寫入端](flow-objects/index.md#flow-bind)、[Compound action 的 output](flow-objects/index.md#flow-compound) |
| §11.11 Hierarchical resource object binding | [Compound action 的 resource](resource-objects/index.md#resource-compound) |
| §12 Pools | [Flow Object](flow-objects/index.md#flow-pool)、[Resource Object](resource-objects/index.md#resource-pool) |
| §13.3 Sequencing constraints on state objects | [`state`](flow-objects/index.md#state) |
| §14 Action inferencing | [補上缺少的 action](flow-objects/index.md#flow-inference) |
| §17.1 Type inheritance | [Component](components/index.md#component-inheritance)、[Action](actions/index.md#action-inheritance)、[Struct](data-types/struct.md#struct-inheritance) |
| §17.2 Type extension | [Enum](data-types/enum.md#enum-extend)、[Struct](data-types/struct.md#struct-extend) |
| §18.3 Name resolution | [名字相同](packages/index.md#name-conflict) |
| §20.3 Native PSS functions | [函式](functions/index.md#function) |
| §20.4 Foreign procedural interface | [其他語言的函式](functions/index.md#foreign-function) |
| §20.5 Target-template exec blocks | [Exec Block](exec/index.md#exec-body) |
| §20.6 Target-template functions | [Target template](functions/index.md#template-function) |

## 尚未介紹的章節 {#not-covered}

這些章節請直接看 LRM：

| LRM 章節 | 用途 |
| :---------- | :------------- |
| §7.7 Chandles | 來自其他語言的指標 |
| §7.13, §21.6 Annotations | 給工具看的 model 額外資訊 |
| §8.7 Evaluation rules | 運算式結果的寬度和正負號 |
| §10 Template types | 有參數的型別 |
| §11.6 Activities with inheritance and extension | `super` |
| §11.7 Symbols | 替 activity 的一部分取名字 |
| §11.8 Named sub-activities | 指到另一個 action 裡面的 action 的路徑 |
| §13.2 Scheduling constraints | 用 constraint 表示 action 的順序 |
| §13.4 Randomization process | 每個值在什麼時候選擇 |
| §15 Data coverage | `covergroup` |
| §16 Behavioral coverage | `cover`, `monitor` |
| §17.2, §17.3 Extension of a component or an action | `extend` |
| §17.4 Access protection | `public`, `protected`, `private` |
| §17.5 Overriding types | `override` |
| §20.8 Blocking calls and concurrent execution | target 程式碼如何平行執行 |
| §20.10 Exported actions | 從其他語言的程式碼啟動 action |
| §21.1–21.5 Core library: utilities | 列印、檔案、錯誤、亂數、數學函式 |
| §21.7–21.9 Core library: executors and synchronization | 程式碼在哪個 core 執行，以及 core 之間如何等待 |
| §21.10–21.13 Core library: memory | 位址空間、配置、讀寫 |
| §21.14 Core library: registers | Register model |

依照要做的事情找範例，請看[實用範例](../recipes/index.md)。想在一頁裡看完 PSSGen 對每個功能的支援，請看 [Support Matrix](../support-matrix.md)。

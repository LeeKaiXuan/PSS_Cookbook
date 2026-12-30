---
title: 資料型別
description: LRM 3.1 §7 Data types
source: a8107fb6b1dd
---

# 資料型別

## 純量型別 {#datatypes_scalar}
| 純量型別   | 可以隨機化  |
| :------------ | :-----------: |
| [`bit`](integer-types.md#datatypes_integertypes_bit "bit")<br><!-- md:pssgen 1.0.0 -->          | :white_check_mark: 可以   |
| [`int`](integer-types.md#datatypes_integertypes_integer "integer")<br><!-- md:pssgen 1.0.0 -->  | :white_check_mark: 可以   |
| [`bool`](bool.md#bool "bool")<br><!-- md:pssgen 3.0.0 -->                                        | :white_check_mark: 可以   |
| [`enum`](enum.md#enum "enum")<br><!-- md:pssgen 1.0.0 -->                                        | :white_check_mark: 可以   |
| [`string`](string-type.md#string-type "string")<br><!-- md:pssgen 1.0.0 -->                    | :white_check_mark: 可以   |
| [`float32`](floating-point-types.md#float-type "float32")<br><!-- md:lrm 2.1 --> <!-- md:pssgen-unsupported -->  |                                   |
| [`float64`](floating-point-types.md#float-type "float64")<br><!-- md:lrm 2.1 --> <!-- md:pssgen-unsupported -->  |                                   |
| `chandle`<br><!-- md:pssgen-unsupported -->                                                  |                                   |

## *Aggregate* 型別 {#datatypes_aggregate}
| Aggregate 型別    | 可以隨機化  |
| :---------------- | :------------ |
| [`array`](collections/arrays.md#array)<br><!-- md:pssgen 2.2.0 -->  | :white_check_mark: *element* 的型別可以隨機化時    |
| [`list`](collections/lists.md#list)<br><!-- md:pssgen 2.2.0 -->     | :white_check_mark: *element* 的型別可以隨機化時；size 不是隨機的<br><!-- md:lrm 2.1 --> <!-- md:pssgen 3.1.0 --> |
| [`map`](collections/maps.md#map)<br><!-- md:pssgen 2.2.0 -->        |                                                                       |
| [`set`](collections/sets.md#set)<br><!-- md:pssgen 2.2.0 -->        |                                                                       |
| [`struct`](struct.md#struct)<br><!-- md:pssgen 1.0.0 -->                                   | :white_check_mark: 只有 `rand` 欄位，而且欄位的型別要可以隨機化    |

!!! Note "*Aggregate* 可以巢狀"
    `rand` 欄位也可以巢狀，例如 struct 的陣列。`rand` array 或 list 的 *element* 型別必須可以隨機化，但 `rand` struct 可以包含不能隨機化的欄位，例如 `map` 或 `set` (LRM 3.1 §7.9.1)。

## *Non-aggregate* 型別 {#datatypes_non_aggregate}
- `component`
- `action`
- `monitor`（LRM 3.0 新增）
- [`buffer`](../flow-objects/index.md#buffer)
- [`stream`](../flow-objects/index.md#stream)
- [`state`](../flow-objects/index.md#state)
- [`resource`](../resource-objects/index.md#resource-object)

!!! info "PSSGen"
    以下功能尚未支援：

    - `monitor`
    - `stream` 或 `state` object 的 `input` 和 `output`
    - 用 `lock` 或 `share` 取得 `resource`

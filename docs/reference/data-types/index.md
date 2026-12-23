---
title: Data Types
description: LRM 3.1 §7 Data types
---

# Data Types

## *Scalar* Type {#datatypes_scalar}
| Scalar Type   | Randomizable  |
| :------------ | :-----------: |
| [`bit`](integer-types.md#datatypes_integertypes_bit "bit")<br><!-- md:pssgen 1.0.0 -->          | :white_check_mark: Randomizable   |
| [`int`](integer-types.md#datatypes_integertypes_integer "integer")<br><!-- md:pssgen 1.0.0 -->  | :white_check_mark: Randomizable   |
| [`bool`](bool.md#bool "bool")<br><!-- md:pssgen 3.0.0 -->                                        | :white_check_mark: Randomizable   |
| [`enum`](enum.md#enum "enum")<br><!-- md:pssgen 1.0.0 -->                                        | :white_check_mark: Randomizable   |
| [`string`](string-type.md#string-type "string")<br><!-- md:pssgen 1.0.0 -->                    | :white_check_mark: Randomizable   |
| [`float32`](../literals/floating-point.md#floating-point "float32")<br><!-- md:lrm 2.1 --> <!-- md:pssgen-unsupported -->  |                                   |
| [`float64`](../literals/floating-point.md#floating-point "float64")<br><!-- md:lrm 2.1 --> <!-- md:pssgen-unsupported -->  |                                   |
| `chandle`<br><!-- md:pssgen-unsupported -->                                                  |                                   |

## *Aggregate* {#datatypes_aggregate}
| Aggregate Type    | Randomizable  |
| :---------------- | :------------ |
| [`array`](collections/arrays.md#array)<br><!-- md:pssgen 2.2.0 -->  | :white_check_mark: When the *element* type is randomizable    |
| [`list`](collections/lists.md#list)<br><!-- md:pssgen 2.2.0 -->     | :white_check_mark: When the *element* type is randomizable; the size is not random<br><!-- md:lrm 2.1 --> <!-- md:pssgen 3.1.0 --> |
| [`map`](collections/maps.md#map)<br><!-- md:pssgen 2.2.0 -->        |                                                                       |
| [`set`](collections/sets.md#set)<br><!-- md:pssgen 2.2.0 -->        |                                                                       |
| [`struct`](struct.md#struct)<br><!-- md:pssgen 1.0.0 -->                                   | :white_check_mark: Its `rand` fields, which must be of randomizable types    |

!!! Note "*Aggregate* may be nested."
    A `rand` field may be nested too, e.g., an array of structs. A `rand` array or list needs a randomizable *element* type, but a `rand` struct may contain fields that cannot be randomized, e.g., a `map` or a `set` (LRM 3.1 §7.9.1).

## *Non-aggregate* {#datatypes_non_aggregate}
- `component`
- `action`
- `monitor` (added in LRM 3.0)
- [`buffer`](../flow-objects/index.md#buffer)
- [`stream`](../flow-objects/index.md#stream)
- [`state`](../flow-objects/index.md#state)
- [`resource`](../resource-objects/index.md#resource-object)

!!! info "PSSGen"
    The following are not supported:

    - `monitor`
    - `input` and `output` of a `stream` or `state` object
    - Claiming a `resource` with `lock` or `share`

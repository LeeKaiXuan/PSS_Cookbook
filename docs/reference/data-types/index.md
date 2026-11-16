---
title: Data Types
description: PSSv3.1/7. Data types
---

# Data Types

## *Scalar* Type {#datatypes_scalar}
| Scalar Type   | Randomizable  |
| :------------ | :-----------: |
| [`bit`](integer-types.md#datatypes_integertypes_bit "bit")<br><!-- md:pssgen 1.0.0 -->          | :white_check_mark: Randomizable   |
| [`int`](integer-types.md#datatypes_integertypes_integer "integer")<br><!-- md:pssgen 1.0.0 -->  | :white_check_mark: Randomizable   |
| `bool`<br><!-- md:pssgen-unsupported -->                                                     | :white_check_mark: Randomizable   |
| `enum`<br><!-- md:pssgen 1.0.0 -->                                                             | :white_check_mark: Randomizable   |
| `string`<br><!-- md:pssgen 1.0.0 -->                                                           | :white_check_mark: Randomizable   |
| `float32`<br><!-- md:pssgen-unsupported --> <!-- md:lrm 2.1 -->  |                                   |
| `float64`<br><!-- md:pssgen-unsupported --> <!-- md:lrm 2.1 -->  |                                   |
| `chandle`<br><!-- md:pssgen-unsupported -->                                                  |                                   |

## *Aggregate* {#datatypes_aggregate}
| Aggregate Type    | Randomizable  |
| :---------------- | :------------ |
| [`array`](collections/arrays.md#array)<br><!-- md:pssgen 2.2.0 -->  | :white_check_mark: Only for `bit`, `int`, `bool`, `enum`, `string`    |
| [`list`](collections/lists.md#list)<br><!-- md:pssgen 2.2.0 -->     | :white_check_mark: Only for `bit`, `int`, `bool`, `enum`, `string`<br><!-- md:pssgen-unsupported --> <!-- md:lrm 2.1 --> |
| [`map`](collections/maps.md#map)<br><!-- md:pssgen 2.2.0 -->        |                                                                       |
| [`set`](collections/sets.md#set)<br><!-- md:pssgen 2.2.0 -->        |                                                                       |
| `struct`<br><!-- md:pssgen 1.0.0 -->                                   | :white_check_mark: Only for `bit`, `int`, `bool`, `enum`, `string`    |

!!! Note "*Aggregate* may be nested."

## *Non-aggregate* {#datatypes_non_aggregate}
- `component`
- `action`
- `buffer`
- `stream`
- `state`
- `resource`

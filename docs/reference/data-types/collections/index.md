---
title: Collections
description: LRM 3.1 §7.9 Collections
---

# Collections {#collections}

PSS has four built-in collection types. They differ in ordering, sizing, and whether
they can be randomized.

| Collection | Ordering | Size | Element access | Randomizable |
| :--------- | :------- | :--- | :------------- | :----------- |
| [`array`](arrays.md) | Ordered by *index* | Fixed at declaration | `[index]` | When the *data_type* is randomizable |
| [`list`](lists.md) | Ordered by *index* | Variable | `[index]` | When the *data_type* is randomizable (LRM 2.1 or later); the size is not random |
| [`map`](maps.md) | Unordered, unique *key*s | Variable | `[key]` | No |
| [`set`](sets.md) | Unordered, unique *element*s | Variable | Not indexable | No |

## Operators {#operators}

| Operator | `array` | `list` | `map` | `set` |
| :------- | :-----: | :----: | :---: | :---: |
| `[]` | [:material-check:](arrays.md#index) | [:material-check:](lists.md#index) | [:material-check:](maps.md#index) | |
| `=` | [:material-check:](arrays.md#assignment) | [:material-check:](lists.md#assignment) | [:material-check:](maps.md#assignment) | [:material-check:](sets.md#assignment) |
| `==` | [:material-check:](arrays.md#equality) | [:material-check:](lists.md#equality) | [:material-check:](maps.md#equality) | [:material-check:](sets.md#equality) |
| `!=` | [:material-check:](arrays.md#inequality) | [:material-check:](lists.md#inequality) | [:material-check:](maps.md#inequality) | [:material-check:](sets.md#inequality) |
| `in` | [:material-check:](arrays.md#in) | [:material-check:](lists.md#in) | | [:material-check:](sets.md#in) |
| `foreach` | [:material-check:](arrays.md#foreach) | [:material-check:](lists.md#foreach) | [:material-check:](maps.md#foreach) | [:material-check:](sets.md#foreach) |

The set membership operator `in` cannot be applied to a map directly; apply it to
the result of [`keys()`](maps.md#keys) or [`values()`](maps.md#values) instead.

## Methods {#methods}

| Method | `array` | `list` | `map` | `set` |
| :----- | :-----: | :----: | :---: | :---: |
| `size()` | [:material-check:](arrays.md#size) | [:material-check:](lists.md#size) | [:material-check:](maps.md#size) | [:material-check:](sets.md#size) |
| `clear()` | | [:material-check:](lists.md#clear) | [:material-check:](maps.md#clear) | [:material-check:](sets.md#clear) |
| `delete()` | | [:material-check:](lists.md#delete) | [:material-check:](maps.md#delete) | [:material-check:](sets.md#delete) |
| `insert()` | | [:material-check:](lists.md#insert) | [:material-check:](maps.md#insert) | [:material-check:](sets.md#insert) |
| `pop_front()` / `push_front()` | | [:material-check:](lists.md#pop_front) | | |
| `pop_back()` / `push_back()` | | [:material-check:](lists.md#pop_back) | | |
| `shuffle()` | | [:material-check:](lists.md#shuffle) | | |
| `sum()` | [:material-check:](arrays.md#sum_int) | | | |
| `join()` / `str_from_chars()` | [:material-check:](arrays.md#join) | [:material-check:](lists.md#join) | | |
| `keys()` / `values()` | | | [:material-check:](maps.md#keys) | |
| `to_list()` | [:material-check:](arrays.md#to_list) | | | [:material-check:](sets.md#to_list) |
| `to_set()` | [:material-check:](arrays.md#to_set) | [:material-check:](lists.md#to_set) | | |

!!! note
    Any collection can be nested inside another (for example, a `list` of `array`s),
    and its *data_type* may be any scalar or aggregate type.

!!! Warning
    Two collections with different *data_type*s cannot be compared (LRM 3.1 §8.5.3).

!!! info "PSSGen"
    - A `list` can be randomized since v3.1.0.
    - Comparing two collections with different *data_type*s is not reported, up to and including
      v3.1.0; the collections are evaluated as not equal.

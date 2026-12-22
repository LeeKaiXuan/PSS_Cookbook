---
title: String Type
description: LRM 3.1 §7.6 Strings
---

# String Type {#string-type}
<!-- md:pssgen 1.0.0 -->

An uninitialized `string` is the empty string `""`. For the literals, see [String](../literals/string.md).

```sv linenums="1"
string strA;                    //  strA: ""
string strB = "abc";            //  strB: "" -> "abc"
bool   same = strB == "ABC";    //  same: false (case-sensitive)
```

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> declaration, initial value
    - <!-- md:pssgen 3.0.0 --> `""` as the default value, `==` and `!=` in an `exec` block

## Random {#string-random}
<!-- md:pssgen 1.0.0 -->

A constraint compares a `rand string` with `==`, `!=` or `in`:

```sv linenums="1"
rand bit    sel;
rand string name;
constraint if (sel == 1) {
    name == "FOO";
} else {
    name in ["BAR", "BAZ"];
}
```

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> `==`
    - <!-- md:pssgen 2.4.0 --> `in`

!!! info "PSSGen"
    Without a constraint, a `rand string` gets random letters and digits. The LRM does not define
    this value, so do not rely on it.

## Value domain {#string-value-domain}
<!-- md:pssgen-unsupported -->

`in [...]` lists the values that a `rand string` can take:

```sv linenums="1"
rand string in ["Hello", "Hallo", "Ni Hao"] greeting;
```

???+ failure "Illegal domain"
    ```sv linenums="1"
    rand string in ["a".."c"] letter;    //  ILLEGAL (1)
    ```

    1.  A range of strings is not allowed. List each value.

!!! info "PSSGen"
    - Use a constraint instead: `constraint greeting in ["Hello", "Hallo", "Ni Hao"];`
    - Before v2.4.0, the domain is ignored without a warning.

## Methods {#string-methods}
<!-- md:lrm 3.0 --> <!-- md:pssgen-unsupported -->

The first character is at position `0`. For a part of a string, e.g., `text[7..11]`, see
[Sub-string operator](../operators/primary-expressions.md#primary_expressions_sub-string).

| Method | Returns |
| :----- | :------ |
| int `size()` | The number of characters. |
| int `find(sub_str, first_pos = 0)` | The position of the first `sub_str`, searching forward from `first_pos`, or `-1`. |
| int `find_last(sub_str, first_pos = -1)` | The position of the last `sub_str`, searching backward from `first_pos` (`-1`: the end), or `-1`. |
| list<int\> `find_all(sub_str)` | The positions of every `sub_str`, or an empty list. |
| string `lower()`, string `upper()` | The string in lower case or in upper case. |
| list<string\> `split(sep)` | The parts between the separators. `sep` must not be empty. |
| list<bit[8]\> `chars()` | The ASCII code of each character. |

```sv linenums="1"
string text = "Hello, world";

int          len   = text.size();            //  len:   12
int          posA  = text.find("o");         //  posA:  4
int          posB  = text.find("o", 5);      //  posB:  8
int          posC  = text.find("earth");     //  posC:  -1
int          posD  = text.find_last("o");    //  posD:  8
list<int>    posL  = text.find_all("o");     //  posL:  {4, 8}
string       low   = text.lower();           //  low:   "hello, world"
string       up    = text.upper();           //  up:    "HELLO, WORLD"
list<string> parts = "a,b,,c".split(",");    //  parts: {"a", "b", "", "c"}
list<bit[8]> codes = "PSS".chars();          //  codes: {80, 83, 83}
```

For the reverse of `split()` and `chars()`, see the list methods
[`join()`](collections/lists.md#join) and [`str_from_chars()`](collections/lists.md#str_from_chars).

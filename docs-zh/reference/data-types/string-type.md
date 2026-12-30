---
title: 字串型別
description: LRM 3.1 §7.6 Strings
source: 2e54edf8d59b
---

# 字串型別 {#string-type}
<!-- md:pssgen 1.0.0 -->

沒有初始化的 `string` 是空字串 `""`。字串的寫法請看[字串](../literals/string.md)。

```sv linenums="1"
string strA;                    //  strA: ""
string strB = "abc";            //  strB: "" -> "abc"
bool   same = strB == "ABC";    //  same: false (case-sensitive)
```

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> 宣告、初始值
    - <!-- md:pssgen 3.0.0 --> 以 `""` 為預設值、在 `exec` block 裡使用 `==` 和 `!=`

## 隨機 {#string-random}
<!-- md:pssgen 1.0.0 -->

constraint 用 `==`、`!=` 或 `in` 來比較 `rand string`：

```sv linenums="1"
rand bit    sel;
rand string name;
constraint if (sel == 1) {
    name == "FOO";
} else {
    name in ["BAR", "BAZ"];
}
```

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> `==`
    - <!-- md:pssgen 2.4.0 --> `in`

!!! info "PSSGen"
    沒有 constraint 時，`rand string` 會是隨機的字母和數字。LRM 沒有定義這個值，所以不要依賴它。

## 值域 {#string-value-domain}
<!-- md:pssgen-unsupported -->

`in [...]` 列出 `rand string` 可以用的值：

```sv linenums="1"
rand string in ["Hello", "Hallo", "Ni Hao"] greeting;
```

???+ failure "不合法的值域"
    ```sv linenums="1"
    rand string in ["a".."c"] letter;    //  ILLEGAL (1)
    ```

    1.  字串不能用範圍表示，要逐一列出每個值。

!!! info "PSSGen"
    - 請改用 constraint：`constraint greeting in ["Hello", "Hallo", "Ni Hao"];`
    - v2.4.0 以前，值域會被忽略，而且沒有警告。

## Method {#string-methods}
<!-- md:lrm 3.0 --> <!-- md:pssgen-unsupported -->

第一個字元的位置是 `0`。要取出字串的一部分，例如 `text[7..11]`，請看[子字串運算子](../operators/primary-expressions.md#primary_expressions_sub-string)。

| Method | 回傳 |
| :----- | :------ |
| int `size()` | 字元數。 |
| int `find(sub_str, first_pos = 0)` | 從 `first_pos` 往後找，第一個 `sub_str` 的位置；找不到時是 `-1`。 |
| int `find_last(sub_str, first_pos = -1)` | 從 `first_pos` 往前找（`-1` 是字串結尾），最後一個 `sub_str` 的位置；找不到時是 `-1`。 |
| list<int\> `find_all(sub_str)` | 每個 `sub_str` 的位置；找不到時是空的 list。 |
| string `lower()`, string `upper()` | 轉成小寫或大寫的字串。 |
| list<string\> `split(sep)` | 用分隔字串切開的每一段。`sep` 不能是空字串。 |
| list<bit[8]\> `chars()` | 每個字元的 ASCII 碼。 |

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

`split()` 和 `chars()` 的反向操作，請看 list 的 [`join()`](collections/lists.md#join) 和 [`str_from_chars()`](collections/lists.md#str_from_chars)。

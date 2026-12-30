---
title: 字串
description: LRM 3.1 §4.7 String literals
source: f689c772dc84
---

# 字串 {#string}

| 形式 | 範例 | 多行 | 跳脫字元 | `{{ }}` `{% %}` `{# #}` |
| :--- | :------ | :--------: | :-----: | :---------------------: |
| [雙引號](#quoted) | `"Say \"hi\"\n"` | | :white_check_mark: | |
| [三個雙引號](#triple-quoted) | `"""Say "hi"<newline>"""` | :white_check_mark: | | :white_check_mark: |

## 雙引號 {#quoted}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
string strA = "Hello";        //  strA: "" -> Hello
string strB = "";             //  strB: "" (empty)
string strC = "Say \"hi\"";   //  strC: "" -> Say "hi"
string strD = "x\ty\nz";      //  strD: "" -> x<tab>y<newline>z
string strE = "\101\102";     //  strE: "" -> AB
```

| 跳脫字元 | 意思 | 跳脫字元 | 意思 |
| :----- | :-------- | :----- | :-------- |
| `\n` | 換行 | `\\` | `\` |
| `\t` | 水平 tab | `\"` | `"` |
| `\r` | 歸位 (carriage return) | `\'` | `'` |
| `\v` | 垂直 tab | `\?` | `?` |
| `\f` | 換頁 (form feed) | `\ddd` | 3 個八進位數字，例如 `\101` 是 `A` |
| `\b` | 退格 (backspace) | `\a` | 響鈴 (bell) |

???+ failure "不合法"
    ```sv linenums="1"
    string strA = "\x41";   //  ILLEGAL SYNTAX (1)
    ```

    1.  `\x` 不是跳脫字元。

!!! Success "PSSGen：支援的寫法"
    - <!-- md:pssgen 1.0.0 --> 雙引號字串
    - <!-- md:pssgen 3.0.0 --> 跳脫字元

## 三個雙引號 {#triple-quoted}
<!-- md:pssgen 1.0.0 -->

所有字元都會原樣保留，包括換行和 `"`，沒有跳脫字元。只有 `"""` 不能出現在裡面。

```sv linenums="1"
string strA = """Say "hi"
to all""";                      //  strA: "" -> Say "hi"<newline>to all
string strB = """C:\temp\n""";  //  strB: "" -> C:\temp\n
```

!!! info "PSSGen"
    v3.1.0 以前，三個雙引號的字串裡的 `"` 會被丟掉：`strA` 會變成 `Say hi`。

### Mustache {#mustache}
<!-- md:pssgen 1.0.0 -->

`{{expression}}` 會插入純量運算式的值。

=== "Template"
    ```sv linenums="1"
    int      i   = -5;
    bit [8]  b   = 200;
    bool     f   = true;
    color_e  col = GREEN;
    string   s   = "str";

    exec body SV = """
    // i={{i}} b={{b}} f={{f}} col={{col}} s={{s}} next={{i + 1}}
    """;
    ```

=== "輸出"
    ```sv linenums="1"
    // i=-5 b=200 f=true col=GREEN s=str next=-4
    ```

| 型別 | 插入的內容 |
| :--- | :---------- |
| `int` | 有號十進位 |
| `bit` | 無號十進位 |
| `bool` | `true` 或 `false` |
| `enum` | enumerator 的名字 |
| `string` | 字串本身 |
| `float32`, `float64` | 浮點數 (`%f`) |
| `chandle` | 指標 (`%p`) |

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen：只支援變數，例如 `{{i}}`；不支援運算式，例如 `{{i + 1}}`。

!!! info "PSSGen"
    v3.0.0 以前，`enum` 的值會以數字插入，例如 `col=1`。

#### 用在字串運算式 {#mustache-in-string-expressions}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

在 target template 區塊以外，字串會在計算運算式時展開。

```sv linenums="1"
int    intA = 5;
string strA = """a={{intA}}""";   //  strA: "" -> a=5
intA = 6;                         //  strA: a=5 (not re-expanded)
```

### 流程控制指令 {#control-flow-directives}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

| 指令 | 語法 |
| :-------- | :----- |
| if | `{% if (cond) %}` … `{% else if (cond) %}` … `{% else %}` … `{%%}` |
| repeat | `{% repeat ([index :] count) %}` … `{%%}` |
| foreach | `{% foreach ([iterator :] collection[[index]]) %}` … `{%%}` |
| 宣告變數 | `{% int sum = 0; %}` |
| 指定變數 | `{% sum = sum + v; %}` |

只有指令和空白的一行，不會在字串裡留下任何東西，連換行也不會留下。

=== "Template"
    ```sv linenums="1"
    rand bit [2]  mode;         //  mode: 1
    array<int, 3> vals;         //  vals: {10, 20, 30}

    exec body SV = """
    {% if (mode == 0) %}
    // zero
    {% else if (mode == 1) %}
    // one
    {% else %}
    // other
    {%%}
    {% foreach (v : vals[i]) %}
    // vals[{{i}}]={{v}}
    {%%}
    {% int sum = 0; %}
    {% foreach (v : vals) %}
    {% sum = sum + v; %}
    {%%}
    // sum={{sum}}
    // {% repeat (i : 3) %}{{i}},{%%}
    """;
    ```

=== "輸出"
    ```sv linenums="1"
    // one
    // vals[0]=10
    // vals[1]=20
    // vals[2]=30
    // sum=60
    // 0,1,2,
    ```

???+ failure "不合法"
    ```sv linenums="1"
    int intA;
    string strA = """{% if ({{intA}} == 1) %}one{%%}""";  //  ILLEGAL (1)
    string strB = """{% intA = 1; %}""";                   //  ILLEGAL (2)
    ```

    1.  指令裡的運算式不用寫 `{{ }}`。
    2.  指令只能指定給同一個字串裡由指令宣告的變數。

### 內嵌註解 {#embedded-comments}
<!-- md:lrm 3.0 -->
<!-- md:pssgen 3.1.0 -->

`{# … #}`（可以多行）和 `{#}`（到行尾）會從字串中移除，裡面的 `{{ }}` 和 `{% %}` 不會展開。只有整行都是指令時才會連換行一起移除，所以只有註解的一行會變成空行。

=== "Template"
    ```sv linenums="1"
    int x = 7;

    exec body SV = """
    // kept {{x}}
    {# dropped
       {{x}} not expanded #}
    {#} dropped {{x}}
    // end
    """;
    ```

=== "輸出"
    ```sv linenums="1"
    // kept 7


    // end
    ```

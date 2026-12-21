---
title: String
description: LRM 3.1 §4.7 String literals
---

# String {#string}

| Form | Example | Multi-line | Escapes | `{{ }}` `{% %}` `{# #}` |
| :--- | :------ | :--------: | :-----: | :---------------------: |
| [Quoted](#quoted) | `"Say \"hi\"\n"` | | :white_check_mark: | |
| [Triple-quoted](#triple-quoted) | `"""Say "hi"<newline>"""` | :white_check_mark: | | :white_check_mark: |

## Quoted {#quoted}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
string strA = "Hello";        //  strA: "" -> Hello
string strB = "";             //  strB: "" (empty)
string strC = "Say \"hi\"";   //  strC: "" -> Say "hi"
string strD = "x\ty\nz";      //  strD: "" -> x<tab>y<newline>z
string strE = "\101\102";     //  strE: "" -> AB
```

| Escape | Character | Escape | Character |
| :----- | :-------- | :----- | :-------- |
| `\n` | newline | `\\` | `\` |
| `\t` | horizontal tab | `\"` | `"` |
| `\r` | carriage return | `\'` | `'` |
| `\v` | vertical tab | `\?` | `?` |
| `\f` | form feed | `\ddd` | 3 octal digits, e.g., `\101` is `A` |
| `\b` | backspace | `\a` | alert (bell) |

???+ failure "Illegal"
    ```sv linenums="1"
    string strA = "\x41";   //  ILLEGAL SYNTAX (1)
    ```

    1.  `\x` is not an escape sequence.

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> quoted strings
    - <!-- md:pssgen 3.0.0 --> escape sequences

## Triple-quoted {#triple-quoted}
<!-- md:pssgen 1.0.0 -->

Any character, including newlines and `"`, is kept as written; there are no escape sequences. Only
`"""` cannot appear inside.

```sv linenums="1"
string strA = """Say "hi"
to all""";                      //  strA: "" -> Say "hi"<newline>to all
string strB = """C:\temp\n""";  //  strB: "" -> C:\temp\n
```

!!! info "PSSGen"
    Before v3.1.0, a `"` inside a triple-quoted string is dropped: `strA` is `Say hi`.

### Mustache {#mustache}
<!-- md:pssgen 1.0.0 -->

`{{expression}}` inserts the value of a scalar expression.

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

=== "Output"
    ```sv linenums="1"
    // i=-5 b=200 f=true col=GREEN s=str next=-4
    ```

| Type | Inserted as |
| :--- | :---------- |
| `int` | signed decimal |
| `bit` | unsigned decimal |
| `bool` | `true` or `false` |
| `enum` | enumerator name |
| `string` | the string |
| `float32`, `float64` | floating-point (`%f`) |
| `chandle` | pointer (`%p`) |

!!! Failure "<!-- md:pssgen-unsupported -->"
    PSSGen: Supports a variable reference only, e.g., `{{i}}`; an expression such as `{{i + 1}}`
    is not supported.

!!! info "PSSGen"
    Before v3.0.0, an `enum` value is inserted as a number, e.g., `col=1`.

#### In string expressions {#mustache-in-string-expressions}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

Outside a target-template block, the string is expanded when the expression is evaluated.

```sv linenums="1"
int    intA = 5;
string strA = """a={{intA}}""";   //  strA: "" -> a=5
intA = 6;                         //  strA: a=5 (not re-expanded)
```

### Control-flow directives {#control-flow-directives}
<!-- md:lrm 3.1 -->
<!-- md:pssgen-unsupported -->

| Directive | Syntax |
| :-------- | :----- |
| if | `{% if (cond) %}` … `{% else if (cond) %}` … `{% else %}` … `{%%}` |
| repeat | `{% repeat ([index :] count) %}` … `{%%}` |
| foreach | `{% foreach ([iterator :] collection[[index]]) %}` … `{%%}` |
| variable declaration | `{% int sum = 0; %}` |
| variable assignment | `{% sum = sum + v; %}` |

A line that holds only directives and whitespace adds nothing to the string, not even its newline.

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

=== "Output"
    ```sv linenums="1"
    // one
    // vals[0]=10
    // vals[1]=20
    // vals[2]=30
    // sum=60
    // 0,1,2,
    ```

???+ failure "Illegal"
    ```sv linenums="1"
    int intA;
    string strA = """{% if ({{intA}} == 1) %}one{%%}""";  //  ILLEGAL (1)
    string strB = """{% intA = 1; %}""";                   //  ILLEGAL (2)
    ```

    1.  An expression in a directive is written without `{{ }}`.
    2.  A directive can assign only to a variable declared by a directive in the same string.

### Embedded comments {#embedded-comments}
<!-- md:lrm 3.0 -->
<!-- md:pssgen 3.1.0 -->

`{# … #}` (multi-line) and `{#}` (to the end of the line) are dropped from the string, and the
`{{ }}` and `{% %}` inside them are not expanded. Only a line of directives loses its newline, so a
line that holds only a comment becomes an empty line.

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

=== "Output"
    ```sv linenums="1"
    // kept 7


    // end
    ```

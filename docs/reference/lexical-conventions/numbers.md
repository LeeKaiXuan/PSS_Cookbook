---
title: Numbers
description: LRM 3.1 §4.6 Numbers
---

# Numbers {#numbers}

A number constant is either an [integer constant](#integer-constants) or a
[floating-point constant](#floating-point-constants) (LRM 3.1 §4.6).

## Integer constants {#integer-constants}

An integer constant is written in one of five forms: four unsized forms, told apart by their
prefix, and the based form, which can also state a size and signedness (LRM 3.1 §4.6.1).

| Form | Example | Value | Signedness |
| :--- | :------ | ----: | :--------- |
| [Decimal](#decimal-numbers) | `123` | 123 | signed |
| [Hexadecimal](#hexadecimal-numbers) | `0xFF` | 255 | unsigned |
| [Octal](#octal-numbers) | `017` | 15 | signed |
| [Binary](#binary-numbers) | `0b1010` | 10 | unsigned |
| [Based](#based-numbers) | `8'hFF`, `4'sb1010` | 255, -6 | unsigned, unless `s` follows the apostrophe |

### Decimal {#decimal-numbers}
<!-- md:pssgen 1.0.0 -->

A decimal number starts with a digit `1` to `9`, followed by digits `0` to `9`.

```sv linenums="1"
int intVal = 123;   //  intVal: 0 -> 123
```

### Hexadecimal {#hexadecimal-numbers}
<!-- md:pssgen 1.0.0 -->

A hexadecimal number starts with `0x` or `0X`, followed by digits `0` to `9`, `a` to `f`, and
`A` to `F`. The case of the prefix and the digits does not matter.

```sv linenums="1"
bit [32] wordVal = 0xFF;    //  wordVal: 0 -> 255
bit [32] wordAlt = 0XfF;    //  wordAlt: 0 -> 255
```

!!! Success "PSSGen: supported prefixes"
    - <!-- md:pssgen 1.0.0 --> `0x`
    - <!-- md:pssgen 2.1.0 --> `0X`

### Octal {#octal-numbers}
<!-- md:pssgen 1.0.0 -->

A number that starts with `0` is octal: it may contain only the digits `0` to `7`.

```sv linenums="1"
int intVal = 017;   //  intVal: 0 -> 15
int intAlt = 010;   //  intAlt: 0 -> 8, not 10
```

!!! warning "A leading `0` makes a number octal"
    `010` is eight, not ten. Do not pad a decimal number with zeros to align a column; use
    spaces, or write the based form `'d010`.

???+ failure "Illegal: decimal digits in an octal number"
    ```sv linenums="1"
    int intVal = 089;   //  ILLEGAL SYNTAX (1)
    ```

    1.  The leading `0` makes `089` an octal number, and `8` and `9` are not octal digits.

### Binary {#binary-numbers}
<!-- md:lrm 2.1 -->
<!-- md:pssgen 2.4.0 -->

A binary number starts with `0b` or `0B`, followed by digits `0` and `1`.

```sv linenums="1"
bit [8] byteVal = 0b1010;   //  byteVal: 0 -> 10
bit [8] byteAlt = 0B1_0;    //  byteAlt: 0 -> 2
```

### Based {#based-numbers}
<!-- md:pssgen 1.0.0 -->

A based number has up to three tokens:

1. An optional **size**: the width in bits, a non-zero decimal number.
2. An **apostrophe** (`'`), an optional **`s`** or **`S`** that makes the number signed, and the
   **base**: `d` (decimal), `h` (hexadecimal), `o` (octal), or `b` (binary), in either case.
3. The **digits**, which must be legal for the base.

```sv linenums="1"
bit [16] hexVal  = 'hFF;      //  hexVal : 0 -> 255 (no size)
bit [16] decVal  = 8'd200;    //  decVal : 0 -> 200
bit [16] binVal  = 4'b1010;   //  binVal : 0 -> 10
bit [16] octVal  = 8'o17;     //  octVal : 0 -> 15
bit [16] caseVal = 8'HfF;     //  caseVal: 0 -> 255 (base and digits in any case)
bit [16] gapVal  = 8'h FF;    //  gapVal : 0 -> 255 (whitespace between base and digits)
```

Without a size, a based number is at least 32 bits wide, like an
[unsized number](#width-of-unsized-numbers).

???+ failure "Illegal: malformed based numbers"
    ```sv linenums="1"
    bit [8] byteVal = 8' hFF;   //  ILLEGAL SYNTAX (1)
    bit [8] byteAlt = 0'hF;     //  ILLEGAL SYNTAX (2)
    ```

    1.  No whitespace is allowed between the apostrophe and the base.
    2.  The size must be a non-zero number.

!!! info "PSSGen"
    Whitespace between the base and the digits (e.g., `8'h FF`) is accepted since v3.1.0.

#### Size and truncation {#size-and-truncation}
<!-- md:pssgen 2.4.0 -->

When the digits need more bits than the size, they are truncated from the left. When they need
fewer, an unsigned number is padded on the left with zeros.

```sv linenums="1"
bit [16] truncHex = 4'hFF;    //  truncHex: 0 -> 15 (8'hFF truncated to 4'hF)
bit [16] truncDec = 4'd17;    //  truncDec: 0 -> 1  (17 = 5'b10001, truncated to 4'b0001)
bit [16] padHex   = 8'hF;     //  padHex  : 0 -> 15 (padded to 8'h0F)
```

!!! info "PSSGen"
    Before v2.4.0, digits wider than the size are not truncated: `4'hFF` is 255 and `4'd17` is 17.

#### Signed based numbers {#signed-based-numbers}
<!-- md:pssgen 3.1.0 -->

A based number is unsigned unless the base carries `s`. A signed number that is narrower than its
size is sign-extended: it is padded with the left-most bit of its digits.

```sv linenums="1"
int [16] negVal  = 4'sb1010;  //  negVal : 0 -> -6
int [16] posVal  = 8'sd5;     //  posVal : 0 -> 5
int [16] extVal  = 8'shF;     //  extVal : 0 -> -1 (4'hF has left-most bit 1, padded to 8'hFF)
int [16] zeroVal = 8'hF;      //  zeroVal: 0 -> 15 (unsigned, padded with zeros to 8'h0F)
```

!!! warning "Sign extension of the digits"
    The digits of a signed based number are extended from their own left-most bit, not from the
    bit at the size: `8'shF` is `8'hFF`, which is -1, not 15. Write all the digits, e.g.,
    `8'sh0F`, to get 15. Sign extension is new in LRM 3.1; up to LRM 3.0 a signed number is
    padded with zeros, so `8'shF` is 15.

!!! info "PSSGen"
    Before v3.1.0, `s` is ignored: a based number is unsigned and padded with zeros, so
    `4'sb1010` is 10 and `8'shF` is 15.

### Width of unsized numbers {#width-of-unsized-numbers}
<!-- md:pssgen 2.4.0 -->

An unsized number is at least 32 bits wide. A value that needs more bits is as wide as needed,
including a sign bit if the number is signed.

```sv linenums="1"
bit [64] wideHex = 0x7_0000_0000;  //  wideHex: 0 -> 30064771072 (unsigned, 35 bits)
bit [64] wideDec = 4294967296;     //  wideDec: 0 -> 4294967296  (2**32, signed, 34 bits)
```

!!! note
    Up to LRM 3.0, the width of an unsized number is tool-specific, as long as it is at least
    32 bits and wide enough for the value.

!!! info "PSSGen"
    - An unsized number is 65 bits wide, not 32 bits. The width matters in expressions; see
      [Negative numbers in expressions](#negative-numbers-in-expressions) and the result width
      in [Operators and Expressions](../operators/index.md#expression-operators-and-data-types).
    - In v2.1.0 to v2.3.1_pre, a decimal number above 32 bits (e.g., `4294967296`) becomes `0`
      without a warning. v1.0.0 and v2.0.0 stop with an exception.

### Underscores {#underscores}
<!-- md:pssgen 2.1.0 -->

An underscore (`_`) may appear anywhere in a number except as its first character. It has no
value and only groups the digits.

```sv linenums="1"
int      million  = 1_000_000;      //  million : 0 -> 1000000
bit [32] deadBeef = 32'hDEAD_BEEF;  //  deadBeef: 0 -> 3735928559
```

???+ failure "Illegal: leading underscore"
    ```sv linenums="1"
    bit [8] byteVal = 'h_FF;    //  ILLEGAL SYNTAX (1)
    ```

    1.  The digits after the base must start with a digit. (`_100`, without a base, is not a number
        but an identifier.)

### Negative numbers in expressions {#negative-numbers-in-expressions}
<!-- md:pssgen 3.1.0 -->

A minus sign is the unary negation operator, not part of the number. A number without a base is
signed, so `-12` is negative. A based number without `s` is unsigned, so its negation is a
large positive value (LRM 3.1 §4.6.1):

```sv linenums="1"
int intA;
intA = -12 / 3;         //  intA: -4
intA = -'d12 / 3;       //  intA: 1431655761 ((2**32 - 12) / 3)
intA = -'sd12 / 3;      //  intA: -4
intA = -4'sd12 / 3;     //  intA: 1 (4'sd12 is 4'b1100, i.e., -4; -(-4) / 3 = 1)
```

!!! info "PSSGen"
    - Since v3.1.0, `-'d12 / 3` gives -1431655770, not 1431655761: an unsized number is 65 bits
      wide in PSSGen, so the quotient is (2^65^ - 12) / 3, truncated to the 32-bit `intA`. The other
      three lines match the LRM.
    - Before v3.1.0, all four lines give -4: a based number is taken as a positive integer, so
      neither the unsignedness of `'d12` nor the 4-bit size of `4'sd12` applies.

## Floating-point constants {#floating-point-constants}
<!-- md:lrm 2.1 -->
<!-- md:pssgen-unsupported -->

A floating-point constant is written in decimal notation, with a digit on each side of the
decimal point, or in scientific notation, with `e` or `E` and an optional sign before the exponent
(LRM 3.1 §4.6.2). No whitespace is allowed inside the constant.

```sv linenums="1"
float64 decimalVal = 14.72;   //  decimalVal: 0 -> 14.72
float64 sciVal     = 39e8;    //  sciVal    : 0 -> 3900000000 (39 * 10**8)
float64 fracVal    = 2.5E+3;  //  fracVal   : 0 -> 2500
float64 tinyVal    = 1e-9;    //  tinyVal   : 0 -> 0.000000001
```

???+ failure "Illegal: malformed floating-point constants"
    ```sv linenums="1"
    float64 floatVal = 1.;      //  ILLEGAL SYNTAX (1)
    float64 floatAlt = .5;      //  ILLEGAL SYNTAX (1)
    float64 floatGap = 20 .15;  //  ILLEGAL SYNTAX (2)
    ```

    1.  A decimal point needs at least one digit on each side.
    2.  No whitespace is allowed between the components.

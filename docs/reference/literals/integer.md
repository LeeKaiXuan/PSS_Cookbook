---
title: Integer
description: LRM 3.1 §4.6.1 Integer constants
---

# Integer {#integer}

| Base | Unsized | Based: `[size]'[s]<base><digits>` |
| :--- | :------ | :-------------------------------- |
| [Decimal](#decimal) | `123` (signed) | `8'd200`, `8'sd5` |
| [Hexadecimal](#hexadecimal) | `0xFF` (unsigned) | `8'hFF`, `8'shF` |
| [Octal](#octal) | `017` (signed) | `8'o17`, `8'so17` |
| [Binary](#binary) | `0b1010` (unsigned) | `4'b1010`, `4'sb1010` |

- A based number is unsigned unless `s` follows the apostrophe. The `s`, the base and the digits
  are case-insensitive.
- Digits wider than the size are truncated from the left. Narrower digits are padded with `0`s, or
  for a signed number, with their own left-most bit.
- A number without a size is at least 32 bits wide, and wider if the value needs it.
- `_` may stand anywhere in a number except first, and only groups the digits.

## Decimal {#decimal}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
int      intA = 123;         //  intA: 0 -> 123
int      intB = 1_000_000;   //  intB: 0 -> 1000000
bit [64] bigA = 4294967296;  //  bigA: 0 -> 4294967296 (34 bits)
bit [16] decA = 8'd200;      //  decA: 0 -> 200
bit [16] decB = 4'd17;       //  decB: 0 -> 1 (truncated to 4 bits)
int [16] decC = 8'sd5;       //  decC: 0 -> 5
```

A minus sign negates the number after it, so an unsigned based number turns into a large
positive value:

```sv linenums="1"
int intA;
intA = -12 / 3;      //  intA: -4
intA = -'d12 / 3;    //  intA: 1431655761 ((2**32 - 12) / 3)
intA = -'sd12 / 3;   //  intA: -4
intA = -4'sd12 / 3;  //  intA: 1 (4'sd12 is -4)
```

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> `123`, `8'd200`
    - <!-- md:pssgen 2.1.0 --> `_`
    - <!-- md:pssgen 2.4.0 --> truncation to the size, values above 32 bits
    - <!-- md:pssgen 3.1.0 --> `s`

!!! info "PSSGen"
    - A number without a size is 65 bits wide, so `-'d12 / 3` gives -1431655770.
    - In v2.1.0 to v2.3.1_pre, a decimal value above 32 bits (e.g., `4294967296`) becomes `0`
      without a warning.

## Hexadecimal {#hexadecimal}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
bit [32] hexA = 0xFF;           //  hexA: 0 -> 255
bit [32] hexB = 0XfF;           //  hexB: 0 -> 255
bit [64] hexC = 0x7_0000_0000;  //  hexC: 0 -> 30064771072 (35 bits)
bit [32] hexD = 32'hDEAD_BEEF;  //  hexD: 0 -> 3735928559
bit [16] hexE = 4'hFF;          //  hexE: 0 -> 15 (truncated to 4'hF)
bit [16] hexF = 8'h FF;         //  hexF: 0 -> 255
int [16] hexG = 8'shF;          //  hexG: 0 -> -1 (padded with 1s to 8'hFF)
int [16] hexH = 8'hF;           //  hexH: 0 -> 15 (padded with 0s to 8'h0F)
```

!!! warning "`8'shF` is -1"
    A signed number is padded with its own left-most bit, so write `8'sh0F` for 15. Up to
    LRM 3.0, a signed number is padded with `0`s and `8'shF` is 15.

???+ failure "Illegal"
    ```sv linenums="1"
    bit [8] hexA = 8' hFF;  //  ILLEGAL SYNTAX (1)
    bit [8] hexB = 0'hF;    //  ILLEGAL SYNTAX (2)
    bit [8] hexC = 'h_FF;   //  ILLEGAL SYNTAX (3)
    ```

    1.  No whitespace between the apostrophe and the base.
    2.  The size must be non-zero.
    3.  The digits must not start with `_`.

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> `0xFF`, `8'hFF`
    - <!-- md:pssgen 2.1.0 --> `0X`, `_`
    - <!-- md:pssgen 2.4.0 --> truncation to the size, values above 32 bits
    - <!-- md:pssgen 3.1.0 --> `s`, whitespace after the base

## Octal {#octal}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
int      octA = 017;    //  octA: 0 -> 15
int      octB = 010;    //  octB: 0 -> 8, not 10
bit [16] octC = 8'o17;  //  octC: 0 -> 15
```

???+ failure "Illegal"
    ```sv linenums="1"
    int octA = 089;  //  ILLEGAL SYNTAX (1)
    ```

    1.  A leading `0` makes the number octal, and `8` and `9` are not octal digits.

## Binary {#binary}
<!-- md:pssgen 1.0.0 -->

```sv linenums="1"
bit [8]  binA = 0b1010;    //  binA: 0 -> 10
bit [8]  binB = 0B1_0;     //  binB: 0 -> 2
bit [16] binC = 4'b1010;   //  binC: 0 -> 10
int [16] binD = 4'sb1010;  //  binD: 0 -> -6
```

The `0b` prefix needs LRM 2.1 or later.

???+ failure "Illegal"
    ```sv linenums="1"
    bit [8] binA = 0b102;  //  ILLEGAL SYNTAX (1)
    ```

    1.  `2` is not a binary digit.

!!! Success "PSSGen: supported forms"
    - <!-- md:pssgen 1.0.0 --> `4'b1010`
    - <!-- md:pssgen 2.4.0 --> `0b`, `0B`
    - <!-- md:pssgen 3.1.0 --> `s`

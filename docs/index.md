---
title: Home
description: PSS Cookbook
---

# Portable Test and Stimulus Standard (PSS) Cookbook

This cookbook summarizes the PSS Language Reference Manual (LRM) and adds examples and
tips that the LRM does not cover. [AndesTech](https://github.com/andestech "Andes Technology")
develops PSSGen, an open-source and free PSS generator, and most examples in this
cookbook are tested with PSSGen.

## How this cookbook is organized

| Section | Use it when you want to |
| :------ | :---------------------- |
| [Reference](reference/index.md) | Look up what a construct is, its syntax, and its semantics, ordered by LRM chapter |
| [Recipes](recipes/index.md) | Solve a concrete modeling problem with a tested pattern |
| [Support Matrix](support-matrix.md) | Check which features PSSGen supports, and since which version |

## Symbols {#symbol}

### <!-- md:lrm *x*.*y* --> - LRM: Minimum version v*x*.*y*
PSS has several revisions; this cookbook covers LRM 2.0 and later.
A feature introduced after LRM 2.0 is marked with this badge and the LRM version that
introduced it.

### <!-- md:pssgen *x*.*y*.*z* --> - PSSGen: Minimum version v*x*.*y*.*z*
A feature supported by PSSGen is marked with this badge and the first PSSGen version
that supports it. When a feature carries several version badges, the later versions extend
the support, e.g., to more *element* types; the text next to each badge says what was added.

### <!-- md:pssgen-unsupported --> - PSSGen: Not supported yet
A feature that PSSGen does **not** support yet is marked with this badge.

## External references {#reference}
- AndesTech PSS Generator: [PSSGen](https://github.com/andestech/pss-gen)
- LRM 3.1: [PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/pss/Portable_Test_Stimulus_Standard_v3.1.pdf)
- LRM 3.0: [PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/pss/Portable_Test_Stimulus_Standard_v3.0.pdf)
- LRM 2.1: [PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/pss/Portable_Test_Stimulus_Standard_v2.1.pdf)
- LRM 2.0: [PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/Portable_Test_Stimulus_Standard_v20.pdf)

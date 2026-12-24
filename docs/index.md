---
title: Home
description: PSS Cookbook
---

# Portable Test and Stimulus Standard (PSS) Cookbook

PSS is a language for describing tests. You write what a test can do and which values are allowed. A
tool chooses the values and the order, and writes the test:

<div class="flow">
<p>From one PSS model to many tests</p>
<ol>
<li>PSS model<small>you write it once</small></li>
<li class="flow-tool">PSS tool<small>chooses values and order</small></li>
<li>Generated test<small>SystemVerilog, C or assembly</small></li>
<li>Run it<small>simulator, FPGA or chip</small></li>
</ol>
</div>

Unlike a SystemVerilog random test, the model does not depend on the testbench, so the same model can
make tests for a simulator and for a real chip.

**New to PSS?** Start with [Getting Started](learn/getting-started.md): seven
short pages, from the first file to a complete test.

## How this cookbook is organized

| Section | Use it when you want to |
| :------ | :---------------------- |
| [Learn PSS](learn/getting-started.md) | Learn the language step by step, with examples that you can run |
| [Reference](reference/index.md) | Look up what a construct is, its syntax, and its semantics, ordered by LRM chapter |
| [Cheat Sheet](reference/cheat-sheet.md) | Find the syntax or a keyword quickly |
| [Recipes](recipes/index.md) | Solve a concrete modeling problem with a tested pattern |
| [Support Matrix](support-matrix.md) | Check which features PSSGen supports, and since which version |

This cookbook summarizes the PSS Language Reference Manual (LRM) and adds examples and
tips that the LRM does not cover. [AndesTech](https://github.com/andestech "Andes Technology")
develops PSSGen, an open-source and free PSS generator. Examples of features that PSSGen supports
are tested with it.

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

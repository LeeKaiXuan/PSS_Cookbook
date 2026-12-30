---
title: 首頁
description: PSS Cookbook 中文版
source: b9cec4887a33
---

# Portable Test and Stimulus Standard (PSS) Cookbook

PSS 是用來描述測試的語言。你寫下測試可以做什麼、哪些值可以用，再由工具選擇數值和順序，產生測試：

<div class="flow">
<p>一個 PSS model 產生許多測試</p>
<ol>
<li>PSS model<small>只要寫一次</small></li>
<li class="flow-tool">PSS 工具<small>選擇數值和順序</small></li>
<li>產生的測試<small>SystemVerilog、C 或組合語言</small></li>
<li>執行<small>模擬器、FPGA 或晶片</small></li>
</ol>
</div>

和 SystemVerilog 的隨機測試不同，PSS model 不依賴 testbench，所以同一個 model 可以替模擬器產生測試，也可以替真正的晶片產生測試。

**第一次接觸 PSS？**從[開始使用](learn/getting-started.md)讀起：七個短頁面，從第一個檔案到完整的測試。

## 這份 Cookbook 的內容 {#how-this-cookbook-is-organized}

| 章節 | 適合什麼時候看 |
| :------ | :---------------------- |
| [PSS 入門](learn/getting-started.md) | 一步一步學 PSS，每個範例都可以執行 |
| [語法參考](reference/index.md) | 查某個語法的定義、寫法和語意，依 LRM 章節排列 |
| [Cheat Sheet](reference/cheat-sheet.md) | 快速查語法或關鍵字 |
| [實用範例](recipes/index.md) | 用測試過的寫法解決具體的建模問題 |
| [Support Matrix](support-matrix.md) | 查 PSSGen 支援哪些功能，從哪一版開始支援 |

這份 Cookbook 整理了 PSS Language Reference Manual (LRM) 的重點，並補充 LRM 沒有的範例和技巧。[AndesTech](https://github.com/andestech "Andes Technology") 開發的 PSSGen 是開源、免費的 PSS 產生器。PSSGen 支援的功能，範例都用它測試過。

## 符號 {#symbol}

### <!-- md:lrm *x*.*y* --> - LRM：最低版本 v*x*.*y* {#vxy-lrm-minimum-version-vxy}
PSS 有多個版本，這份 Cookbook 涵蓋 LRM 2.0 以後的版本。LRM 2.0 之後才加入的功能會有這個標示，並註明從哪一版 LRM 開始。

### <!-- md:pssgen *x*.*y*.*z* --> - PSSGen：最低版本 v*x*.*y*.*z* {#vxyz-pssgen-minimum-version-vxyz}
PSSGen 支援的功能會有這個標示，並註明從哪一版 PSSGen 開始支援。如果一個功能有多個版本標示，表示後面的版本擴充了支援範圍，例如支援更多 *element* 型別；新增的內容寫在標示旁邊。

### <!-- md:pssgen-unsupported --> - PSSGen：尚未支援 {#not-supported-yet-pssgen-not-supported-yet}
PSSGen **尚未**支援的功能會有這個標示。

## 外部參考 {#reference}
- AndesTech PSS 產生器：[PSSGen](https://github.com/andestech/pss-gen)
- LRM 3.1：[PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/pss/Portable_Test_Stimulus_Standard_v3.1.pdf)
- LRM 3.0：[PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/pss/Portable_Test_Stimulus_Standard_v3.0.pdf)
- LRM 2.1：[PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/pss/Portable_Test_Stimulus_Standard_v2.1.pdf)
- LRM 2.0：[PSS Language Reference Manual](https://www.accellera.org/images/downloads/standards/Portable_Test_Stimulus_Standard_v20.pdf)

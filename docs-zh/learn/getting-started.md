---
title: 開始使用
description: 安裝 PSSGen，產生第一個測試
source: 29337a331b6c
---

# 開始使用

讀完這一頁，你會產生出第一個測試。你需要先安裝 Java，版本請看 [PSSGen 的需求](https://github.com/andestech/pss-gen#requirements)。

## 1. 取得 PSSGen {#1-get-pssgen}

[PSSGen](https://github.com/andestech/pss-gen) 是免費的 PSS 工具。把[最新版本](https://github.com/andestech/pss-gen/releases/latest)的兩個 `.jar` 檔下載到一個空的資料夾：

- `pssgen_<version>.jar`
- `antlr-<version>-complete.jar`

在這個資料夾開啟終端機，替指令取一個簡短的名字。後面幾頁也會用到：

```bash
pssgen() { java -cp "*" PSSGenMain "$@"; }
```

## 2. 寫一個 PSS 檔案 {#2-write-a-pss-file}

```sv linenums="1" title="hello.pss"
component pss_top {
    action root_a {
        exec body SV = """$display("Hello PSS");""";
    }
}
```

- `component pss_top`：每個 model 的最上層。
- `action root_a`：測試要做的一件事。PSSGen 從這個 action 開始。
- `exec body SV`：這個 action 要寫進測試的程式碼。`"""` 之間的文字會原樣複製。這裡寫的是 SystemVerilog，也可以是 C 或組合語言。

## 3. 產生測試 {#3-generate-the-test}

```bash
pssgen hello.pss -o test.sv
```

```text title="test.sv"
$display("Hello PSS");
```

這就是產生出來的測試。你可以把它 include 到 testbench 裡，例如放在 `initial` block 內。

!!! tip "如果沒有成功"
    - `Cannot find root action 'pss_top::root_a'`：action 的名字不一樣。改掉名字，或在指令加上 `-root pss_top::my_action`。
    - 沒有任何訊息，而且 `test.sv` 存在：成功了。PSSGen 只會印出錯誤和警告。

**下一頁：**讓工具選擇數值，請看[隨機值](random.md)。

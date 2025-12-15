<!--
-------------------------------------------------------------------------------
  專案頭部區域 (HEADER)
  這是使用者第一眼看到的地方。一個精美的橫幅或 Logo 能立刻提升專業感。
-------------------------------------------------------------------------------
-->
<p align="center">
  <!-- 建議尺寸: 1280x640px。可以使用 Canva, Figma 或 https://banners.beyondco.de/ 等工具製作 -->
  <img src="https://github.com/tukuaiai.png" alt="專案橫幅">
</p>

<div align="center">

# Prompt Library

**一個全面的高質量AI提示詞庫，支援Excel和Markdown格式之間的雙向轉換。**

---

<!--
  徽章區域 (BADGES)
  從 https://shields.io/ 生成。選擇與你的品牌色一致的顏色。
  建議包含：構建狀態, 版本, 許可證, 語言, 程式碼大小, 下載量, 社群連結等。
-->
<p>
  <a href="https://github.com/tukuaiai/prompt-library/actions/workflows/sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/tukuaiai/prompt-library/sync.yml?style=for-the-badge" alt="構建狀態"></a>
  <a href="https://github.com/tukuaiai/prompt-library/releases"><img src="https://img.shields.io/github/v/release/tukuaiai/prompt-library?style=for-the-badge" alt="最新版本"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/tukuaiai/prompt-library?style=for-the-badge" alt="許可證"></a>
  <a href="https://github.com/tukuaiai/prompt-library"><img src="https://img.shields.io/github/languages/top/tukuaiai/prompt-library?style=for-the-badge" alt="主要語言"></a>
  <a href="https://github.com/tukuaiai/prompt-library"><img src="https://img.shields.io/github/languages/code-size/tukuaiai/prompt-library?style=for-the-badge" alt="程式碼大小"></a>
</p>

[✨ 功能特性](#-功能特性) •
[🚀 快速開始](#-快速開始) •
[⚙️ API參考](#️-api參考) •
[🤝 參與貢獻](#-參與貢獻) •
[🗺️ 路線圖](#️-路線圖)

</div>

<!--
-------------------------------------------------------------------------------
  概覽與核心視覺區域 (OVERVIEW & VISUALS)
  展示專案最直觀的部分。
-------------------------------------------------------------------------------
-->

---

## 🖼️ 概覽與演示

本詞庫是一個結構化的、高質量的AI提示詞（Prompts）集合，旨在為開發人員、研究人員和內容創作者提供強大而靈活的工具。與許多靜態的提示詞列表不同，本專案提供了一個雙向轉換的工作流程，允許使用者在易於協作的Excel格式和便於版本控制的Markdown格式之間無縫切換。

> **核心理念**: 讓高質量的提示詞像程式碼一樣被管理、分享和迭代。

<p align="center">
  <!-- 建議使用 GIF，工具: ScreenToGif, GIPHY CAPTURE -->
  <img src="https://user-images.githubusercontent.com/12523395/269150161-1a83689c-2f3a-4a0e-8d18-114cec03be8d.gif" alt="專案演示動畫" width="80%">
</p>

---

<!--
-------------------------------------------------------------------------------
  主要內容區域 (MAIN CONTENT)
  詳細介紹專案的方方面面。
-------------------------------------------------------------------------------
-->

## ✨ 功能特性

- 📊 **雙向轉換**: 支援Excel ↔️ Markdown格式互轉，兼顧易用性與版本控制。
- 🗂️ **結構化管理**: 包含多個分類，覆蓋從軟體工程到哲學思辨的廣泛領域。
- 🤖 **多平臺相容**: 提示詞設計相容Claude、GPT、Gemini等主流AI模型。
- 🛠️ **自動化工具**: 提供命令列工具，支援批次轉換和管理。
- 🎨 **易於擴充套件**: 可以方便地新增新的提示詞、分類和自定義屬性。

---

## ⚙️ 架構與工作流程

本專案的工作流程圍繞“以結構化資料為中心”的思想構建。

```mermaid
graph LR
    subgraph "Excel-First 工作流"
        A[1. 在 Excel 中編輯提示詞] --> B{執行轉換指令碼};
    end

    subgraph "Git-Native 工作流"
        D[3. 在 Markdown 檔案中編輯] --> E{執行轉換指令碼};
    end

    subgraph "中央產物"
        B --> C[2. 生成結構化的 Markdown 檔案];
        E --> F[4. 更新或生成 Excel 檔案]
    end

    style A fill:#D5E8D4
    style D fill:#DAE8FC
    style C fill:#F8CECC
    style F fill:#F8CECC
```
這個流程確保了無論是喜歡電子表格的非技術人員，還是習慣於Git和程式碼編輯器的開發人員，都可以高效地協作。

---

## 🚀 快速開始

### 1. 環境依賴

- [Python](https://www.python.org/) >= 3.8

### 2. 安裝

<details>
<summary><b>從原始碼構建</b></summary>

```bash
git clone https://github.com/tukuaiai/prompt-library.git
cd prompt-library
pip install -r requirements.txt
```
</details>

### 3. 使用

<details>
<summary><b>Excel → Markdown 轉換</b></summary>

```bash
# 執行互動式轉換
python3 main.py
```
程式將掃描 `prompt_excel` 目錄下的 `.xlsx` 檔案，並讓你選擇一個進行轉換。結果將輸出到 `prompt_docs` 目錄下一個帶時間戳的資料夾中。
</details>

<details>
<summary><b>Markdown → Excel 轉換</b></summary>

```bash
# 執行互動式轉換
python3 main.py
```
程式將掃描 `prompt_docs` 目錄，讓你選擇一個文件集，然後將其轉換回 Excel 檔案，並輸出到 `prompt_excel` 目錄下一個帶時間戳的資料夾中。
</details>

<details>
<summary><b>非互動式轉換</b></summary>

```bash
# 指定要轉換的 Excel 檔案
python3 main.py --select "prompt_excel/your_file.xlsx"

# 指定要轉換的 Markdown 目錄
python3 main.py --select "prompt_docs/your_docs_folder"
```

</details>

---

<details>
<summary>❓ 常見問題 (FAQ) (可選)</summary>

- **Q: 為什麼轉換會失敗？**
  - **A:** 請確保您的Excel檔案格式與提供的示例一致，特別是工作表（Sheet）的名稱和列的標題。

- **Q: 我可以新增自己的轉換邏輯嗎？**
  - **A:** 當然可以。核心邏輯位於 `scripts/` 目錄下，您可以自由修改或擴充套件它們。

</details>

---

<!--
-------------------------------------------------------------------------------
  社群與治理區域 (COMMUNITY & GOVERNANCE)
  展示專案的健康度和發展方向。
-------------------------------------------------------------------------------
-->

## 🗺️ 路線圖

```mermaid
gantt
    title 專案發展路線圖
    dateFormat  YYYY-MM
    section 核心功能
    雙向轉換指令碼 :done, 2024-10, 30d
    互動式CLI :done, 2024-11, 20d
    section 未來計劃
    Web介面 :2025-01, 30d
    更豐富的匯出格式 :2025-02, 20d
    雲同步功能 : 2025-03, 30d
```

---

## 🤝 參與貢獻

我們熱烈歡迎各種形式的貢獻！如果您對本專案有任何想法或建議，請隨時開啟一個 [Issue](https://github.com/tukuaiai/prompt-library/issues) 或提交一個 [Pull Request](https://github.com/tukuaiai/prompt-library/pulls)。

在您開始之前，請花點時間閱讀我們的 [**貢獻指南 (CONTRIBUTING.md)**](CONTRIBUTING.md) 和 [**行為準則 (CODE_OF_CONDUCT.md)**](CODE_OF_CONDUCT.md)。

### ✨ 貢獻者們

感謝所有為本專案做出貢獻的開發者！

<a href="https://github.com/tukuaiai/prompt-library/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=tukuaiai/prompt-library" />
</a>

---

## 🛡️ 安全策略

我們非常重視專案的安全性。如果您發現了任何安全漏洞，請不要公開討論，而是透過電子郵件 `tukuaiai@example.com` 與我們聯絡。

---

<!--
-------------------------------------------------------------------------------
  頁尾區域 (FOOTER)
  最後的行動號召和感謝。
-------------------------------------------------------------------------------
-->

## 📜 許可證

本專案採用 [MIT](LICENSE) 許可證。

---

<div align="center">

**如果這個專案對您有幫助，請不要吝嗇您的 Star ⭐！**

<!-- Star History: https://star-history.com/ -->
<a href="https://star-history.com/#tukuaiai/prompt-library&Date">
  <img src="https://api.star-history.com/svg?repos=tukuaiai/prompt-library&type=Date" alt="Star History Chart" width="80%">
</a>

<br>

**Made with ❤️ by tukuaiai**

[⬆ 回到頂部](#prompt-library)

</div>

<div align="center">

# 📚 小紅書圖文批次轉 PDF
### Batch Convert XHS Images to PDF

**一個智慧 Python 指令碼，用於將從小紅書批次下載的 ZIP 壓縮包，按順序自動拼接為清晰的 PDF 檔案。**
*A smart Python script that automatically converts ZIP archives from Xiaohongshu into well-ordered PDF files.*

---

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Status: Active](https://img.shields.io/badge/Status-Active-success.svg?style=for-the-badge)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg?style=for-the-badge)]()
[![Language: Python](https://img.shields.io/badge/Language-Python-orange.svg?style=for-the-badge)]()

[✨ 功能特性](#-功能特性) • [⚙️ 工作流程](#️-工作流程) • [🚀 快速開始](#-快速開始) • [🗂️ 專案結構](#️-專案結構) • [🤝 參與貢獻](#-參與貢獻)

</div>

---

## ✨ 功能特性

| 特性 | 描述 |
|:---:|:---|
| 📦 **全自動處理** | 無需手動解壓，指令碼自動處理 `.zip` 壓縮包。 |
| 🔢 **智慧自然排序** | 完美處理 `1, 2, ... 10, 11` 這樣的檔名排序，確保圖片順序正確。 |
| 🚀 **批次轉換** | 支援一次性轉換資料夾內的所有 `.zip` 檔案，省時省力。 |
| 🗑️ **自動清理** | 轉換成功後，自動刪除原始的 `.zip` 檔案和臨時檔案，保持目錄整潔。 |
| 📖 **PDF 最佳化** | 生成的 PDF 檔案經過最佳化，保證清晰度的同時控制檔案大小。 |
| 💻 **跨平臺相容** | 依賴的 `Pillow` 庫和 Python 指令碼可在 Windows, macOS, Linux 上執行。 |

---

## ⚙️ 工作流程

<table>
<tr>
<td width="50%">

指令碼的核心邏輯非常簡單直接：監控並處理資料夾內的 ZIP 檔案，透過一系列自動化步驟輸出 PDF。

### 核心步驟
1.  **掃描**: 查詢當前目錄下的所有 `.zip` 檔案。
2.  **解壓**: 將找到的 `.zip` 檔案解壓到臨時目錄。
3.  **排序**: 智慧地對所有圖片檔案進行“自然排序”。
4.  **合併**: 將排序後的圖片合併成一個 PDF 檔案。
5.  **清理**: 刪除原始的 `.zip` 檔案和臨時資料夾。

</td>
<td width="50%">

```mermaid
graph TD
    A[📁 放置 .zip 檔案] --> B{執行 pdf.py 指令碼};
    B --> C[🔄 解壓到臨時目錄];
    C --> D[🔢 按檔名自然排序];
    D --> E[🖼️ 合併圖片為 PDF];
    E --> F[📄 生成 output.pdf];
    F --> G[🗑️ 刪除原 .zip 檔案];
    G --> H[✅ 完成];
```

</td>
</tr>
</table>

---

## 🚀 快速開始

### 1. 環境準備

首先，確保你的電腦上安裝了 **Python 3**。

然後，將本專案克隆到你的本地：
```bash
git clone https://github.com/tukuaiai/XHS-image-to-PDF-conversion.git
cd XHS-image-to-PDF-conversion
```

### 2. 安裝依賴

本專案依賴 `Pillow` 庫來處理圖片。執行以下命令安裝它：
```bash
pip install -r requirements.txt
```
或者，你也可以使用 `Makefile` (如果你的系統支援 `make`):
```bash
make install
```

### 3. 下載圖文

使用你喜歡的瀏覽器擴充套件（如推薦的 **小地瓜**）從小紅書下載圖文，並確保它們是 `.zip` 格式。

-   **小地瓜 - 小紅書圖片影片下載助手**: [Firefox 擴充套件](https://addons.mozilla.org/zh-CN/firefox/addon/%E5%B0%8F%E5%9C%B0%E7%93%9C-%E5%B0%8F%E7%BA%A2%E4%B9%A6%E5%9B%BE%E7%89%87%E8%A7%86%E9%A2%91%E4%B8%8B%E8%BD%BD%E5%8A%A9%E6%89%8B/)

### 4. 執行指令碼

<details>
<summary><b>模式一：批次處理所有 ZIP 檔案 (推薦)</b></summary>

1.  將所有下載的 `.zip` 檔案移動到本專案資料夾中。
2.  直接執行 `pdf.bat` (Windows) 或在終端中執行以下命令：
    ```bash
    python pdf.py
    ```
    或者使用 `make`:
    ```bash
    make run
    ```
3.  指令碼會自動處理資料夾內所有的 `.zip` 檔案。

</details>

<details>
<summary><b>模式二：處理單個 ZIP 檔案</b></summary>

如果你只想處理一個檔案，可以使用拖放或命令列引數：

1.  **拖放 (Windows)**: 將一個 `.zip` 檔案直接拖到 `pdf.bat` 圖示上。
2.  **命令列**:
    ```bash
    python pdf.py "你的檔案路徑.zip"
    ```
</details>

---

## 🗂️ 專案結構

```
XHS-image-to-PDF-conversion/
├── .git/
├── docs/                # (未來可能新增的文件)
├── 📚...pdf            # (示例檔案)
├── pdf.bat              # Windows 批處理指令碼
├── pdf.py               # 核心 Python 指令碼
├── Makefile             # 自動化命令
├── requirements.txt     # Python 依賴
├── README.md            # 你正在閱讀的這個檔案
├── LICENSE              # MIT 許可證
├── CODE_OF_CONDUCT.md   # 社群行為準則
└── CONTRIBUTING.md      # 貢獻指南
```

---

## 🤝 參與貢獻

我們歡迎任何形式的貢獻！無論是報告 Bug、提出功能建議還是直接貢獻程式碼。

請參考我們的 [**貢獻指南 (CONTRIBUTING.md)**](CONTRIBUTING.md) 來了解如何參與。

---

## 📜 許可證

本專案採用 [MIT](LICENSE) 許可證。

---

<div align="center">

**如果這個專案對你有幫助，請給一個 Star ⭐！**

[![Star History Chart](https://api.star-history.com/svg?repos=tukuaiai/XHS-image-to-PDF-conversion&type=Date)](https://star-history.com/#tukuaiai/XHS-image-to-PDF-conversion&Date)

---

**Made with 🐍 & ❤️ by tukuaiai**

[⬆ 回到頂部](#-小紅書圖文批次轉-pdf)

</div>

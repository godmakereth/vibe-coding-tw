<!--
-------------------------------------------------------------------------------
  專案頭部區域 (HEADER)
-------------------------------------------------------------------------------
-->
<p align="center">
  <!-- 建議尺寸: 1280x640px。可以使用 Canva, Figma 或 https://banners.beyondco.de/ 等工具製作 -->
  <img src="https://github.com/tukuaiai.png" alt="Vibe Coding 指南" width="80px">
</p>

<div align="center">

# vibe coding 至尊超級終極無敵指南 V114514

**一個透過與 AI 結對程式設計，將想法變為現實的終極工作站**

## 🌏 繁體中文版本說明

> **本專案為繁體中文（台灣正體）版本**
> 基於 [tukuaiai/vibe-coding-cn](https://github.com/tukuaiai/vibe-coding-cn) 使用 OpenCC 轉換而成

### 📋 關於此版本

- **轉換範圍**：764 個 Markdown 文件 + 1 個 Excel 提示詞庫（97 個工作表）
- **轉換標準**：使用 OpenCC (s2twp.json) 台灣正體標準
- **維護者**：[@godmakereth](https://github.com/godmakereth)
- **原作者**：[@tukuaiai](https://github.com/tukuaiai) / [@123olp](https://x.com/123olp)

### 🔄 主要轉換示例

| 簡體中文 | 繁體中文 |
|---------|---------|
| 项目 | 專案 |
| 结对编程 | 結對程式設計 |
| 代码库 | 程式碼庫 |
| 软件工程 | 軟體工程 |
| 数据库 | 資料庫 |
| 文件 | 檔案 |

### ⭐ 支援原作者

如果您覺得這個專案有幫助，請：
- ⭐ Star [原始專案](https://github.com/tukuaiai/vibe-coding-cn)
- ⭐ Star [繁體中文版](https://github.com/godmakereth/vibe-coding-tw)
- 加入 [Telegram 交流群](https://t.me/glue_coding) 與社群互動

---

<!--
  徽章區域 (BADGES)
-->
<p>
  <a href="https://github.com/godmakereth/vibe-coding-tw"><img src="https://img.shields.io/badge/版本-繁體中文-blue?style=for-the-badge" alt="繁體中文版"></a>
  <a href="https://github.com/tukuaiai/vibe-coding-cn"><img src="https://img.shields.io/badge/原始專案-簡體中文-green?style=for-the-badge" alt="原始專案"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/godmakereth/vibe-coding-tw?style=for-the-badge" alt="許可證"></a>
  <a href="https://github.com/godmakereth/vibe-coding-tw"><img src="https://img.shields.io/github/languages/code-size/godmakereth/vibe-coding-tw?style=for-the-badge" alt="程式碼大小"></a>
  <a href="https://github.com/godmakereth/vibe-coding-tw/stargazers"><img src="https://img.shields.io/github/stars/godmakereth/vibe-coding-tw?style=for-the-badge" alt="Stars"></a>
  <a href="https://t.me/glue_coding"><img src="https://img.shields.io/badge/chat-telegram-blue?style=for-the-badge&logo=telegram" alt="交流群"></a>
</p>

[📚 相關文件](#-相關文件)
[🚀 入門指南](#-入門指南)
[⚙️ 完整設定流程](#️-完整設定流程)
[📞 聯絡方式](#-聯絡方式)
[✨ 贊助地址](#-贊助地址)
[🤝 參與貢獻](#-參與貢獻)

本倉庫的 ai 解讀倉庫連結：https://zread.ai/tukuaiai/vibe-coding-cn/1-overview

</div>

---

## 🖼️ 概覽

**Vibe Coding** 是一個與 AI 結對程式設計的終極工作流程，旨在幫助開發者絲滑地將想法變為現實。本指南詳細介紹了從專案構思、技術選型、實施規劃到具體開發、除錯和擴充套件的全過程，強調以**規劃驅動**和**模組化**為核心，避免讓 AI 失控導致專案混亂。

> **核心理念**: *規劃就是一切。* 謹慎讓 AI 自主規劃，否則你的程式碼庫會變成一團無法管理的亂麻。

PS：下面的經驗並非通用，具體實踐中要分場景，辯證的看

## 🔑 [元方法](./documents/A%20Formalization%20of%20Recursive%20Self-Optimizing%20Generative%20Systems.md)

這個思想的核心是構建一個能夠**自我完善**的 AI 系統。我們可以將其分解為以下步驟，以突出其遞迴的本質：

#### 1. 定義核心角色：

*   **α-提示詞 (生成器)**: 一個“母體”提示詞，其唯一職責是**生成**其他提示詞或技能。
*   **Ω-提示詞 (最佳化器)**: 另一個“母體”提示詞，其唯一職責是**最佳化**其他提示詞或技能。

#### 2. 描述遞迴的生命週期：

1.  **創生 (Bootstrap)**:
    *   用 AI 生成 `α-提示詞` 和 `Ω-提示詞` 的初始版本 (v1)。

2.  **自省與進化 (Self-Correction & Evolution)**:
    *   用 `Ω-提示詞 (v1)` 去**最佳化** `α-提示詞 (v1)`，得到一個更強大的 `α-提示詞 (v2)`。

3.  **創造 (Generation)**:
    *   用**進化後的** `α-提示詞 (v2)` 去生成我們需要的**所有**目標提示詞和技能。

4.  **迴圈與飛躍 (Recursive Loop)**:
    *   最關鍵的一步：將新生成的、更強大的產物（甚至包括新版本的 `Ω-提示詞`）反饋給系統，再次用於最佳化 `α-提示詞`，從而啟動下一輪進化。

#### 3. 終極目標：

透過這個永不停止的**遞迴最佳化迴圈**，系統在每一次迭代中都進行**自我超越**，無限逼近我們設定的**理想狀態**。

## 🧭 道

* **凡是 ai 能做的，就不要人工做**
* **一切問題問 ai**
* **目的主導：開發過程中的一切動作圍繞"目的"展開**
* **上下文是 vibe coding 的第一性要素，垃圾進，垃圾出**
* **系統性思考，實體，連結，功能/目的，三個維度**
* **資料與函式即是程式設計的一切**
* **輸入，處理，輸出刻畫整個過程**
* **多問 ai 是什麼？，為什麼？，怎麼做？**
* **先結構，後代碼，一定要規劃好框架，不然後面技術債還不完**
* **奧卡姆剃刀定理，如無必要，勿增程式碼**
* **帕累托法則，關注重要的那20%**
* **逆向思考，先明確你的需求，從需求逆向構建程式碼**
* **重複，多試幾次，實在不行重新開個視窗，**
* **專注，極致的專注可以擊穿程式碼，一次只做一件事（神人除外）**

## 🧩 法

* **一句話目標 + 非目標**
* **正交性，功能不要太重複了，（這個分場景）**
* **能抄不寫，不重複造輪子，先問 ai 有沒有合適的倉庫，下載下來改**
* **一定要看官方文件，先把官方文件爬下來餵給 ai**
* **按職責拆模組**
* **介面先行，實現後補**
* **一次只改一個模組**
* **文件即上下文，不是事後補**

## 🛠️ 術

* 明確寫清：**能改什麼，不能改什麼**
* Debug 只給：**預期 vs 實際 + 最小復現**
* 測試可交給 AI，**斷言人審**
* 程式碼一多就**切會話**

## 📋 器

- [**微軟大戰程式碼**](https://code.visualstudio.com/)，整合開發環境，初學者地基，你可以在這裡手動修改和方便的閱讀程式碼，cursor 更簡單直觀適合新手，外掛現在應該只推薦一個就是 Local History
- **虛擬環境.venv**，有了這個再也不用裝環境了，直接命令 ai 必須安裝和全程使用虛擬環境（.venv）（記得寫入你的AGENTS或者CLAUDE的md檔案的記憶裡面）就行了，一鍵配置好再也不用浪費時間配環境了，主要是適用於 python
- [**Claude Opus 4.5**](https://claude.ai/new)，在 Claude Code 中使用，很貴，但是尼區 iOS 訂閱要便宜幾百人民幣，快 + 效果好，頂中頂，有 CLI 和 IDE 外掛
- [**gpt-5.1-codex.1-codex (xhigh)**](https://chatgpt.com/codex/)，在 Codex CLI 中使用，頂中頂，除了慢其他沒得挑，大專案複雜邏輯唯一解，買 ChatGPT 會員就能用，有 CLI 和 IDE 外掛
- [**Droid**](https://factory.ai/news/terminal-bench)，這裡面的 Claude Opus 4.5 體感比 Claude Code 原生還強，頂，有 CLI
- [**Kiro**](https://kiro.dev/)，這裡面的 Claude Opus 4.5 目前免費，就是 CLI 看不到正在執行的情況，沒有找到恢復對話，有客戶端和 CLI
- [**Gemini CLI**](https://geminicli.com/)，目前免費用，幹髒活用，Claude Code 或 Codex 寫好的指令碼拿它來執行可以，整理文件和找思路也合適，有客戶端和 CLI
- [**antigravity**](https://antigravity.google/)，谷歌的，可以免費用 Claude Opus 4.5 和 Gemini 3.0 Pro，大善人
- [**AI Studio**](https://aistudio.google.com/prompts/new_chat)，谷歌家的，免費用 Gemini 3.0 Pro 和 Nano Banana
- [**Gemini Enterprise**](https://cloud.google.com/gemini-enterprise)，谷歌企業版，目前能免費用 Nano Banana Pro
- [**Augment**](https://app.augmentcode.com/)，上下文引擎和提示詞最佳化按鈕神中神，新手直接用它，點按鈕自動幫你寫好提示詞，懶人必備
- [**Cursor**](https://cursor.com/)，已經佔領使用者心智高地，人盡皆知
- [**Windsurf**](https://windsurf.com/)，新使用者有免費額度
- [**Ollama**](https://ollama.com/)，本地模型 CLI 管理器，拉模型、跑模型一條命令，可用本地部署一些開源的模型
- [**Warp**](https://www.warp.dev/)，AI 終端，體驗不錯，寫命令和解釋錯誤挺省心
- [**GitHub Copilot**](https://github.com/copilot)，沒深度用過
- [**Kimi K2**](https://www.kimi.com/)，國產，還行，幹髒活和簡單任務用，之前 2 元一個 key，一週 1024 次呼叫，價效比高
- [**GLM**](https://bigmodel.cn/)，國產，聽說很強，體感接近 Claude Sonnet 4
- [**Qwen**](https://qwenlm.github.io/qwen-code-docs/zh/cli/)，阿里出的，CLI 有免費額度
- [**提示詞庫（直接複製貼上即可用）**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=2093180351#gid=2093180351&range=A1)
- [**其他程式設計工具的系統提示詞學習庫**](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)
- [**Skills 製作器（下好後讓 AI 按你的需求生成 Skills）**](https://github.com/yusufkaraaslan/Skill_Seekers)
- [**元提示詞（生成提示詞的提示詞）**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=1770874220#gid=1770874220)
- [**通用專案架構模板**](./documents/通用專案架構模板.md)，一鍵丟給 AI 就能搭好目錄結構
- [**Augment 提示詞最佳化器**](https://app.augmentcode.com/)，提示詞最佳化是真的好用，強烈推薦
- [**Mermaid Chart**](https://www.mermaidchart.com/)，架構 / 思維導圖視覺化，做架構圖，序列圖的時候複製到這裡看
- [**NotebookLM**](https://notebooklm.google.com/)，資料 AI 解讀、聽音訊、看思維導圖、配合 Nano Banana 圖片
- [**Zread**](https://zread.ai/)，AI 讀 GitHub 倉庫神器，減少造輪子
- [**元技能：Skills 的 Skills**](./skills/claude-skills/SKILL.md)，就是生成 Skills 的 Skills
- [**tmux快捷鍵大全**](./documents/tmux快捷鍵大全.md)，遠端連結ssh用，再也不怕ssh端了終端會話丟失了
- [**二哥的Java進階之路**](https://javabetter.cn/)，裡面有小工具的詳細配置教程
- [**tmux**](https://github.com/tmux/tmux)，終端複用神器，一個視窗頂多個終端會話，分屏、會話保持、遠端不斷線，伺服器黨 / 多專案並行必備
- [**nvim**](https://github.com/neovim/neovim)，現代化 Vim，外掛生態成熟、效能極強，適合寫程式碼、改配置、SSH 遠端幹活，鍵盤流天花板
- [**LazyVim**](https://github.com/LazyVim/LazyVim)，基於 Neovim 的成體系配置框架，預置 LSP / 補全 / 除錯 / Git 等全套能力，開箱即用又能逐步深度定製，不想從零配 nvim 的最優解
- [**LazyVim快捷鍵大全**](./documents/LazyVim快捷鍵大全.md)，系統掌握 LazyVim 鍵盤流，提升編碼效率
- [**DBeaver**](https://dbeaver.io/)，全能資料庫客戶端，支援 MySQL / PostgreSQL / SQLite / ClickHouse 等，連本地、伺服器、SSH 隧道都很順，查資料、改表結構、看執行計劃都很舒服，工程黨必備
- [**虛擬卡**](https://www.bybit.com/cards/?ref=YDGAVPN&source=applet_invite)，註冊有這個卡你可以註冊 aws 贈送的 100 美金的伺服器額度，可以用很久，選澳大利亞地區的透過很快

---

## coding模型主觀排行榜

*最好只用一等模型，其他的複雜任務實測大機率純浪費時間*

一等模型

codex-5.1-max-xhigh；claude-opus-4.5-xhigh；gpt-5.2-xhigh

二等模型

claude-sonnet-4.5；kimi-k2-thinking；minimax-m2；glm-4.6；gemini-3.0-pro；gemini-2.5-pro

三等模型

qwen3；SWE；grok4

---

## 📚 相關文件/資源

- [**vibecoding交流群**](https://t.me/glue_coding)
- [**我的頻道**](https://t.me/tradecat_ai_channel)
- [**小登論道：我的學習經驗**](./documents/小登論道.md)
- [**程式設計書籍推薦**](./documents/程式設計書籍推薦.md)
- [**元提示詞，生成提示詞的提示詞**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=1770874220#gid=1770874220)
- [**元技能 Skills 就是生成 Skills 的 Skills**](./skills/claude-skills/SKILL.md)
- [**skills技能倉庫複製即用**](./skills)
- [**Skills生成器，把任何資料轉agent的Skills（技能）**](https://github.com/yusufkaraaslan/Skill_Seekers)
- [**google表格提示詞資料庫，我係統性收集和製作的幾百個適用於各個場景的使用者提示詞和系統提示詞線上表格**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=2093180351#gid=2093180351&range=A1)
- [**系統提示詞收集倉庫**](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)
- [**prompts-library 提示詞庫xlsx與md資料夾互轉工具與使用說明，有幾百個適用於各個領域的提示詞與元提示詞**](./libs/external/prompts-library/)
- [**coding_prompts我收集和製作的幾十個vibecoding適用的提示詞**](./prompts/coding_prompts/)
- [**程式碼組織.md**](./documents/程式碼組織.md)
- [**關於手機ssh任意位置連結本地計算機，基於frp實現的方法.md**](./documents/關於手機ssh任意位置連結本地計算機，基於frp實現的方法.md)
- [**工具集.md**](./documents/工具集.md)
- [**程式設計之道.md**](./documents/程式設計之道.md)
- [**膠水程式設計.md**](./documents/膠水程式設計.md)
- [**gluecoding.md**](./documents/gluecoding.md)
- [**CONTRIBUTING.md**](./CONTRIBUTING.md)
- [**CODE_OF_CONDUCT.md**](./CODE_OF_CONDUCT.md)
- [**系統提示詞構建原則.md**](./documents/系統提示詞構建原則.md) - 深入探討構建高效、可靠AI系統提示詞的核心原則、溝通互動、任務執行、編碼規範與安全防護等全方位指南。
- [**系統架構視覺化生成Mermaid**](./prompts/coding_prompts/系統架構視覺化生成Mermaid.md) - 根據專案直接生成 .mmd 匯入思維導圖網站直觀看架構圖，序列圖等等
- [**開發經驗.md**](./documents/開發經驗.md) - 包含變數命名、檔案結構、編碼規範、系統架構原則、微服務、Redis和訊息佇列等開發經驗與專案規範的詳細整理。
- [**vibe-coding-經驗收集.md**](./documents/vibe-coding-經驗收集.md) - AI開發最佳實踐與系統提示詞最佳化技巧的經驗收集。
- [**通用專案架構模板.md**](./documents/通用專案架構模板.md) - 提供了多種專案型別的標準目錄結構、核心設計原則、最佳實踐建議及技術選型參考。
- [**auggie-mcp 詳細配置文件**](./documents/auggie-mcp配置文件.md) - augment上下文引擎mcp，非常好用。
- [**system_prompts/**](./prompts/system_prompts/) - AI開發系統提示詞集合，包含多版本開發規範與思維框架（1-8號配置）。
  - `1/CLAUDE.md` - 開發者行為準則與工程規範
  - `2/CLAUDE.md` - ultrathink模式與架構視覺化規範
  - `3/CLAUDE.md` - 思維創作哲學與執行確認機制
  - `4/CLAUDE.md` - Linus級工程師服務認知架構
  - `5/CLAUDE.md` - 頂級程式設計師思維框架與程式碼品味
  - `6/CLAUDE.md` - 綜合版本，整合所有最佳實踐
  - `7/CLAUDE.md` - 推理與規劃智慧體，專職複雜任務分解與高可靠決策支援
  - `8/CLAUDE.md` - 最新綜合版本，頂級程式設計師服務Linus級工程師，包含完整元規則與認知架構
  - `9/CLAUDE.md` - 失敗的簡化版本，效果不行
  - `10/CLAUDE.md` - 最新綜合版本，加入了augment上下文引擎的使用規範與要求

---

### 專案目錄結構概覽

本專案 `vibe-coding-cn` 的核心結構主要圍繞知識管理、AI 提示詞的組織與自動化展開。以下是經過整理和簡化的目錄樹及各部分說明：

```
.
├── CODE_OF_CONDUCT.md           # 社群行為準則，規範貢獻者行為。
├── CONTRIBUTING.md              # 貢獻指南，說明如何為本專案做出貢獻。
├── GEMINI.md                    # AI 助手的上下文文件，包含專案概述、技術棧和檔案結構。
├── LICENSE                      # 開源許可證檔案。
├── Makefile                     # 專案自動化指令碼，用於程式碼檢查、構建等。
├── README.md                    # 專案主文件，包含專案概覽、使用指南、資源連結等。
├── .gitignore                   # Git 忽略檔案。
├── AGENTS.md                    # AI 代理相關的文件或配置。
├── CLAUDE.md                    # AI 助手的核心行為準則或配置。
│
├── backups/                     # 專案備份指令碼。
│   ├── gz/                      # 備份檔案存放目錄。
│   ├── 一鍵備份.sh                # 一鍵執行備份的 Shell 指令碼。
│   └── 快速備份.py                # 實際執行邏輯的 Python 指令碼。
│
├── documents/                   # 存放各類說明文件、經驗總結和配置詳細說明。
│   ├── auggie-mcp配置文件.md      # Augment 上下文引擎配置文件。
│   ├── 程式碼組織.md                # 程式碼組織與結構相關文件。
│   ├── ... (其他文件)
│
├── libs/                        # 通用庫程式碼，用於專案內部模組化。
│   ├── common/                  # 通用功能模組。
│   │   ├── models/              # 模型定義。
│   │   │   └── __init__.py
│   │   └── utils/               # 工具函式。
│   │       └── backups/         # 內部備份工具。
│   ├── database/                # 資料庫相關模組。
│   │   └── .gitkeep             # 佔位檔案，確保目錄被 Git 跟蹤。
│   └── external/                # 外部整合模組。
│       ├── my-nvim/             # 使用者的 Neovim 配置。
│       ├── prompts-library/     # 提示詞庫管理工具（Excel-Markdown 轉換）。
│       │   ├── main.py          # 提示詞庫管理工具主入口。
│       │   ├── scripts/         # 包含 Excel 與 Markdown 互轉指令碼和配置。
│       │   ├── prompt_excel/    # 存放 Excel 格式的原始提示詞資料。
│       │   ├── prompt_docs/     # 存放從 Excel 轉換而來的 Markdown 提示詞文件。
│       │   └── ... (其他 prompts-library 內部檔案)
│       └── XHS-image-to-PDF-conversion/ # 小紅書圖片轉PDF工具。
│
├── prompts/                     # 集中存放所有型別的 AI 提示詞。
│   ├── assistant_prompts/       # 輔助類提示詞。
│   ├── coding_prompts/          # 專門用於程式設計和程式碼生成相關的提示詞集合。
│   │   └── ... (具體程式設計提示詞檔案)
│   │
│   ├── system_prompts/          # AI 系統級提示詞，用於設定 AI 行為和框架。
│   │   └── ... (其他系統提示詞)
│   │
│   └── user_prompts/            # 使用者自定義或常用提示詞。
│       ├── ASCII圖生成.md         # ASCII 藝術圖生成提示詞。
│       ├── 資料管道.md            # 資料管道處理提示詞。
│       └── ... (其他使用者提示詞)
│
├── skills/                      # 集中存放所有型別的 skills 技能。
    ├── claude-skills            # 生成 SKILL 的元 SKILL
    │   ├── SKILL.md
    │   └── ... (其他)
    └── ... (與其他 skill)
```
---

## 🖼️ 概覽與演示

一句話：Vibe Coding = **規劃驅動 + 上下文固定 + AI 結對執行**，讓「從想法到可維護程式碼」變成一條可審計的流水線，而不是一團無法迭代的巨石檔案。

**你能得到**
- 成體系的提示詞工具鏈：`prompts/system_prompts/` 約束 AI 行為邊界，`prompts/coding_prompts/` 提供需求澄清、計劃、執行的全鏈路指令碼。
- 閉環交付路徑：需求 → 上下文文件 → 實施計劃 → 分步實現 → 自測 → 進度記錄，全程可覆盤、可移交。
---

## ⚙️ 架構與工作流程

核心資產對映：
```
prompts/
  coding_prompts/        # 需求澄清、計劃、執行鏈的核心提示詞
  system_prompts/        # 約束 AI 行為邊界的系統級提示詞
  assistant_prompts/     # 輔助/配合型提示
  user_prompts/          # 可複用的使用者側提示詞
  prompts-library/       # Excel↔Markdown 提示詞轉換與索引工具
documents/
  程式碼組織.md, 通用專案架構模板.md, 開發經驗.md, 系統提示詞構建原則.md 等知識庫
backups/
  一鍵備份.sh, 快速備份.py  # 本地/遠端快照指令碼
```

```mermaid
graph TB
  %% GitHub 相容簡化版（僅使用基礎語法）

  subgraph ext_layer[外部系統與資料來源層]
    ext_contrib[社群貢獻者]
    ext_sheet[Google 表格 / 外部表格]
    ext_md[外部 Markdown 提示詞]
    ext_api[預留：其他資料來源 / API]
    ext_contrib --> ext_sheet
    ext_contrib --> ext_md
    ext_api --> ext_sheet
  end

  subgraph ingest_layer[資料接入與採集層]
    excel_raw[prompt_excel/*.xlsx]
    md_raw[prompt_docs/外部MD輸入]
    excel_to_docs[prompts-library/scripts/excel_to_docs.py]
    docs_to_excel[prompts-library/scripts/docs_to_excel.py]
    ingest_bus[標準化資料幀]
    ext_sheet --> excel_raw
    ext_md --> md_raw
    excel_raw --> excel_to_docs
    md_raw --> docs_to_excel
    excel_to_docs --> ingest_bus
    docs_to_excel --> ingest_bus
  end

  subgraph core_layer[資料處理與智慧決策層 / 核心]
    ingest_bus --> validate[欄位校驗與規範化]
    validate --> transform[格式對映轉換]
    transform --> artifacts_md[prompt_docs/規範MD]
    transform --> artifacts_xlsx[prompt_excel/匯出XLSX]
    orchestrator[main.py · scripts/start_convert.py] --> validate
    orchestrator --> transform
  end

  subgraph consume_layer[執行與消費層]
    artifacts_md --> catalog_coding[prompts/coding_prompts]
    artifacts_md --> catalog_system[prompts/system_prompts]
    artifacts_md --> catalog_assist[prompts/assistant_prompts]
    artifacts_md --> catalog_user[prompts/user_prompts]
    artifacts_md --> docs_repo[documents/*]
    artifacts_md --> new_consumer[預留：其他下游渠道]
    catalog_coding --> ai_flow[AI 結對程式設計流程]
    ai_flow --> deliverables[專案上下文 / 計劃 / 程式碼產出]
  end

  subgraph ux_layer[使用者互動與介面層]
    cli[CLI: python main.py] --> orchestrator
    makefile[Makefile 任務封裝] --> cli
    readme[README.md 使用指南] --> cli
  end

  subgraph infra_layer[基礎設施與橫切能力層]
    git[Git 版本控制] --> orchestrator
    backups[backups/一鍵備份.sh · backups/快速備份.py] --> artifacts_md
    deps[requirements.txt · scripts/requirements.txt] --> orchestrator
    config[prompts-library/scripts/config.yaml] --> orchestrator
    monitor[預留：日誌與監控] --> orchestrator
  end
```

---

<details>
<summary>📈 效能基準 (可選)</summary>

本倉庫定位為「流程與提示詞」而非效能型程式碼庫，建議跟蹤下列可觀測指標（當前主要依賴人工記錄，可在 `progress.md` 中打分/留痕）：

| 指標 | 含義 | 當前狀態/建議 |
|:---|:---|:---|
| 提示命中率 | 一次生成即滿足驗收的比例 | 待記錄；每個任務完成後在 progress.md 記 0/1 |
| 週轉時間 | 需求 → 首個可執行版本所需時間 | 錄屏時標註時間戳，或用 CLI 定時器統計 |
| 變更可覆盤度 | 是否同步更新上下文/進度/備份 | 透過手工更新；可在 backups 指令碼中加入 git tag/快照 |
| 例程覆蓋 | 是否有最小可執行示例/測試 | 建議每個示例專案保留 README+測試用例 |

</details>

---

## 🗺️ 路線圖

```mermaid
gantt
    title 專案發展路線圖
    dateFormat YYYY-MM
    section 近期 (2025)
    補全演示GIF與示例專案: active, 2025-12, 15d
    prompts 索引自動生成指令碼: 2025-12, 10d
    section 中期 (2026 Q1)
    一鍵演示/驗證 CLI 工作流: 2026-01, 15d
    備份指令碼增加快照與校驗: 2026-01, 10d
    section 遠期 (2026 Q1-Q2)
    模板化示例專案集: 2026-02, 20d
    多模型對比與評估基線: 2026-02, 20d
```

---

## 🚀 入門指南（這裡是原作者的，不是我寫的，我更新了一下我認為最好的模型）
要開始 Vibe Coding，你只需要以下兩種工具之一：
- **Claude Opus 4.5**，在 Claude Code 中使用
- **gpt-5.1-codex.1-codex (xhigh)**，在 Codex CLI 中使用

本指南同時適用於 CLI 終端版本和 VSCode 擴充套件版本（Codex 和 Claude Code 都有擴充套件，且介面更新）。

*(注：本指南早期版本使用的是 **Grok 3**，後來切換到 **Gemini 2.5 Pro**，現在我們使用的是 **Claude 4.5**（或 **gpt-5.1-codex.1-codex (xhigh)**）)*

*(注2：如果你想使用 Cursor，請檢視本指南的 [1.1 版本](https://github.com/EnzeD/vibe-coding/tree/1.1.1)，但我們認為它目前不如 Codex CLI 或 Claude Code 強大)*

---

<details>
<summary><strong>⚙️ 完整設定流程</strong></summary>

<details>
<summary><strong>1. 遊戲設計文件（Game Design Document）</strong></summary>

- 把你的遊戲創意交給 **gpt-5.1-codex** 或 **Claude Opus 4.5**，讓它生成一份簡潔的 **遊戲設計文件**，格式為 Markdown，檔名為 `game-design-document.md`。
- 自己審閱並完善，確保與你的願景一致。初期可以很簡陋，目標是給 AI 提供遊戲結構和意圖的上下文。不要過度設計，後續會迭代。
</details>

<details>
<summary><strong>2. 技術棧與 <code>CLAUDE.md</code> / <code>Agents.md</code></strong></summary>

- 讓 **gpt-5.1-codex** 或 **Claude Opus 4.5** 為你的遊戲推薦最合適的技術棧（例如：多人3D遊戲用 ThreeJS + WebSocket），儲存為 `tech-stack.md`。
  - 要求它提出 **最簡單但最健壯** 的技術棧。
- 在終端中開啟 **Claude Code** 或 **Codex CLI**，使用 `/init` 命令，它會讀取你已建立的兩個 .md 檔案，生成一套規則來正確引導大模型。
- **關鍵：一定要審查生成的規則。** 確保規則強調 **模組化**（多檔案）和禁止 **單體巨檔案**（monolith）。可能需要手動修改或補充規則。
  - **極其重要：** 某些規則必須設為 **"Always"**（始終應用），確保 AI 在生成任何程式碼前都強制閱讀。例如新增以下規則並標記為 "Always"：
    > ```
    > # 重要提示：
    > # 寫任何程式碼前必須完整閱讀 memory-bank/@architecture.md（包含完整資料庫結構）
    > # 寫任何程式碼前必須完整閱讀 memory-bank/@game-design-document.md
    > # 每完成一個重大功能或里程碑後，必須更新 memory-bank/@architecture.md
    > ```
  - 其他（非 Always）規則要引導 AI 遵循你技術棧的最佳實踐（如網路、狀態管理等）。
  - *如果想要程式碼最乾淨、專案最最佳化，這一整套規則設定是強制性的。*
</details>

<details>
<summary><strong>3. 實施計劃（Implementation Plan）</strong></summary>

- 將以下內容提供給 **gpt-5.1-codex** 或 **Claude Opus 4.5**：
  - 遊戲設計文件（`game-design-document.md`）
  - 技術棧推薦（`tech-stack.md`）
- 讓它生成一份詳細的 **實施計劃**（Markdown 格式），包含一系列給 AI 開發者的分步指令。
  - 每一步要小而具體。
  - 每一步都必須包含驗證正確性的測試。
  - 嚴禁包含程式碼——只寫清晰、具體的指令。
  - 先聚焦於 **基礎遊戲**，完整功能後面再加。
</details>

<details>
<summary><strong>4. 記憶庫（Memory Bank）</strong></summary>

- 新建專案資料夾，並在 VSCode 中開啟。
- 在專案根目錄下建立子資料夾 `memory-bank`。
- 將以下檔案放入 `memory-bank`：
  - `game-design-document.md`
  - `tech-stack.md`
  - `implementation-plan.md`
  - `progress.md`（新建一個空檔案，用於記錄已完成步驟）
  - `architecture.md`（新建一個空檔案，用於記錄每個檔案的作用）
</details>

</details>

<details>
<summary><strong>🎮 Vibe Coding 開發基礎遊戲</strong></summary>

現在進入最爽的階段！

<details>
<summary><strong>確保一切清晰</strong></summary>

- 在 VSCode 擴充套件中開啟 **Codex** 或 **Claude Code**，或者在專案終端啟動 Claude Code / Codex CLI。
- 提示詞：閱讀 `/memory-bank` 裡所有文件，`implementation-plan.md` 是否完全清晰？你有哪些問題需要我澄清，讓它對你來說 100% 明確？
- 它通常會問 9-10 個問題。全部回答完後，讓它根據你的回答修改 `implementation-plan.md`，讓計劃更完善。
</details>

<details>
<summary><strong>你的第一個實施提示詞</strong></summary>

- 開啟 **Codex** 或 **Claude Code**（擴充套件或終端）。
- 提示詞：閱讀 `/memory-bank` 所有文件，然後執行實施計劃的第 1 步。我會負責跑測試。在我驗證測試透過前，不要開始第 2 步。驗證通過後，開啟 `progress.md` 記錄你做了什麼供後續開發者參考，再把新的架構洞察新增到 `architecture.md` 中解釋每個檔案的作用。
- **永遠** 先用 "Ask" 模式或 "Plan Mode"（Claude Code 中按 `shift+tab`），確認滿意後再讓 AI 執行該步驟。
- **極致 Vibe：** 安裝 [Superwhisper](https://superwhisper.com)，用語音隨便跟 Claude 或 gpt-5.1-codex 聊天，不用打字。
</details>

<details>
<summary><strong>工作流</strong></summary>

- 完成第 1 步後：
  - 把改動提交到 Git（不會用就問 AI）。
  - 新建聊天（`/new` 或 `/clear`）。
  - 提示詞：閱讀 memory-bank 所有檔案，閱讀 progress.md 瞭解之前的工作進度，然後繼續實施計劃第 2 步。在我驗證測試前不要開始第 3 步。
- 重複此流程，直到整個 `implementation-plan.md` 全部完成。
</details>

</details>

<details>
<summary><strong>✨ 新增細節功能</strong></summary>

恭喜！你已經做出了基礎遊戲！可能還很粗糙、缺少功能，但現在可以盡情實驗和打磨了。
- 想要霧效、後期處理、特效、音效？更好的飛機/汽車/城堡？絕美天空？
- 每增加一個主要功能，就新建一個 `feature-implementation.md`，寫短步驟+測試。
- 繼續增量式實現和測試。

</details>

<details>
<summary><strong>🐞 修復 Bug 與卡殼情況</strong></summary>

<details>
<summary><strong>常規修復</strong></summary>

- 如果某個提示詞失敗或搞崩了專案：
  - Claude Code 用 `/rewind` 回退；用 gpt-5.1-codex 的話多提交 git，需要時 reset。
- 報錯處理：
  - **JavaScript 錯誤：** 開啟瀏覽器控制檯（F12），複製錯誤，貼給 AI；視覺問題截圖發給它。
  - **懶人方案：** 安裝 [BrowserTools](https://browsertools.agentdesk.ai/installation)，自動複製錯誤和截圖。
</details>

<details>
<summary><strong>疑難雜症</strong></summary>

- 實在卡住：
  - 回退到上一個 git commit（`git reset`），換新提示詞重試。
- 極度卡殼：
  - 用 [RepoPrompt](https://repoprompt.com/) 或 [uithub](https://uithub.com/) 把整個程式碼庫合成一個檔案，然後丟給 **gpt-5.1-codex 或 Claude** 求救。
</details>

</details>

<details>
<summary><strong>💡 技巧與竅門</strong></summary>

<details>
<summary><strong>Claude Code & Codex 使用技巧</strong></summary>

- **終端版 Claude Code / Codex CLI：** 在 VSCode 終端裡執行，能直接看 diff、喂上下文，不用離開工作區。
- **Claude Code 的 `/rewind`：** 迭代跑偏時一鍵回滾到之前狀態。
- **自定義命令：** 建立像 `/explain $引數` 這樣的快捷命令，觸發提示詞：“深入分析程式碼，徹底理解 $引數 是怎麼工作的。理解完告訴我，我再給你任務。” 讓模型先拉滿上下文再改程式碼。
- **清理上下文：** 經常用 `/clear` 或 `/compact`（保留歷史對話）。
- **省時大法（風險自負）：** 用 `claude --dangerously-skip-permissions` 或 `codex --yolo`，徹底關閉確認彈窗。
</details>

<details>
<summary><strong>其他實用技巧</strong></summary>

- **小修改：** 用 gpt-5.1-codex (medium)
- **寫頂級營銷文案：** 用 Opus 4.1
- **生成優秀 2D 精靈圖：** 用 ChatGPT + Nano Banana
- **生成音樂：** 用 Suno
- **生成音效：** 用 ElevenLabs
- **生成影片：** 用 Sora 2
- **提升提示詞效果：**
  - 加一句：“慢慢想，不著急，重要的是嚴格按我說的做，執行完美。如果我表達不夠精確請提問。”
  - 在 Claude Code 中觸發深度思考的關鍵詞強度：`think` < `think hard` < `think harder` < `ultrathink`。
</details>

</details>

<details>
<summary><strong>❓ 常見問題解答 (FAQ)</strong></summary>

- **Q: 我在做應用不是遊戲，這個流程一樣嗎？**
  - **A:** 基本完全一樣！把 GDD 換成 PRD（產品需求文件）即可。你也可以先用 v0、Lovable、Bolt.new 快速原型，再把程式碼搬到 GitHub，然後克隆到本地用本指南繼續開發。

- **Q: 你那個空戰遊戲的飛機模型太牛了，但我一個提示詞做不出來！**
  - **A:** 那不是一個提示詞，是 ~30 個提示詞 + 專門的 `plane-implementation.md` 檔案引導的。用精準指令如“在機翼上為副翼切出空間”，而不是“做一個飛機”這種模糊指令。

- **Q: 為什麼現在 Claude Code 或 Codex CLI 比 Cursor 更強？**
  - **A:** 完全看個人喜好。我們強調的是：Claude Code 能更好發揮 Claude Opus 4.5 的實力，Codex CLI 能更好發揮 gpt-5.1-codex 的實力，而 Cursor 對這兩者的利用都不如原生終端版。終端版還能在任意 IDE、使用 SSH 遠端伺服器等場景工作，自定義命令、子代理、鉤子等功能也能長期大幅提升開發質量和速度。最後，即使你只是低配 Claude 或 ChatGPT 訂閱，也完全夠用。

- **Q: 我不會搭建多人遊戲的伺服器怎麼辦？**
  - **A:** 問你的 AI。

</details>

---

## 📞 聯絡方式

GitHub: https://github.com/tukuaiai

推特：https://x.com/123olp

telegram：https://t.me/desci0

telegram交流群：https://t.me/glue_coding

telegram頻道：https://t.me/tradecat_ai_channel

郵箱（不一定能及時看到）：tukuai.ai@gmail.com

---

## ✨ 贊助地址

救救孩子！！！錢包被ai們榨乾了，求讓孩子蹭蹭會員求求求求求求求求求了（可以tg或者x聯絡我）🙏🙏🙏

**Tron (TRC20)**: `TQtBXCSTwLFHjBqTS4rNUp7ufiGx51BRey`

**Solana**: `HjYhozVf9AQmfv7yv79xSNs6uaEU5oUk2USasYQfUYau`

**Ethereum (ERC20)**: `0xa396923a71ee7D9480b346a17dDeEb2c0C287BBC`

**BNB Smart Chain (BEP20)**: `0xa396923a71ee7D9480b346a17dDeEb2c0C287BBC`

**Bitcoin**: `bc1plslluj3zq3snpnnczplu7ywf37h89dyudqua04pz4txwh8z5z5vsre7nlm`

**Sui**: `0xb720c98a48c77f2d49d375932b2867e793029e6337f1562522640e4f84203d2e`

**幣安uid支付**: `572155580`

---

### ✨ 貢獻者們

感謝所有為本專案做出貢獻的開發者！

<a href="https://github.com/tukuaiai/vibe-coding-cn/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=tukuaiai/vibe-coding-cn" />
  <img src="https://contrib.rocks/image?repo=EnzeD/vibe-coding" />
</a>

<p>特別鳴謝以下成員的寶貴貢獻 (排名不分先後):<br/>
<a href="https://x.com/shao__meng">@shao__meng</a> | 
<a href="https://x.com/0XBard_thomas">@0XBard_thomas</a> | 
<a href="https://x.com/Pluvio9yte">@Pluvio9yte</a> | 
<a href="https://x.com/xDinoDeer">@xDinoDeer</a>
</p>

---

## 🤝 參與貢獻

我們熱烈歡迎各種形式的貢獻！如果您對本專案有任何想法或建議，請隨時開啟一個 [Issue](https://github.com/tukuaiai/vibe-coding-cn/issues) 或提交一個 [Pull Request](https://github.com/tukuaiai/vibe-coding-cn/pulls)。

在您開始之前，請花點時間閱讀我們的 [**貢獻指南 (CONTRIBUTING.md)**](CONTRIBUTING.md) 和 [**行為準則 (CODE_OF_CONDUCT.md)**](CODE_OF_CONDUCT.md)。

---

## 📜 許可證

本專案採用 [MIT](LICENSE) 許可證。

---

<div align="center">

**如果這個專案對您有幫助，請不要吝嗇您的 Star ⭐！**

## Star History

<a href="https://www.star-history.com/#tukuaiai/vibe-coding-cn&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=tukuaiai/vibe-coding-cn&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=tukuaiai/vibe-coding-cn&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=tukuaiai/vibe-coding-cn&type=date&legend=top-left" />
 </picture>
</a>

---

**Made with ❤️ and a lot of ☕ by [tukuaiai](https://github.com/tukuaiai),[Nicolas Zullo](https://x.com/NicolasZu)and [123olp](https://x.com/123olp)**

[⬆ 回到頂部](#vibe-coding-至尊超級終極無敵指南-V114514)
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

---

<!--
  徽章區域 (BADGES)
-->
<p>
  <a href="https://github.com/tukuaiai/vibe-coding-cn/actions"><img src="https://img.shields.io/github/actions/workflow/status/tukuaiai/vibe-coding-cn/main.yml?style=for-the-badge" alt="構建狀態"></a>
  <a href="https://github.com/tukuaiai/vibe-coding-cn/releases"><img src="https://img.shields.io/github/v/release/tukuaiai/vibe-coding-cn?style=for-the-badge" alt="最新版本"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/tukuaiai/vibe-coding-cn?style=for-the-badge" alt="許可證"></a>
  <a href="https://github.com/tukuaiai/vibe-coding-cn"><img src="https://img.shields.io/github/languages/top/tukuaiai/vibe-coding-cn?style=for-the-badge" alt="主要語言"></a>
  <a href="https://github.com/tukuaiai/vibe-coding-cn"><img src="https://img.shields.io/github/languages/code-size/tukuaiai/vibe-coding-cn?style=for-the-badge" alt="程式碼大小"></a>
  <a href="https://github.com/tukuaiai/vibe-coding-cn/graphs/contributors"><img src="https://img.shields.io/github/contributors/tukuaiai/vibe-coding-cn?style=for-the-badge" alt="貢獻者"></a>
  <a href="https://t.me/glue_coding"><img src="https://img.shields.io/badge/chat-telegram-blue?style=for-the-badge&logo=telegram" alt="交流群"></a>
</p>

[📚 相關文件](#-相關文件)
[🚀 入門指南](#-入門指南)
[⚙️ 完整設定流程](#️-完整設定流程)
[📞 聯絡方式](#-聯絡方式)
[✨ 贊助地址](#-贊助地址)
[🤝 參與貢獻](#-參與貢獻)


</div>

---

## 🖼️ 概覽

**Vibe Coding** 是一個與 AI 結對程式設計的終極工作流程，旨在幫助開發者絲滑地將想法變為現實。本指南詳細介紹了從專案構思、技術選型、實施規劃到具體開發、除錯和擴充套件的全過程，強調以**規劃驅動**和**模組化**為核心，避免讓 AI 失控導致專案混亂。

> **核心理念**: *規劃就是一切。* 謹慎讓 AI 自主規劃，否則你的程式碼庫會變成一團無法管理的亂麻。

## 🧭 道

* **凡是 ai 能做的，就不要人工做**
* **一切問題問 ai**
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

- [**Claude Opus 4.5**](https://claude.ai/new)，在 Claude Code 中使用 很貴，但是尼區ios訂閱要便宜幾百人民幣，快+效果好，頂中頂中頂，有 cli 和 ide 外掛
- [**gpt-5.1-codex.1-codex (xhigh)**](https://chatgpt.com/codex/)，在 Codex CLI 中使用，頂中頂，除了慢其他沒得挑，大專案複雜邏輯唯一解，買chatgpt會員就能用，有 cli 和 ide 外掛
- [**Droid**](https://factory.ai/news/terminal-bench)，這個裡面的 Claude Opus 4.5比 Claude Code 還強，頂，有 cli
- [**Kiro**](https://kiro.dev/)，這個裡面的 Claude Opus 4.5 現在免費，就是cli有點拉，看不到正在執行的情況有客戶端和 cli
- [**gemini**](https://geminicli.com/)，目前免費用，幹髒活，用 Claude Code 或者 codex 寫好的指令碼，拿他來執行可以，整理文件和找思路就它了有客戶端和 cli
- [**antigravity**](https://antigravity.google/)，谷歌的，可以免費用 Claude Opus 4.5 和 gemini 3.0 pro 大善人
- [**aistudio**](https://aistudio.google.com/prompts/new_chat)，谷歌家的，免費用 gemini 3.0 pro 和 Nano Banana
- [**gemini-enterprise**](https://cloud.google.com/gemini-enterprise)，谷歌企業版，現在能免費用 Nano Banana pro
- [**augment**](https://app.augmentcode.com/)，它的上下文引擎和提示詞最佳化按鈕真的神中神中神，小白就用它就行了，點選按鈕自動幫你寫好提示詞，懶人必備
- [**cursor**](https://cursor.com/)，很多人用哈哈
- [**Windsurf**](https://windsurf.com/)，新使用者有免費額度
- [**GitHub Copilot**](https://github.com/features/copilot)，沒用過
- [**kimik2**](https://www.kimi.com/)，國產，還行，幹髒活寫簡單任務用，之前2r一個key，一週1024次呼叫挺爽
- [**GLM**](https://bigmodel.cn/)，國產，聽說很強，聽說和 Claude Sonnet 4 差不多？
- [**Qwen**](https://qwenlm.github.io/qwen-code-docs/zh/cli/)，國產阿里的，cli有免費額度
- [**提示詞庫，直接複製貼上即可使用**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=2093180351#gid=2093180351&range=A1)
- [**其他程式設計工具的系統提示詞學習庫**](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)
- [**Skills製作器（ ai 你下好之後讓 ai 用這個倉庫按照你的需求生成 Skills 即可）**](https://github.com/yusufkaraaslan/Skill_Seekers)
- [**元提示詞，生成提示詞的提示詞**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=1770874220#gid=1770874220)
- [**通用專案架構模板；這個就是框架，複製給ai一鍵搭好目錄結構**](./documents/通用專案架構模板.md) - 提供了多種專案型別的標準目錄結構、核心設計原則、最佳實踐建議及技術選型參考。
- [**augment提示詞最佳化器**](https://app.augmentcode.com/)，這個提示詞最佳化是真的好用，強烈強烈強烈強烈強烈強烈強烈強烈強烈強烈強烈強烈推薦
- [**思維導圖神器，讓ai生成專案架構的.mmd圖複製到這個裡面就能視覺化檢視啦，，提示詞在下面的“系統架構視覺化生成Mermaid”裡面**](https://www.mermaidchart.com/)
- [**notebooklm，資料ai解讀和技術文件放這裡可以，聽音訊看思維導圖和 Nano Banana 生成的圖片什麼的**](https://notebooklm.google.com/)
- [**zread，ai讀倉庫神器，複製github倉庫連結進去就能分析，減少用輪子的工作量了**](https://zread.ai/)

---

## 📚 相關文件/資源

- [**vibecoding交流群**](https://t.me/glue_coding)
- [**我的頻道**](https://t.me/tradecat_ai_channel)
- [**小登論道：我的學習經驗**](./documents/小登論道.md)
- [**程式設計書籍推薦**](./documents/程式設計書籍推薦.md)
- [**Skills生成器，把任何資料轉agent的Skills（技能）**](https://github.com/yusufkaraaslan/Skill_Seekers)
- [**google表格提示詞資料庫，我係統性收集和製作的幾百個適用於各個場景的使用者提示詞和系統提示詞線上表格**](https://docs.google.com/spreadsheets/d/1ngoQOhJqdguwNAilCl1joNwTje7FWWN9WiI2bo5VhpU/edit?gid=2093180351#gid=2093180351&range=A1)
- [**系統提示詞收集倉庫**](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools)
- [**prompts-library 提示詞庫xlsx與md資料夾互轉工具與使用說明，有幾百個適用於各個領域的提示詞與元提示詞**](./prompts-library/)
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

## ✉️ 聯絡方式

- **GitHub**: [tukuaiai](https://github.com/tukuaiai)
- **Telegram**: [@desci0](https://t.me/desci0)
- **X (Twitter)**: [@123olp](https://x.com/123olp)
- **Email**: `tukuai.ai@gmail.com`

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
├── documents/                   # 存放各類說明文件、經驗總結和配置詳細說明。
│   ├── auggie-mcp配置文件.md      # Augment 上下文引擎配置文件。
│   ├── 程式碼組織.md                # 程式碼組織與結構相關文件。
│   ├── ... (其他文件)
│
├── libs/                        # 通用庫程式碼，用於專案內部模組化。
│   ├── common/                  # 通用功能模組。
│   │   ├── __init__.py          # Python 包初始化檔案。
│   │   ├── models/              # 模型定義。
│   │   │   └── __init__.py
│   │   └── utils/               # 工具函式。
│   │       └── __init__.py
│   ├── database/                # 資料庫相關模組。
│   │   └── .gitkeep             # 佔位檔案，確保目錄被 Git 跟蹤。
│   └── external/                # 外部整合模組。
│       └── .gitkeep             # 佔位檔案，確保目錄被 Git 跟蹤。
│
├── prompts/                     # 集中存放所有型別的 AI 提示詞。
│   ├── assistant_prompts/       # 輔助類提示詞。
│   ├── coding_prompts/          # 專門用於程式設計和程式碼生成相關的提示詞集合。
│   │   ├── ... (具體程式設計提示詞檔案)
│   │
│   ├── prompts-library/         # 提示詞庫管理工具（Excel-Markdown 轉換）
│   │   ├── main.py              # 提示詞庫管理工具主入口。
│   │   ├── scripts/             # 包含 Excel 與 Markdown 互轉指令碼和配置。
│   │   ├── prompt_excel/        # 存放 Excel 格式的原始提示詞資料。
│   │   ├── prompt_docs/         # 存放從 Excel 轉換而來的 Markdown 提示詞文件。
│   │   ├── ... (其他 prompts-library 內部檔案)
│   │
│   ├── system_prompts/          # AI 系統級提示詞，用於設定 AI 行為和框架。
│   │   ├── CLAUDE.md/           # （注意：此路徑下檔案和目錄同名，可能需使用者確認）
│   │   ├── ... (其他系統提示詞)
│   │
│   └── user_prompts/            # 使用者自定義或常用提示詞。
│       ├── ASCII圖生成.md         # ASCII 藝術圖生成提示詞。
│       ├── 資料管道.md            # 資料管道處理提示詞。
│       ├── ... (其他使用者提示詞)
│
└── backups/                     # 專案備份指令碼。
    ├── 一鍵備份.sh                # 一鍵執行備份的 Shell 指令碼。
    └── 快速備份.py                # 實際執行邏輯的 Python 指令碼。
```

---

## 🖼️ 概覽與演示

一句話：Vibe Coding = **規劃驅動 + 上下文固定 + AI 結對執行**，讓「從想法到可維護程式碼」變成一條可審計的流水線，而不是一團無法迭代的巨石檔案。

**你能得到**
- 成體系的提示詞工具鏈：`prompts/system_prompts/` 約束 AI 行為邊界，`prompts/coding_prompts/` 提供需求澄清、計劃、執行的全鏈路指令碼。
- 閉環交付路徑：需求 → 上下文文件 → 實施計劃 → 分步實現 → 自測 → 進度記錄，全程可覆盤、可移交。
- 共享記憶庫：在 `memory-bank/`（或你的等價目錄）同步 `project-context.md`、`progress.md` 等，讓人類與 AI 共用同一真相源。

**3 分鐘 CLI 演示（在 Codex CLI / Claude Code 中按順序執行即可）**
1) 複製你的需求，載入 `prompts/coding_prompts/(1,1)_#_📘_專案上下文文件生成_·_工程化_Prompt（專業最佳化版）.md` 生成 `project-context.md`。
2) 載入 `prompts/coding_prompts/(3,1)_#_流程標準化.md`，得到可執行的實施計劃與每步驗收方式。
3) 使用 `prompts/coding_prompts/(5,1)_{content#_🚀_智慧需求理解與研發導航引擎（Meta_R&D_Navigator_·.md` 驅動 AI 按計劃寫程式碼；每完成一項就更新 `progress.md` 並執行計劃中的測試或 `make test`。

**錄屏要點（便於替換成 GIF）**
- 畫面 1：貼上需求 → 自動生成上下文文件。
- 畫面 2：生成實施計劃，勾選 3–5 個任務。
- 畫面 3：AI 寫出首個模組並跑通測試結果。
- 建議將錄屏儲存為 `documents/assets/vibe-coding-demo.gif`，再替換下方連結。

<p align="center">
  <img src="./documents/assets/vibe-coding-demo.gif" alt="Vibe Coding 三步演示" width="80%">
</p>

**演示劇本（文字版，可直接餵給 AI 使用）**
- 需求示例：幫我用 FastAPI 寫一個帶 Redis 快取的天氣查詢服務（含 Dockerfile 和基礎測試）。
- 提醒 AI：按上述 1→2→3 的 prompt 順序執行；每一步必須給出驗收指令；禁止生成單檔案巨石。
- 驗收標準：介面返回示例、`docker build` 與 `pytest` 全部透過；README 需補充使用說明與架構摘要。

> 想快速試水，把自己的需求原樣貼給 AI，按 1-2-3 的 prompt 串起來，就能得到可落地、可驗證、可維護的交付流程。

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

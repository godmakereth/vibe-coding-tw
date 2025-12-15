# 💡 AI 提示詞庫 (Prompts)

`prompts/` 存放本倉庫的提示詞資產：用 **系統提示詞** 約束 AI 的邊界與品味，用 **任務提示詞** 驅動「需求澄清 → 計劃 → 執行 → 覆盤」的開發流水線。

## 推薦使用路徑（從 0 到可控）

1. **先定邊界**：選擇一個系統提示詞版本（推薦 `v8` 或 `v10`）。
2. **再跑流程**：在具體任務裡按階段選用 `coding_prompts/`（澄清 / 計劃 / 執行 / 覆盤）。
3. **最後產品化**：當你在某領域反覆做同類工作，把「提示詞 + 資料」升級為 `skills/` 裡的 Skill（更可複用、更穩定）。

## 目錄結構（以倉庫真實目錄為準）

```
prompts/
├── README.md
├── coding_prompts/                 # 程式設計/研發提示詞（當前 41 個 .md）
│   ├── index.md                    # 自動生成的索引與版本矩陣（請勿手改）
│   ├── 標準化流程.md
│   ├── 專案上下文文件生成.md
│   ├── 智慧需求理解與研發導航引擎.md
│   └── ...
├── system_prompts/                 # 系統提示詞（CLAUDE 多版本 + 其他收集）
│   ├── CLAUDE.md/                  # 1~10 版本目錄（v9 目前僅佔位）
│   │   ├── 1/CLAUDE.md
│   │   ├── 2/CLAUDE.md
│   │   ├── ...
│   │   ├── 9/AGENTS.md             # v9 當前沒有 CLAUDE.md
│   │   └── 10/CLAUDE.md
│   └── ...
└── user_prompts/                   # 使用者自用/一次性提示詞
    ├── ASCII圖生成.md
    ├── 資料管道.md
    └── 專案變數與工具統一維護.md
```

## `system_prompts/`：系統級提示詞（先把 AI 變“可控”）

系統提示詞用於定義 **工作模式、程式碼品味、輸出格式、安全邊界**。目錄採用版本化結構：

- 路徑約定：`prompts/system_prompts/CLAUDE.md/<版本號>/CLAUDE.md`
- 推薦版本：
  - `v8`：綜合版，適合通用 Vibe Coding
  - `v10`：偏 Augment/上下文引擎的規範化約束
- 注意：`v9` 目錄目前僅佔位（無 `CLAUDE.md`）

## `coding_prompts/`：任務級提示詞（把流程跑通）

`coding_prompts/` 面向「一次任務」：從需求澄清、計劃拆解到交付與覆盤。建議把它當作工作流指令碼庫：

- **入口級**（新會話/新專案必用）
  - `專案上下文文件生成.md`：固化上下文，降低跨會話漂移
  - `智慧需求理解與研發導航引擎.md`：把模糊需求拆成可執行任務
- **交付級**（保證輸出可審計）
  - `標準化流程.md`：把“先做什麼、後做什麼”寫死，減少失控
  - `系統架構視覺化生成Mermaid.md`：把架構輸出成視覺化（圖勝千言）

### 關於 `index.md`（重要）

[`coding_prompts/index.md`](./coding_prompts/index.md) 是自動生成的索引（包含版本矩陣與跳轉連結），**不要手工編輯**。如果你批次增刪/調整版本，建議透過工具鏈生成索引再同步。

## `user_prompts/`：個人工作臺（不追求體系化）

放一些個人習慣、臨時腳手架提示詞，原則是 **能用、別爛、別汙染主庫**。

## 快速使用（複製即用）

```bash
# 檢視一個任務提示詞
sed -n '1,160p' prompts/coding_prompts/標準化流程.md

# 選定系統提示詞版本（建議先備份你當前的 CLAUDE.md）
cp prompts/system_prompts/CLAUDE.md/10/CLAUDE.md ./CLAUDE.md
```

## 維護與批次管理（可選）

如果你需要 Excel ↔ Markdown 的批次維護能力，倉庫內建了第三方工具：`libs/external/prompts-library/`。建議把它視為“提示詞資產的生產工具”，而把 `prompts/` 視為“日常開發的精選集”。

## 相關資源

- [`../skills/`](../skills/)：把高頻領域能力沉澱為 Skills（更強複用）
- [`../documents/`](../documents/)：方法論與最佳實踐（提示詞設計與工作流原則）
- [`../libs/external/prompts-library/`](../libs/external/prompts-library/)：提示詞 Excel ↔ Markdown 管理工具

# 🔌 libs/external：外部整合與第三方工具

`libs/external/` 用來收納第三方工具、外部依賴與整合模組。核心原則是：

- **儘量原樣保留**：避免“魔改後不可升級”
- **隔離依賴與風險**：外部工具的依賴不要汙染主倉庫
- **可追溯**：來源、許可證、用法要寫清楚

## 目錄結構

```
libs/external/
├── README.md
├── prompts-library/                 # 提示詞庫管理工具（Excel ↔ Markdown）
├── my-nvim/                         # Neovim 配置（含 nvim-config/）
├── XHS-image-to-PDF-conversion/     # 圖片合併 PDF 工具
└── .gitkeep
```

## 工具清單（入口與文件）

- `prompts-library/`：提示詞 Excel ↔ Markdown 批次互轉與索引生成（詳見 [`prompts-library/README.md`](./prompts-library/README.md)）
- `my-nvim/`：個人 Neovim 配置（詳見 [`my-nvim/README.md`](./my-nvim/README.md)）
- `XHS-image-to-PDF-conversion/`：圖片合併 PDF（詳見 [`XHS-image-to-PDF-conversion/README.md`](./XHS-image-to-PDF-conversion/README.md)）

## 新增外部工具（最小清單）

1. 建立目錄：`libs/external/<tool-name>/`
2. 必備檔案：`README.md`（用途/入口/依賴/輸入輸出）、許可證與來源說明（如 `LICENSE` / `SOURCE.md`）
3. 依賴約束：儘量使用工具自帶的虛擬環境/容器化方式，不影響倉庫其他部分
4. 文件同步：在本 README 增加一行工具說明，保證可發現性

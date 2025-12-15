# 📦 通用庫與外部整合 (libs)

`libs/` 用來放兩類東西：

1. **內部可複用的膠水程式碼**：小而穩、低耦合、可替換（`common/`）
2. **第三方工具與外部整合**：儘量保持原樣、只做最薄適配（`external/`）

`database/` 預留未來的資料持久化層（當前僅佔位）。

## 目錄結構

```
libs/
├── README.md
├── common/
│   ├── README.md
│   ├── __init__.py
│   ├── models/
│   │   └── __init__.py
│   └── utils/
│       └── backups/
│           ├── README.md
│           ├── 快速備份.py
│           └── 一鍵備份.sh
├── database/
│   ├── README.md
│   └── .gitkeep
└── external/
    ├── README.md
    ├── prompts-library/
    ├── my-nvim/
    ├── XHS-image-to-PDF-conversion/
    └── .gitkeep
```

## 子目錄職責與邊界

### `common/`：內部通用模組

- 入口：[`common/README.md`](./common/README.md)
- 只放 **可複用** 的基礎能力：模型、工具函式、指令碼等
- 不要把業務邏輯、專案臨時程式碼塞進來
- 約定：新增/調整能力時，同步更新 `libs/common/README.md`

### `database/`：資料庫適配層（預留）

- 入口：[`database/README.md`](./database/README.md)
- 目標是把“儲存細節”關進盒子裡：連線、遷移、查詢適配、事務邊界
- 約定：實現前先寫清楚目錄結構與邊界（見 `libs/database/README.md`）

### `external/`：第三方工具與外部整合

- 入口：[`external/README.md`](./external/README.md)
- 儘量保持第三方程式碼原樣，避免“魔改後不可升級”
- 每個工具目錄至少包含：`README.md`（用途/入口/依賴）與許可證/來源說明
- 約定：新增外部工具時，同步更新 `libs/external/README.md`

## 常用入口

- 提示詞批次管理：[`external/prompts-library/`](./external/prompts-library/)（配合 `../prompts/` 使用）
- 備份工具：優先使用倉庫根目錄的 `backups/`（當前與 `libs/common/utils/backups/` 內容一致）

## 貢獻約定（最小要求）

1. 新增模組先定義職責邊界，再寫程式碼/文件
2. 新增依賴記錄安裝方式與最低版本（必要時補充到 `documents/工具集.md`）
3. 目錄結構/職責變化時，更新對應 README，保證“文件即真相源”

# 快速備份工具

基於 `.gitignore` 規則的專案備份工具，自動排除不需要的檔案。

## 功能特性

- 自動讀取 `.gitignore` 規則
- 支援取反規則（`!` 語法）
- 目錄級剪枝最佳化
- 生成 `.tar.gz` 壓縮包
- 零依賴（僅使用 Python 內建模組）

## 檔案結構

```
backups/
├── 快速備份.py    # 核心備份引擎
├── 一鍵備份.sh    # Shell 啟動指令碼
└── README.md      # 本文件
```

## 使用方法

```bash
# 方式一：Shell 指令碼（推薦）
bash backups/一鍵備份.sh

# 方式二：直接執行 Python
python3 backups/快速備份.py

# 指定輸出檔案
python3 backups/快速備份.py -o my_backup.tar.gz

# 指定專案目錄
python3 backups/快速備份.py -p /path/to/project
```

## 輸出位置

預設輸出到 `backups/gz/備份_YYYYMMDD_HHMMSS.tar.gz`

## 引數說明

| 引數 | 說明 | 預設值 |
|------|------|--------|
| `-p, --project` | 專案根目錄 | 當前目錄 |
| `-o, --output` | 輸出檔案路徑 | `backups/gz/備份_時間戳.tar.gz` |
| `-g, --gitignore` | gitignore 檔案路徑 | `.gitignore` |

## 依賴

- Python 3.x（無需額外包）
- Bash（用於 Shell 指令碼）

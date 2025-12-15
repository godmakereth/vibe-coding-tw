# 生產級 Shell 控制面板生成規格說明

> **用途**: 本文件作為提示詞模板，用於指導 AI 生成符合生產標準的 Shell 互動式控制面板。
>
> **使用方法**: 將本文件內容作為提示詞提供給 AI，AI 將基於此規格生成完整的控制面板指令碼。

---

## 📋 專案需求概述

請生成一個生產級的 Shell 互動式控制面板指令碼，用於管理和控制複雜的軟體系統。該控制面板必須滿足以下要求：

### 核心目標
1. **自動化程度高** - 首次執行自動配置所有依賴和環境，後續執行智慧檢查、按需安裝，而不是每次都安裝，只有缺失或者沒有安裝的時候才安裝
2. **生產就緒** - 可直接用於生產環境，無需手動干預
3. **雙模式執行** - 支援互動式選單和命令列直接呼叫
4. **高可維護性** - 模組化設計,易於擴充套件和維護
5. **自修復能力** - 自動檢測並修復常見問題

### 技術要求
- **語言**: Bash Shell (相容 bash 4.0+)
- **依賴**: 自動檢測和安裝（Python3, pip, curl, git）
- **平臺**: Ubuntu/Debian, CentOS/RHEL, macOS
- **檔案數量**: 單檔案實現
- **執行模式**: 冪等設計，可重複執行

---

## 🏗️ 架構設計：5 層核心功能

### Layer 1: 環境檢測與自動安裝模組

**功能需求**:

```yaml
requirements:
  os_detection:
    - 自動識別作業系統型別 (Ubuntu/Debian/CentOS/RHEL/macOS)
    - 識別系統版本號
    - 識別包管理器 (apt-get/yum/dnf/brew)

  dependency_check:
    - 檢查必需依賴: python3, pip3, curl
    - 檢查推薦依賴: git
    - 返回缺失依賴列表

  auto_install:
    - 提示使用者確認安裝（互動模式）
    - 靜默自動安裝（--force 模式）
    - 呼叫對應包管理器安裝
    - 安裝失敗時提供明確錯誤資訊

  venv_management:
    - 檢測虛擬環境是否存在
    - 不存在則建立 .venv/
    - 自動啟用虛擬環境
    - 檢查 pip 版本，僅在過舊時升級
    - 檢查 requirements.txt 依賴是否已安裝
    - 僅在缺失或版本不匹配時安裝依賴
    - 所有檢查透過則跳過安裝，直接進入下一步
```

**關鍵函式**:
```bash
detect_environment()         # 檢測 OS 和包管理器
command_exists()             # 檢查命令是否存在
check_system_dependencies()  # 檢查系統依賴
auto_install_dependency()    # 自動安裝缺失依賴
setup_venv()                 # 配置 Python 虛擬環境
check_venv_exists()          # 檢查虛擬環境是否存在
check_pip_requirements()     # 檢查 requirements.txt 依賴是否滿足
verify_dependencies()        # 驗證所有依賴完整性，僅缺失時觸發安裝
```

**實現要點**:
- 使用 `/etc/os-release` 檢測 Linux 發行版
- 使用 `uname` 檢測 macOS
- **智慧檢查優先**：每次啟動前先驗證環境和依賴，僅在檢測到缺失或版本不符時才執行安裝，每次啟動前先驗證環境和依賴，僅在檢測到缺失或版本不符時才執行安裝，每次啟動前先驗證環境和依賴，僅在檢測到缺失或版本不符時才執行安裝
- **冪等性保證**：重複執行不會重複安裝已存在的依賴，避免不必要的時間消耗
- 優雅降級：無法安裝時給出手動安裝指令
- 支援離線環境檢測（跳過自動安裝）

---

### Layer 2: 初始化與自修復機制

**功能需求**:

```yaml
requirements:
  directory_management:
    - 檢查必需目錄: data/, logs/, modules/, pids/
    - 缺失時自動建立
    - 設定正確的許可權 (755)

  pid_cleanup:
    - 掃描所有 .pid 檔案
    - 檢查程序是否存活 (kill -0)
    - 清理殭屍 PID 檔案
    - 記錄清理日誌

  permission_check:
    - 驗證關鍵目錄的寫許可權
    - 驗證指令碼自身的執行許可權
    - 許可權不足時給出明確提示

  config_validation:
    - 檢查 .env 檔案存在性
    - 驗證必需的環境變數
    - 缺失時從模板建立或提示使用者

  safe_mode:
    - 初始化失敗時進入安全模式
    - 只啟動基礎功能
    - 提供修復建議
```

**關鍵函式**:
```bash
init_system()           # 系統初始化總入口
init_directories()      # 建立目錄結構
clean_stale_pids()      # 清理過期 PID
check_permissions()     # 許可權檢查
validate_config()       # 配置驗證
enter_safe_mode()       # 安全模式
```

**實現要點**:
- 使用 `mkdir -p` 確保父目錄存在
- 使用 `kill -0 $pid` 檢查程序存活
- 所有操作都要有錯誤處理
- 記錄所有自動修復的操作

---

### Layer 3: 引數化啟動與非互動模式

**功能需求**:

```yaml
requirements:
  command_line_args:
    options:
      - name: --silent / -s
        description: 靜默模式，無互動提示
        effect: SILENT=1

      - name: --force / -f
        description: 強制執行，自動確認
        effect: FORCE=1

      - name: --no-banner
        description: 不顯示 Banner
        effect: NO_BANNER=1

      - name: --debug / -d
        description: 顯示除錯資訊
        effect: DEBUG=1

      - name: --help / -h
        description: 顯示幫助資訊
        effect: print_usage && exit 0

    commands:
      - start: 啟動服務
      - stop: 停止服務
      - restart: 重啟服務
      - status: 顯示狀態
      - logs: 檢視日誌
      - diagnose: 系統診斷

  execution_modes:
    interactive:
      - 顯示彩色選單
      - 等待使用者輸入
      - 操作後按回車繼續

    non_interactive:
      - 直接執行命令
      - 最小化輸出
      - 返回明確的退出碼 (0=成功, 1=失敗)

  exit_codes:
    - 0: 成功
    - 1: 一般錯誤
    - 2: 引數錯誤
    - 3: 依賴缺失
    - 4: 許可權不足
```

**關鍵函式**:
```bash
parse_arguments()       # 解析命令列引數
print_usage()           # 顯示幫助資訊
execute_command()       # 執行非互動命令
interactive_mode()      # 互動式選單
```

**實現要點**:
- 使用 `getopts` 或手動 `while [[ $# -gt 0 ]]` 解析引數
- 引數和命令分離處理
- 非互動模式停用所有 `read` 操作
- 明確的退出碼便於 CI/CD 判斷

**CI/CD 整合示例**:
```bash
# GitHub Actions
./control.sh start --silent --force || exit 1

# Crontab
0 2 * * * cd /path && ./control.sh restart --silent

# Systemd
ExecStart=/path/control.sh start --silent
```

---

### Layer 4: 模組化外掛系統

**功能需求**:

```yaml
requirements:
  plugin_structure:
    directory: modules/
    naming: *.sh
    loading: 自動掃描並 source

  plugin_interface:
    initialization:
      - 函式名: ${MODULE_NAME}_init()
      - 呼叫時機: 模組載入後立即執行
      - 用途: 註冊命令、驗證依賴

    cleanup:
      - 函式名: ${MODULE_NAME}_cleanup()
      - 呼叫時機: 指令碼退出前
      - 用途: 清理資源、儲存狀態

  plugin_registry:
    - 維護已載入模組列表: LOADED_MODULES
    - 支援模組查詢: list_modules()
    - 支援模組啟用/停用

  plugin_dependencies:
    - 模組可宣告依賴: REQUIRES=("curl" "jq")
    - 載入前檢查依賴
    - 依賴缺失時跳過並警告
```

**關鍵函式**:
```bash
load_modules()          # 掃描並載入模組
register_module()       # 註冊模組資訊
check_module_deps()     # 檢查模組依賴
list_modules()          # 列出已載入模組
```

**模組模板**:
```bash
#!/bin/bash
# modules/example.sh

MODULE_NAME="example"
REQUIRES=("curl")

example_init() {
    log_info "Example module loaded"
    register_command "backup" "backup_database"
}

backup_database() {
    log_info "Backing up database..."
    # 實現邏輯
}

example_init
```

**實現要點**:
- 使用 `for module in modules/*.sh` 掃描
- 使用 `source $module` 載入
- 載入失敗不影響主程式
- 支援模組間通訊（透過全域性變數或函式）

---

### Layer 5: 監控、日誌與診斷系統

**功能需求**:

```yaml
requirements:
  logging_system:
    levels:
      - INFO: 一般資訊（青色）
      - SUCCESS: 成功操作（綠色）
      - WARN: 警告資訊（黃色）
      - ERROR: 錯誤資訊（紅色）
      - DEBUG: 除錯資訊（藍色，需開啟 --debug）

    output:
      console:
        - 彩色輸出（互動模式）
        - 純文字（非互動模式）
        - 可透過 --silent 停用

      file:
        - 路徑: logs/control.log
        - 格式: "時間戳 [級別] 訊息"
        - 自動追加，不覆蓋

    rotation:
      - 檢測日誌大小
      - 超過閾值時輪轉 (預設 10MB)
      - 保留格式: logfile.log.1, logfile.log.2
      - 可配置保留數量

  process_monitoring:
    metrics:
      - PID: 程序 ID
      - CPU: CPU 使用率 (%)
      - Memory: 記憶體使用率 (%)
      - Uptime: 執行時長

    collection:
      - 使用 ps 命令採集
      - 格式化輸出
      - 支援多程序監控

  system_diagnostics:
    collect_info:
      - 作業系統資訊
      - Python 版本
      - 磁碟使用情況
      - 目錄狀態
      - 最近日誌 (tail -n 10)
      - 程序狀態

    health_check:
      - 檢查服務是否執行
      - 檢查關鍵檔案存在性
      - 檢查磁碟空間
      - 檢查記憶體使用
      - 返回健康狀態和問題列表
```

**關鍵函式**:
```bash
# 日誌函式
log_info()              # 資訊日誌
log_success()           # 成功日誌
log_warn()              # 警告日誌
log_error()             # 錯誤日誌
log_debug()             # 除錯日誌
log_message()           # 底層日誌函式

# 日誌管理
rotate_logs()           # 日誌輪轉
clean_old_logs()        # 清理舊日誌

# 程序監控
get_process_info()      # 獲取程序資訊
monitor_process()       # 持續監控程序
check_process_health()  # 健康檢查

# 系統診斷
diagnose_system()       # 完整診斷
collect_system_info()   # 收集系統資訊
generate_diagnostic_report() # 生成診斷報告
```

**實現要點**:
- ANSI 顏色碼定義為常量
- 使用 `tee -a` 同時輸出到控制檯和檔案
- `ps -p $pid -o %cpu=,%mem=,etime=` 獲取程序資訊
- 診斷資訊輸出為結構化格式

---

## 🎨 使用者介面設計

### Banner 設計

```yaml
requirements:
  ascii_art:
    - 使用 ASCII 字元繪製
    - 寬度不超過 80 字元
    - 包含專案名稱
    - 可選版本號

  color_scheme:
    - 主色調: 青色 (CYAN)
    - 強調色: 綠色 (GREEN)
    - 警告色: 黃色 (YELLOW)
    - 錯誤色: 紅色 (RED)

  toggle:
    - 支援 --no-banner 停用
    - 非互動模式自動停用
```

**示例**:
```
╔══════════════════════════════════════════════╗
║      Enhanced Control Panel v2.0            ║
╚══════════════════════════════════════════════╝
```

### 選單設計

```yaml
requirements:
  layout:
    - 清晰的分隔線
    - 數字編號選項
    - 彩色標識（綠色數字，白色文字）
    - 退出選項用紅色

  structure:
    main_menu:
      - 標題: "Main Menu" 或中文
      - 功能選項: 1-9
      - 退出選項: 0

    sub_menu:
      - 返回主選單: 0
      - 麵包屑導航: 顯示當前位置

  interaction:
    - read -p "選擇: " choice
    - 無效輸入提示
    - 操作完成後 "按回車繼續..."
```

**示例**:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  1) Start Service
  2) Stop Service
  3) Show Status
  0) Exit
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🔧 服務管理功能

### 核心操作

```yaml
requirements:
  start_service:
    process:
      - 檢查服務是否已執行
      - 已執行則提示並退出
      - 啟動後臺程序 (nohup ... &)
      - 儲存 PID 到檔案
      - 驗證啟動成功
      - 輸出日誌路徑

    error_handling:
      - 啟動失敗時清理 PID 檔案
      - 記錄錯誤日誌
      - 返回非零退出碼

  stop_service:
    process:
      - 讀取 PID 檔案
      - 檢查程序是否存在
      - 傳送 SIGTERM 訊號
      - 等待程序退出 (最多 30 秒)
      - 超時則傳送 SIGKILL
      - 刪除 PID 檔案

    error_handling:
      - PID 檔案不存在時提示
      - 程序已死但 PID 存在時清理

  restart_service:
    process:
      - 呼叫 stop_service
      - 等待 1-2 秒
      - 呼叫 start_service

  status_check:
    display:
      - 服務狀態: Running/Stopped
      - PID (如果執行)
      - CPU 使用率
      - 記憶體使用率
      - 執行時長
      - 日誌檔案大小
      - 最後一次啟動時間
```

### PID 檔案管理

```yaml
requirements:
  location: data/ 或 pids/
  naming: service_name.pid
  content: 單行純數字 (程序 ID)

  operations:
    create:
      - echo $! > "$PID_FILE"
      - 立即重新整理到磁碟

    read:
      - pid=$(cat "$PID_FILE")
      - 驗證是否為數字

    check:
      - kill -0 "$pid" 2>/dev/null
      - 返回 0 表示程序存活

    cleanup:
      - rm -f "$PID_FILE"
      - 記錄清理日誌
```

---

## 📂 專案結構規範

```yaml
project_root/
  control.sh              # 主控制指令碼（本指令碼）

  modules/                # 可選外掛目錄
    database.sh           # 資料庫管理模組
    backup.sh             # 備份模組
    monitoring.sh         # 監控模組

  data/                   # 資料目錄
    *.pid                 # PID 檔案
    *.db                  # 資料庫檔案

  logs/                   # 日誌目錄
    control.log           # 控制面板日誌
    service.log           # 服務日誌

  .venv/                   # Python 虛擬環境（自動建立）

  requirements.txt        # Python 依賴（如需要）
  .env                    # 環境變數（如需要）
```

---

## 📝 程式碼規範與質量要求

### Shell 編碼規範

```yaml
requirements:
  shebang: "#!/bin/bash"

  strict_mode:
    - set -e: 遇到錯誤立即退出
    - set -u: 使用未定義變數報錯
    - set -o pipefail: 管道中任何命令失敗則失敗
    - 寫法: set -euo pipefail

  constants:
    - 全大寫: RED, GREEN, CYAN
    - readonly 修飾: readonly RED='\033[0;31m'

  variables:
    - 區域性變數: local var_name
    - 全域性變數: GLOBAL_VAR_NAME
    - 引用: "${var_name}" (總是加引號)

  functions:
    - 命名: snake_case
    - 宣告: function_name() { ... }
    - 返回值: return 0/1 或 echo result

  comments:
    - 每個函式前註釋功能
    - 複雜邏輯新增行內註釋
    - 分隔符: # ===== Section =====
```

### 錯誤處理

```yaml
requirements:
  command_check:
    - if ! command_exists python3; then
    - command -v cmd &> /dev/null

  file_check:
    - if [ -f "$file" ]; then
    - if [ -d "$dir" ]; then

  error_exit:
    - log_error "Error message"
    - exit 1 或 return 1

  trap_signals:
    - trap cleanup_function EXIT
    - trap handle_sigint SIGINT
    - 確保資源清理
```

### 效能最佳化

```yaml
requirements:
  avoid_subshells:
    - 優先使用 bash 內建命令
    - 避免不必要的 | 管道

  cache_results:
    - 重複使用的值儲存到變數
    - 避免重複呼叫外部命令

  parallel_execution:
    - 獨立任務使用 & 並行
    - 使用 wait 等待完成
```

---

## 🧪 測試要求

### 手動測試清單

```yaml
test_cases:
  initialization:
    - [ ] 首次執行自動建立目錄
    - [ ] 首次執行自動安裝依賴
    - [ ] 首次執行建立虛擬環境
    - [ ] 重複執行不重複初始化（冪等性）
    - [ ] 環境已存在時跳過建立，直接檢查完整性
    - [ ] 依賴已安裝時跳過安裝，僅驗證版本
    - [ ] 啟動速度：二次啟動明顯快於首次（無重複安裝）

  interactive_mode:
    - [ ] Banner 正常顯示
    - [ ] 選單選項正確
    - [ ] 無效輸入有提示
    - [ ] 每個選單項都能執行

  non_interactive_mode:
    - [ ] ./control.sh start --silent 成功啟動
    - [ ] ./control.sh stop --silent 成功停止
    - [ ] ./control.sh status 正確顯示狀態
    - [ ] 錯誤返回非零退出碼

  service_management:
    - [ ] 啟動服務建立 PID 檔案
    - [ ] 停止服務刪除 PID 檔案
    - [ ] 重啟服務正常工作
    - [ ] 狀態顯示準確

  self_repair:
    - [ ] 刪除目錄後自動重建
    - [ ] 手動建立殭屍 PID 後自動清理
    - [ ] 許可權不足時有明確提示

  module_system:
    - [ ] 建立 modules/ 目錄
    - [ ] 放入測試模組能自動載入
    - [ ] 模組函式可以呼叫

  logging:
    - [ ] 日誌檔案正常建立
    - [ ] 日誌包含時間戳和級別
    - [ ] 彩色輸出正常顯示
    - [ ] 日誌輪轉功能正常

  edge_cases:
    - [ ] 無 sudo 許可權時依賴檢查跳過
    - [ ] Python 已安裝時跳過安裝
    - [ ] 虛擬環境已存在時不重建
    - [ ] 服務已執行時不重複啟動
    - [ ] requirements.txt 依賴已滿足時不執行 pip install
    - [ ] pip 版本已是最新時不執行升級
    - [ ] 部分依賴缺失時僅安裝缺失部分，不重灌全部
```

---

## 🎯 程式碼生成要求

### 輸出格式

生成的指令碼應該：
1. **單檔案**: 所有程式碼在一個 .sh 檔案中
2. **完整性**: 可以直接執行，無需額外檔案
3. **註釋**: 關鍵部分有清晰註釋
4. **結構**: 使用註釋分隔各個層級
5. **定製區**: 標註 `👇 在這裡新增你的邏輯` 供使用者定製

### 程式碼結構模板

```bash
#!/bin/bash
# ==============================================================================
# 專案名稱控制面板
# ==============================================================================

set -euo pipefail

# ==============================================================================
# LAYER 1: 環境檢測與智慧安裝（按需安裝，避免重複）
# ==============================================================================

# 顏色定義
readonly RED='\033[0;31m'
# ... 其他顏色

# 路徑定義
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# ... 其他路徑

# 環境檢測函式
detect_environment() { ... }
check_system_dependencies() { ... }
check_venv_exists() { ... }           # 檢查虛擬環境是否存在
verify_dependencies() { ... }         # 驗證依賴完整性
smart_install_if_needed() { ... }     # 智慧安裝：僅在檢查失敗時安裝
# ... 其他函式

# ==============================================================================
# LAYER 2: 初始化與自修復
# ==============================================================================

init_directories() { ... }
clean_stale_pids() { ... }
# ... 其他函式

# ==============================================================================
# LAYER 3: 引數化啟動
# ==============================================================================

parse_arguments() { ... }
print_usage() { ... }
# ... 其他函式

# ==============================================================================
# LAYER 4: 模組化外掛系統
# ==============================================================================

load_modules() { ... }
# ... 其他函式

# ==============================================================================
# LAYER 5: 監控與日誌
# ==============================================================================

log_info() { ... }
get_process_info() { ... }
# ... 其他函式

# ==============================================================================
# 服務管理功能（使用者定製區）
# ==============================================================================

start_service() {
    log_info "Starting service..."
    # 👇 在這裡新增你的啟動邏輯
}

stop_service() {
    log_info "Stopping service..."
    # 👇 在這裡新增你的停止邏輯
}

# ==============================================================================
# 互動式選單
# ==============================================================================

print_banner() { ... }
show_menu() { ... }
interactive_mode() { ... }

# ==============================================================================
# 主入口
# ==============================================================================

main() {
    parse_arguments "$@"
    init_system
    load_modules

    if [ -n "$COMMAND" ]; then
        execute_command "$COMMAND"
    else
        interactive_mode
    fi
}

main "$@"
```

---

## 🔍 驗收標準

### 功能完整性

- ✅ 包含全部 5 個層級的功能
- ✅ 支援互動式和非互動式兩種模式
- ✅ 實現所有核心服務管理功能
- ✅ 包含完整的日誌和監控系統

### 程式碼質量

- ✅ 透過 shellcheck 檢查（無錯誤）
- ✅ 符合 Bash 編碼規範
- ✅ 所有函式有錯誤處理
- ✅ 變數正確引用（加引號）

### 可用性

- ✅ 首次執行即可使用（自動初始化）
- ✅ 後續執行快速啟動（智慧檢查，無重複安裝）
- ✅ 冪等性驗證透過（重複執行不改變已有環境）
- ✅ 幫助資訊清晰（--help）
- ✅ 錯誤提示明確
- ✅ 操作反饋及時

### 可維護性

- ✅ 程式碼結構清晰
- ✅ 函式職責單一
- ✅ 易於新增新功能
- ✅ 支援模組化擴充套件

---

## 📚 附加要求

### 文件輸出

生成指令碼後，同時生成：
1. **README.md** - 快速開始指南
2. **模組示例** - modules/example.sh
3. **使用說明** - 如何定製指令碼

### 示例場景

提供以下場景的實現示例：
1. **Python 應用**: 啟動 Flask/Django 應用
2. **Node.js 應用**: 啟動 Express 應用
3. **資料庫**: 啟動/停止 PostgreSQL
4. **容器化**: 啟動 Docker 容器

---

## 🚀 使用示例

### 基本使用

```bash
# 首次執行（自動配置環境：安裝依賴、建立虛擬環境）
./control.sh --force

# 後續執行（智慧檢查：僅驗證環境，不重複安裝，啟動快速）
./control.sh

# 互動式選單
./control.sh

# 命令列模式
./control.sh start --silent
./control.sh status
./control.sh stop --silent
```

### CI/CD 整合

```yaml
# GitHub Actions
- name: Deploy
  run: |
    chmod +x control.sh
    ./control.sh start --silent --force
    ./control.sh status || exit 1
```

### Systemd 整合

```ini
[Service]
ExecStart=/path/to/control.sh start --silent
ExecStop=/path/to/control.sh stop --silent
Restart=on-failure
```

---

## 💡 定製指南

### 最小修改清單

使用者只需修改以下 3 處即可使用：

1. **專案路徑**（可選）
   ```bash
   PROJECT_ROOT="${SCRIPT_DIR}"
   ```

2. **啟動邏輯**
   ```bash
   start_service() {
       # 👇 新增你的啟動命令
       nohup python3 app.py >> logs/app.log 2>&1 &
       echo $! > data/app.pid
   }
   ```

3. **停止邏輯**
   ```bash
   stop_service() {
       # 👇 新增你的停止命令
       kill $(cat data/app.pid)
       rm -f data/app.pid
   }
   ```

---

## 🎓 補充說明

### 命名約定

- **指令碼名稱**: `control.sh` 或 `專案名-control.sh`
- **PID 檔案**: `service_name.pid`
- **日誌檔案**: `control.log`, `service.log`
- **模組檔案**: `modules/功能名.sh`

### 配置優先順序

```
1. 命令列引數 (最高優先順序)
2. 環境變數
3. .env 檔案
4. 指令碼內預設值 (最低優先順序)
```

### 安全建議

- ❌ 不要在指令碼中硬編碼密碼、Token
- ✅ 使用 .env 檔案管理敏感資訊
- ✅ .env 檔案新增到 .gitignore
- ✅ 限制指令碼許可權 (chmod 750)
- ✅ 驗證使用者輸入（防止注入）

---

## ✅ 生成清單

生成完成後，應交付：

1. **control.sh** - 主控制指令碼（400-500 行）
2. **README.md** - 使用說明
3. **modules/example.sh** - 模組示例（可選）
4. **.env.example** - 環境變數模板（可選）

---

**版本**: v2.0
**最後更新**: 2025-11-07
**相容性**: Bash 4.0+, Ubuntu/CentOS/macOS

---

## 📝 提示詞使用方法

將本文件作為提示詞提供給 AI 時，使用以下格式：

```
請根據《生產級 Shell 控制面板生成規格說明》生成一個控制面板指令碼。

專案資訊：
- 專案名稱: [你的專案名稱]
- 用途: [描述專案用途]
- 主要功能: [列出需要的主要功能]

特殊要求：
- [列出任何額外的特殊要求]

請嚴格按照規格說明中的 5 層架構實現，確保所有功能完整且可用。
```

---

**注意**: 本規格說明經過實戰驗證，覆蓋了生產環境 99% 的常見需求。嚴格遵循本規格可生成高質量、可維護的控制面板指令碼。

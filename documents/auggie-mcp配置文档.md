# auggie-mcp 詳細配置文件

## 安裝步驟

### 1. 安裝 Auggie CLI
```bash
npm install -g @augmentcode/auggie@prerelease
```

### 2. 使用者認證
```bash
# 方式一：互動式登入
auggie login

# 方式二：使用 token（適用於 CI/CD）
export AUGMENT_API_TOKEN="your-token"
export AUGMENT_API_URL="https://i0.api.augmentcode.com/"
```

## Claude Code 配置

### 新增到使用者配置（全域性）
```bash
claude mcp add-json auggie-mcp --scope user '{
  "type": "stdio",
  "command": "auggie",
  "args": ["--mcp"],
  "env": {
    "AUGMENT_API_TOKEN": "your-token",
    "AUGMENT_API_URL": "https://i0.api.augmentcode.com/"
  }
}'
```

### 新增到專案配置（當前專案）
```bash
claude mcp add-json auggie-mcp --scope project '{
  "type": "stdio",
  "command": "auggie",
  "args": ["-w", "/path/to/project", "--mcp"],
  "env": {
    "AUGMENT_API_TOKEN": "your-token",
    "AUGMENT_API_URL": "https://i0.api.augmentcode.com/"
  }
}'
```

## Codex 配置

編輯 `~/.codex/config.toml`：
```toml
[mcp_servers."auggie-mcp"]
command = "auggie"
args = ["-w", "/path/to/project", "--mcp"]
startup_timeout_ms = 20000
```

## 驗證安裝

```bash
# 檢查 MCP 狀態
claude mcp list

# 應該顯示：
# auggie-mcp: auggie --mcp - ✓ Connected

# 測試功能
claude --print "使用 codebase-retrieval 搜尋當前目錄下的所有檔案"
```

## 工具使用示例

### 1. 搜尋特定檔案
```bash
# 搜尋所有 Python 檔案
claude --print "使用 codebase-retrieval 搜尋 *.py 檔案"

# 搜尋特定目錄
claude --print "使用 codebase-retrieval 搜尋 src/ 目錄下的檔案"
```

### 2. 程式碼分析
```bash
# 分析函式實現
claude --print "使用 codebase-retrieval 查詢 main 函式的實現"

# 搜尋 API 端點
claude --print "使用 codebase-retrieval 搜尋所有 API 端點定義"
```

## 環境變數配置

建立 `~/.augment/config` 檔案：
```json
{
  "apiToken": "your-token",
  "apiUrl": "https://i0.api.augmentcode.com/",
  "defaultModel": "gpt-4",
  "workspaceRoot": "/path/to/project"
}
```

## 故障排除

### 1. 連線失敗
```bash
# 檢查 token
auggie token print

# 重新登入
auggie logout && auggie login
```

### 2. 路徑錯誤
```bash
# 使用絕對路徑
auggie -w $(pwd) --mcp

# 檢查路徑是否存在
ls -la /path/to/project
```

### 3. 許可權問題
```bash
# 檢查檔案許可權
ls -la ~/.augment/

# 修復許可權
chmod 600 ~/.augment/session.json
```

## 高階配置

### 自定義快取目錄
```bash
export AUGMENT_CACHE_DIR="/custom/cache/path"
```

### 設定重試超時
```bash
export AUGMENT_RETRY_TIMEOUT=30
```

### 停用確認提示
```bash
auggie --allow-indexing --mcp
```

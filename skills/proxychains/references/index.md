# Proxychains 參考文件索引

## 核心文件

- **proxychains.conf** - 完整配置檔案示例（針對 127.0.0.1:9910 最佳化）
- **quick-reference.md** - 快速命令參考和常見場景
- **troubleshooting.md** - 故障排除指南
- **setup-guide.md** - 安裝和初始配置指南

## 使用場景

本技能包專為以下場景設計：

1. **自動代理重試** - Claude 檢測到網路錯誤時自動使用代理
2. **已知慢速源** - 訪問 GitHub、PyPI、npm 等自動走代理
3. **一鍵配置** - 快速配置代理指向 127.0.0.1:9910

## 快速開始

### 1. 安裝 proxychains4

```bash
# Ubuntu/Debian
sudo apt install proxychains4

# CentOS/RHEL
sudo yum install proxychains-ng

# macOS
brew install proxychains-ng
```

### 2. 配置代理（127.0.0.1:9910）

```bash
mkdir -p ~/.proxychains
cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 15000
tcp_connect_time_out 8000

[ProxyList]
http 127.0.0.1 9910
EOF
```

### 3. 測試代理

```bash
# 測試配置
proxychains4 curl https://ipinfo.io/json

# 應該顯示代理伺服器的 IP 地址
```

## 核心概念

**Proxychains 工作原理：**
- 透過 LD_PRELOAD 攔截程式的 socket 呼叫
- 將所有 TCP 連線重定向到代理伺服器
- 支援 HTTP、SOCKS4、SOCKS5 代理協議
- 透明代理，應用程式無需修改

**適用範圍：**
- ✅ 動態連結的程式
- ✅ TCP 連線
- ✅ HTTP/HTTPS 請求
- ❌ 靜態連結程式
- ❌ UDP 連線

## 參考文件說明

### proxychains.conf
完整的配置檔案模板，已針對 127.0.0.1:9910 最佳化，包含：
- 超時時間設定
- DNS 代理配置
- 代理鏈模式選擇

### quick-reference.md
快速命令參考，包含：
- 常用命令模式
- 不同工具的代理使用方法
- 環境變數配置

### troubleshooting.md
故障排除指南，包含：
- 常見錯誤和解決方案
- 代理服務檢查方法
- 配置驗證步驟

### setup-guide.md
詳細的安裝和配置指南，包含：
- 不同系統的安裝方法
- 配置檔案詳解
- 高階配置選項

---

**使用提示：** Claude 會自動使用這些參考文件中的資訊來幫助解決網路問題。

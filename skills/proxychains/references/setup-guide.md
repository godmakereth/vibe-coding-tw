# Proxychains 安裝和配置指南

## 安裝 Proxychains

### Linux 系統

#### Ubuntu/Debian

```bash
# 更新包列表
sudo apt update

# 安裝 proxychains4
sudo apt install proxychains4

# 驗證安裝
proxychains4 --version
```

#### CentOS/RHEL 7/8

```bash
# 安裝 EPEL 倉庫
sudo yum install epel-release

# 安裝 proxychains-ng
sudo yum install proxychains-ng

# 驗證安裝
proxychains4 --version
```

#### Fedora

```bash
# 安裝 proxychains-ng
sudo dnf install proxychains-ng

# 驗證安裝
proxychains4 --version
```

#### Arch Linux

```bash
# 安裝 proxychains-ng
sudo pacman -S proxychains-ng

# 驗證安裝
proxychains4 --version
```

#### 從原始碼編譯（通用方法）

```bash
# 安裝依賴
sudo apt install build-essential git  # Debian/Ubuntu
# 或
sudo yum install gcc git make  # CentOS/RHEL

# 克隆倉庫
git clone https://github.com/haad/proxychains.git
cd proxychains

# 編譯安裝
./configure --prefix=/usr --sysconfdir=/etc
make
sudo make install
sudo make install-config  # 安裝預設配置檔案

# 驗證安裝
proxychains4 --version
```

### macOS

```bash
# 使用 Homebrew 安裝
brew install proxychains-ng

# 驗證安裝
proxychains4 --version
```

### WSL (Windows Subsystem for Linux)

```bash
# 在 WSL 中安裝（使用 Ubuntu 示例）
sudo apt update
sudo apt install proxychains4

# 驗證安裝
proxychains4 --version
```

---

## 基礎配置

### 配置檔案位置

Proxychains 按以下順序查詢配置檔案：

1. `${PROXYCHAINS_CONF_FILE}` 環境變數指定的路徑
2. 命令列 `-f` 引數指定的路徑
3. `./proxychains.conf` (當前目錄)
4. `~/.proxychains/proxychains.conf` (使用者主目錄) **推薦**
5. `/etc/proxychains.conf` (系統級)

### 建立使用者級配置（推薦）

```bash
# 建立配置目錄
mkdir -p ~/.proxychains

# 建立配置檔案（針對 127.0.0.1:9910）
cat > ~/.proxychains/proxychains.conf << 'EOF'
# Proxychains 配置檔案
# 代理地址：127.0.0.1:9910

# 代理鏈模式
strict_chain

# 代理 DNS 請求
proxy_dns

# DNS 設定
remote_dns_subnet 224

# 超時設定（毫秒）
tcp_read_time_out 15000
tcp_connect_time_out 8000

# 代理列表
[ProxyList]
http 127.0.0.1 9910
EOF

# 設定許可權
chmod 644 ~/.proxychains/proxychains.conf
```

### 建立系統級配置（可選）

```bash
# 需要 root 許可權
sudo cat > /etc/proxychains.conf << 'EOF'
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 15000
tcp_connect_time_out 8000

[ProxyList]
http 127.0.0.1 9910
EOF

# 設定許可權
sudo chmod 644 /etc/proxychains.conf
```

---

## 配置詳解

### 代理鏈模式

在配置檔案中只能選擇一種模式：

#### strict_chain（嚴格鏈，推薦）

```conf
# 嚴格按順序使用所有代理
# 所有代理必須線上，任何一個失敗則整個鏈失敗
strict_chain
```

**適用場景：**
- 只有一個代理伺服器
- 需要確保所有代理都被使用
- 對安全性要求高

#### dynamic_chain（動態鏈）

```conf
# 自動跳過離線代理
# 至少需要一個可用代理
dynamic_chain
```

**適用場景：**
- 有多個代理伺服器
- 某些代理可能不穩定
- 需要自動故障轉移

#### random_chain（隨機鏈）

```conf
# 從列表中隨機選擇代理
random_chain
chain_len = 2  # 隨機鏈長度（可選）
```

**適用場景：**
- 需要隱藏流量模式
- 有多個代理可用
- 對匿名性要求高

### DNS 設定

```conf
# 透過代理伺服器解析 DNS
proxy_dns

# DNS 解析使用的虛擬子網（1-255）
remote_dns_subnet 224

# 可選：自定義 DNS 伺服器（透過環境變數）
# export PROXY_DNS_SERVER=8.8.8.8
```

### 超時設定

```conf
# TCP 讀取超時（毫秒）
tcp_read_time_out 15000  # 15秒

# TCP 連線超時（毫秒）
tcp_connect_time_out 8000  # 8秒
```

**調優建議：**
- 慢速網路：增加到 30000 和 15000
- 快速網路：減少到 10000 和 5000
- 本地代理：可以設定為 5000 和 3000

### 日誌設定

```conf
# 靜默模式（不輸出代理鏈資訊）
quiet_mode
```

**注意：** 除錯時應註釋掉此選項以檢視詳細輸出。

---

## 代理列表配置

### 基本格式

```conf
[ProxyList]
# 格式：type host port [username password]
```

### HTTP 代理

```conf
# 不需要認證
http 127.0.0.1 9910

# 需要認證
http 127.0.0.1 8080 username password
```

### SOCKS4 代理

```conf
# 不需要認證
socks4 127.0.0.1 1080

# SOCKS4 不支援使用者認證
```

### SOCKS5 代理

```conf
# 不需要認證
socks5 127.0.0.1 1080

# 需要認證
socks5 127.0.0.1 1080 username password
```

### 多代理配置

```conf
[ProxyList]
# 主代理
http 127.0.0.1 9910

# 備用代理（strict_chain 模式下會按順序使用）
# 取消註釋以啟用
#http 127.0.0.1 8080
#socks5 127.0.0.1 1080
```

### 代理鏈示例

```conf
# 多級代理（流量經過多個代理）
strict_chain

[ProxyList]
http 127.0.0.1 9910
socks5 proxy2.example.com 1080
http proxy3.example.com 8080
```

---

## 高階配置

### 使用環境變數

```bash
# SOCKS5 代理（簡化配置）
export PROXYCHAINS_SOCKS5_HOST=127.0.0.1
export PROXYCHAINS_SOCKS5_PORT=9910
proxychains4 curl https://github.com

# 指定配置檔案
export PROXYCHAINS_CONF_FILE=~/.proxychains/custom.conf
proxychains4 command

# 自定義 DNS 伺服器
export PROXY_DNS_SERVER=8.8.8.8
proxychains4 curl https://example.com
```

### 多配置檔案管理

```bash
# 為不同場景建立不同配置檔案
mkdir -p ~/.proxychains

# 國內代理配置
cat > ~/.proxychains/cn.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
http 127.0.0.1 9910
EOF

# 國外代理配置
cat > ~/.proxychains/intl.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
socks5 proxy.example.com 1080
EOF

# 使用特定配置
proxychains4 -f ~/.proxychains/cn.conf curl https://github.com
proxychains4 -f ~/.proxychains/intl.conf curl https://google.com
```

### 建立 Shell 別名

```bash
# 新增到 ~/.bashrc 或 ~/.zshrc
cat >> ~/.bashrc << 'EOF'

# Proxychains 別名
alias pc='proxychains4'
alias pccn='proxychains4 -f ~/.proxychains/cn.conf'
alias pcintl='proxychains4 -f ~/.proxychains/intl.conf'

# 常用命令別名
alias pcgit='proxychains4 git'
alias pcpip='proxychains4 pip'
alias pcnpm='proxychains4 npm'
alias pccurl='proxychains4 curl'
alias pcwget='proxychains4 wget'
alias pcssh='proxychains4 ssh'

EOF

# 重新載入配置
source ~/.bashrc
```

---

## 測試配置

### 基本連線測試

```bash
# 測試 proxychains 是否工作
proxychains4 curl https://ipinfo.io/json

# 應該顯示代理伺服器的 IP 地址，而不是本機 IP
```

### 對比測試

```bash
# 不使用代理的 IP
curl https://ipinfo.io/json

# 使用代理的 IP（應該不同）
proxychains4 curl https://ipinfo.io/json
```

### DNS 測試

```bash
# 測試 DNS 解析
proxychains4 nslookup google.com
proxychains4 dig github.com

# 使用 proxyresolv 工具
proxyresolv google.com
```

### 完整功能測試

```bash
# HTTP 請求
proxychains4 curl -I https://github.com

# HTTPS 請求
proxychains4 curl https://www.google.com

# SSH 連線（如果有測試伺服器）
proxychains4 ssh user@example.com

# Git 克隆
proxychains4 git clone https://github.com/haad/proxychains.git /tmp/test-repo
```

---

## 與代理軟體整合

### V2Ray

```bash
# 假設 V2Ray HTTP 代理埠是 10809
# 更新 proxychains 配置
cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
http 127.0.0.1 10809
EOF
```

### Clash

```bash
# 假設 Clash HTTP 代理埠是 7890
# 更新 proxychains 配置
cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
http 127.0.0.1 7890
EOF
```

### Shadowsocks

```bash
# 假設 Shadowsocks SOCKS5 埠是 1080
# 更新 proxychains 配置
cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1080
EOF
```

### SSH 動態埠轉發

```bash
# 建立 SSH 動態埠轉發（SOCKS5）
ssh -fN -D 1080 user@remote-server

# 配置 proxychains 使用 SSH 隧道
cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1080
EOF

# 使用
proxychains4 curl https://example.com
```

---

## 常見配置模板

### 模板 1: 單個 HTTP 代理（預設）

```conf
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 15000
tcp_connect_time_out 8000

[ProxyList]
http 127.0.0.1 9910
```

### 模板 2: 單個 SOCKS5 代理

```conf
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 15000
tcp_connect_time_out 8000

[ProxyList]
socks5 127.0.0.1 1080
```

### 模板 3: 多代理動態鏈（自動故障轉移）

```conf
dynamic_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 15000
tcp_connect_time_out 8000

[ProxyList]
http 127.0.0.1 9910
http 127.0.0.1 8080
socks5 127.0.0.1 1080
```

### 模板 4: 低延遲最佳化

```conf
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 10000
tcp_connect_time_out 5000
quiet_mode

[ProxyList]
http 127.0.0.1 9910
```

---

## 持久化配置

### 系統啟動時自動使用代理

**不推薦全域性使用，僅對特定使用者/命令使用**

```bash
# 建立啟動指令碼（示例）
cat > ~/start-with-proxy.sh << 'EOF'
#!/bin/bash
proxychains4 bash
EOF

chmod +x ~/start-with-proxy.sh
```

### 為特定應用建立包裝指令碼

```bash
# Git 包裝指令碼
cat > ~/bin/git-proxy << 'EOF'
#!/bin/bash
proxychains4 git "$@"
EOF

chmod +x ~/bin/git-proxy

# 使用
git-proxy clone https://github.com/user/repo.git
```

---

## 故障排除配置

如果遇到問題，使用此配置進行除錯：

```conf
# 除錯配置
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 30000
tcp_connect_time_out 15000
# 註釋掉 quiet_mode 以檢視詳細輸出

[ProxyList]
http 127.0.0.1 9910
```

---

## 安全建議

1. **配置檔案許可權**
   ```bash
   chmod 644 ~/.proxychains/proxychains.conf
   ```

2. **不要在配置檔案中明文儲存密碼**
   - 如果必須使用認證，確保配置檔案許可權正確
   - 考慮使用環境變數

3. **定期更新 proxychains**
   ```bash
   sudo apt update && sudo apt upgrade proxychains4
   ```

4. **驗證代理伺服器可信度**
   - 只使用信任的代理伺服器
   - 避免使用公共免費代理

---

## 下一步

配置完成後：

1. 閱讀 `quick-reference.md` 瞭解常用命令
2. 閱讀 `troubleshooting.md` 瞭解問題解決
3. 開始使用 proxychains4！

---

**提示：** 配置檔案修改後立即生效，無需重啟服務。

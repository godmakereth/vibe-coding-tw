# Proxychains 故障排除指南

## 常見錯誤及解決方案

### 錯誤 1: "proxychains: command not found"

**症狀：**
```bash
$ proxychains4 curl https://github.com
bash: proxychains4: command not found
```

**原因：** proxychains 未安裝

**解決方案：**

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install proxychains4

# CentOS/RHEL
sudo yum install epel-release
sudo yum install proxychains-ng

# Fedora
sudo dnf install proxychains-ng

# macOS
brew install proxychains-ng

# Arch Linux
sudo pacman -S proxychains-ng

# 驗證安裝
proxychains4 --version
```

---

### 錯誤 2: "can't read configuration file"

**症狀：**
```bash
$ proxychains4 curl https://github.com
[proxychains] can't read configuration file /etc/proxychains.conf
```

**原因：** 配置檔案不存在或路徑錯誤

**解決方案：**

```bash
# 方法 1: 建立使用者級配置檔案
mkdir -p ~/.proxychains
cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
http 127.0.0.1 9910
EOF

# 方法 2: 複製系統配置模板
sudo cp /usr/share/doc/proxychains*/proxychains.conf /etc/
# 或
sudo cp /usr/local/etc/proxychains.conf /etc/

# 方法 3: 指定配置檔案路徑
proxychains4 -f /path/to/proxychains.conf curl https://github.com

# 驗證配置檔案
cat ~/.proxychains/proxychains.conf
```

---

### 錯誤 3: "timeout"

**症狀：**
```bash
$ proxychains4 curl https://github.com
[proxychains] Strict chain ... 127.0.0.1:9910 ... github.com:443 ... timeout
curl: (28) Connection timed out after 10000 milliseconds
```

**原因：** 代理服務未執行、埠錯誤或防火牆阻止

**解決方案：**

```bash
# 1. 檢查代理服務是否執行
netstat -tunlp | grep 9910
ss -tunlp | grep 9910
lsof -i :9910

# 2. 測試代理服務直接連線
curl -x http://127.0.0.1:9910 https://www.google.com

# 3. 檢查防火牆規則
sudo iptables -L -n | grep 9910
sudo ufw status

# 4. 確認代理配置正確
cat ~/.proxychains/proxychains.conf | grep -A 2 "\[ProxyList\]"

# 5. 增加超時時間（編輯配置檔案）
tcp_connect_time_out 15000
tcp_read_time_out 30000

# 6. 如果代理服務未執行，啟動代理服務
# （根據你的代理軟體，例如：）
# v2ray、clash、shadowsocks 等
```

---

### 錯誤 4: "connection refused"

**症狀：**
```bash
$ proxychains4 curl https://github.com
[proxychains] Strict chain ... 127.0.0.1:9910 ... connect refused
curl: (7) Failed to connect to 127.0.0.1 port 9910: Connection refused
```

**原因：** 代理埠未監聽或代理服務未啟動

**解決方案：**

```bash
# 1. 確認代理服務狀態
# 檢查你的代理軟體是否執行（v2ray、clash、shadowsocks 等）

# 2. 驗證代理埠
netstat -tunlp | grep 9910
# 如果沒有輸出，說明埠未監聽

# 3. 檢查代理軟體配置
# 確認代理軟體監聽的埠是 9910

# 4. 嘗試其他可能的代理埠
# 常見埠：1080 (SOCKS), 7890 (HTTP), 8080 (HTTP)
netstat -tunlp | grep -E '1080|7890|8080|9910'

# 5. 更新 proxychains 配置為正確埠
nano ~/.proxychains/proxychains.conf
# 修改 [ProxyList] 部分：
# http 127.0.0.1 [正確的埠]

# 6. 重啟代理服務
# 根據你的代理軟體執行相應命令
```

---

### 錯誤 5: "DNS request timed out"

**症狀：**
```bash
$ proxychains4 curl https://github.com
[proxychains] DNS request timed out
curl: (6) Could not resolve host: github.com
```

**原因：** DNS 解析失敗或 proxy_dns 配置問題

**解決方案：**

```bash
# 1. 檢查配置檔案中的 proxy_dns 設定
cat ~/.proxychains/proxychains.conf | grep proxy_dns
# 應該有：proxy_dns

# 2. 如果沒有，新增 proxy_dns
nano ~/.proxychains/proxychains.conf
# 新增：
proxy_dns
remote_dns_subnet 224

# 3. 測試 DNS 解析
proxychains4 nslookup github.com
proxychains4 dig github.com

# 4. 使用自定義 DNS 伺服器
export PROXY_DNS_SERVER=8.8.8.8
proxychains4 curl https://github.com

# 5. 或者使用 IP 地址直接訪問（跳過 DNS）
proxychains4 curl https://140.82.114.4  # GitHub IP

# 6. 檢查 /etc/resolv.conf
cat /etc/resolv.conf
# 確保有有效的 nameserver
```

---

### 錯誤 6: "Program not supported"

**症狀：**
```bash
$ proxychains4 ./static-binary
[proxychains] Program not supported
```

**原因：** 程式是靜態連結的，proxychains 只支援動態連結程式

**解決方案：**

```bash
# 1. 檢查程式是否靜態連結
ldd ./program
# 如果輸出 "not a dynamic executable"，則為靜態連結

# 2. 對於靜態連結程式，需要其他方案：
# - 使用系統級代理（iptables 轉發）
# - 使用 VPN
# - 使用容器級代理

# 3. Go 程式示例（通常是靜態連結）
# 設定環境變數而不是用 proxychains
export HTTP_PROXY=http://127.0.0.1:9910
export HTTPS_PROXY=http://127.0.0.1:9910
./go-program

# 4. 對於可重新編譯的程式
# 編譯為動態連結版本
```

---

### 錯誤 7: "strict chain ... all proxy servers are down"

**症狀：**
```bash
$ proxychains4 curl https://github.com
[proxychains] strict chain ... all proxy servers are down!
curl: (97) Failure in receiving network data
```

**原因：** strict_chain 模式下所有代理都不可用

**解決方案：**

```bash
# 1. 測試代理列表中的每個代理
cat ~/.proxychains/proxychains.conf | grep -A 10 "\[ProxyList\]"

# 逐個測試
curl -x http://127.0.0.1:9910 https://www.google.com
curl -x http://127.0.0.1:8080 https://www.google.com

# 2. 切換到 dynamic_chain 模式（自動跳過死代理）
nano ~/.proxychains/proxychains.conf
# 註釋掉：#strict_chain
# 啟用：dynamic_chain

# 3. 或者移除不可用的代理
nano ~/.proxychains/proxychains.conf
# 只保留可用的代理在 [ProxyList] 中

# 4. 重新測試
proxychains4 curl https://ipinfo.io/json
```

---

### 錯誤 8: "Permission denied"

**症狀：**
```bash
$ proxychains4 curl https://github.com
[proxychains] Permission denied
```

**原因：** 配置檔案或 proxychains 可執行檔案許可權問題

**解決方案：**

```bash
# 1. 檢查配置檔案許可權
ls -la ~/.proxychains/proxychains.conf

# 2. 修復許可權
chmod 644 ~/.proxychains/proxychains.conf

# 3. 檢查目錄許可權
ls -la ~/.proxychains/

# 4. 修復目錄許可權
chmod 755 ~/.proxychains/

# 5. 檢查 proxychains 可執行檔案許可權
ls -la $(which proxychains4)

# 6. 如果是系統級配置檔案
sudo chmod 644 /etc/proxychains.conf
```

---

## 高階故障排除

### 除錯模式

```bash
# 啟用詳細輸出
# 編輯配置檔案，註釋掉 quiet_mode
nano ~/.proxychains/proxychains.conf
# 註釋：#quiet_mode

# 使用 strace 跟蹤系統呼叫
strace -e trace=network proxychains4 curl https://github.com

# 檢視環境變數
env | grep -i proxy
```

### 日誌分析

```bash
# proxychains 輸出到檔案
proxychains4 curl https://github.com 2>&1 | tee proxychains.log

# 分析連線過程
cat proxychains.log | grep -E 'chain|connect|timeout'
```

### 網路連通性測試

```bash
# 測試本地連線
ping 127.0.0.1
telnet 127.0.0.1 9910

# 測試外部連線（不透過代理）
curl https://ipinfo.io/json

# 測試外部連線（透過代理）
proxychains4 curl https://ipinfo.io/json

# 比較 IP 地址
# 不透過代理的 IP 應該是本機 IP
# 透過代理的 IP 應該是代理伺服器 IP
```

### 配置驗證

```bash
# 驗證配置檔案語法
proxychains4 -f ~/.proxychains/proxychains.conf true

# 測試不同的代理型別
# HTTP
proxychains4 -f - curl https://github.com << 'EOF'
strict_chain
[ProxyList]
http 127.0.0.1 9910
EOF

# SOCKS5
proxychains4 -f - curl https://github.com << 'EOF'
strict_chain
[ProxyList]
socks5 127.0.0.1 1080
EOF
```

---

## 效能問題

### 連線緩慢

**症狀：** 命令執行很慢

**解決方案：**

```bash
# 1. 減少超時時間
nano ~/.proxychains/proxychains.conf
tcp_connect_time_out 5000
tcp_read_time_out 10000

# 2. 啟用 quiet_mode 減少輸出
quiet_mode

# 3. 使用更快的代理伺服器

# 4. 測試代理延遲
time proxychains4 curl -I https://github.com

# 5. 使用 dynamic_chain 跳過慢速代理
dynamic_chain
```

### 頻繁斷開

**症狀：** 連線經常中斷

**解決方案：**

```bash
# 1. 增加超時時間
tcp_read_time_out 30000

# 2. 檢查代理伺服器穩定性
# 持續 ping 測試
ping -c 100 127.0.0.1

# 3. 更換代理伺服器

# 4. 檢查網路穩定性
mtr 8.8.8.8
```

---

## 檢查清單

使用此清單快速診斷問題：

```bash
# ✅ 檢查 1: proxychains 已安裝
which proxychains4

# ✅ 檢查 2: 配置檔案存在
ls -la ~/.proxychains/proxychains.conf

# ✅ 檢查 3: 配置檔案格式正確
cat ~/.proxychains/proxychains.conf

# ✅ 檢查 4: 代理服務執行中
netstat -tunlp | grep 9910

# ✅ 檢查 5: 代理可直接訪問
curl -x http://127.0.0.1:9910 https://www.google.com

# ✅ 檢查 6: DNS 解析正常
proxychains4 nslookup github.com

# ✅ 檢查 7: proxychains 連線正常
proxychains4 curl https://ipinfo.io/json

# ✅ 檢查 8: IP 地址已變更
# 對比直接訪問和代理訪問的 IP 應該不同
curl https://ipinfo.io/json
proxychains4 curl https://ipinfo.io/json
```

---

## 獲取幫助

如果以上方法都無法解決問題：

```bash
# 檢視幫助文件
man proxychains4
proxychains4 --help

# 檢視系統日誌
sudo journalctl -xe | grep proxy
dmesg | grep -i proxy

# 檢查 proxychains 版本
proxychains4 --version

# GitHub Issues
# https://github.com/haad/proxychains/issues
```

---

**提示：** 大多數問題都是由於代理服務未執行或埠配置錯誤造成的。首先確保代理服務正常執行。

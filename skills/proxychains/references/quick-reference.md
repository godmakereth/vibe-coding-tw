# Proxychains 快速參考

## 基本語法

```bash
proxychains4 [command] [arguments]
```

## 常用命令模式

### Git 操作

```bash
# 克隆倉庫
proxychains4 git clone https://github.com/user/repo.git

# 拉取更新
proxychains4 git pull

# 推送程式碼
proxychains4 git push origin main

# 新增子模組
proxychains4 git submodule update --init --recursive
```

### Python/pip

```bash
# 安裝包
proxychains4 pip install requests
proxychains4 pip install -r requirements.txt

# 升級包
proxychains4 pip install --upgrade package-name

# 搜尋包
proxychains4 pip search package-name

# 使用國內映象 + 代理（雙保險）
proxychains4 pip install -i https://pypi.tuna.tsinghua.edu.cn/simple package-name
```

### Node.js/npm/yarn

```bash
# npm 安裝
proxychains4 npm install package-name
proxychains4 npm install -g package-name
proxychains4 npm install

# yarn 安裝
proxychains4 yarn add package-name
proxychains4 yarn install

# 清理快取後安裝
proxychains4 npm cache clean --force
proxychains4 npm install
```

### curl/wget

```bash
# curl 下載
proxychains4 curl -O https://example.com/file.tar.gz
proxychains4 curl -L https://example.com/redirect

# wget 下載
proxychains4 wget https://example.com/file.tar.gz
proxychains4 wget -c https://example.com/large-file.iso

# API 請求
proxychains4 curl -X POST https://api.example.com/endpoint
```

### Docker

```bash
# 拉取映象
proxychains4 docker pull ubuntu:latest
proxychains4 docker pull nginx:alpine

# 構建映象（如果需要下載基礎映象）
proxychains4 docker build -t myapp:latest .

# 推送映象
proxychains4 docker push myregistry.com/myapp:latest
```

### SSH/SCP

```bash
# SSH 連線
proxychains4 ssh user@remote-host

# SCP 檔案傳輸
proxychains4 scp file.txt user@remote-host:/path/
proxychains4 scp -r folder/ user@remote-host:/path/

# rsync 同步
proxychains4 rsync -avz folder/ user@remote-host:/path/
```

### 其他工具

```bash
# telnet
proxychains4 telnet example.com 80

# nc (netcat)
proxychains4 nc example.com 80

# ftp
proxychains4 ftp ftp.example.com

# svn
proxychains4 svn checkout https://example.com/svn/repo

# mercurial (hg)
proxychains4 hg clone https://example.com/hg/repo
```

## 配置檔案選項

### 指定配置檔案

```bash
# 使用自定義配置檔案
proxychains4 -f /path/to/proxychains.conf curl https://example.com

# 使用當前目錄配置
proxychains4 -f ./proxychains.conf command
```

### 環境變數方式

```bash
# 設定代理主機和埠（SOCKS5）
export PROXYCHAINS_SOCKS5_HOST=127.0.0.1
export PROXYCHAINS_SOCKS5_PORT=9910
proxychains4 curl https://example.com

# 指定配置檔案路徑
export PROXYCHAINS_CONF_FILE=~/.proxychains/custom.conf
proxychains4 command

# 自定義 DNS 伺服器
export PROXY_DNS_SERVER=8.8.8.8
proxychains4 curl https://example.com
```

### 啟動代理會話

```bash
# 在代理環境中啟動 shell
proxychains4 bash
# 或
proxychains4 zsh

# 然後所有命令都會透過代理
git clone https://github.com/user/repo.git
pip install requests
npm install package-name

# 退出代理會話
exit
```

## 診斷和測試

### 測試代理連線

```bash
# 測試 HTTP 代理
proxychains4 curl https://ipinfo.io/json
proxychains4 curl https://ifconfig.me

# 測試特定網站
proxychains4 curl -I https://github.com
proxychains4 curl -I https://google.com

# 詳細輸出（除錯）
proxychains4 -q curl -v https://example.com
```

### 檢查代理服務

```bash
# 檢查埠是否監聽
netstat -tunlp | grep 9910
ss -tunlp | grep 9910
lsof -i :9910

# 測試代理直接連線（不用 proxychains）
curl -x http://127.0.0.1:9910 https://www.google.com
curl -x socks5://127.0.0.1:1080 https://www.google.com

# 測試代理認證
curl -x http://username:password@127.0.0.1:9910 https://www.google.com
```

### DNS 解析測試

```bash
# 透過代理解析 DNS
proxychains4 nslookup google.com
proxychains4 dig google.com

# 使用 proxyresolv 工具（proxychains 自帶）
proxyresolv google.com
proxyresolv github.com
```

## 快速配置生成

### 單行命令建立配置

```bash
# 建立使用者級配置（HTTP 代理 127.0.0.1:9910）
mkdir -p ~/.proxychains && cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
remote_dns_subnet 224
tcp_read_time_out 15000
tcp_connect_time_out 8000
[ProxyList]
http 127.0.0.1 9910
EOF

# 建立 SOCKS5 配置
mkdir -p ~/.proxychains && cat > ~/.proxychains/proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1080
EOF
```

### 臨時配置（當前目錄）

```bash
# 在當前目錄建立臨時配置
cat > proxychains.conf << 'EOF'
strict_chain
proxy_dns
[ProxyList]
http 127.0.0.1 9910
EOF

# 使用臨時配置
proxychains4 -f ./proxychains.conf curl https://github.com
```

## 效能最佳化

### 減少延遲

```bash
# 配置檔案中調整超時
tcp_connect_time_out 5000  # 5秒
tcp_read_time_out 10000    # 10秒

# 使用 quiet_mode 減少輸出
quiet_mode
```

### 並行下載

```bash
# aria2 多執行緒下載
proxychains4 aria2c -x 16 https://example.com/large-file.iso

# wget 多連線下載
proxychains4 wget --limit-rate=10m https://example.com/file.tar.gz
```

## 常見組合場景

### 場景 1: Python 專案依賴安裝

```bash
# 克隆專案
proxychains4 git clone https://github.com/user/project.git
cd project

# 建立虛擬環境
python3 -m venv venv
source venv/bin/activate

# 安裝依賴
proxychains4 pip install -r requirements.txt
```

### 場景 2: Node.js 專案初始化

```bash
# 克隆專案
proxychains4 git clone https://github.com/user/project.git
cd project

# 安裝依賴
proxychains4 npm install
# 或
proxychains4 yarn install

# 執行專案（如果需要下載額外資源）
proxychains4 npm start
```

### 場景 3: Docker 映象構建

```bash
# 拉取基礎映象
proxychains4 docker pull node:18-alpine

# 構建映象（Dockerfile 中有 FROM 遠端映象）
proxychains4 docker build -t myapp:latest .

# 推送到倉庫
proxychains4 docker push myregistry.com/myapp:latest
```

### 場景 4: 系統軟體更新

```bash
# Ubuntu/Debian
proxychains4 sudo apt update
proxychains4 sudo apt upgrade

# CentOS/RHEL
proxychains4 sudo yum update

# Arch Linux
proxychains4 sudo pacman -Syu
```

## 別名設定（可選）

```bash
# 新增到 ~/.bashrc 或 ~/.zshrc
alias pc='proxychains4'
alias pcgit='proxychains4 git'
alias pcpip='proxychains4 pip'
alias pcnpm='proxychains4 npm'
alias pccurl='proxychains4 curl'
alias pcwget='proxychains4 wget'

# 使用別名
pc curl https://github.com
pcgit clone https://github.com/user/repo.git
pcpip install requests
```

## 故障排除快速檢查清單

```bash
# 1. 檢查 proxychains 是否安裝
which proxychains4

# 2. 檢查配置檔案是否存在
ls -la ~/.proxychains/proxychains.conf
cat ~/.proxychains/proxychains.conf

# 3. 檢查代理服務是否執行
netstat -tunlp | grep 9910

# 4. 測試代理直接連線
curl -x http://127.0.0.1:9910 https://www.google.com

# 5. 測試 proxychains 連線
proxychains4 curl https://ipinfo.io/json

# 6. 檢視詳細錯誤資訊
proxychains4 curl -v https://example.com
```

---

**提示：** 將常用命令儲存為 shell 指令碼或別名，可以提高效率。

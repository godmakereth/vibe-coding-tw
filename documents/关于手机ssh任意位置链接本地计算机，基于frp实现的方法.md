# 關於手機ssh任意位置連結本地計算機，基於frp實現的方法

不會弄怎麼辦？伺服器和電腦都按照好codex，然後把文件貼上到codex裡面讓他幫你配置好就行，實在不會弄，直接找我，telegram=https://t.me/desci0 x=https://x.com/123olp （ps：報酬是給我永久用你的cc或者codex會員，我會另外提供能力範圍內的技術支援嘻嘻 ^_^）

# 📌 前置準備工作（Prerequisites）

在開始部署 FRP 服務端與客戶端之前，請確保具備以下環境與工具。這些前置條件是保證 FRP 隧道正常工作所必需的。

## 1. 基礎環境要求

### ✔ 一臺可長期線上的 **AWS EC2 例項**

* 推薦系統：Ubuntu 20.04/22.04（本文以 Ubuntu 為例）
* 必須具備公網 IP（AWS 預設提供）
* 需要具備修改安全組規則的許可權（開放 FRP 埠）

用途：作為 FRP 伺服器端（frps），給 Windows 電腦提供固定訪問入口。

## 2. 一臺能夠上網的 **Windows 電腦**

* Windows 10 或 Windows 11
* 需要具備普通使用者許可權（但部分配置需要管理員許可權）
* 必須已安裝 **OpenSSH Server**

用途：作為 FRP 客戶端（frpc），無論連線什麼網路，都可自動掛到 AWS 上。

## 3. 必需下載的軟體 / 倉庫

### ✔ FRP（Fast Reverse Proxy）

倉庫地址（官方）：

```
https://github.com/fatedier/frp
```

本部署使用版本：

```
frp_0.58.1
```

下載頁面：

```
https://github.com/fatedier/frp/releases
```

需要下載：

* Linux 版（用於 AWS）
* Windows 版（用於本地電腦）

## 4. 必須安裝的軟體

### ✔ Windows：OpenSSH Server + OpenSSH Client

安裝路徑：

```
設定 → 應用 → 可選功能 → 新增功能
```

用途：提供 SSH 登入能力，讓 FRP 轉發到 Windows 的 SSH。

## 5. 終端工具

### ✔ Termius（推薦）

* 用於從手機或電腦透過 SSH 連線你的 Windows
* 支援生成 SSH Key
* 支援管理多個主機

必須使用 Termius 生成 SSH 私鑰（因為你啟用了“僅金鑰登入”）。

官方下載：

```
https://termius.com
```

## 6. 網路與埠要求

在 AWS 安全組中必須開放以下埠：

| 埠                             | 用途                    | 是否必須 |
| ------------------------------ | --------------------- | ---- |
| **FRP 控制埠**（如：1234 或 114514）  | frpc → frps 連線        | ✔ 必須 |
| **SSH 對映埠**（如：12345 或 114515） | Termius → Windows SSH | ✔ 必須 |

若使用 UFW（Ubuntu 防火牆），還需：

```
sudo ufw allow <FRP控制埠>/tcp
sudo ufw allow <SSH對映埠>/tcp
```

## 7. 公鑰 / 私鑰 準備（金鑰登入必需）

你需要預先準備：

* Termius 生成的 SSH 私鑰（本地）
* Termius 生成的 SSH 公鑰（需放到 Windows 的 authorized_keys）

本部署已經停用密碼登入，因此 **私鑰必須妥善保管，否則將無法登入 Windows**。

## 8. 基本 Linux 操作能力

需要了解以下基礎命令（很簡單）：

```
cd /path
nano / vim / notepad
chmod / chown
ps -ef | grep
ss -lnpt
nohup <cmd> &
tail -f
```

你文件中都已覆蓋，不會有額外要求。

# 📌 前置條件總結（最終版）

```
必須具備：
- AWS EC2（Ubuntu，帶公網 IP）
- Windows 電腦（安裝 OpenSSH Server）
- Termius（用於 SSH + 生成金鑰）
- FRP（下載 Linux + Windows 版本）
- AWS 安全組已開放 FRP 控制埠與 SSH 對映埠
- Termius 生成的 SSH 金鑰對
```

只要滿足以上前置準備，你的 FRP 隧道、SSH 金鑰登入、跨網路遠端訪問電腦 100% 能正常執行。

如果你願意，我還可以幫你：

* 把整個文件串成專業正式的一體化教程
* 為你的文件新增「適用範圍、版本說明、架構概覽圖、流程圖」
* 為 FRP 部署提供 systemd 服務模板
* 為 Windows 提供後臺 frpc 自啟指令碼（更可靠）

需要的話告訴我！

# FRP 伺服器端部署說明

本說明記錄了當前 AWS EC2 (Ubuntu) 上的 FRP 服務端配置與操作方法，便於後續維護或重建。

## 基本資訊
- 工作目錄：`/home/ubuntu/.frp`
- FRP 版本：`frp_0.58.1_linux_amd64`
- 可執行檔案：`/home/ubuntu/.frp/frp_0.58.1_linux_amd64/frps`
- 配置檔案：`/home/ubuntu/.frp/frp_0.58.1_linux_amd64/frps.ini`
- 日誌檔案：`/home/ubuntu/.frp/frps.log`
- 啟動指令碼：`/home/ubuntu/.frp/start_frps.sh`
- 監聽埠：
  - 控制埠 `bind_port = 1234`
  - SSH 對映埠 `12345`
- token：`123456`

## 安裝步驟
1. 新建目錄並下載 FRP：
   ```bash
   mkdir -p /home/ubuntu/.frp
   cd /home/ubuntu/.frp
   wget https://github.com/fatedier/frp/releases/download/v0.58.1/frp_0.58.1_linux_amd64.tar.gz
   tar -zxf frp_0.58.1_linux_amd64.tar.gz
   ```
2. 建立配置 `/home/ubuntu/.frp/frp_0.58.1_linux_amd64/frps.ini`：
   ```ini
   [common]
   bind_port = 1234
   token = 123456
   ```
3. 編寫啟動指令碼 `/home/ubuntu/.frp/start_frps.sh`（已就緒）：
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
   FRP_DIR="$BASE_DIR/frp_0.58.1_linux_amd64"
   FRPS_BIN="$FRP_DIR/frps"
   CONFIG_FILE="$FRP_DIR/frps.ini"
   LOG_FILE="$BASE_DIR/frps.log"

   if ! [ -x "$FRPS_BIN" ]; then
     echo "frps binary not found at $FRPS_BIN" >&2
     exit 1
   fi
   if ! [ -f "$CONFIG_FILE" ]; then
     echo "Config not found at $CONFIG_FILE" >&2
     exit 1
   fi

   PIDS=$(pgrep -f "frps.*frps\\.ini" || true)
   if [ -n "$PIDS" ]; then
     echo "frps is running; restarting (pids: $PIDS)..."
     kill $PIDS
     sleep 1
   fi

   echo "Starting frps with $CONFIG_FILE (log: $LOG_FILE)"
   cd "$FRP_DIR"
   nohup "$FRPS_BIN" -c "$CONFIG_FILE" >"$LOG_FILE" 2>&1 &

   sleep 1
   PIDS=$(pgrep -f "frps.*frps\\.ini" || true)
   if [ -n "$PIDS" ]; then
     echo "frps started (pid: $PIDS)"
   else
     echo "frps failed to start; check $LOG_FILE" >&2
     exit 1
   fi
   ```

## 啟動與停止
- 啟動/重啟：
  ```bash
  cd /home/ubuntu/.frp
  bash ./start_frps.sh
  ```
- 檢視程序：`ps -ef | grep frps`
- 檢視監聽：`ss -lnpt | grep 1234`
- 檢視日誌：`tail -n 50 /home/ubuntu/.frp/frps.log`
- 停止（如需手動）：`pkill -f "frps.*frps.ini"`

## 安全組與防火牆
- AWS 安全組（sg-099756caee5666062）需開放入站 TCP 1234（FRP 控制）與 12345（SSH 對映）。
- 若使用 ufw，需執行：
  ```bash
  sudo ufw allow 1234/tcp
  sudo ufw allow 12345/tcp
  ```

## 遠端客戶端要求
- Windows `frpc.ini` 中 `server_addr` 指向該 EC2 公網 IP，`server_port=1234`，`remote_port=12345`，token 與伺服器一致。
- Termius/SSH 客戶端使用 `ssh lenovo@<AWS IP> -p 12345`，認證方式為金鑰（Termius Keychain 生成的私鑰）。

## 維護建議
- FRP 官方已提示 INI 格式未來會被棄用，後續升級建議改用 TOML/YAML。
- 可將 `start_frps.sh` 註冊成 systemd 服務，確保例項重啟後自動拉起。
- 定期檢查 `frps.log` 是否有異常連線或錯誤，並確保 token 不洩露。

FRP Windows 客戶端配置說明
================================
最後更新：2025-12-05
適用環境：Windows 10/11，使用者 lenovo，本機已安裝 OpenSSH Server。

一、目錄與檔案
- FRP 程式目錄：C:\frp\
  - frpc.exe
  - frpc.ini（客戶端配置）
  - start_frpc.bat（後臺啟動指令碼）
- SSH 金鑰：
  - 私鑰：C:\Users\lenovo\.ssh\666
  - 公鑰：C:\Users\lenovo\.ssh\666.pub
  - 管理員授權公鑰：C:\ProgramData\ssh\666_keys

二、frpc.ini 內容（當前生效）
[common]
server_addr = 13.14.223.23
server_port = 1234
token = 123456

[ssh]
type = tcp
local_ip = 127.0.0.1
local_port = 22
remote_port = 12345

三、啟動與自啟
1) 手動前臺驗證（可選）
   PowerShell：
   cd C:\frp
   .\frpc.exe -c frpc.ini

2) 後臺快捷啟動
   雙擊 C:\frp\start_frpc.bat

3) 開機自啟（簡單方式）
   將 start_frpc.bat 複製到啟動資料夾：
   C:\Users\lenovo\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup
   下次登入自動後臺啟動。

四、SSH 連線方式
- 終端命令：
  ssh -i "C:\Users\lenovo\.ssh\666" -p 12345 lenovo@13.14.223.23

- Termius 填寫：
  Host 13.14.223.23
  Port 12345
  User lenovo
  Key  選擇 C:\Users\lenovo\.ssh\666（無口令）

五、許可權與安全
- 私鑰許可權已限制為 lenovo、SYSTEM 可讀。
- sshd 已關閉密碼登入（PasswordAuthentication no），僅金鑰。
- 管理員組使用者使用 C:\ProgramData\ssh\666_keys 作為授權列表。

六、常用檢查
- 檢視 frpc 執行：任務管理器或
  netstat -ano | findstr 1234
- 檢視 frpc 日誌（WSL 版，如需）：/tmp/frpc-wsl.log
- 測試 SSH：上面的 ssh 命令返回 ok 即通。

七、故障排查速查
- "Permission denied (publickey)":
  * 確認 666 公鑰在 C:\ProgramData\ssh\666_keys
  * 確認私鑰路徑/許可權正確。
- "Connection refused": frps 未執行或埠 1234/12345 未放行。
- frpc 未連線：前臺執行 frpc 檢視提示，或檢查 frpc.ini 中 server_addr、token 是否匹配。


Termius（手機端）連線步驟：

1. 建立主機
    - Host (Address): 13.14.223.23
    - Port: 12345
    - Label 可自定義（如 FRP-Home）
2. 認證方式選擇 Key
    - 在 Authentication 選擇 Key
    - 點選 Import Key（或“從檔案/貼上”）
    - 將本機私鑰 666 的內容匯入（建議用安全方式傳到手機，再貼上；如果 Termius 支援從檔案匯入，選該檔案）。
      私鑰內容在 PC 路徑：C:\Users\lenovo\.ssh\666（純文字，-----BEGIN OPENSSH PRIVATE KEY----- 開頭）。
    - Passphrase 留空（此鑰無口令）。
3. 使用者名稱
    - Username: lenovo
4. 儲存並連線
    - 首次連線接受指紋提示即可。
5. 可選安全措施
    - 在 Termius 中為該私鑰設定本地加密密碼（App 層保護）。
    - 若不方便複製私鑰，可生成移動端新鑰，並將其公鑰追加到 C:\ProgramData\ssh\666_keys，但目前 666 已可用，按上面匯入即可。

一鍵啟動命令（在當前管理員 PowerShell 執行）

# 放行、防解除阻 & 直接前臺啟動
Add-MpPreference -ExclusionPath "C:\frp"
Unblock-File C:\frp\frpc.exe
cd C:\frp
.\frpc.exe -c frpc.ini

如果想後臺啟動（不佔視窗）：

cd C:\frp
Start-Process -FilePath ".\frpc.exe" -ArgumentList "-c frpc.ini" -WindowStyle Hidden

需要開機自啟（最高許可權）：

schtasks /Create /TN "FRPClient" /TR "C:\frp\frpc.exe -c C:\frp\frpc.ini" /SC ONLOGON /RL HIGHEST /F /RU lenovo

# Telegram 生態開發資源索引

## 官方文件

### Bot API
**主文件:** https://core.telegram.org/bots/api  
**描述:** Telegram Bot API 完整參考文件

**核心功能：**
- 訊息傳送和接收
- 媒體檔案處理
- 內聯模式
- 支付整合
- Webhook 配置
- 遊戲和投票

### Mini Apps (Web Apps)
**主文件:** https://core.telegram.org/bots/webapps  
**完整平臺:** https://docs.telegram-mini-apps.com  
**描述:** Telegram 小程式開發文件

**核心功能：**
- WebApp API
- 主題和 UI 控制元件
- 儲存（Cloud/Device/Secure）
- 生物識別認證
- 位置和感測器
- 支付整合

### Telegram API & MTProto
**主文件:** https://core.telegram.org  
**描述:** 完整的 Telegram 協議和客戶端開發

**核心功能：**
- MTProto 協議
- TDLib 客戶端庫
- 認證和加密
- 檔案操作
- Secret Chats

## 官方 GitHub 倉庫

### Bot API 伺服器
**倉庫:** https://github.com/tdlib/telegram-bot-api  
**描述:** Telegram Bot API 伺服器實現  
**特點:**
- 本地模式部署
- 支援大檔案（最高 2000 MB）
- C++ 實現
- TDLib 基礎

### Android 客戶端
**倉庫:** https://github.com/DrKLO/Telegram  
**描述:** 官方 Android 客戶端原始碼  
**特點:**
- 完整的 Android 實現
- Material Design
- 可自定義編譯

### Desktop 客戶端
**倉庫:** https://github.com/telegramdesktop/tdesktop  
**描述:** 官方桌面客戶端 (Windows, macOS, Linux)  
**特點:**
- Qt/C++ 實現
- 跨平臺支援
- 完整功能

### 官方組織
**組織頁面:** https://github.com/orgs/TelegramOfficial/repositories  
**包含:**
- Beta 版本
- 支援工具
- 示例程式碼

## API 方法分類

### 更新管理
- `getUpdates` - 長輪詢
- `setWebhook` - 設定 Webhook
- `deleteWebhook` - 刪除 Webhook  
- `getWebhookInfo` - Webhook 資訊

### 訊息操作
**傳送訊息：**
- `sendMessage` - 文字訊息
- `sendPhoto` - 圖片
- `sendVideo` - 影片
- `sendDocument` - 文件
- `sendAudio` - 音訊
- `sendVoice` - 語音
- `sendLocation` - 位置
- `sendVenue` - 地點
- `sendContact` - 聯絡人
- `sendPoll` - 投票
- `sendDice` - 骰子/飛鏢

**編輯訊息：**
- `editMessageText` - 編輯文字
- `editMessageCaption` - 編輯標題
- `editMessageMedia` - 編輯媒體
- `editMessageReplyMarkup` - 編輯鍵盤
- `deleteMessage` - 刪除訊息

**其他操作：**
- `forwardMessage` - 轉發訊息
- `copyMessage` - 複製訊息
- `sendChatAction` - 傳送動作（輸入中...）

### 檔案操作
- `getFile` - 獲取檔案資訊
- 檔案下載 URL: `https://api.telegram.org/file/bot<token>/<file_path>`
- 檔案上傳：支援 multipart/form-data
- 最大檔案：50 MB (標準), 2000 MB (本地 Bot API)

### 內聯模式
- `answerInlineQuery` - 響應內聯查詢
- 結果型別：article, photo, gif, video, audio, voice, document, location, venue, contact, game, sticker

### 回撥查詢
- `answerCallbackQuery` - 響應按鈕點選
- 可顯示通知或警告

### 支付
- `sendInvoice` - 傳送發票
- `answerPreCheckoutQuery` - 預結賬
- `answerShippingQuery` - 配送查詢
- 支援提供商：Stripe, Yandex.Money, Telegram Stars

### 遊戲
- `sendGame` - 傳送遊戲
- `setGameScore` - 設定分數
- `getGameHighScores` - 獲取排行榜

### 群組管理
- `kickChatMember` / `unbanChatMember` - 封禁/解封
- `restrictChatMember` - 限制許可權
- `promoteChatMember` - 提升管理員
- `setChatTitle` / `setChatDescription` - 設定資訊
- `setChatPhoto` - 設定頭像
- `pinChatMessage` / `unpinChatMessage` - 置頂訊息

## Mini Apps API 詳解

### 初始化
```javascript
const tg = window.Telegram.WebApp;
tg.ready();
tg.expand();
```

### 主要物件
- **WebApp** - 主介面
- **MainButton** - 主按鈕
- **SecondaryButton** - 次要按鈕
- **BackButton** - 返回按鈕
- **SettingsButton** - 設定按鈕
- **HapticFeedback** - 觸覺反饋
- **CloudStorage** - 雲端儲存
- **BiometricManager** - 生物識別
- **LocationManager** - 位置服務
- **Accelerometer** - 加速度計
- **Gyroscope** - 陀螺儀
- **DeviceOrientation** - 裝置方向

### 事件系統
40+ 事件包括：
- `themeChanged` - 主題改變
- `viewportChanged` - 視口改變
- `mainButtonClicked` - 主按鈕點選
- `backButtonClicked` - 返回按鈕點選
- `settingsButtonClicked` - 設定按鈕點選
- `invoiceClosed` - 支付完成
- `popupClosed` - 彈窗關閉
- `qrTextReceived` - 掃碼結果
- `clipboardTextReceived` - 剪貼簿文字
- `writeAccessRequested` - 寫入許可權請求
- `contactRequested` - 聯絡人請求

### 主題引數
```javascript
tg.themeParams = {
    bg_color,           // 背景色
    text_color,         // 文字色
    hint_color,         // 提示色
    link_color,         // 連結色
    button_color,       // 按鈕色
    button_text_color,  // 按鈕文字色
    secondary_bg_color, // 次要背景色
    header_bg_color,    // 頭部背景色
    accent_text_color,  // 強調文字色
    section_bg_color,   // 區塊背景色
    section_header_text_color, // 區塊頭文字色
    subtitle_text_color,       // 副標題色
    destructive_text_color     // 危險操作色
}
```

## 開發工具

### @BotFather 命令
建立和管理 Bot 的核心工具：

**Bot 管理：**
- `/newbot` - 建立新 Bot
- `/mybots` - 管理我的 Bots
- `/deletebot` - 刪除 Bot
- `/token` - 重新生成 token

**設定命令：**
- `/setname` - 設定名稱
- `/setdescription` - 設定描述
- `/setabouttext` - 設定關於文字
- `/setuserpic` - 設定頭像

**功能配置：**
- `/setcommands` - 設定命令列表
- `/setinline` - 啟用內聯模式
- `/setinlinefeedback` - 內聯反饋
- `/setjoingroups` - 允許加入群組
- `/setprivacy` - 隱私模式

**支付和遊戲：**
- `/setgamescores` - 遊戲分數
- `/setpayments` - 配置支付

**Mini Apps：**
- `/newapp` - 建立 Mini App
- `/myapps` - 管理 Mini Apps
- `/setmenubutton` - 設定選單按鈕

### API ID 獲取
訪問 https://my.telegram.org
1. 登入賬號
2. 進入 API development tools
3. 建立應用
4. 獲取 API ID 和 API Hash

## 常用 Python 庫

### python-telegram-bot
```bash
pip install python-telegram-bot
```

**特點：**
- 完整的 Bot API 包裝
- 非同步和同步支援
- 豐富的擴充套件
- 活躍維護

**基礎示例：**
```python
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('你好！')

app = Application.builder().token("TOKEN").build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
```

### aiogram
```bash
pip install aiogram
```

**特點：**
- 純非同步
- 高效能
- FSM 狀態機
- 中介軟體系統

### Telethon / Pyrogram
MTProto 客戶端庫：
```bash
pip install telethon
pip install pyrogram
```

**用途：**
- 自定義客戶端
- 使用者賬號自動化
- 完整 Telegram 功能

## 常用 Node.js 庫

### node-telegram-bot-api
```bash
npm install node-telegram-bot-api
```

### Telegraf
```bash
npm install telegraf
```

**特點：**
- 現代化
- 中介軟體架構
- TypeScript 支援

### grammY
```bash
npm install grammy
```

**特點：**
- 輕量級
- 型別安全
- 外掛生態

## 部署選項

### Webhook 託管
**推薦平臺：**
- Heroku
- AWS Lambda
- Google Cloud Functions
- Azure Functions
- Vercel
- Railway
- Render

**要求：**
- HTTPS 支援
- 公網可訪問
- 支援的埠：443, 80, 88, 8443

### 長輪詢託管
**推薦平臺：**
- VPS (Vultr, DigitalOcean, Linode)
- Raspberry Pi
- 本地伺服器

**優點：**
- 無需 HTTPS
- 簡單配置
- 適合開發測試

## 安全最佳實踐

1. **Token 安全**
   - 不要提交到 Git
   - 使用環境變數
   - 定期輪換

2. **資料驗證**
   - 驗證 initData
   - 伺服器端驗證
   - 不信任客戶端

3. **許可權控制**
   - 檢查使用者許可權
   - 管理員驗證
   - 群組許可權

4. **速率限制**
   - 實現請求限制
   - 防止濫用
   - 監控異常

## 除錯技巧

### Bot 除錯
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Mini App 除錯
```javascript
// 開啟除錯模式
tg.showAlert(JSON.stringify(tg.initDataUnsafe, null, 2));

// 控制檯日誌
console.log('WebApp version:', tg.version);
console.log('Platform:', tg.platform);
console.log('Theme:', tg.colorScheme);
```

### Webhook 測試
使用 ngrok 本地測試：
```bash
ngrok http 5000
# 將生成的 https URL 設定為 webhook
```

## 社群資源

- **Telegram 開發者群組**: @BotDevelopers
- **Telegram API 討論**: @TelegramBots
- **Mini Apps 討論**: @WebAppChat

## 更新日誌

**最新功能：**
- Paid Media (付費媒體)
- Checklist Tasks (檢查列表任務)
- Gift Conversion (禮物轉換)
- Business Features (商業功能)
- Poll 選項增加到 12 個
- Story 釋出和編輯

---

## 完整實現模板 (新增)

### Telegram Bot 按鈕和鍵盤實現指南
**檔案:** `Telegram_Bot_按鈕和鍵盤實現模板.md`
**行數:** 404 行
**大小:** 12 KB
**語言:** 中文

精簡實用的 Telegram Bot 互動式功能實現指南：

**核心內容：**
- 三種按鈕型別詳解（Inline/Reply/Command Menu）
- python-telegram-bot 和 Telethon 雙實現對比
- 完整的程式碼示例（即拿即用）
- 專案結構和模組化設計
- Handler 優先順序和事件處理
- 生產環境部署方案
- 安全和錯誤處理最佳實踐

**特色：**
- 核心程式碼精簡，去除冗餘示例
- 聚焦常用場景和實用技巧
- 完整的快速參考表

---

### 動態檢視對齊 - 資料展示指南
**檔案:** `動態檢視對齊實現文件.md`
**行數:** 407 行
**大小:** 12 KB
**語言:** 中文

專業的等寬字型資料對齊和格式化方案：

**核心功能：**
- 智慧動態檢視對齊演算法（三步法）
- 自動計算列寬，無需硬編碼
- 智慧對齊規則（文字左，數字右）
- 完整的格式化系統：
  - 交易量智慧縮寫（B/M/K）
  - 價格智慧精度（自適應小數位）
  - 漲跌幅格式化（+/- 符號）
  - 資金流向智慧顯示

**應用場景：**
- 排行榜、資料表格、即時行情
- 任何需要專業資料展示的 Telegram Bot

**技術特點：**
- O(n×m) 線性複雜度，高效實用
- 1000 行資料處理僅需 5-10ms
- 支援中文字元寬度擴充套件

**視覺效果示例：**
```
1.   BTC      $1.23B    $45,000   +5.23%
2.   ETH    $890.5M     $2,500   +3.12%
3.   SOL    $567.8M       $101   +8.45%
```

---

**這些模板提供了從基礎到生產級別的完整 Telegram Bot 開發解決方案！**

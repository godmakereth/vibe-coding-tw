# Telegram Bot 按鈕與鍵盤實現指南

> 完整的 Telegram Bot 互動式功能開發參考

---

## 📋 目錄

1. [按鈕和鍵盤型別](#按鈕和鍵盤型別)
2. [實現方式對比](#實現方式對比)
3. [核心程式碼示例](#核心程式碼示例)
4. [最佳實踐](#最佳實踐)

---

## 按鈕和鍵盤型別

### 1. Inline Keyboard（內聯鍵盤）

**特點**：
- 顯示在訊息下方
- 點選後觸發回撥，不傳送訊息
- 支援回撥資料、URL、切換查詢等

**應用場景**：確認/取消、選單導航、分頁控制、設定選項

### 2. Reply Keyboard（底部虛擬鍵盤）

**特點**：
- 顯示在輸入框上方
- 點選後傳送文字訊息
- 可設定持久化或一次性

**應用場景**：快捷命令、常用操作、表單輸入、主選單

### 3. Bot Command Menu（命令選單）

**特點**：
- 顯示在輸入框左側 "/" 按鈕
- 透過 BotFather 或 API 設定
- 提供命令列表和描述

**應用場景**：功能索引、新使用者引導、快速命令訪問

### 4. 型別對比

| 特性 | Inline | Reply | Command Menu |
|------|--------|-------|--------------|
| 位置 | 訊息下方 | 輸入框上方 | "/" 選單 |
| 觸發 | 回撥查詢 | 文字訊息 | 命令 |
| 持久化 | 隨訊息 | 可配置 | 始終存在 |
| 場景 | 臨時互動 | 常駐功能 | 命令索引 |

---

## 實現方式對比

### python-telegram-bot（推薦 Bot 開發）

**優點**：
- 官方推薦，完整的 Handler 系統
- 豐富的按鈕和鍵盤支援
- 非同步版本效能優異

**安裝**：
```bash
pip install python-telegram-bot==20.7
```

### Telethon（適合使用者賬號自動化）

**優點**：
- 完整的 MTProto API 訪問
- 可使用使用者賬號和 Bot
- 強大的訊息監聽能力

**安裝**：
```bash
pip install telethon cryptg
```

---

## 核心程式碼示例

### 1. Inline Keyboard 實現

**python-telegram-bot：**
```python
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """顯示內聯鍵盤"""
    keyboard = [
        [
            InlineKeyboardButton("📊 檢視資料", callback_data="view_data"),
            InlineKeyboardButton("⚙️ 設定", callback_data="settings"),
        ],
        [
            InlineKeyboardButton("🔗 訪問網站", url="https://example.com"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("請選擇：", reply_markup=reply_markup)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """處理按鈕點選"""
    query = update.callback_query
    await query.answer()  # 必須呼叫

    if query.data == "view_data":
        await query.edit_message_text("顯示資料...")
    elif query.data == "settings":
        await query.edit_message_text("設定選項...")

# 註冊處理器
app = Application.builder().token("TOKEN").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_callback))
app.run_polling()
```

**Telethon：**
```python
from telethon import TelegramClient, events, Button

client = TelegramClient('bot', api_id, api_hash).start(bot_token=BOT_TOKEN)

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    buttons = [
        [Button.inline("📊 檢視資料", b"view_data"), Button.inline("⚙️ 設定", b"settings")],
        [Button.url("🔗 訪問網站", "https://example.com")]
    ]
    await event.respond("請選擇：", buttons=buttons)

@client.on(events.CallbackQuery)
async def callback(event):
    if event.data == b"view_data":
        await event.edit("顯示資料...")
    elif event.data == b"settings":
        await event.edit("設定選項...")

client.run_until_disconnected()
```

### 2. Reply Keyboard 實現

**python-telegram-bot：**
```python
from telegram import KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """顯示底部鍵盤"""
    keyboard = [
        [KeyboardButton("📊 檢視資料"), KeyboardButton("⚙️ 設定")],
        [KeyboardButton("📚 幫助"), KeyboardButton("❌ 隱藏鍵盤")],
    ]
    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        one_time_keyboard=False
    )
    await update.message.reply_text("選單已啟用", reply_markup=reply_markup)

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """處理文字訊息"""
    text = update.message.text
    if text == "📊 檢視資料":
        await update.message.reply_text("顯示資料...")
    elif text == "❌ 隱藏鍵盤":
        await update.message.reply_text("已隱藏", reply_markup=ReplyKeyboardRemove())
```

**Telethon：**
```python
@client.on(events.NewMessage(pattern='/menu'))
async def menu(event):
    buttons = [
        [Button.text("📊 檢視資料"), Button.text("⚙️ 設定")],
        [Button.text("📚 幫助"), Button.text("❌ 隱藏鍵盤")]
    ]
    await event.respond("選單已啟用", buttons=buttons)

@client.on(events.NewMessage)
async def handle_text(event):
    if event.text == "📊 檢視資料":
        await event.respond("顯示資料...")
```

### 3. Bot Command Menu 設定

**透過 BotFather：**
```
1. 傳送 /setcommands 到 @BotFather
2. 選擇你的 Bot
3. 輸入命令列表（每行格式：command - description）

start - 啟動機器人
help - 獲取幫助
menu - 顯示主選單
settings - 配置設定
```

**透過 API（python-telegram-bot）：**
```python
from telegram import BotCommand

async def set_commands(app: Application):
    """設定命令選單"""
    commands = [
        BotCommand("start", "啟動機器人"),
        BotCommand("help", "獲取幫助"),
        BotCommand("menu", "顯示主選單"),
        BotCommand("settings", "配置設定"),
    ]
    await app.bot.set_my_commands(commands)

# 在啟動時呼叫
app.post_init = set_commands
```

### 4. 專案結構示例

```
telegram_bot/
├── bot.py                    # 主程式
├── config.py                 # 配置管理
├── requirements.txt
├── .env
├── handlers/
│   ├── command_handlers.py   # 命令處理器
│   ├── callback_handlers.py  # 回撥處理器
│   └── message_handlers.py   # 訊息處理器
├── keyboards/
│   ├── inline_keyboards.py   # 內聯鍵盤佈局
│   └── reply_keyboards.py    # 回覆鍵盤佈局
└── utils/
    ├── logger.py             # 日誌
    └── database.py           # 資料庫
```

**模組化示例（keyboards/inline_keyboards.py）：**
```python
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_main_menu():
    """主選單鍵盤"""
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📊 資料", callback_data="data"),
            InlineKeyboardButton("⚙️ 設定", callback_data="settings"),
        ],
        [InlineKeyboardButton("📚 幫助", callback_data="help")],
    ])

def get_data_menu():
    """資料選單鍵盤"""
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("📈 即時", callback_data="data_realtime"),
            InlineKeyboardButton("📊 歷史", callback_data="data_history"),
        ],
        [InlineKeyboardButton("⬅️ 返回", callback_data="back")],
    ])
```

---

## 最佳實踐

### 1. Handler 優先順序

```python
# 先註冊先匹配，按從特殊到通用的順序
app.add_handler(CommandHandler("start", start))           # 1. 特定命令
app.add_handler(CallbackQueryHandler(callback))           # 2. 回撥查詢
app.add_handler(ConversationHandler(...))                 # 3. 對話流程
app.add_handler(MessageHandler(filters.TEXT, text_msg))   # 4. 通用訊息（最後）
```

### 2. 錯誤處理

```python
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """全域性錯誤處理"""
    logger.error(f"更新 {update} 引起錯誤", exc_info=context.error)

    # 通知使用者
    if update and update.effective_message:
        await update.effective_message.reply_text("操作失敗，請重試")

app.add_error_handler(error_handler)
```

### 3. 回撥資料管理

```python
# 使用結構化的 callback_data
callback_data = "action:page:item"  # 例如 "view:1:product_123"

# 解析回撥資料
async def callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    parts = query.data.split(":")
    action, page, item = parts

    if action == "view":
        await show_item(query, page, item)
```

### 4. 鍵盤設計原則

- **簡潔**：每行最多 2-3 個按鈕
- **清晰**：使用 emoji 增強識別度
- **一致**：保持統一的佈局風格
- **響應**：及時反饋使用者操作

### 5. 安全考慮

```python
# 驗證使用者許可權
ADMIN_IDS = [123456789]

async def admin_only(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("無許可權")
        return

    # 執行管理員操作
```

### 6. 部署方案

**Webhook（推薦生產環境）：**
```python
from flask import Flask, request

app_flask = Flask(__name__)

@app_flask.route('/webhook', methods=['POST'])
def webhook():
    update = Update.de_json(request.get_json(), bot)
    application.update_queue.put(update)
    return "OK"

# 設定 webhook
bot.set_webhook(f"https://yourdomain.com/webhook")
```

**Systemd Service（Linux）：**
```ini
[Unit]
Description=Telegram Bot
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/bot
ExecStart=/path/to/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 7. 常用庫版本

```txt
# requirements.txt
python-telegram-bot==20.7
python-dotenv==1.0.0
aiosqlite==0.19.0
httpx==0.25.2
```

---

## 快速參考

### Inline Keyboard 按鈕型別

```python
InlineKeyboardButton("文字", callback_data="data")     # 回撥按鈕
InlineKeyboardButton("連結", url="https://...")        # URL按鈕
InlineKeyboardButton("切換", switch_inline_query="")   # 內聯查詢
InlineKeyboardButton("登入", login_url=...)            # 登入按鈕
InlineKeyboardButton("支付", pay=True)                 # 支付按鈕
InlineKeyboardButton("應用", web_app=WebAppInfo(...))  # Mini App
```

### 常用事件型別

- `events.NewMessage` - 新訊息
- `events.CallbackQuery` - 回撥查詢
- `events.InlineQuery` - 內聯查詢
- `events.ChatAction` - 群組動作

---

**這份指南涵蓋了 Telegram Bot 按鈕和鍵盤的所有核心實現！**

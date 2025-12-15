# 🎯 AI Skills 技能庫

`skills/` 目錄存放 AI 技能（Skills），這些是比提示詞更高階的能力封裝，可以讓 AI 在特定領域表現出專家級水平。當前包含 **14 個**專業技能。

## 目錄結構

```
skills/
├── README.md                # 本檔案
│
├── # === 元技能（核心） ===
├── claude-skills/           # ⭐ 元技能：生成 Skills 的 Skills（11KB）
│
├── # === Claude 工具 ===
├── claude-code-guide/       # Claude Code 使用指南（9KB）
├── claude-cookbooks/        # Claude API 最佳實踐（9KB）
│
├── # === 資料庫 ===
├── postgresql/              # ⭐ PostgreSQL 專家技能（76KB，最詳細）
├── timescaledb/             # 時序資料庫擴充套件（3KB）
│
├── # === 加密貨幣/量化 ===
├── ccxt/                    # 加密貨幣交易所統一 API（18KB）
├── coingecko/               # CoinGecko 行情 API（3KB）
├── cryptofeed/              # 加密貨幣即時資料流（6KB）
├── hummingbot/              # 量化交易機器人框架（4KB）
├── polymarket/              # 預測市場 API（6KB）
│
├── # === 開發工具 ===
├── telegram-dev/            # Telegram Bot 開發（18KB）
├── twscrape/                # Twitter/X 資料抓取（11KB）
├── snapdom/                 # DOM 快照工具（8KB）
└── proxychains/             # 代理鏈配置（6KB）
```

## Skills 一覽表

### 按檔案大小排序（詳細程度）

| 技能 | 大小 | 領域 | 說明 |
|------|------|------|------|
| **postgresql** | 76KB | 資料庫 | ⭐ 最詳細，PostgreSQL 完整專家技能 |
| **telegram-dev** | 18KB | Bot 開發 | Telegram Bot 開發完整指南 |
| **ccxt** | 18KB | 交易 | 加密貨幣交易所統一 API |
| **twscrape** | 11KB | 資料採集 | Twitter/X 資料抓取 |
| **claude-skills** | 11KB | 元技能 | ⭐ 生成 Skills 的 Skills |
| **claude-code-guide** | 9KB | 工具 | Claude Code 使用最佳實踐 |
| **claude-cookbooks** | 9KB | 工具 | Claude API 使用示例 |
| **snapdom** | 8KB | 前端 | DOM 快照與測試 |
| **cryptofeed** | 6KB | 資料流 | 加密貨幣即時資料流 |
| **polymarket** | 6KB | 預測市場 | Polymarket API 整合 |
| **proxychains** | 6KB | 網路 | 代理鏈配置與使用 |
| **hummingbot** | 4KB | 量化 | 量化交易機器人框架 |
| **timescaledb** | 3KB | 資料庫 | PostgreSQL 時序擴充套件 |
| **coingecko** | 3KB | 行情 | CoinGecko 行情 API |

### 按領域分類

#### 🔧 元技能與工具

| 技能 | 說明 | 推薦場景 |
|------|------|----------|
| `claude-skills` | 生成 Skills 的 Skills | 建立新技能時必用 |
| `claude-code-guide` | Claude Code CLI 使用指南 | 日常開發 |
| `claude-cookbooks` | Claude API 最佳實踐 | API 整合 |

#### 🗄️ 資料庫

| 技能 | 說明 | 推薦場景 |
|------|------|----------|
| `postgresql` | PostgreSQL 完整指南（76KB） | 關係型資料庫開發 |
| `timescaledb` | 時序資料庫擴充套件 | 時間序列資料 |

#### 💰 加密貨幣/量化

| 技能 | 說明 | 推薦場景 |
|------|------|----------|
| `ccxt` | 交易所統一 API | 多交易所對接 |
| `coingecko` | 行情資料 API | 價格查詢 |
| `cryptofeed` | 即時資料流 | WebSocket 行情 |
| `hummingbot` | 量化交易框架 | 自動化交易 |
| `polymarket` | 預測市場 API | 預測市場交易 |

#### 🛠️ 開發工具

| 技能 | 說明 | 推薦場景 |
|------|------|----------|
| `telegram-dev` | Telegram Bot 開發 | Bot 開發 |
| `twscrape` | Twitter 資料抓取 | 社交媒體資料 |
| `snapdom` | DOM 快照 | 前端測試 |
| `proxychains` | 代理鏈配置 | 網路代理 |

## Skills vs Prompts 的區別

| 維度 | Prompts（提示詞） | Skills（技能） |
|------|------------------|----------------|
| 粒度 | 單次任務指令 | 完整能力封裝 |
| 複用性 | 複製貼上 | 配置後自動生效 |
| 上下文 | 需手動提供 | 內建領域知識 |
| 適用場景 | 臨時任務 | 長期專案 |
| 結構 | 單檔案 | 目錄（含 assets/scripts/references） |

## 技能目錄結構

每個技能遵循統一結構：

```
skill-name/
├── SKILL.md         # 技能主檔案，包含領域知識和規則
├── assets/          # 靜態資源（圖片、配置模板等）
├── scripts/         # 輔助指令碼
└── references/      # 參考文件
```

## 快速使用

### 1. 檢視技能

```bash
# 檢視元技能
cat skills/claude-skills/SKILL.md

# 檢視 PostgreSQL 技能（最詳細）
cat skills/postgresql/SKILL.md

# 檢視 Telegram Bot 開發技能
cat skills/telegram-dev/SKILL.md
```

### 2. 複製到專案中使用

```bash
# 複製整個技能目錄
cp -r skills/postgresql/ ./my-project/

# 或只複製主檔案到 CLAUDE.md
cp skills/postgresql/SKILL.md ./CLAUDE.md
```

### 3. 結合 Claude Code 使用

在專案根目錄建立 `CLAUDE.md`，引用技能：

```markdown
# 專案規則

請參考以下技能檔案：
@skills/postgresql/SKILL.md
@skills/telegram-dev/SKILL.md
```

## 建立自定義 Skill

### 方法一：使用元技能生成（推薦）

1. 準備領域資料（文件、程式碼、規範）
2. 將資料和 `skills/claude-skills/SKILL.md` 一起提供給 AI
3. AI 會生成針對該領域的專用 Skill

```bash
# 示例：讓 AI 讀取元技能後生成新技能
cat skills/claude-skills/SKILL.md
# 然後告訴 AI：請根據這個元技能，為 [你的領域] 生成一個新的 SKILL.md
```

### 方法二：手動建立

```bash
# 建立技能目錄
mkdir -p skills/my-skill/{assets,scripts,references}

# 建立主檔案
cat > skills/my-skill/SKILL.md << 'EOF'
# My Skill

## 概述
簡要說明技能用途和適用場景

## 領域知識
- 核心概念
- 最佳實踐
- 常見模式

## 規則與約束
- 必須遵守的規則
- 禁止的操作
- 邊界條件

## 示例
具體的使用示例和程式碼片段

## 常見問題
FAQ 和解決方案
EOF
```

## 核心技能詳解

### `claude-skills/SKILL.md` - 元技能 ⭐

**生成 Skills 的 Skills**，是建立新技能的核心工具。

使用方法：
1. 準備你的領域資料（文件、程式碼、規範等）
2. 將資料和 SKILL.md 一起提供給 AI
3. AI 會生成針對該領域的專用 Skill

### `postgresql/SKILL.md` - PostgreSQL 專家 ⭐

最詳細的技能（76KB），包含：
- 資料庫設計最佳實踐
- 查詢最佳化技巧
- 索引策略
- 效能調優
- 常見問題解決方案
- SQL 程式碼示例

### `telegram-dev/SKILL.md` - Telegram Bot 開發

完整的 Telegram Bot 開發指南（18KB）：
- Bot API 使用
- 訊息處理
- 鍵盤與回撥
- Webhook 配置
- 錯誤處理

### `ccxt/SKILL.md` - 加密貨幣交易所 API

統一的交易所 API 封裝（18KB）：
- 支援 100+ 交易所
- 統一的資料格式
- 訂單管理
- 行情獲取

## 相關資源

- [Skills 生成器](https://github.com/yusufkaraaslan/Skill_Seekers) - 把任何資料轉為 AI Skills
- [元技能檔案](./claude-skills/SKILL.md) - 生成 Skills 的 Skills
- [提示詞庫](../prompts/) - 更細粒度的提示詞集合
- [Claude Code 指南](./claude-code-guide/SKILL.md) - Claude Code 使用最佳實踐
- [文件庫](../documents/) - 方法論與開發經驗

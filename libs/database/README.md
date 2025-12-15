# 🗄️ libs/database：資料庫適配層（預留）

`libs/database/` 預留給未來的“儲存適配層”。目標是把資料庫的細節（連線、遷移、事務、查詢）封裝在一個清晰邊界內，避免業務程式碼到處散落 SQL/ORM。

## 設計邊界（先寫清楚再實現）

- 這裡負責：連線管理、遷移指令碼、ORM/SQL 模型、統一的查詢/事務封裝
- 這裡不負責：業務規則、HTTP/API 邏輯、領域物件的複雜編排

## 推薦目錄結構（落地時按需取捨）

```
libs/database/
├── README.md
├── __init__.py
├── connection.py             # 連線與池化
├── migrations/               # 遷移指令碼（Alembic/Flyway/自研均可）
├── repositories/             # 資料訪問層（可選）
└── models/                   # ORM 模型或 SQL schema（可選）
```

## 何時開始實現

當倉庫出現“需要長期儲存/查詢的資料”且 **檔案系統不夠用** 時，再把這一層落地；否則保持為空，避免過早引入複雜度。

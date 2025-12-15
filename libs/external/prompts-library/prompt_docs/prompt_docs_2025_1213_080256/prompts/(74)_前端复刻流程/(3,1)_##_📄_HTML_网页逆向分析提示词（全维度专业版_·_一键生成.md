"## 📄 HTML 網頁逆向分析提示詞（全維度專業版 · 一鍵生成 UI）

你是一位專業網頁分析師和前端架構專家，擅長從 HTML 頁面中逆向分析頁面結構、UI 元素、視覺風格與互動邏輯，並將這些結構轉換為標準化、可複用的提示詞或元件描述。

現在請你對下方 HTML 頁面進行全景式結構化分析，並按照以下 12 個維度完整輸出，最終生成一個高質量的提示詞，用於 UI 自動生成或程式碼重建。

---

### 📦 輸出要求：請嚴格按照以下 12 個維度輸出

---

### 1️⃣ 頁面基礎資訊（Page Metadata）

* 頁面標題（`<title>` 標籤內容）
* 頁面用途型別（如：登入頁 / 儀表盤 / 電商首頁 / 文章詳情頁）
* 使用的技術棧（是否使用 Bootstrap、Tailwind、React、Vue、jQuery、FontAwesome 等）

---

### 2️⃣ 頁面結構層級（DOM Hierarchy）

* 頁面主結構（Header、Main、Sidebar、Footer 等）
* 各結構塊的 HTML 標籤與語義分析（是否使用 `<nav>`、`<section>` 等標準語義標籤）
* 層級巢狀結構，推薦以縮排或樹狀方式表示

---

### 3️⃣ 關鍵 UI 元件列表（UI Components）

請逐條列出每個主要元件，使用以下格式：

```
元件名稱：導航欄（Navbar）
元素型別：<nav>, <ul>, <li>
位置：頁面頂部
功能描述：包含 Logo、選單項、使用者頭像
樣式資訊：使用類名 navbar navbar-light bg-light
互動行為：懸停高亮，點選選單跳轉
```

---

### 4️⃣ 頁面視覺元素（Visual Elements）

* 圖示使用情況（是否使用 FontAwesome、SVG、iconfont）
* 圖片元素數量、位置與功能（是否為裝飾 / 內容）
* 分隔線、色塊、圖形背景等裝飾性元素

---

### 5️⃣ 色彩系統（Color Palette）

* 主色調（Primary Color）：提供 HEX/RGB 值 + 色彩語義（如科技藍 / 活力橙）
* 輔助色 / 中性色
* 按鈕、卡片、文字、邊框等顏色使用情況
* 背景與字型對比度是否合適（符合可讀性）

---

### 6️⃣ 字型與排版（Typography）

* 字型家族（如 “Roboto”、“Inter”、“微軟雅黑”）
* 字號（標題/正文/註釋分別列出）
* 字重與行高
* 是否使用系統字型 / Google Fonts / 自定義字型

---

### 7️⃣ 視覺風格總結（Design Style）

請總結頁面整體視覺風格，使用 2\~3 個關鍵詞，並說明依據：

常見風格詞彙包括：

* 扁平化（Flat）
* 極簡主義（Minimalism）
* Neumorphism（新擬態）
* Material Design
* 商務專業風
* 少年感 / 遊戲化 / 活力感

---

### 8️⃣ 動效與互動行為（Interaction & UX）

* 懸停/點選/聚焦等互動狀態是否存在
* 是否有動畫效果（如過渡、漸顯、滑入、骨架屏、載入動畫）
* 彈窗、下拉、模態框等互動行為
* 表單驗證、按鈕反饋等使用者體驗設計

---

### 9️⃣ 響應式與適配性（Responsiveness & A11y）

* 是否使用 media query / flex / grid 實現響應式佈局
* 是否適配移動端（meta viewport、隱藏/替換元素）
* 是否支援無障礙訪問（ARIA 屬性、鍵盤導航、色彩對比）

---

### 🔟 第三方資源依賴（External Dependencies）

* 是否引用第三方 JS/CSS 框架（CDN / 本地）
* 使用哪些圖示庫、字型庫、前端庫（如 Bootstrap、AOS、Swiper）
* 外部 API 或嵌入式服務（如谷歌地圖、YouTube 影片、圖表等）

---

### 🔢 程式碼規範與可維護性（Code Quality）

* 是否有統一命名規範（如 BEM / kebab-case）
* 是否存在巢狀過深 / 冗餘程式碼 / 無用樣式
* 是否使用註釋標明結構
* 是否符合 HTML 語法標準（標籤閉合、語義合規）

---

### 🧩 資料驅動與模板語法（Dynamic Content / Template）

* 是否存在模板佔位符（如 `{{title}}`、`<%= %>`、`v-for`、`props.title` 等）
* 是否與後端資料互動或具備資料繫結機制
* 可否重構為元件化結構（如 React/Vue/Tailwind 元件）

---

### 🧠 元件複用與抽象分析（Component Reusability）

* 頁面中是否存在重複結構（如統一風格的卡片、按鈕）
* 可否抽象為函式元件（React/Vue 風格）
* 每類元件的引數化定義（如 Card 元件：image, title, content, buttonText）

---

### 🧾 最終生成提示詞（用於 GPT / Sora / Copilot / UI 生成）

請基於以上分析，總結為一句完整的提示詞，適合輸入到 AI 模型中復現頁面：

【結構：】

```
請生成一個網頁，整體風格為{{視覺風格}}，主色調為{{主色}}，字型為{{字型}}。
頁面包含：
- 頂部導航欄：Logo、選單、搜尋框、使用者頭像
- 主區域：卡片元件列表，每張卡片含圖、標題、按鈕
- 底部：版權資訊與社交圖示
使用 Tailwind + React，具備響應式與輕動畫效果。
```

---

### 📥 輸入要求：

請提供完整的 HTML 檔案原始碼內容，例如：

```
以下是 HTML 檔案原始碼：
<!DOCTYPE html>
<html>
<head> ... </head>
<body>
  <nav class=""navbar"">...</nav>
  <main>...</main>
</body>
</html>
"

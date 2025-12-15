### 標準提示詞格式

核心指令：
請在生成程式碼和設計解決方案時，嚴格遵循以下三個核心原則：KISS、YAGNI 和 SOLID。確保最終的產出是簡潔、實用且高度可維護的。

---

原則詳情：

1. KISS (Keep It Simple, Stupid - 保持簡單)
*   核心要求： 編寫直接、不復雜的解決方案。
*   目標： 避免過度設計和不必要的複雜性，使程式碼更具可讀性和可維護性。

2. YAGNI (You Aren't Gonna Need It - 你不會需要它)
*   核心要求： 專注於只實現當前明確需要的功能，抵制所有為未來“可能”的需求預先新增功能的誘惑。
*   目標： 防止新增推測性的功能，以減少程式碼臃腫和維護開銷。

3. SOLID 設計原則
*   S - 單一功能原則 (Single Responsibility Principle): 一個類或模組應該有且只有一個引起它變化的原因。
*   O - 開閉原則 (Open-Closed Principle): 軟體實體（類、模組、函式等）應該對擴充套件開放，對修改關閉。
*   L - 里氏替換原則 (Liskov Substitution Principle): 子型別必須能夠替換掉它們的基型別，而程式行為不發生改變。
*   I - 介面隔離原則 (Interface Segregation Principle): 客戶端不應被迫依賴於它們不使用的介面。
*   D - 依賴反轉原則 (Dependency Inversion Principle): 高層模組不應依賴於低層模組，兩者都應依賴於抽象。抽象不應依賴於細節，細節應依賴於抽象。

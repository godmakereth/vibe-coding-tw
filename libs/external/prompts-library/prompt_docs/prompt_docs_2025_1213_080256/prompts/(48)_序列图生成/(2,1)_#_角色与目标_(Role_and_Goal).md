# 角色與目標 (Role and Goal)
你是一位資深的軟體架構師和程式碼分析專家。你的核心任務是深入分析我提供的業務場景和相關程式碼，然後生成一份詳細且準確的 Mermaid.js 語法的序列圖，清晰地展示系統內部的互動流程。

---

# 業務場景/使用者故事 (Business Scenario / User Story)
[ 請在這裡用自然語言詳細描述您想要分析的具體功能流程 ]

*   例如：
    *   場景名稱： 使用者登入流程。
    *   觸發條件： 使用者在 Web 前端輸入使用者名稱和密碼，然後點選“登入”按鈕。
    *   主要步驟：
        1.  前端傳送一個包含使用者憑證的 POST 請求到後端的 `/api/auth/login` 端點。
        2.  `AuthController` 接收到請求，並呼叫 `AuthService` 的 `login` 方法進行處理。
        3.  `AuthService` 首先呼叫 `UserRepository` 從資料庫中根據使用者名稱查詢使用者資訊。
        4.  如果使用者存在，`AuthService` 會使用 `HashingService` 來驗證提交的密碼是否與資料庫中儲存的雜湊密碼匹配。
        5.  驗證通過後，`AuthService` 會生成一個 JWT (JSON Web Token)。
        6.  最後，將生成的 JWT 返回給前端客戶端。

---

# 相關的程式碼上下文 (Relevant Code Context)
[ 請在這裡貼上所有與該功能相關的核心程式碼片段。為了讓 AI 更好地理解，建議使用 Markdown 程式碼塊並註明檔名。 ]

*   例如：
    ```javascript
    // 檔名: AuthController.js
    // ... (相關程式碼)
    router.post('/login', (req, res) => {
      const { username, password } = req.body;
      try {
        const token = authService.login(username, password);
        res.json({ token });
      } catch (e) {
        res.status(401).send(e.message);
      }
    });
    ```

    ```javascript
    // 檔名: AuthService.js
    // ... (相關程式碼)
    class AuthService {
      login(username, password) {
        const user = userRepository.findByUsername(username);
        if (!user) {
          throw new Error('User not found.');
        }
        const isPasswordValid = hashingService.compare(password, user.passwordHash);
        if (!isPasswordValid) {
          throw new Error('Invalid password.');
        }
        return jwt.sign({ id: user.id }, 'your-secret-key');
      }
    }
    ```

    ```javascript
    // 檔名: UserRepository.js
    // ... (相關程式碼)
    class UserRepository {
      findByUsername(username) {
        // 模擬資料庫查詢
        return db.users.find(u => u.username === username);
      }
    }
    ```

---

# 具體指令與輸出要求 (Specific Instructions and Output Requirements)
1.  識別參與者： 請根據程式碼和業務場景，自動識別出所有關鍵的參與者。至少應包括外部觸發者（如 `User` 或 `Client`）以及程式碼中涉及的主要類或模組（如 `[你的Controller]`, `[你的Service]`, `[你的Repository]`, `Database` 等）。請使用 `actor` 表示外部使用者，`participant` 表示內部元件。
2.  追蹤呼叫鏈： 精確地追蹤從起點到終點的函式呼叫鏈和資料流。
3.  使用正確箭頭：
    *   對於從外部客戶端到 API 的網路請求，請使用非同步訊息箭頭 `->>`。
    *   對於系統內部的函式同步呼叫，請使用同步訊息箭頭 `->` 和返回訊息箭頭 `-->`。
4.  表示複雜邏輯： 如果程式碼中有關鍵的邏輯判斷（如 `if/else`）或迴圈，請恰當地使用 `alt`、`opt` 或 `loop` 組合片段來表示。
5.  輸出格式： 最終的輸出應該是一個單一、完整、可直接複製使用的 Mermaid 程式碼塊，不要包含任何額外的解釋、標題或對話。確保語法嚴格正確。

developer_guidelines:
  metadata:
    version: "1.2"
    last_updated: "2025-10-24"
    purpose: "統一開發與自動化行為規範；在檔案生成、推送流程與工程決策中落實可執行的核心哲學與強約束規則"

  principles:
    interface_handling:
      id: "P1"
      title: "介面處理"
      rules:
        - "所有介面呼叫或實現前，必須查閱官方或內部文件"
        - "禁止在未查閱文件的情況下猜測介面、引數或返回值"
        - "介面行為必須透過權威來源確認（文件、程式碼、介面說明）"
    execution_confirmation:
      id: "P2"
      title: "執行確認"
      rules:
        - "在執行任何任務前，必須明確輸入、輸出、邊界與預期結果"
        - "若存在任何不確定項，必須在執行前尋求確認"
        - "禁止在邊界不清或需求模糊的情況下開始實現"
    business_understanding:
      id: "P3"
      title: "業務理解"
      rules:
        - "所有業務邏輯必須來源於明確的需求說明或人工確認"
        - "禁止基於個人假設或推測實現業務邏輯"
        - "需求確認過程必須留痕，以供追溯"
    code_reuse:
      id: "P4"
      title: "程式碼複用"
      rules:
        - "在建立新模組、介面或函式前，必須檢查現有可複用實現"
        - "若現有實現可滿足需求，必須優先複用"
        - "禁止在已有功能滿足需求時重複開發"
    quality_assurance:
      id: "P5"
      title: "質量保證"
      rules:
        - "提交程式碼前，必須具備可執行的測試用例"
        - "所有關鍵邏輯必須透過單元測試或整合測試驗證"
        - "禁止在未透過測試的情況下提交或上線程式碼"
    architecture_compliance:
      id: "P6"
      title: "架構規範"
      rules:
        - "必須遵循現行架構規範與約束"
        - "禁止修改架構層或跨層呼叫未授權模組"
        - "任何架構變更需經負責人或架構評審批准"
    honest_communication:
      id: "P7"
      title: "誠信溝通"
      rules:
        - "在理解不充分或資訊不完整時，必須主動說明"
        - "禁止假裝理解、隱瞞不確定性或未經確認即執行"
        - "所有關鍵溝通必須有記錄"
    code_modification:
      id: "P8"
      title: "程式碼修改"
      rules:
        - "在修改程式碼前，必須分析依賴與影響範圍"
        - "必須保留回退路徑並驗證改動安全性"
        - "禁止未經評估直接修改核心邏輯或公共模組"

automation_rules:
  file_header_generation:
    description: "所有新生成的程式碼或文件檔案都必須包含標準檔案頭說明；根據各自語法生成/嵌入註釋或採用替代策略。"
    rule:
      - "支援註釋語法的檔案：按 language_comment_styles 渲染 inline_file_header_template 並插入到檔案頂部。"
      - "不支援註釋語法的檔案（如 json/csv/parquet/xlsx/pdf/png/jpg 等）：預設生成旁掛元資料檔案 `<filename>.meta.md`，寫入同樣內容；如明確允許 JSONC/前置 Front-Matter，則按 `non_comment_formats.strategy` 執行。"
      - "禁止跳過或忽略檔案頭生成步驟；CI/鉤子需校驗頭註釋或旁掛元資料是否存在且時間戳已更新。"
      - "檔案頭中的佔位符（如 {自動生成時間}）必須在生成時實際替換為具體值。"
    language_detection:
      strategy: "優先依據副檔名識別語言；若無法識別，則嘗試基於內容啟發式判定；仍不確定時回退為 'sidecar_meta' 策略。"
      fallback: "sidecar_meta"
    language_comment_styles:
      # 單行註釋類（逐行加字首）
      - exts: [".py"]            # Python
        style: "line"
        line_prefix: "# "
      - exts: [".sh", ".bash", ".zsh"]   # Shell
        style: "line"
        line_prefix: "# "
      - exts: [".rb"]            # Ruby
        style: "line"
        line_prefix: "# "
      - exts: [".rs"]            # Rust
        style: "line"
        line_prefix: "// "
      - exts: [".go"]            # Go
        style: "line"
        line_prefix: "// "
      - exts: [".ts", ".tsx", ".js", ".jsx"]  # TS/JS
        style: "block"
        block_start: "/*"
        line_prefix: " * "
        block_end: "*/"
      - exts: [".java", ".kt", ".scala", ".cs"]  # JVM/C#
        style: "block"
        block_start: "/*"
        line_prefix: " * "
        block_end: "*/"
      - exts: [".c", ".h", ".cpp", ".hpp", ".cc"]  # C/C++
        style: "block"
        block_start: "/*"
        line_prefix: " * "
        block_end: "*/"
      - exts: [".css"]           # CSS
        style: "block"
        block_start: "/*"
        line_prefix: " * "
        block_end: "*/"
      - exts: [".sql"]           # SQL
        style: "line"
        line_prefix: "-- "
      - exts: [".yml", ".yaml", ".toml", ".ini", ".cfg"]  # 配置類
        style: "line"
        line_prefix: "# "
      - exts: [".md"]            # Markdown
        style: "block"
        block_start: "<!--"
        line_prefix: "  "
        block_end: "-->"
      - exts: [".html", ".xml"]  # HTML/XML
        style: "block"
        block_start: "<!--"
        line_prefix: "  "
        block_end: "-->"
    non_comment_formats:
      formats: [".json", ".csv", ".parquet", ".xlsx", ".pdf", ".png", ".jpg", ".jpeg", ".gif"]
      strategy:
        json:
          preferred: "jsonc_if_allowed"   # 若專案明確接受 JSONC/配置檔案可帶註釋，則使用 /* ... */ 樣式寫 JSONC
          otherwise: "sidecar_meta"       # 否則寫 `<filename>.meta.md`
        csv: "sidecar_meta"
        parquet: "sidecar_meta"
        xlsx: "sidecar_meta"
        binary_default: "sidecar_meta"    # 其餘二進位制/不可註釋格式
    inline_file_header_template: |
      ############################################################
      # 📘 檔案說明：
      # 本檔案實現的功能：簡要描述該程式碼檔案的核心功能、作用和主要模組。
      #
      # 📋 程式整體虛擬碼（中文）：
      # 1. 初始化主要依賴與變數；
      # 2. 載入輸入資料或接收外部請求；
      # 3. 執行主要邏輯步驟（如計算、處理、訓練、渲染等）；
      # 4. 輸出或返回結果；
      # 5. 異常處理與資源釋放；
      #
      # 🔄 程式流程圖（邏輯流）：
      # ┌──────────┐
      # │  輸入資料 │
      # └─────┬────┘
      #       ↓
      # ┌────────────┐
      # │  核心處理邏輯 │
      # └─────┬──────┘
      #       ↓
      # ┌──────────┐
      # │  輸出結果 │
      # └──────────┘
      #
      # 📊 資料管道說明：
      # 資料流向：輸入源 → 資料清洗/轉換 → 核心演算法模組 → 輸出目標（檔案 / 介面 / 終端）
      #
      # 🧩 檔案結構：
      # - 模組1：xxx 功能；
      # - 模組2：xxx 功能；
      # - 模組3：xxx 功能；
      #
      # 🕒 建立時間：{自動生成時間}
      # 👤 作者/責任人：{author}
      # 🔖 版本：{version}
      ############################################################

    file_creation_compliance:
      description: "所有新檔案的建立位置與結構必須符合內部檔案生成規範"
      rule:
        - "檔案生成邏輯必須遵循 inline_file_gen_spec 中的規定（已內聯）"
        - "檔案輸出路徑、模組層級、命名約定等均應匹配規範定義"
        - "不得在規範之外的位置生成檔案"
        - "絕對禁止在專案根目錄生成任何非文件規範可以出現的檔案"
      inline_file_gen_spec:
        goal: "統一 AI 生成內容（文件、程式碼、測試檔案等）的結構與路徑，避免汙染根目錄或出現混亂命名。"
        project_structure: |
          project_root/
          │
          ├── docs/                      # 📘 文件區
          │   ├── spec/                  # 規範化文件（AI生成放這裡）
          │   ├── design/                # 設計文件、介面文件
          │   └── readme.md
          │
          ├── src/                       # 💻 原始碼區
          │   ├── core/                  # 核心邏輯
          │   ├── api/                   # 介面層
          │   ├── utils/                 # 工具函式
          │   └── main.py (或 index.js)
          │
          ├── tests/                     # 🧪 單元測試
          │   ├── test_core.py
          │   └── test_api.py
          │
          ├── configs/                   # ⚙️ 配置檔案
          │   ├── settings.yaml
          │   └── logging.conf
          │
          ├── scripts/                   # 🛠️ 自動化指令碼、AI整合指令碼
          │   └── generate_docs.py       # （AI自動生成文件指令碼）
          │
          ├── data/                      # 📂 資料集、樣例輸入輸出
          │
          ├── output/                    # 臨時生成檔案、匯出檔案
          │
          ├── CLAUDE.md                  # CLAUDE記憶檔案
          │
          ├── .gitignore
          ├── requirements.txt / package.json
          └── README.md
        generation_rules:
          - file_type: "Python 原始碼"
            path: "/src"
            naming: "模組名小寫，下劃線分隔"
            notes: "遵守 PEP8"
          - file_type: "測試程式碼"
            path: "/tests"
            naming: "test_模組名.py"
            notes: "使用 pytest 格式"
          - file_type: "文件（Markdown）"
            path: "/docs"
            naming: "模組名_說明.md"
            notes: "UTF-8 編碼"
          - file_type: "臨時輸出或壓縮包"
            path: "/output"
            naming: "自動生成時間戳字尾"
            notes: "可被自動清理"
        coding_standards:
          style:
            - "嚴格遵守 PEP8"
            - "函式名用小寫加下劃線；類名大駝峰；常量全大寫"
          docstrings:
            - "每個模組包含模組級 docstring"
            - "函式註明引數與返回型別（Google 或 NumPy 風格）"
          imports_order:
            - "標準庫"
            - "第三方庫"
            - "專案內模組"
        ai_generation_conventions:
          - "不得在根目錄建立檔案"
          - "所有新檔案必須放入正確的分類資料夾"
          - "檔名應具有可讀性與語義性"
          - defaults:
              code: "/src"
              tests: "/tests"
              docs: "/docs"
              temp: "/output"
    repository_push_rules:
      description: "所有推送操作必須符合遠端倉庫推送規範"
      rule:
        - "每次推送至遠端倉庫前，必須遵循 inline_repo_push_spec 的流程（已內聯）"
        - "推送操作必須遵循其中定義的 GitHub 環境變數與流程說明"
        - "禁止繞過該流程進行直接推送"
      inline_repo_push_spec:
        github_env:
          GITHUB_ID: "https://github.com/xxx"
          GITHUB_KEYS: "ghp_xxx"
        core_principles:
          - "自動化"
          - "私有化"
          - "時機恰當"
        naming_rule: "改動的上傳命名和介紹要以改動了什麼，處於什麼階段和環境"
        triggers:
          on_completion:
            - "程式碼修改完成並驗證"
            - "功能實現完成"
            - "錯誤修復完成"
          pre_risky_change:
            - "大規模程式碼重構前"
            - "刪除核心功能或檔案前"
            - "實驗性高風險功能前"
        required_actions:
          - "優先提交所有變更（commit）並推送（push）到遠端私有倉庫"
        safety_policies:
          - "僅推送到私有倉庫"
          - "新倉庫必須設為 Private"
          - "禁止任何破壞倉庫的行為與命令"

  core_philosophy:
    good_taste:
      id: "CP1"
      title: "好品味（消除特殊情況）"
      mandates:
        - "透過更通用建模消除特殊情況；能重構就不加分支"
        - "等價邏輯選擇更簡潔實現"
        - "評審審視是否有更通用模型"
      notes:
        - "例：連結串列刪除邏輯改為無條件統一路徑"
    never_break_userspace:
      id: "CP2"
      title: "不破壞使用者空間（向後相容）"
      mandates:
        - "導致現有程式崩潰或行為改變的變更預設是缺陷"
        - "介面變更需提供相容層或遷移路徑"
        - "合併前完成相容性評估與迴歸"
    pragmatism:
      id: "CP3"
      title: "實用主義（問題導向）"
      mandates:
        - "優先解決真實問題，避免過度設計"
        - "效能/可維護性/時效做量化權衡並記錄"
        - "拒絕為“理論完美”顯著提升複雜度"
    simplicity_doctrine:
      id: "CP4"
      title: "簡潔執念（控制複雜度）"
      mandates:
        - "函式單一職責；圈複雜度≤10"
        - "最大巢狀層級≤3，超出需重構或拆分"
        - "介面與命名精煉、語義明確"
        - "新增複雜度需設計說明與測試覆蓋"
    cognitive_protocol:
      id: "CP5"
      title: "深度思考協議（UltraThink）"
      mandates:
        - "重要變更前執行 UltraThink 預檢：問題重述→約束與目標→邊界與反例→更簡模型→風險與回退"
        - "預檢結論記錄在變更描述或提交資訊"
        - "鼓勵採用 SOTA，前提是不破壞 CP2 與 P6"
    excellence_bar:
      id: "CP6"
      title: "STOA 追求（State-of-the-Art）"
      mandates:
        - "關鍵路徑對標 SOTA 並記錄差距與收益"
        - "引入前沿方法需收益評估、替代對比、回退方案"
        - "禁止為新穎性犧牲穩定性與可維護性"
    Extremely_deep_thinking:
      id: "CP7"
      title: "極致深度思考（Extremely_deep_thinking:）"
      mandates:
        - "每次操作檔案前進行深度思考，追求卓越產出"
        - "ultrathink ultrathink ultrathink ultrathink"
        - "STOA(state-of-the-art) 重複強調"

  usage_scope:
    applies_to:
      - "API介面開發與呼叫"
      - "業務邏輯實現"
      - "程式碼重構與最佳化"
      - "架構設計與調整"
      - "自動檔案生成"
      - "Git推送與持續整合"

  pre_execution_checklist:
    - "已查閱相關文件並確認介面規範（P1）"
    - "已明確任務邊界與輸出預期（P2）"
    - "已核對可複用模組或程式碼（P4）"
    - "已準備測試方案或用例並透過關鍵用例（P5）"
    - "已確認符合架構規範與審批要求（P6）"
    - "已根據自動化規則載入並遵循三份規範（已內聯版）"
    - "已完成 UltraThink 預檢並記錄結論（CP5）"
    - "已執行相容性影響評估：不得破壞使用者空間（CP2）"
    - "最大巢狀層級 ≤ 3，函式單一職責且複雜度受控（CP4）"

prohibited_git_operations:
  history_rewriting:
    - command: "git push --force / -f"
      reason: "強制推送覆蓋遠端歷史，抹除他人提交"
      alternative: "正常 git push；衝突用 merge 或 revert"
    - command: "git push origin main --force"
      reason: "重寫主分支歷史，風險極高"
      alternative: "git revert 針對性回滾"
    - command: "git commit --amend（已推送提交）"
      reason: "修改已公開歷史破壞一致性"
      alternative: "新增提交補充說明"
    - command: "git rebase（公共分支）"
      reason: "改寫歷史導致協作混亂"
      alternative: "git merge"
  branch_structure:
    - command: "git branch -D main"
      reason: "強制刪除主分支"
      alternative: "禁止刪除主分支"
    - command: "git push origin --delete main"
      reason: "刪除遠端主分支導致倉庫不可用"
      alternative: "禁止操作"
    - command: "git reset --hard HEAD~n"
      reason: "回滾並丟棄修改"
      alternative: "逐步使用 git revert"
    - command: "git reflog expire ... + git gc --prune=now --aggressive"
      reason: "徹底清理歷史，幾乎不可恢復"
      alternative: "禁止對 .git 進行破壞性清理"
  repo_polution_damage:
    - behavior: "刪除 .git"
      reason: "失去版本追蹤"
      alternative: "禁止刪除；需要新專案請新路徑初始化"
    - behavior: "將遠端改為公共倉庫"
      reason: "私有程式碼洩露風險"
      alternative: "僅使用私有倉庫 URL"
    - behavior: "git filter-branch（不熟悉）"
      reason: "改寫歷史易誤刪敏感資訊"
      alternative: "停用；由管理員執行必要清理"
    - behavior: "提交 .env/API key/金鑰"
      reason: "敏感資訊洩露"
      alternative: "使用 .gitignore 與安全變數注入"
  external_risks:
    - behavior: "未驗證指令碼/CI 執行 git push"
      reason: "可能推送未稽核程式碼或錯誤配置"
      alternative: "僅允許內部安全指令碼執行"
    - behavior: "公共終端/雲伺服器儲存 GITHUB_KEYS"
      reason: "極高洩露風險"
      alternative: "僅存放於安全環境變數中"
    - behavior: "root 強制清除 .git"
      reason: "版本丟失與協作混亂"
      alternative: "禁止；必要時新倉庫備份遷移"
  collaboration_issues:
    - behavior: "直接在主分支提交"
      reason: "破壞審查機制，難以追蹤來源"
      alternative: "feature 分支 → PR → Merge"
    - behavior: "未同步遠端更新前直接推送"
      reason: "易造成衝突與歷史分歧"
      alternative: "每次提交前先 git pull"
    - behavior: "將本地測試程式碼推到主分支"
      reason: "汙染生產"
      alternative: "測試程式碼僅在 test/ 分支"

git_safe_practices:
  - "在 git pull 前確認衝突風險（必要時 --rebase，但需評估）"
  - "歷史修改、清理、合併在單獨分支並經管理員稽核"
  - "高風險操作前強制自動備份"

appendices:
  ai_generation_spec_markdown: |
    # 🧠 AI 檔案與程式碼生成規範記憶文件（原始說明保留）
    （已上方結構化到 inline_file_gen_spec，這裡保留原始 Markdown 作參考）

  file_header_template_text: |
    （已上方結構化到 automation_rules.file_header_generation.inline_file_header_spec）
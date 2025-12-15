# “宣告式配置（declarative configuration）”。

解釋
- 宣告式：你只需要在一個 JSON（或 YAML、TOML 等）檔案裡 描述目標狀態（比如 VS Code 的主題、快捷鍵、擴充套件、程式碼風格等），而不是寫一堆命令去逐步告訴程式怎麼做到。
- 配置即程式碼（Configuration as Code）：VS Code 把所有的自定義選項都集中在 settings.json、keybindings.json 等檔案裡，這樣不僅能高度自定義，還能方便共享、版本控制。
- 優點：
  - 可讀性和可維護性強（配置集中在檔案中）
  - 跨裝置同步方便（直接複製配置檔案或用 git 管理）
  - 自動化（可以寫指令碼一鍵部署開發環境）

類似的叫法
- “基於 JSON 的配置系統”（強調格式）
- “配置即程式碼”（Configuration as Code, CaC）（強調可以管理和複用）
- “宣告式配置”（強調描述目標而不是步驟）

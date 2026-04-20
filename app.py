import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(
    page_title="Claude Code 快速參考表",
    page_icon="🤖",
    layout="wide"
)

# Sidebar for navigation
st.sidebar.title("導航")
selection = st.sidebar.radio("前往", [
    "首頁", 
    "最近更新", 
    "鍵盤快捷鍵", 
    "MCP 伺服器", 
    "斜線指令", 
    "記憶與檔案", 
    "工作流程與技巧", 
    "配置與環境變數", 
    "技能與代理", 
    "CLI 指令與旗標"
])

# Title
st.title("🤖 Claude Code 快速參考表 (v2.1.114)")
st.caption("最後更新日期：2026 年 4 月 18 日")

if selection == "首頁":
    st.markdown("""
    ## 歡迎使用 Claude Code 快速參考表
    這是一個互動式的參考工具，幫助您快速查找 Claude Code 的各項指令與功能。
    請使用左側導航欄查看不同類別的詳細資訊。
    
    ---
    *由 @phasE89 製作 | 繁體中文翻譯整理*
    """)

elif selection == "最近更新":
    st.header("📋 最近更新")
    st.markdown("""
    * **原生二進位檔**：CLI 現在會啟動原生的 Claude Code 二進位檔，而非封裝的 JavaScript。
    * **網域封鎖**：`sandbox.network.deniedDomains` 可封鎖特定網域，即使有萬用字元允許。
    * **安全性增強**：Bash `find` 拒絕規則不再自動核准 `-exec` / `-delete`；macOS `/private` 路徑被視為危險刪除目標。
    * **Opus 4.7 xhigh 努力程度**：介於 high 與 max 之間，可透過 `/effort` 或 `--effort` 設定。
    * **`/ultrareview`**：使用平行多代理分析進行全面的雲端程式碼審查。
    * **自動模式**：Max 訂閱者使用 Opus 4.7 時不再需要 `--enable-auto-mode`。
    """)

elif selection == "鍵盤快捷鍵":
    st.header("⌨️ 鍵盤快捷鍵")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("一般控制")
        st.markdown("""
        * `Ctrl + C`：取消輸入 / 生成
        * `Ctrl + D`：結束會話
        * `Ctrl + L`：清除輸入並強制全螢幕重繪
        * `Ctrl + O`：切換轉錄檢視器 (詳細工具使用)；全螢幕下循環切換焦點視圖 **[新]**
        * `Ctrl + U`：清除整個輸入緩衝區
        * `Ctrl + Y`：恢復已清除的輸入
        * `Ctrl + G`：在編輯器中開啟 (同 `Ctrl + X Ctrl + E`)
        * `Ctrl + R`：反向搜尋歷史記錄
        * `Ctrl + X Ctrl + K`：殺死所有背景代理 (連按兩次確認)
        * `Ctrl + B`：背景執行任務
        * `Ctrl + T`：切換任務列表
        * `Esc Esc`：倒回或總結
        """)

    with col2:
        st.subheader("模式切換 & Mac 選項")
        st.markdown("""
        * `Shift + Tab`：循環切換權限模式 (預設 → acceptEdits → plan → ...)
        * `⌥ + P`：切換模型
        * `⌥ + T`：切換擴展思考 (Extended Thinking)
        * `⌥ + O`：切換快速模式
        """)
        st.subheader("輸入與前綴")
        st.markdown("""
        * `\ + Enter`：換行
        * `/`：斜線指令 (Slash command)
        * `!`：直接執行 Bash 指令
        * `@`：檔案提及與自動補全
        """)

elif selection == "MCP 伺服器":
    st.header("🔌 MCP 伺服器 (Model Context Protocol)")
    
    st.subheader("新增伺服器")
    st.code("--transport http  # 遠端 HTTP (推薦)\n--transport stdio # 本地程序\n--transport sse   # 遠端 SSE")
    
    st.subheader("作用範圍")
    st.markdown("""
    * **本地 (Local)**：`~/.claude.json` (僅限本人)
    * **專案 (Project)**：`.mcp.json` (共享/版本控制)
    * **使用者 (User)**：`~/.claude.json` (全域)
    """)
    
    st.subheader("管理指令")
    st.markdown("""
    * `/mcp`：互動式介面
    * `claude mcp list`：列出所有伺服器
    * `maxResultSizeChars`：提高每個工具的文字閾值 (最高 50 萬字元) **[新]**
    """)

elif selection == "斜線指令":
    st.header("⚡ 斜線指令 (Slash Commands)")
    
    tab1, tab2, tab3 = st.tabs(["會話管理", "配置設定", "工具與特殊指令"])
    
    with tab1:
        st.markdown("""
        * `/clear`：清除對話
        * `/compact [focus]`：壓縮上下文
        * `/branch [name]`：分支對話 (別名：`/fork`)
        * `/cost`：Token 使用量 (依模型與快取細分) **[新]**
        * `/context`：視覺化上下文 (網格狀)
        * `/diff`：互動式差異檢視器
        * `/copy [N]`：複製最後一個 (或第 N 個) 回答
        * `/recap`：返回時總結會話上下文 **[新]**
        * `/undo`：撤銷 (別名：`/rewind`) **[新]**
        * `/rewind`：倒回對話 / 程式碼檢查點
        * `/export`：匯出對話
        * `/plan [desc]`：直接進入計畫模式
        * `/resume [session]`：依 ID 或名稱恢復會話
        * `/focus`：切換焦點視圖 (僅限全螢幕) **[新]**
        """)
        
    with tab2:
        st.markdown("""
        * `/model [model]`：切換模型 **[新]**
        * `/fast [on|off]`：切換快速模式
        * `/theme`：更改顏色主題 (包含自動匹配終端)
        * `/permissions`：查看/更新權限
        * `/effort [level]`：設定努力程度 (low/medium/high/xhigh/max)
        * `/color [color]`：設定提示列顏色
        * `/keybindings`：自定義快捷鍵
        * `/terminal-setup`：配置終端快捷鍵
        """)
        
    with tab3:
        st.markdown("""
        * `/init`：建立 `CLAUDE.md`
        * `/memory`：編輯 `CLAUDE.md`
        * `/mcp`：管理 MCP 伺服器
        * `/review [PR]`：本地審查 PR
        * `/ultrareview [PR#]`：雲端程式碼審查
        * `/simplify [focus]`：程式碼審查並修復 **[新]**
        * `/security-review`：掃描差異中的漏洞
        * `/loop [interval] [prompt]`：循環任務 **[新]**
        * `/chrome`：Chrome 瀏覽器整合
        * `/btw <question>`：在不加入對話的情況下詢問側邊問題
        * `/voice`：切換語音聽寫
        """)

elif selection == "記憶與檔案":
    st.header("📁 記憶與檔案")
    
    st.subheader("CLAUDE.md 位置")
    st.markdown("""
    * `./CLAUDE.md`：專案 (團隊共享)
    * `./CLAUDE.local.md`：本地個人專案筆記
    * `~/.claude/CLAUDE.md`：個人 (所有專案)
    * `/etc/claude-code/CLAUDE.md`：託管策略 (組織級別)
    """)
    
    st.subheader("自動記憶")
    st.markdown("""
    * 路徑：`~/.claude/projects/<proj>/memory/`
    * `MEMORY.md` 在啟動時自動載入 (前 25KB 或 200 行)
    """)

elif selection == "工作流程與技巧":
    st.header("🧠 工作流程與技巧")
    st.markdown("""
    * **計畫模式 (Plan Mode)**：使用 `Shift + Tab` 切換，或啟動時加上 `--permission-mode plan`。
    * **思考與努力**：`Alt + T` 切換思考開關；`/effort` 提供從 low 到 max 的等級。
    * **Git Worktrees**：使用 `--worktree` 為每個功能建立隔離分支。
    * **語音模式**：`/voice` 啟用，按住空白鍵錄音，放開即傳送。支援 20 種語言。
    * **上下文管理**：當容量達到 ~95% 時會自動壓縮。
    """)

elif selection == "配置與環境變數":
    st.header("⚙️ 配置與環境變數")
    st.markdown("""
    ### 設定檔案
    * `~/.claude/settings.json`：使用者設定
    * `.claude/settings.json`：專案設定 (共享)
    
    ### 關鍵環境變數
    * `ANTHROPIC_API_KEY`：API 金鑰
    * `ANTHROPIC_MODEL`：指定模型
    * `MAX_THINKING_TOKENS`：思考 Token 限制
    * `API_TIMEOUT_MS`：API 超時時間
    """)

elif selection == "技能與代理":
    st.header("🔧 技能與代理 (Skills & Agents)")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("內建技能")
        st.markdown("""
        * `/simplify`：程式碼審查 (3 個代理)
        * `/batch`：大規模平行變更
        * `/debug`：故障排除
        * `/loop`：循環排程任務
        """)
    with col2:
        st.subheader("內建代理")
        st.markdown("""
        * **Explore**：快速唯讀 (Haiku)
        * **Plan**：研究代理
        * **General**：全工具支援，處理複雜任務
        * **Bash**：獨立上下文的終端代理
        """)

elif selection == "CLI 指令與旗標":
    st.header("🖥️ CLI 指令與旗標 (Flags)")
    
    st.subheader("核心指令")
    st.code("claude        # 進入互動模式\nclaude \"問題\"  # 帶有提示啟動\nclaude update # 更新版本\nclaude auth   # 登入")
    
    st.subheader("權限模式 (Permission Modes)")
    st.markdown("""
    * `default`：詢問提示
    * `acceptEdits`：自動接受編輯
    * `plan`：唯讀模式
    * `dontAsk`：除非允許否則拒絕
    * `bypassPermissions`：跳過所有提示
    * `--dangerously-skip-permissions`：CLI 強制跳過旗標 ⚠️
    """)

# Sidebar Footer
st.sidebar.markdown("---")
st.sidebar.info("這是一個根據 https://cc.storyfox.cz/ 製作的互動式 Cheat Sheet。")

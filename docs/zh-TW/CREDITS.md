# 參考與取捨

這份技能的文字和程式都是自己寫的，沒有複製下列儲存庫的內容。這一頁在 2026-12-28 整理，記錄看了什麼、學到什麼、哪些沒有採用和原因。

## 怎麼找的

在 GitHub 用 20 組關鍵詞和主題搜尋，得到 404 個不重複的儲存庫，依星數、最近更新日和內容相關程度，下載 26 個來看。其中 22 個統計了主檔長度、標頭欄位、參考檔、腳本、測試和授權。下面分成「讀過原檔」和「只比較結構」。

## 讀過原檔的

| 儲存庫 | 版本 | 星數 | 授權 | 學到什麼 |
| --- | --- | ---: | --- | --- |
| [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) 的 `agent-cast` | ccc441b | 24,839 | MIT | 主檔只有十幾行，細節交給一支只用標準函式庫的程式。說明書先教使用者怎麼開口，再講安裝 |
| [antonbabenko/deliberation](https://github.com/antonbabenko/deliberation) | 3e67e93 | 198 | MIT | 每件意見逐條寫採用或不採用，不採用要有理由。沒看到檔案的人說通過，不算證據。告訴對方沒有第二輪，不然它可能只說接下來要做什麼就停了 |
| [lploc94/cross-review](https://github.com/lploc94/cross-review) | 8e71a12 | 179 | MIT | 先把自己的分析寫下來，再看對方的。一方沒有新證據就讓步，不算達成共識。在對方的執行環境做記號，它就不能自己再開一輪。給 Antigravity 的題目從標準輸入送 |
| [hex/claude-council](https://github.com/hex/claude-council) | 76d4aab | 1,013 | MIT | 同一家的模型意見一致，只是弱證據，要明白告訴使用者 |
| [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) | db52e28 | 36,236 | Apache-2.0 | 對方失敗時照實回報，不自己編一份代替 |
| [mattpocock/skills](https://github.com/mattpocock/skills) 的 `writing-for-agents`、`code-review` | a4351dd | 358,602 | MIT | 每一步都要有看得出做完沒的條件。每次都用到的留在主檔，只有部分情況用到的才拆出去 |
| [obra/superpowers](https://github.com/obra/superpowers) 的 `writing-skills`、`receiving-code-review` | 522986d | 344,552 | MIT | 先看沒有這份技能時 AI 會怎麼做錯，再寫規則。收到意見先查證，不急著說對 |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) 的規格和最佳做法 | 83021e2 | 28,467 | Apache-2.0 | 名稱 64 字內、說明 1,024 字內、主檔 500 行內。給預設做法，不給一排選項。觸發題庫要放「很像但不該觸發」的題目 |
| [zhjai/agent-arena](https://github.com/zhjai/agent-arena) | 沒有版本號 | 23 | MIT | 比較方案前，先檢查題目本身的問法有沒有問題 |

## 用來檢查和修改這個專案的

| 儲存庫 | 版本 | 星數 | 授權 | 這裡因此改了什麼 |
| --- | --- | ---: | --- | --- |
| [jackypan1989/skills](https://github.com/jackypan1989/skills) 的 `agent-cli`、`skill-eval` | 023b53f | 10 | MIT | 「什麼都沒送出」有自己的退出碼，不會被當成評核結果。同一件事講兩次的指示刪掉一次 |
| [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | 0.14.0 | 4,159 | MIT | 說明書先寫讀者想知道的事，技術細節另放一頁 |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) 的繁體中文改作版 | f4518a8 | 25,768 | MIT | 檢查中文說明書的用字 |

每次修改都會用 Ruff 和 mypy 檢查，設定在 `pyproject.toml`。Bandit、Vulture、codespell、detect-secrets、coverage.py、check-jsonschema 和 [zizmor](https://github.com/zizmorcore/zizmor) 在每次出新版前手動跑。因為 zizmor 的提醒，自動測試用到的 GitHub Actions 都固定了版本。技能本體也照 OpenAI 的 Codex Security 外掛裡 `check-skills` 的方法，從安裝者的角度讀過一遍。

每次出新版前，把這裡的每個檔案和這一頁列出的專案逐段比對，共 4,959 個文字檔。相同的只有 Python 和 GitHub 設定檔的慣用寫法、型號名稱和一個安裝路徑。

## 只比較結構的

[anthropics/skills](https://github.com/anthropics/skills)、[openai/skills](https://github.com/openai/skills)、[blader/humanizer](https://github.com/blader/humanizer)、[cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)、[janestreet/agent_skills](https://github.com/janestreet/agent_skills)、[google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)、[WenyuChiou/agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills)、[team-attention/agent-council](https://github.com/team-attention/agent-council)、[yogirk/agent-council](https://github.com/yogirk/agent-council)、[cathrynlavery/codex-skill](https://github.com/cathrynlavery/codex-skill)、[ngmeyer/council-review](https://github.com/ngmeyer/council-review)、[aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council)、[timharris707/skills](https://github.com/timharris707/skills)、[OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files)。

統計 22 個儲存庫、239 份技能後看到的共同點：

- 標頭幾乎都只有 `name` 和 `description`，少數加 `license`、`metadata`。
- 主檔的中位數多在 40 到 200 行，超過 400 行的很少。
- 說明的中位數多在 80 到 500 字，寫的是「什麼時候用」和使用者會講的話。
- 星數高的不一定有測試。有放測試和自動檢查的，多半是會呼叫外部程式的那幾個。

## 採用了哪些

1. **主檔講判斷，程式做固定動作。** 送出、等待、逾時、收答案和記錄輪數都放進 `collab.py`，主檔不教 AI 自己拼指令。
2. **先寫下自己的答案，再看別人的。**
3. **每一步有完成條件。**
4. **預設做法只有一種**，要改才用選項。
5. **離線測試用假的命令列工具**，任何人都能跑，不花額度。
6. **觸發題庫**放了 11 題該觸發、9 題很像但不該觸發。
7. **說明書先寫怎麼開口。**

## 沒有採用的

| 做法 | 為什麼不用 |
| --- | --- |
| 投票或多數決 | 只有一家發現的問題也可能是真的 |
| 讓幾家來回辯論到同意 | 一方讓步不代表它錯了。意見不同改成回原始資料查 |
| 用同一家模型扮演不同角色 | 同一家容易漏掉彼此的錯 |
| 讓別家直接改檔 | 這份技能的讀者包含不寫程式的人，檔案只由主責改比較安全。要派別家改程式碼，用 `agent-cast` 或 `codex-plugin-cc` |
| 另外架服務或要求 API 金鑰 | 三家官方命令列工具就夠用，也不必保管金鑰 |
| 支援十幾種工具 | 只支援實際查證過能力和弱點的三家 |

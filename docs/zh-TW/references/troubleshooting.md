# 安裝、登入和排除問題

> 這是中文對照，方便閱讀。AI 實際使用的是 [troubleshooting.md](../../../skills/multi-ai-collab/references/troubleshooting.md)，兩份不一致時以英文版為準。

## 三個命令列工具

至少需要兩個。桌面 App 和它的命令列工具通常要分開登入，只用聊天網頁不夠。

| 工具 | 帳號 | 登入 | 官方說明 |
| --- | --- | --- | --- |
| Claude Code | Claude Pro 以上，或 Console 帳號 | `claude auth login` | [安裝](https://code.claude.com/docs/en/setup) |
| Codex | ChatGPT Plus 以上，或 API 金鑰 | `codex login` | [命令列](https://learn.chatgpt.com/docs/codex/cli) |
| Antigravity CLI | 預設型號要付費的 Google AI Pro 以上。免費、Google AI Plus 和試用中的帳號可以用 `gemini-helium`，改 `scripts/peers.json` 裡的 `model` | `agy login` | [開始使用](https://antigravity.google/docs/getting-started/) |

| 要安裝 | 在 macOS 或 Linux | 在 Windows 的 PowerShell |
| --- | --- | --- |
| Claude Code | `curl -fsSL https://claude.ai/install.sh \| bash` | `irm https://claude.ai/install.ps1 \| iex` |
| Codex | `curl -fsSL https://chatgpt.com/codex/install.sh \| sh` | `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 \| iex"` |
| Antigravity CLI | `curl -fsSL https://antigravity.google/cli/install.sh \| bash` | `irm https://antigravity.google/cli/install.ps1 \| iex` |

這些是各家自己的安裝程式，2026-12-28 查過。指令不能用時，改用官方說明頁上的。

由使用者自己安裝和登入，或先明確同意。不要代替使用者登入，也不要把登入資訊搬到別的程式。

程式會忽略 `ANTHROPIC_…` 和 `OPENAI_…` 開頭的環境變數，別的用途設的金鑰才不會被扣錢。想用多少付多少的人，要改用那種方式登入：`claude auth login --console` 或 `codex login --with-api-key`，之後每一題都要付錢。

## 出錯時

照訊息寫的做，也照 `check` 和 `status` 印出的 `next` 做。每一則失敗訊息最後都有 `if signed out, run: …`，那一段是固定加上的，要看它前面寫什麼。

| 看到什麼 | 怎麼做 |
| --- | --- |
| `check` 顯示 `"found": false` | 工具沒有安裝、不在 `PATH`，或被沙箱擋住。先在沙箱外執行 `check`。裝在別的位置時，把路徑加進 `scripts/peers.json` 的 `find` |
| `check` 顯示 `"signed_in": null` | 查不出有沒有登入。使用者同意後，送一題短的試試看。Antigravity 命令列 1.5.27 以前的版本沒有 `agy login`，例如有些 Gemini App 裡附的那份，用上面的指令安裝新版 |
| 警告說沒有人驗過這個版本 | 工具在這份技能測過之後更新了。對那一家跑一次 `selftest --to`。通過的話，會把版本記進 `peers.json`。只看版本號的前兩個數字，小更新不會再跳出這句 |
| `selftest` 顯示 `TOOLS ARE ON` | 那一家還碰得到這台電腦的檔案。不要送任何東西給它，先用其他家，並看這份技能有沒有新版 |
| `failed`，訊息說沒有登入或出現 401 | 登入過期。請使用者執行訊息最後列的指令 |
| `failed`，訊息提到上限、額度或 429 | 那一家的方案額度暫時用完了。告訴使用者，訊息裡有重置時間就一起說。先用其他家繼續，或等它重置。會另外收費的做法先問。`agy usage` 可以查 Antigravity 還剩多少，不會用掉額度 |
| `failed`，訊息提到模型或等級 | 改名了、不支援，或使用者的方案沒有。看[更新這份表](models.md#更新這份表)，再改 `peers.json`。GPT-6.3 Astra 還在分批開放，方案裡還沒有的可以用 `gpt-6.2-sol` |
| `failed`，`stopped after … seconds` | 對方已經停掉。用 `--wait` 加長時間再送，或把問題縮小 |
| `Not sent: …` | 什麼都沒送出，訊息裡有原因。只是長得像密碼或金鑰的文字，改寫那一段。成品和上次一樣時，先改成品，或用 `--source` 補證據 |
| `status` 顯示 `running` | 等原來的指令結束，不要重送 |
| `status` 顯示 `interrupted` 或 `abandoned` | 指令中途斷掉。先看它印出了什麼，答案可能已經在裡面。沒有的話，照它的 `next` 做，再重送一次，放在背景執行 |
| 沒有網路，或連線被拒 | 多半是沙箱擋住。用你那個 App 的核准流程，在沙箱外執行同一個指令 |

使用者指名的那一家一直不能用時，先做不需要它的部分，並說明少了什麼。改送別家前先問。

## 移除這份技能

先把準備刪除的東西列給使用者看，問過再刪。

- 用 `npx skills` 裝的，執行 `npx skills remove multi-ai-collab -g -y`。
- 不是的話，刪掉 `~/.claude/skills`、`~/.agents/skills` 和 `~/.codex/skills` 裡的 `multi-ai-collab` 資料夾，有哪個就刪哪個。Codex 內建的安裝方式會放在最後那個位置。

紀錄留著，除非使用者也要刪。命令列工具、App 和 Python 都不動，因為別的東西可能要用。

## 紀錄

答案在目前資料夾的 `.collab/ask-…`，各輪評核在 `.collab/reviews/`，裡面有成品的片段。每個資料夾都會放一份 `.gitignore`，讓它們不會進到 Git 提交。你工作的資料夾如果會同步到雲端硬碟，紀錄也會跟著上去。這些隨時都可以刪，先把清單給使用者看。

Antigravity 命令列還會在使用者的電腦裡自己多留一份題目和答案，每份大約 0.5 MB，沒有設定可以關掉。Claude Code 和 Codex 已經要求不留。

```sh
agy conversations list
agy conversations clean --dry-run <編號>
agy conversations clean --dry-run --older-than 30d
```

第一個指令列出這些紀錄。另外兩個先列出會刪掉什麼，拿掉 `--dry-run` 才真的刪。`--older-than` 也會包含使用者自己開的對話，所以先把清單給使用者看，問過再刪。

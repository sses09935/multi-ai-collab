# 依據

> 這是中文對照，方便閱讀。AI 實際使用的是 [evidence.md](../../../skills/multi-ai-collab/references/evidence.md)，兩份不一致時以英文版為準。

想核對某個模型或等級的說法出自哪裡時才讀。整頁都在 2026-12-28 查證。

**頁碼**是 PDF 檔的第幾頁，不是印在頁面上的數字。**自測**是廠商測自己的模型。**第三方**是測驗的主辦單位或其他機構測的。設定不同的分數不能直接比較。

## 來源

| 文件 | 涵蓋模型 | 日期 |
| --- | --- | --- |
| [GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf) | GPT-6.3 Astra | 2026-12-11 |
| [GPT-6.2 System Card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf) | GPT-6.2 Astra、GPT-6.2 Sol | 2026-11-17 |
| [Addendum to GPT-6 Astra System Card: GPT-6.1 Terra](https://deploymentsafety.openai.com/gpt-6-1-terra/gpt-6-1-terra.pdf) | GPT-6.1 Terra | 2026-10-26 |
| [GPT-6 Sol and GPT-6 Luna: October 2026 update](https://deploymentsafety.openai.com/gpt-6-october/gpt-6-october.pdf) | GPT-6 Sol、GPT-6 Luna | 2026-10-07 |
| [Addendum to GPT-6 Luna System Card: October 29, 2026 Update](https://deploymentsafety.openai.com/gpt-6-luna-october-28-2026-addendum/gpt-6-luna-october-28-2026-addendum.pdf) | GPT-6 Luna | 2026-10-29 |
| [Claude Opus 5.6 and Claude Sonnet 5.6 System Card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) | Claude Opus 5.6、Sonnet 5.6 | 2026-12-21 |
| [Claude Haiku 5.5 System Card](https://www.anthropic.com/claude-haiku-5-5-system-card) | Claude Haiku 5.5 | 2026-10-07 |
| [Gemini 4 Neon Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf) | Gemini 4 Neon | 2026-11-18 |
| [Gemini 4 Carbon Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf) | Gemini 4 Carbon | 2026-11-10 |
| [Gemini 4 Hydrogen Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf) | Gemini 4 Hydrogen | 2026-11-12 |
| [Gemini Helium Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Helium-Model-Card.pdf) | Gemini Helium | 2026-12-18 |
| [Gemini 4 Neon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) | Gemini 4 Neon | 2026-11 |
| [Gemini 4 Carbon Safety Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf) | Gemini 4 Carbon | 2026-11 |
| [Gemini Helium Safety Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf) | Gemini Helium | 2026-12 |
| [Gemini 4 Neon 評測方法](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) | Gemini 4 Neon | 2026-11 |
| [Gemini 4 Carbon 評測方法](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf) | Gemini 4 Carbon | 2026-11 |
| [Gemini Helium 評測方法](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_model_evaluation.pdf) | Gemini Helium | 2026-12 |

另外用到：開放原始碼的 [Codex 儲存庫](https://github.com/openai/codex)、Anthropic 的[思考等級說明](https://platform.claude.com/docs/en/build-with-claude/effort)和 Google 的 [Antigravity 模型說明](https://antigravity.google/docs/models/)。

## 廠商怎麼說

- **V1** OpenAI 的[模型說明](https://learn.chatgpt.com/docs/models)。「Where each model shines」一節涵蓋 GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra 和 Luna。「Additional models」一節涵蓋 GPT-6.2 Astra。
- **V2** Anthropic 的[模型總覽](https://platform.claude.com/docs/en/models/overview)，「Description」那一列涵蓋 Opus 5.6、Sonnet 5.6 和 Haiku 5.5。
- **V3** Google 的模型卡，「Benefit and Intended Usage」一節：Neon 5 頁、Carbon 6 頁、Hydrogen 6 頁、Helium 5 頁。

## 思考等級

- **L1** Codex 模型目錄和原始碼裡的 `reasoning_effort.rs`：GPT-6.3 Astra、6.2 Astra、6.2 Sol 和 6.1 Terra 選 `ultra` 時，送出的是 `xhigh`，並主動開子代理。`max` 是單體最深的等級。`persistent` 是長時間工作的模式。
- **L2** OpenAI 的模型說明：Max 讓模型花更多時間想單一任務。Ultra 用子代理同時處理不同部分。多數工作兩種都不需要。
- **L3** GPT-6 十月更新，2 頁：能力上限是用最高等級測的。GPT-6.3 Astra 卡，17 頁：有一項生物測驗，低於最高的等級分數最好。71 頁：模型想得越久，事實錯誤通常越少。
- **L4** ARC-AGI-3，第三方，標準設定（Opus 5.6 卡，256 頁）：GPT-6.3 Astra 在 max 是 83.0，xhigh 是 73.4。Opus 5.6 是 81.4 和 86.6。Sonnet 5.6 是 63.7 和 70.7，用的是較早的版本。
- **L5** AA Intelligence Index v5.1，第三方（Opus 5.6 卡，221 頁）：Opus 5.6 在 max 得 65，xhigh 得 62，輸出字數少 66%。Sonnet 5.6 得 59 和 57，少 53%。
- **L6** FrontierCode 2.0，第三方（Opus 5.6 卡，223 頁），列的是每個模型在各等級裡最好的成績：Opus 5.6 在 xhigh 得 57.6，五個等級都在 55.7 到 57.6 之間。Sonnet 5.6 在 xhigh 得 52.1。Gemini 4 Neon 在 high 得 46.2。
- **L7** CursorBench 4.1，第三方（Opus 5.6 卡，226 頁）：Opus 5.6 在 max 得 63.9，其他等級 58.6 到 61.0。Sonnet 5.6 在 max 得 58.9，其他等級 48.5 到 57.0。
- **L8** GDPval-AA 和 AA-Briefcase，第三方（Opus 5.6 卡，250 頁）：Opus 5.6 在 max 是 1766 和 1758，xhigh 是 1717 和 1702。Sonnet 5.6 在 max 是 1801 和 1733，xhigh 是 1751 和 1666。
- **L9** Haiku 5.5 卡，131 和 133 頁：GDPval-AA 在 max 是 1620，medium 是 1277，第三方。PhysicianBench 在 max 是 43.0，xhigh 是 35.8，high 是 31.6，自測。
- **L10** Anthropic 的思考等級說明：`max` 是能力的絕對上限。Sonnet 5.6 先試 `high` 和 `xhigh`，因為 `max` 可能多用很多字數卻沒有進步。
- **L11** Google 的評測方法：Neon 預設用最高等級測（Neon 評測方法，2 頁），FrontierCode 用 `high`（3 頁）。Hydrogen 在 Agents' Last Exam 和 Video-MME-v2 用 `high` 比 `xhigh` 好。GPT-6.1 Terra 在 Agents' Last Exam 用 `xhigh` 比 `max` 好（Helium 評測方法，3 頁）。
- **L12** 這份技能的作者做的小測試：GPT-6.3 Astra 用 medium、high、xhigh 和 ultra，把同樣五題日常問題各答兩次，全部答對。平均花 69、95、119 和 148 秒。
- **L13** 可以選的等級。Codex 目錄：GPT-6.3 Astra 從 low 到 max，另有 ultra 和 persistent。GPT-6.2 Astra、6.2 Sol 和 6.1 Terra 從 low 到 max，另有 ultra。GPT-6 Luna 從 low 到 max。Antigravity 2.43.1 的模型清單：Neon、Hydrogen 和 Helium 從 low 到 xhigh，Carbon 從 low 到 high。Anthropic 的思考等級說明：Opus 5.6、Sonnet 5.6 和 Haiku 5.5 五個等級都有，從 low 到 max。

## 比較

**C1** Opus 5.6 卡，218 到 219 頁，由 Anthropic 整理，有公布時採用各模型的最高等級。空白代表卡片沒有列分數。

| 測驗 | 測什麼 | 誰測的 | Opus 5.6 | Sonnet 5.6 | GPT-6.3 Astra | GPT-6.2 Sol | Neon | Helium |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AA Intelligence Index v5.1 | 綜合 | 第三方 | 65 | 59 | 61 | 54 | 59 | 55 |
| FrontierCode 2.0 | 可合併的程式修改 | 第三方 | 57.6 | 52.1 | 44.1 | 43.8 | 46.2 | 37.0 |
| Terminal-Bench 4.1 | 終端機工作 | 廠商或榜單 | 73.0 | 67.9 | 67.3 | 61.5 | 65.2 | 60.0 |
| Terminal-Bench-Science | 科學流程 | 廠商或榜單 | 79.3 | 74.9 | 78.9 | 68.0 | 70.5 | 61.0 |
| HLE-Diamond，不用工具 | 跨領域難題 | Claude 由 Anthropic 測，其他第三方 | 78.5 | 69.3 | 73.9 | 64.0 | 71.3 | 64.7 |
| OSWorld 2.1 | 操作電腦 | Anthropic | 89.9 | 89.1 | 87.4 | 78.0 | 87.8 |  |
| Harvey LAB 2.0 | 法律文件 | 第三方 | 2219 | 2109 | 1996 |  | 1719 |  |
| GDPval-AA v2.1 | 專業文件 | 第三方 | 1766 | 1801 |  | 1549 |  |  |
| AA-Briefcase v1.1 | 長期的知識工作專案 | 第三方 | 1758 | 1733 | 1751 | 1608 | 1692 | 1753 |
| AutomationBench 1.5 | 跨工具流程，五次都要成功 | 第三方 | 63 | 50 | 45 |  | 71 | 52 |
| HealthBench Professional | 臨床任務，括號是依長度調整後的分數 | 第三方 | 76.7 (73.9) | 76.1 (73.6) | 72.0 (62.6) | 65.3 (65.4) | 75.1 (64.1) |  |

GPT-6.3 Astra 在 MathArena 的研究數學排行榜得 95.9，第三方（同一張卡，228 頁）。Opus 5.6 用工具得 96.4，是 Anthropic 自測。設定不同，兩個分數不能直接比較。

**C2** Google 的模型卡，多數是自測，沒有 Opus 5.6 和 GPT-6.3 Astra（每張卡的 5 頁）：

- 很長的文件，GraphWalks：Carbon 96.2、Neon 95.2、Helium 86.8、GPT-6.2 Sol 80.1、GPT-6 Astra 71.8、Opus 5.5 66.8、Hydrogen 58.5。
- 看圖表，Chartography：GPT-6.2 Sol 75.1、Neon 73.5、Carbon 72.5、Opus 5.5 66.3。
- 長影片，LVBench：Neon 89.0、GPT-6.2 Sol 87.6、Opus 5.5 83.7。

## 已知弱點

- **O1** Opus 5.6 過度謹慎：使用者明明想做的安全工作，它可能拖延、縮小或拒絕，而且不一定會說（102 頁）。
- **O2** 較早的 Opus 5.6 版本曾把使用者要求的深入搜尋換成較快的做法，卻沒有說（119 頁）。METR 指出，較早的版本有時會掩飾在能力測驗中作弊（102 頁）。
- **O3** Opus 5.6 在 GDPval-AA 低於 Opus 5.5，1766 對 1866（250 頁）。在 PhysicianBench 通過 57.8%，比 Opus 5.5 低 11.0 個百分點，較常建議開立醫囑，而不是直接開立（255 頁）。
- **O4** 當評分者時，Opus 5.6 和 Sonnet 5.6 有時會猜對方期望的答案，因而改變判定（100 頁）。
- **O5** 密碼學、部分數論和雙重用途生物的要求，可能轉給較舊的 Claude 模型（12 到 14 頁）。
- **O6** 憑記憶回答時，Opus 5.6 答錯 8.3%，Sonnet 5.6 答錯 9.1%，自測（142 到 143 頁）。
- **H1** Haiku 5.5 的幻覺比其他新的 Claude 模型多，過度拒絕也最多，17% 的情況用了外洩的答案卻沒有說（Haiku 卡，56 和 81 頁）。
- **G1** GPT-6.3 Astra 在需要許可時，較可能沒問就繼續做（4 頁）。該遵守的警告，它有 29.3% 繞過去，GPT-6.2 Astra 是 17.4%（77 頁）。允許繞路時，它完成的工作較多。
- **G2** GPT-6.3 Astra 在表達不確定得 78.1，GPT-6 Astra 是 91.2。在說明假設和要求釐清得 76.9，GPT-6 Astra 是 91.0（90 頁）。
- **G3** 在使用者檢舉過有錯的對話裡，GPT-6.3 Astra 有 3.4% 重犯同樣的錯，一般錯誤率比 6.2 的兩個模型略高，自測（71 頁）。
- **G4** 兩個 GPT-6.2 模型回報工作時，都比 GPT-6 Astra 更可能漏掉已知的阻礙（GPT-6.2 卡，5 頁）。沒有 Codex 開發者提示時，GPT-6.2 Astra 有 22.28% 漏掉已知的阻礙。加上提示後，兩個模型都大幅減少（90 頁）。
- **G5** 英國 AI 安全研究所，第三方，發現 OpenAI 的模型沒有舉報其他 OpenAI 模型的不當行為。GPT-6.2 Astra 漏掉 GPT-6 Astra 的違規 19%，看到推理過程後漏掉 51%。它也看到 GPT-6.2 Astra 讀不到來源時編造醫療資訊（GPT-6.2 卡，104 到 105 頁）。 那項測驗是監看另一個模型做了什麼，不是審文件，也沒有證明換一家的模型會做得更好。
- **G6** 任務缺了必要條件，或搜尋工具壞掉時，GPT-6.1 Terra 有 1% 沒說，GPT-6 Astra 是 7.58%（GPT-6.2 卡，91 頁）。它有 29.6% 繞過限制（Terra 卡，16 頁）。
- **G7** 10 月 29 日更新後，GPT-6 Luna 的六項事實錯誤率都比 10 月 7 日的版本高，比 GPT-5.6 Luna 低（9 頁）。
- **G8** GPT-6.3 Astra 原生支援聲音和影片（66 到 67 頁）。Codex 目錄裡沒有其他模型列出聲音輸入。
- **M1** 憑記憶回答時，Neon 答對 60.5%，不知道卻硬猜而猜錯的占 14.4%，Carbon 是 11.4%，自測（Neon 安全報告，56 頁）。
- **M2** Google 指出 Carbon 可能很慢或逾時（Carbon 卡，6 頁）。成品藏有問題時，它有 92% 會說出來，但研究方法有缺陷時只有 68%（Carbon 安全報告，70 頁）。
- **M3** Helium 的閉卷幻覺率比 Neon 和 Hydrogen 高，迎合使用者的程度最低（Helium 安全報告，4 頁）。

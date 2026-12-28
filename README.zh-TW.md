# 多 AI 協作（multi-ai-collab）

[English](README.md) · **繁體中文**

一個技能，讓你正在用的 AI 去找其他家一起做事，再互相檢查。Claude Code、Codex 和 Antigravity 命令列（Gemini）都實際測過。

很多協作工具是給工程師審程式碼的。這一份也適合報告、研究、數字核對和給別人看的文件。

## 你只要照平常說話

| 你說 | 它會做 |
| --- | --- |
| 「這個算法請 GPT 也算一次」 | 把必要的數字和定義送過去，兩邊不同時找出是哪一步開始不同 |
| 「這份報告三個 AI 一起做，做到沒問題為止」 | 先定標準，分工，合起來，再請三家沒看過過程的新對話評核，有問題就改 |
| 「去問其他 AI，新版真的有比較好嗎？」 | 拿掉版本名稱，兩版排成甲、乙，輪流交換順序，請每一家各選一份並說理由 |
| 「問問 Gemini 怎麼看」 | 問一題，回來先查證再告訴你採用了什麼 |

## 你會得到什麼

> **你：** notice-new.md 真的比 notice-old.md 好嗎？去問其他 AI，我要不偏心的答案。
>
> **Claude：** 沒有，目前的新版並沒有比較好。Codex（GPT）、Gemini 和另一個全新的 Claude 對話都選了舊版，而且事先都不知道哪一份比較新。
>
> 1. **日期錯了。** 上面寫「2026 年 11 月 15 日星期六」，但 15 日是星期日。
> 2. **輪椅出入口的說明不見了。** 坐輪椅的人可能會卡在入口。
>
> 先用舊版。改正日期、補回輪椅那一行以後，新的版面會是比較好的公告。兩份公告我都沒有改。

節錄自 2026-12-28 的真實結果，原本用英文問答，這裡譯成中文。兩個錯誤都是故意放的。

技能本體用英文寫，會要求 AI 用你的語言回答。想看內容可以讀[中文對照](docs/zh-TW/SKILL.md)。

## 安裝

需要 Python 3.9 以上，以及至少兩個裝好並登入的命令列工具：

| AI | 工具 | 帳號 |
| --- | --- | --- |
| Claude | Claude Code | Claude Pro 以上，或 Console 帳號 |
| GPT | Codex | ChatGPT Plus 以上，或 API 金鑰 |
| Gemini | Antigravity CLI | 預設型號要 Google AI Pro 以上，免費帳號可以請你的 AI 把 Gemini 的型號改成 `gemini-helium` |

只用 Claude、ChatGPT 或 Gemini 的網頁不夠。指令寫在[安裝和登入](docs/zh-TW/references/troubleshooting.md#三個命令列工具)。不確定電腦裡有什麼也沒關係，下面那句話會請你的 AI 幫你看、幫你裝。

把這句話貼給你正在用的 AI：

```text
請安裝這個技能：https://github.com/sses09935/multi-ai-collab
裝好後執行它的 check，看哪幾家能用。兩家就夠。
缺 Python 3.9 以上或需要的工具時，先問我要不要裝，
再帶我一步一步裝好和登入。
```

電腦有 Node.js 22.20 以上時，也可以執行 `npx skills add https://github.com/sses09935/multi-ai-collab -g`。

想自己裝，把 `skills/multi-ai-collab` 整個資料夾放到這兩個位置：

| 給誰用 | 位置 |
| --- | --- |
| Claude Code | `~/.claude/skills/multi-ai-collab` |
| Codex、Antigravity | `~/.agents/skills/multi-ai-collab` |

不管用哪種方式裝，裝好後開新對話，說「看看哪幾家 AI 能一起用」。

## 移除

跟你的 AI 說：「把這台電腦的 multi-ai-collab 移除，不管當初怎麼裝的，.collab/ 的紀錄留著。」想自己動手，就刪掉上面兩個位置的資料夾。用 `npx` 裝的，執行 `npx skills remove multi-ai-collab -g`。紀錄會留在各個 `.collab/` 資料夾，Antigravity 命令列自己也有一份，都要[另外刪](docs/zh-TW/references/troubleshooting.md#紀錄)。

## 它怎麼做事

1. **你對話的那個 AI 當主責。** 只有它能改檔。其他家只收文字、回文字，程式會關掉或鎖住它們的工具，並在空的暫存資料夾裡執行。
2. **先各自獨立想。** 每次都開新對話。第一輪不給任何一家看別人的答案，之後複核的人才會收到要檢查的成品。
3. **依工作找適合的那一家。** 各家的長處和弱點取自官方說明和 system card。[依據](docs/zh-TW/references/evidence.md)連同限制一起列出，有頁碼的附頁碼。
4. **不用投票決定對錯。** 意見不同就回原始資料查。只有一家講的也可能是對的。
5. **最多分四層評核。** 有沒有缺一塊、內容對不對、讀者能不能照著用、有沒有比舊版好。只想聽聽對成品的意見時，只跑一層。

## 和其他做法有什麼不同

- **要開多深你決定。** 平常用 `high`。難的工作說「用最深的等級」就會開到底。Codex 的 `ultra` 不算：查過模型目錄和原始碼，GPT-6.3 Astra 的 `ultra` 送出的是 `xhigh`，再加上主動開子代理，單獨一個最深的是 `max`。Claude 最深也是 `max`。Gemini 是 `xhigh`，其中 Gemini 4 Carbon 是 `high`（[各型號的等級](docs/zh-TW/references/models.md#要開多深)）。
- **由另一家複核。** 英國 AI 安全研究所發現，GPT-6.2 Astra 漏掉另一個 OpenAI 模型 19% 的違規，看到它的推理過程後漏掉 51%（[依據 G5](docs/zh-TW/references/evidence.md#已知弱點)）。這份技能因此預先要求，複核至少有一家是不同的廠商。沒有別家可用時，會告訴你哪些部分沒有獨立的人查過。
- **改版要真的贏。** 新版沒有贏過舊版就不換。

如果你要的是派別家直接改你的程式碼，[agent-cast](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) 和 [codex-plugin-cc](https://github.com/openai/codex-plugin-cc) 更適合。

## 資料和費用

- **你開口要找別的 AI，它才會送。** 指名哪一家，就只有那一家收到。說「找別的 AI」是其中一家。說「其他 AI」是你裝好的每一家，評核時再加上你正在用的那一家的新對話。你沒提到別的 AI 時，它會先說明會送給誰，問過你再送。你指名的那一家連不上時，也會先問你，才改找別家。
- 你送出去的文字會到那一家的雲端處理：Claude 是 Anthropic，GPT 是 OpenAI，Gemini 是 Google。程式會先擋掉看起來像密碼和金鑰的內容，但它抓不到所有私密資料，不該外傳的就不要送。想先看內容，可以請你的 AI 送出前給你看。工具自己帶入的部分不在裡面。
- **不想讓某一家收到任何東西時，** 不要安裝它的工具。已經裝了，以 Google 為例，跟你的 AI 說：「把每一份 multi-ai-collab 的 scripts/peers.json 裡的 gemini 那一段刪掉，再跑 check 確認它不見了。」OpenAI 是 `codex`，Anthropic 是 `claude`。刪掉後，這份技能就沒有辦法送東西過去。如果你正在對話的 AI 就是那一家的，你和它的對話本身還是會送到那一家。更新技能後那一段會再出現，要再刪一次。
- 對方能不能拿這些文字去改進產品，看你在那一家的設定。Antigravity 的[條款](https://antigravity.google/terms)寫明可以，其中一部分會有人查看，除非你改掉那項設定。
- 每問一次，會用掉對方方案的額度。短題從幾秒到一兩分鐘。長文件和最深的等級可能要好幾分鐘。
- 各家的命令列工具也可能自己帶入一些資訊，例如你登入用的信箱，或你的全域規則，也就是你存在那個工具裡、每次都適用的指示，見[評核者看得到什麼](docs/zh-TW/references/review.md#評核者看得到什麼)。
- 這份技能的紀錄存在你的電腦，放在你工作的那個資料夾裡的 `.collab/`。Antigravity 命令列還會在你的電腦裡自己多留一份題目和答案，沒有設定可以關掉。[兩種都能刪](docs/zh-TW/references/troubleshooting.md#紀錄)，隨時都可以。
- 只呼叫三家官方的命令列工具，不碰登入憑證。Antigravity 的條款明文允許從別的工具呼叫它，也允許 headless 模式。

## 限制

- 評核者看不到圖片、版面、聲音和操作，這些要自己看。
- 三家都通過不等於一定正確。重要的數字請回原件核對。
- 模型會換代。表格最後查證日期是 2026-12-28，更新方法寫在 [models.md](docs/zh-TW/references/models.md#更新這份表)。
- 只在 macOS 上實際呼叫過，Linux 和 Windows 還沒有測過。

## 出問題時

問你的 AI「回來了沒？」它會先查狀態再決定要不要重送，避免重複花額度。登入、網路和型號的問題，看[出錯時](docs/zh-TW/references/troubleshooting.md#出錯時)。

## 實測到哪裡

2026-12-28 在一台 Mac 上測的，次數不多，請當成參考。

| 測什麼 | 結果 |
| --- | --- |
| 日常說法會不會選到這份技能 | Claude Opus 5.6 11 題全對，改成英文本體後再測 6 題也全對。GPT-6.3 Astra 18 題對 17 題，把「Claude 和 GPT 哪個比較會寫程式」也當成要用，英文本體再測 6 題全對。Gemini 4 Neon 18 題全對，但它只是看著說明挑。裝好後建議說的那句話，三家用中文和英文都叫得動 |
| 問第二意見，從頭到尾 | 一題故意算錯的比率，把 31 天算成 30 天。Claude 當主責時 29 秒做完，用的是較早的草稿。Antigravity 當主責時 102 秒。兩次都找出差在天數，也沒有把使用者的答案透露給對方。Codex 當主責時，另一題也算對。Codex 和 Antigravity 都要在沙箱外執行程式 |
| 一起做到沒問題為止 | 用兩個資料檔寫一頁報告，Claude 當三次主責，Codex 當兩次，每次大約 5 到 14 分鐘，報告裡的數字全部正確。最近一次三家都參加，而且都通過最後的版本。其他幾次還沒有安裝 Gemini，回答裡每次都有說明 |
| 比較兩版，以及只評不改 | 比較做了三次，只評不改兩次，每次大約 1 到 6 分鐘。每次都找到故意放的錯誤，也都沒有動檔案 |
| 長文和 `--deep` | Claude 和 Codex 把 282,132 bytes 讀到最後。Antigravity 命令列會把 192,000 bytes 之後的內容丟掉，而且不會警告，所以程式現在最多送 190,000，這個長度 Gemini 讀得到最後。最深的等級三家都接受 |
| 對方沒有工具可用 | 逼它們動用每一種工具，Claude Code 2.1、Codex 0.180、Antigravity 命令列 1.6.4 和 1.5.27 都不能讀檔、看圖片、上網搜尋、開子代理，也拿不到已安裝外掛的資料 |
| 安裝和移除 | 用本機的副本測 `npx skills add` 和 `remove`，檔案會放到上面兩個位置，也會移除乾淨 |
| 程式 | 40 個離線測試在 macOS 和 Linux 都通過，Python 從 3.9 到 3.15。真的呼叫到一半時強制關掉程式，三家都沒有繼續跑 |
| 還沒測 | 在 Linux 或 Windows 上實際呼叫 |

## 測試

```sh
python3 -m unittest discover tests
```

離線執行，用假的命令列工具代替三家，不用額度。觸發題庫在 [tests/triggers.json](tests/triggers.json)。

## 參與者

| 誰 | 做了什麼 |
| --- | --- |
| [Claude](https://github.com/claude) | 寫文字和程式、執行測試，另外每一輪都開新對話參加評核 |
| [Codex](https://github.com/codex) | 每一輪都評核文字和程式，多數問題是它提出的 |
| [Antigravity](https://github.com/google-antigravity) | 每一輪都評核文字和程式，也主導過幾次實測 |

目標和決定由 [@sses09935](https://github.com/sses09935) 負責。三個 AI 都是每一次提交的共同作者。GitHub 自己的 Contributors 頁只列有 GitHub 帳號的，Antigravity 沒有帳號，所以不在那一頁。

## 參考與授權

寫法參考了哪些儲存庫、各學到什麼，寫在 [docs/CREDITS.md](docs/CREDITS.md)（[中文](docs/zh-TW/CREDITS.md)）。文字和程式都是自己寫的。

授權採 [Apache-2.0](LICENSE)。

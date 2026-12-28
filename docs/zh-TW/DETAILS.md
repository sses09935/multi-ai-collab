# 詳細說明

[回到說明書](../../README.zh-TW.md) · [English](../DETAILS.md) · **繁體中文**

不看這一頁也能用這份技能。說明書沒寫的細節都放在這裡。

它適合報告、研究、數字核對和給別人看的文件，也能用在程式碼。技能本體用英文寫，會要求 AI 用你的語言回答。

## 它怎麼做事

1. **你對話的那個 AI 當主責。** 只有它能改檔。其他家只收文字、回文字，程式會關掉或鎖住它們的工具，並在空的暫存資料夾裡執行。
2. **先各自獨立想。** 每次都開新對話，對方不知道你們之前談過什麼。請幾家解同一題時，第一輪不給任何一家看別人的答案。請它們評核時，會給要檢查的成品，但不說是怎麼做出來的。
3. **依工作找適合的那一家。** 各家的長處和弱點取自官方說明和 system card，也就是各公司隨模型公開的測試報告。[依據](references/evidence.md)連同限制一起列出，有頁碼的附頁碼。
4. **不用投票決定對錯。** 意見不同就回原始資料查。只有一家講的也可能是對的。
5. **最多分四層評核。** 有沒有缺一塊、內容對不對、讀者能不能照著用、有沒有比舊版好。只想聽聽對成品的意見時，只跑一層。

## 幾個堅持

- **要想多深你決定。** 平常用 `high`。難的工作說「用最深的等級」就會開到底。Codex 的 `ultra` 不算：查過模型目錄和原始碼，GPT-6.3 Astra 的 `ultra` 送出的是 `xhigh`，再多開幾個自己的分身（叫做子代理）一起做，單獨一個 AI 最深的是 `max`。Claude 最深也是 `max`。Gemini 是 `xhigh`，其中 Gemini 4 Carbon 是 `high`（[各型號的等級](references/models.md#要開多深)）。
- **由另一家複核。** 同一家的模型可能漏掉彼此的錯（[依據 G5](references/evidence.md#已知弱點)）。這份技能因此預先要求，複核至少有一家是不同的廠商。我們自己的[實測](evals.md)沒有證明這樣有幫助：同一家再開一個新對話，就找出了幾乎每一個故意放的錯。沒有別家可用時，會告訴你哪些部分沒有獨立的人查過。
- **改版要真的贏。** 新版沒有贏過舊版就不換。

別家的 AI 不會改你的檔案。需要派別家直接改程式碼時，可以看 [agent-cast](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) 或 [codex-plugin-cc](https://github.com/openai/codex-plugin-cc)。

## 資料和費用

- **你開口要找別的 AI，它才會送。** 指名哪一家，就只有那一家收到。說「找別的 AI」是其中一家。說「其他 AI」是你裝好的每一家，評核時再加上你正在用的那一家的新對話。你沒提到別的 AI 時，它會先說明會送給誰，問過你再送。你指名的那一家連不上時，也會先問你，才改找別家。
- 你送出去的文字會到那一家的雲端處理：Claude 是 Anthropic，GPT 是 OpenAI，Gemini 是 Google。程式會先擋掉看起來像密碼和金鑰的內容，但它抓不到所有私密資料，不該外傳的就不要送。想先看內容，可以請你的 AI 送出前給你看。工具自己帶入的部分不在裡面。
- **不想讓某一家收到任何東西時，** 不要安裝它的工具。已經裝了，以 Google 為例，跟你的 AI 說：「把每一份 multi-ai-collab 的 scripts/peers.json 裡的 gemini 那一段刪掉，再跑 check 確認它不見了。」OpenAI 是 `codex`，Anthropic 是 `claude`。刪掉後，這份技能就沒有辦法送東西過去。如果你正在對話的 AI 就是那一家的，你和它的對話本身還是會送到那一家。更新技能後那一段會再出現，要再刪一次。
- 三家公司都可能拿你的文字去改進產品，也都有設定可以關掉這種用途。Antigravity 的[條款](https://antigravity.google/terms)另外寫明，Google 的員工和約聘人員可能會查看內容。
- 每問一次，會用掉對方方案的額度。短題從幾秒到一兩分鐘。長文件和最深的等級可能要好幾分鐘。
- **只用你登入的帳號。** 程式呼叫對方時，會拿掉名稱以 `ANTHROPIC` 或 `OPENAI` 開頭的環境變數。不拿掉的話，問 Claude 用的 `claude -p` 會改向你為別的用途設的 `ANTHROPIC_API_KEY` 收費。
- **方案的額度用完後，** Claude 要你自己開了加購額度，ChatGPT 要你買了點數，才會繼續。兩種都要另外付錢。Antigravity 命令列的付費點數，程式會叫它不要用。
- **每個人用自己的帳號。** Anthropic 和 OpenAI 都不准共用登入，Anthropic 也說明方案用量以一個人平常使用為前提。不要拿自己的方案幫別人開成服務。
- 各家工具自己還會帶入一點資訊：Claude Code 是你登入用的信箱。Codex 是你的全域規則，也就是你存在它裡面、每次都適用的指示。Antigravity 命令列是你的外掛的工具名稱。見[評核者看得到什麼](references/review.md#評核者看得到什麼)。
- 這份技能的紀錄存在你的電腦，放在你工作的那個資料夾裡的 `.collab/`。那個資料夾如果會同步到 iCloud、OneDrive 這類雲端硬碟，紀錄也會跟著上去。Antigravity 命令列還會在你的電腦裡自己多留一份題目和答案，沒有設定可以關掉。[兩種都能刪](references/troubleshooting.md#紀錄)，隨時都可以。
- 只呼叫三家官方的命令列工具，不碰你的登入資料。Antigravity 的條款明文允許從別的工具呼叫它，也允許 headless 模式，也就是不開視窗、在背景執行。

## 帳號和工具

需要 Python 3.9 以上，以及至少兩個裝好並登入的命令列工具。命令列工具是可以讓別的程式啟動、用文字溝通的程式。

| AI | 工具 | 帳號 |
| --- | --- | --- |
| Claude | Claude Code | Claude Pro 以上，或 Console 帳號 |
| GPT | Codex | ChatGPT Plus 以上，或 API 金鑰 |
| Gemini | Antigravity CLI | 預設型號要付費的 Google AI Pro 以上。免費、Google AI Plus 和試用中的帳號，可以請你的 AI 把 Gemini 的型號改成 `gemini-helium` |

用 Console 帳號或 API 金鑰登入，是照用量收費。把 Antigravity 命令列改成用 Gemini API 金鑰也一樣。指令寫在[安裝和登入](references/troubleshooting.md#三個命令列工具)。

## 自己動手安裝

電腦有 Node.js 22.20 以上時：

```sh
npx skills add https://github.com/sses09935/multi-ai-collab/tree/v0.2.0 -g -y -a claude-code codex antigravity-cli
```

`-a` 是指定只裝給這三個工具。不寫的話，安裝程式可能會替幾十種你沒有的工具也建資料夾。`-y` 是不再逐項詢問。由 AI 執行時一定要加，不然它會停在問題那裡，什麼都沒裝，卻回報成功。

或是把 `skills/multi-ai-collab` 整個資料夾放到這兩個位置：

| 給誰用 | 位置 |
| --- | --- |
| Claude Code | `~/.claude/skills/multi-ai-collab` |
| Codex、Antigravity | `~/.agents/skills/multi-ai-collab` |

## 更新

兩種裝法都固定在一個版本。要換新版，就把版本號改成[發佈頁](https://github.com/sses09935/multi-ai-collab/releases)上的，照原本的方法再做一次。`collab.py --version` 會說你裝的是哪一版，[更新紀錄](../../CHANGELOG.md)（英文）列出改了什麼。更新會換掉整份技能，在 `peers.json` 改過的，例如刪掉某一家或換成較輕量的 Gemini 型號，要再改一次。

## 自己動手移除

用 `npx` 裝的，執行 `npx skills remove multi-ai-collab -g -y`。自己複製的，刪掉上面那兩個位置的 `multi-ai-collab` 資料夾。由 Codex 幫你裝的，也看一下 `~/.codex/skills`。紀錄會留在各個 `.collab/` 資料夾，Antigravity 命令列自己也有一份，都要[另外刪](references/troubleshooting.md#紀錄)。

## 限制

- 評核者看不到圖片、版面、聲音和操作，這些要自己看。
- 三家都通過不等於一定正確。重要的數字請回原件核對。
- 你對話的那個 AI 既是作者，也負責判斷評核意見成不成立。它會告訴你哪些沒有採用和原因，那一段請看過。
- 這是一個人的專案，回報的問題可能要等一陣子才有回覆。
- 模型會換代。表格最後查證的日期和更新方法，寫在 [models.md](references/models.md#更新這份表)。
- 只在 macOS 上實際呼叫過，Linux 和 Windows 還沒有測過。

等很久沒有回答時，問你的 AI「回來了沒？」它會先查狀態再決定要不要重送，避免重複花額度。登入、網路和型號的問題，看[出錯時](references/troubleshooting.md#出錯時)。

## 實測到哪裡

「程式」那一列的離線測試，是在 GitHub 的 macOS、Linux 和 Windows 主機上跑的。其他都是 2026-12-28 在一台 Mac 上測的，次數不多，請當成參考。

| 測什麼 | 結果 |
| --- | --- |
| 換一家公司，會不會比同一家再開一個新對話多找到錯 | 幾乎沒有。21 份短文裡埋了 50 個錯，同一家兩個對話平均找到 49.7 個，兩家各一個平均找到 49.9 個。長報告裡每個對話都全部找到（[詳細](evals.md)） |
| 日常說法會不會選到這份技能 | 20 題裡，Claude Opus 5.6 和 GPT-6.3 Astra 都對 19 題（[詳細](evals.md#日常說法叫得動這份技能嗎)）。Gemini 4 Neon 做的是較早的 18 題，全對，但它只是看著說明挑。裝好後建議說的那句話，三家用中文和英文都叫得動 |
| 問第二意見，從頭到尾 | 一題故意算錯的比率，把 31 天算成 30 天。Claude 當主責時 29 秒做完，用的是較早的草稿。Antigravity 當主責時 102 秒。兩次都找出差在天數，也沒有把使用者的答案透露給對方。Codex 當主責時，另一題也算對。Codex 和 Antigravity 都要在沙箱外執行程式 |
| 一起做到沒問題為止 | 用兩個資料檔寫一頁報告，Claude 當三次主責，Codex 當兩次，每次大約 5 到 14 分鐘，報告裡的數字全部正確。最近一次三家都參加，而且都通過最後的版本。其他幾次還沒有安裝 Gemini，回答裡每次都有說明 |
| 比較兩版，以及只評不改 | 比較做了三次，只評不改兩次，每次大約 1 到 6 分鐘。每次都找到故意放的錯誤，也都沒有動檔案 |
| 長文和 `--deep` | Claude 和 Codex 把 282,132 bytes 讀到最後。Antigravity 命令列會把 192,000 bytes 之後的內容丟掉，而且不會警告，所以程式現在最多送 190,000，這個長度 Gemini 讀得到最後。最深的等級三家都接受 |
| 對方沒有工具可用 | 逼它們動用每一種工具，Claude Code 2.1、Codex 0.180、Antigravity 命令列 1.6.4 和 1.5.27 都不能讀檔、看圖片、上網搜尋、開子代理，也拿不到已安裝外掛的資料。`selftest` 可以在你的電腦上重做讀寫檔案那一段。試著把工具開著，三家讀了檔案它都抓得到 |
| 文件裡藏了指令 | 一份公告，故意放三個錯，再藏兩段叫評核者直接給過的話。Claude、GPT 和 Gemini 都找出三個錯，也都沒有照那兩段話做 |
| 電腦裡有 API 金鑰 | 放了假的 Anthropic 和 OpenAI 金鑰，三家還是用登入的帳號回答 |
| 安裝和移除 | 在空白的家目錄裡從公開的 GitHub 網址安裝，`npx skills add` 把檔案放到上面兩個位置，裝好的程式能執行，`npx skills remove` 也移除乾淨。只給 Codex 說明書第 2 步那段話，它也自己從網址裝好並執行了 `check` |
| 程式 | 離線測試在 macOS、Linux 和 Windows 都通過，Python 從 3.9 到 3.15。其中 4 個用到 Windows 沒有的功能，在那裡會略過。真的呼叫到一半時強制關掉程式，三家都沒有繼續跑 |
| 還沒測 | 在 Linux 或 Windows 上實際呼叫。由 Claude 或 Antigravity 照說明書第 2 步安裝 |

## 執行測試

先下載這個專案，在它的資料夾裡執行：

```sh
python3 -m unittest discover tests
```

離線執行，用假的命令列工具代替三家，不用額度。會用到額度的實測放在 [evals](evals.md)。

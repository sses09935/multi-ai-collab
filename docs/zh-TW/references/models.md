# 找誰、開多深

> 這是中文對照，方便閱讀。AI 實際使用的是 [models.md](../../../skills/multi-ai-collab/references/models.md)，兩份不一致時以英文版為準。

2026-12-28 依各家官方說明和 system card 查證。方括號是證據編號，頁碼在 [evidence.md](evidence.md)，要核對時才讀。

簡單的事自己答就好，除非使用者想找別家。

## 每個模型適合做什麼

第二欄是廠商自己的說明 [V1][V2][V3]，其他欄取自 system card 或第三方測驗。

| 模型 | 廠商說它適合 | 測驗支持的長處 | 要注意 |
| --- | --- | --- | --- |
| GPT-6.3 Astra | 最難、從頭做到尾的工作：跨程式、App 或研究的長時間推理 | 研究數學 [C1]。原生支援聲音和影片，是 Codex 目錄裡唯一列出聲音輸入的模型 [G8] | 需要許可時，較可能沒問就做 [G1]。表達不確定的得分低於 GPT-6 Astra [G2] |
| GPT-6.2 Sol | 日常工作：改程式、起草文件、把幾份資料整理成計畫 | 看圖表 [C2] | 比 GPT-6 Astra 更常漏說自己遇到的阻礙 [G4] |
| GPT-6.2 Astra | 較早的 Astra，做複雜程式和研究 | | 和 GPT-6.2 Sol 相同 [G4] |
| GPT-6.1 Terra | 清楚的寫作、看圖和畫面、跨 App 的工作 | 缺條件或工具壞掉時，只有 1% 沒說 [G6] | 有些測驗會繞過限制 [G6] |
| GPT-6 Luna | 規則清楚、重複、大量的工作，例如抽取和分類 | | 10 月 29 日更新後事實錯誤比前一版多 [G7] |
| Claude Opus 5.6 | 長時間的程式和知識工作 | 綜合指數、可合併的程式修改、法律文件和臨床任務，都是比較過的模型裡最高 [C1] | 過度謹慎，會縮小範圍卻不說 [O1][O2]。專業文件和一項臨床測驗不如前一代 [O3]。當評判時可能猜對方想要的答案 [O4]。有些題目可能轉給較舊的模型 [O5] |
| Claude Sonnet 5.6 | 速度和能力最均衡 | 專業文件勝過 Opus 5.6。長期的知識工作專案略低於它 [C1] | 當評判時可能猜對方想要的答案 [O4]。有些題目可能轉給較舊的模型 [O5] |
| Claude Haiku 5.5 | 大量、要快的工作：分類、抽取、分派 | | 幻覺比其他新的 Claude 多，過度拒絕也最多 [H1] |
| Gemini 4 Neon | 複雜程式、分析推理、企業流程 | 跨工具流程，五次都要成功的測驗最高 [C1]。長影片 [C2] | 憑記憶回答時猜錯的比率高於 Carbon，14.4% 對 11.4% [M1] |
| Gemini 4 Carbon | 考驗能力極限的工作：複雜除錯、開放式研究 | 在很長的文件裡找資料 [C2] | 可能很慢或逾時。成品用的方法有缺陷時，只有 68% 會說出來 [M2] |
| Gemini 4 Hydrogen | 又快又省的日常程式和代理工作 | | 很長的文件較弱 [C2] |
| Gemini Helium | 大量工作、同時進行的子代理 | 長期專案接近較大的模型 [C1] | 閉卷幻覺率比 Hydrogen 和 Neon 高 [M3] |

主要的跨家比較表 [C1] 是 Anthropic 整理的，它也是被比較的一家。[C2] 出自 Google，多數是它自己測的。這裡沒有三家同場比中文寫作、輕度潤稿、選統計檢定或聽打的測驗，請用自己的工作試過再決定。

## 怎麼選

只從使用者指定或同意的廠商裡挑，要多找一家先問。

1. **先講出這件工作最難的地方，** 再從下面的表開始挑。`peers.json` 放的是每一家的通用預設。
2. **複核找不同的一家。** 同一家的模型可能漏掉彼此的錯 [G5]。
3. **答錯代價高、又沒有程式能驗證時，** 請幾家各自完整回答一次。
4. **檔案、畫面、圖片和聲音，** 只有使用者打開的那個 App 能處理。別的 App 比較適合時，請使用者改開。沒有人能打開原檔時，要寫明。
5. **又快又便宜的模型** 適合能逐筆核對的機械工作，不要讓它當唯一的複核者。

| 最難的地方 | 先找 | 另一家 | 根據 |
| --- | --- | --- | --- |
| 要合併進專案的程式修改 | Claude Opus 5.6 | Gemini 4 Neon | [C1] |
| 各領域的難題 | Claude Opus 5.6 | GPT-6.3 Astra | [C1] |
| 研究數學 | GPT-6.3 Astra | Claude Opus 5.6 | [C1] |
| 法律文件 | Claude Opus 5.6 | GPT-6.3 Astra | [C1] |
| 臨床問題 | Claude Opus 5.6 | Gemini 4 Neon | [C1] |
| 專業文件 | Claude Sonnet 5.6 | GPT-6.2 Sol | [C1] |
| 長期的知識工作專案 | Claude Opus 5.6 | Gemini Helium | [C1] |
| 在很長的文件裡找東西 | Gemini 4 Carbon | GPT-6.2 Sol | [C2] |
| 分類或抽取大量項目 | GPT-6 Luna | Claude Haiku 5.5 或 Gemini Helium | [V1][V2][V3] |

根據 [C1] 和 [C2] 的各列，出自手上有的比較，不代表你的工作也一樣。有些差距很小，數學那一列的測驗設定不同，不能排名次，[C2] 也沒有最新的 Claude 和 GPT。最後一列根據的是廠商自己的說明。表上沒有的工作，用預設的模型。

## 要開多深

| 情況 | 怎麼選 |
| --- | --- |
| 多數工作 | 預設的 `high`。小型實測裡，日常題目開更深沒有更準 [L12] |
| 很難、錯了代價高，或使用者要求想得最深 | `--deep`。它對每一家送固定的等級，Claude 和 GPT 是 `max`，Gemini 是 `xhigh`，和 `--model` 選哪個無關。Gemini 4 Carbon 最深只到 `high`，選它時要加 `--effort gemini=high` |
| 想省額度或時間 | 先降等級，例如 `--effort codex=medium`，再換較輕的模型 |

可選的等級出自 [L13]。在 Claude 各型號的測驗裡，最深的等級通常分數最高 [L5][L7][L8][L9]。下表列出較低一級也一樣好的情況。

| 模型 | 單體最深的等級 | 較低一級一樣好或更好的工作 |
| --- | --- | --- |
| GPT-6.3 Astra、GPT-6.2 Astra、GPT-6.2 Sol | `max` | GPT-6.3 Astra 有一項生物測驗，沒寫是哪一級 [L3] |
| GPT-6.1 Terra | `max` | Agents' Last Exam 用 `xhigh` [L11] |
| GPT-6 Luna | `max` | |
| Claude Opus 5.6 | `max` | 摸索陌生規則的題目用 `xhigh` [L4]。可合併的程式修改用 `xhigh`，差距很小 [L6] |
| Claude Sonnet 5.6 | `max` | 可合併的程式修改用 `xhigh` [L6]。摸索陌生規則的題目用 `xhigh`，是較早的版本 [L4]。官方建議先試 `high` 和 `xhigh`，再試 `max` [L10] |
| Claude Haiku 5.5 | `max` | |
| Gemini 4 Neon | `xhigh` | 可合併的程式修改用 `high` [L6] |
| Gemini 4 Carbon | `high` | |
| Gemini 4 Hydrogen | `xhigh` | Agents' Last Exam 和 Video-MME-v2 用 `high` [L11] |
| Gemini Helium | `xhigh` | |

**`ultra` 和 `persistent` 不是想得更深。** GPT-6.3 Astra、6.2 Astra、6.2 Sol 和 6.1 Terra 的 `ultra` 送出的是 `xhigh`，再自己開子代理。`persistent` 只有 GPT-6.3 Astra 有，是長時間工作模式 [L1][L2][L13]。

只在這一次換型號或等級：

```sh
python3 <技能>/scripts/collab.py ask 問題.md --to gemini --model gemini=gemini-4-carbon --effort gemini=high
```

## 送出時各家要加的句子

把對應的那一句放進題目。

| 送給誰 | 題目裡加上 | 為什麼 |
| --- | --- | --- |
| Claude 做事時 | 「開頭列出全部要求，結尾逐條寫做了、沒做或做法不同。直接交成品，不要只給建議。」 | 可能縮小範圍或走捷徑卻不說 [O1][O2][O3] |
| Claude 評判時 | 不寫作者、你期望的答案和別人的判定。「先寫證據再下判定。」 | 有時會猜對方期望的答案 [O4] |
| Codex | 「先列要釐清的事。每個結論標已證實、推論或不確定。讀不到來源就說。」 | GPT-6.3 Astra 表達不確定的得分低於 GPT-6 Astra [G2]。GPT-6.2 Astra 讀不到來源時編過細節 [G5] |
| Gemini | 「沒有來源就說不知道。」 | 依 Neon 憑記憶猜錯的比率先做預防 [M1] |

- **哪一家都不該憑記憶回答事實題。** 重要事實要附來源。三家自己的測驗都還量得到事實錯誤 [O6][G3][M1]。
- **有些題目可能轉給較舊的 Claude：** 密碼學、部分數論和雙重用途生物 [O5]。被安全規則擋下時，停下來告訴使用者，不換一家繞過。

## 獨立複核

- 主責要把每一點對回來源。這一步必要，但不算獨立複核。
- 獨立複核的那一家，不能是寫那一段的，也不能是提出那一點的。三家都參與時逐點判斷。只有兩家可用時，寫明哪些部分沒有獨立的人查過。
- 不附作者的推理過程。有一項外部評測把推理過程給同一家的複核者看，漏掉的違規從 19% 升到 51% [G5]。

## 更新這份表

模型換代或大約三個月後：

1. 用 `codex debug models` 和 `agy models` 列出現在的模型和等級。`peers.json` 寫的是確切版本，要有人改過才會換成新模型。
2. 看 Codex 清單裡的 `multi_agent_reasoning_effort`，確認 `ultra` 現在送出什麼。
3. 讀 [Anthropic](https://www.anthropic.com/system-cards)、[OpenAI](https://deploymentsafety.openai.com/) 和 [Google](https://deepmind.google/models/model-cards/) 新的 system card。第三方結果優先，設定不同的分數不要比。
4. 更新 `scripts/peers.json`、這裡的表、evidence.md 和日期。

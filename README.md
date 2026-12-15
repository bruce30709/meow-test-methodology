# 喵實測（MeowTestLab）評分方法與透明存證文件庫

[![官網](https://img.shields.io/badge/網站-meowtestlab.com-D04826)](https://meowtestlab.com)
[![最後更新](https://img.shields.io/badge/存證快照-2026--12--15-116D4B)](./AUDIT_EVIDENCE.md)
[![MCP Ready](https://img.shields.io/badge/MCP-7_Tools_HTTP-116D4B)](./API_AND_MCP.md)
[![CI](https://github.com/bruce30709/meow-test-methodology/actions/workflows/ci.yml/badge.svg)](https://github.com/bruce30709/meow-test-methodology/actions/workflows/ci.yml)

本文件庫專門公開 **《喵實測》([meowtestlab.com](https://meowtestlab.com))** 的評分公式、維度權重、台灣法規合規原則、**可執行 Python 演算法與單元測試（`src/` & `tests/`）**、AI 照護工具架構與各品項社群查驗存證紀錄，方便飼主免下載直接於瀏覽器線上核對。

> **授權說明：** 程式碼（`src/`、`tests/`、`examples/`）採 **MIT License**（見 [LICENSE](./LICENSE)）；文件與公開查驗統計數據（`*.md`、`data/*.csv`）採 **CC BY 4.0**。

> **快速檢視：**
> - [可執行核心演算法 `src/`（DMB% / 貝氏評分 / 合規防線 / 推薦 / Leave-One-Out 偵測）](./src/)
> - [自動化單元測試 `tests/` & 線上 API/MCP 驗證腳本](./examples/verify_live_api_and_mcp.py)
> - [SDD 規格與完整真實 Git 開發時間軸（含非營利承諾與起心動念）](./DEVELOPMENT_TIMELINE_AND_SDD.md)
> - [免費公開 REST API & Remote MCP Server（7 支工具）串接文件](./API_AND_MCP.md)
> - [完整查驗存證總表（PTT／Dcard 原文連結、momo／Yahoo 賣場對照、社群口碑歸納）](./AUDIT_EVIDENCE.md)
> - [社群口碑結構化統計表格（線上可搜尋 CSV）](./data/community-insights-summary.csv)

---

## 一、《獸醫師法》與寵物食品宣傳合規原則

本站嚴格遵守台灣《獸醫師法》與農業部寵物食品標示宣傳規範：

- 全面排除任何涉及「疾病診斷、預防、治療、軟便率、嘔吐或生理症狀」之指標與統計。
- 100% 專注於**公開包裝保證分析之乾物比碳水化合物（DMB Carbs%）數學換算、物理顆粒尺寸（mm）、貓砂物理表現、挑嘴貓適口性與每貓每日飼養成本**。
- 獸醫處方日糧（如皇家 LP34）依法獨立隔離，不納入一般排行亦不提供商業導購。
- 所有排序公式與權重 100% 公開，**廠商無法付費影響排名**。

---

## 二、實測與評比維度

### 1. 貓砂標準實測維度（5 大物理指標）

| 指標 | 評測與紀錄方法 |
|---|---|
| **低粉塵** | 於深黑卡紙上定距倒砂，強光側拍灰塵落點與懸浮量，換算 1–5 分（5 最無塵） |
| **結團力** | 定量注入 20ml 水分，靜置 60 秒夾取並施壓測試碎裂度（1–5 分） |
| **防帶砂** | 記錄出盆後肉球夾帶落砂量與周圍地板沙漠化程度（1–5 分） |
| **除臭力** | 第 3 天與第 7 天使用氨氣感測與居家盲測雙重驗證（1–5 分） |
| **貓咪接受度** | 統計貓咪換砂後正常進盆如廁、無排斥憋尿之比例 |

### 2. 貓飼料合規實測維度（物理規格 ＆ 乾物比營養換算）

| 指標 | 計算與評測方法 |
|---|---|
| **乾物比碳水（DMB%）** | 先算無氮浸出物 `NFE = 100% - (粗蛋白 + 粗脂肪 + 粗纖維 + 粗灰分 + 水分)`，再以 `DMB% = NFE ÷ (100% - 水分)` 還原去除水分後的真實碳水占比 |
| **物理顆粒尺寸（mm）** | 實測顆粒直徑、厚度與幾何形狀，評估小嘴貓與吞嚥習慣契合度 |
| **挑嘴貓適口性** | 彙整社群與實測家庭之開袋聞香反應與主動清碗比例（1–5 分） |
| **每貓每日伙食成本** | 依成貓每日標準熱量攝取克數與大包裝實購均價換算單貓每日開銷（NT$/日） |

### 3. 貓主食罐合規實測維度（AAFCO／FEDIAF 主食規格 ＆ 磷／膠／熱量拆解）

> 本站主食罐品類**嚴格排除副食湯罐與零食罐**，僅收錄符合 AAFCO／FEDIAF 營養標準、可作日常主食之市售主食罐與主食餐包。

| 指標 | 計算與評測方法 |
|---|---|
| **磷含量（mg/100kcal）與鈣磷比（Ca:P）** | 依原廠公開檢驗數據換算為每 100 大卡毫克磷；原廠未公開精確磷值之品項（如德國凱琳 Carny）誠實標示為「原廠未公開」，絕不推估捏造 |
| **無膠檢視** | 核對全成分表是否含卡拉膠、瓜爾豆膠、決明子膠、三仙膠等增稠膠類（僅含寒天／蒟蒻等天然膳食纖維或純肉湯者另行註明） |
| **乾物比碳水（DMB%）** | 去除高水分（75–82%）干擾後還原真實碳水占比，辨別含鷹嘴豆／穀物／木薯澱粉之主食罐 |
| **全濕食單貓每日成本** | 統一以 **4kg 成貓每日 200 kcal 熱量基準**換算每日所需罐數與開銷（NT$/日），公平對比 80g 台罐與 200g 德罐 |

---

## 三、排行綜合分數公式與權重（貝氏平滑）

為避免極少數極端評價拉偏排行，所有綜合評分皆採用**貝氏平滑平均（Bayesian Smoothing，常數 `C = 10`）**：

```text
貝氏平滑分數 = (10 × 品類平均 + Σ 權重 × 分數) ÷ (10 + Σ 權重)
```

| 貓砂綜合評分維度 | 佔比 | 貓飼料綜合評分維度（流派中立） | 佔比 | 貓肉泥綜合評分維度 | 佔比 |
|---|---:|---|---:|---|---:|
| 口碑回購率 | 25% | 口碑回購率 | 45% | 口碑回購率 | 35% |
| 低粉塵表現 | 20% | 挑嘴貓適口性 | 40% | 適口誘食度 | 30% |
| 長效除臭力 | 20% | 單貓日費平滑優勢 | 15% | 每 10g 單價優勢 | 20% |
| 凝結力表現 | 15% | DMB 碳水（另提供獨立排序，不單向扣分熟齡／低脂糧） | — | 標示無膠 | 15% |
| 單貓日費平滑優勢 | 15% | 處方日糧（依法隔離不排名、不導購） | — | — | — |
| 貓咪接受度 | 5% | — | — | — | — |

**主食罐綜合評分維度（流派中立）：** 口碑回購率 **35%** ＋ 適口性 **30%** ＋ 全濕食日費平滑優勢 **20%** ＋ 無膠加權 **15%**（磷含量 `mg/100kcal` 與 DMB 碳水另提供獨立篩選與排序，原廠未公開者不虛構填值）。

---

## 四、最新公開查驗存證摘要（快照：2026-12-15）

> **去識別化與滾動汰換政策**：所有社群資料已全面移除個人帳號與推文者 ID；PTT 採近 36 個月滾動視窗（每款上限 25 篇）、Dcard 採近 36 個月滾動視窗（每款上限 12 篇）、momo 採近 24 個月滾動視窗（每款最新 30 則並保留最多 12 則 1–3 星低星回饋）、Yahoo 採近 24 個月滾動視窗（每款最新 30 則），確保過期老評論自動退場。

| 資料來源 | 收錄規模 | 查驗方式 |
|---|---|---|
| **PTT 貓板（cat）** | 掃描 **4,305** 串公開非交易貼文，實解 **423** 篇全文與 **8,231** 則推文 | [點此查閱各品項 PTT 原文連結](./AUDIT_EVIDENCE.md#一ptt-貓板原文查驗總表) |
| **Dcard 寵物板（pet）** | 涵蓋 **83** 款品項，收錄 **244** 篇不重複貼文（共 **451** 筆商品關聯） | [點此查閱各品項 Dcard 原文連結](./AUDIT_EVIDENCE.md#二dcard-寵物板討論查驗總表) |
| **momo 購物網** | 涵蓋 **55** 款品項（**120** 個上架 SKU），累計 **13,895** 筆已購買家評分與 **1,341** 則文字心得（含 **113** 則 1–3★ 低星回饋） | [點此查閱各品項 momo 賣場存證](./AUDIT_EVIDENCE.md#三momo-購物網已購買家存證總表) |
| **Yahoo! 購物中心** | 對應 **986** 個架上賣場，累計 **1,255** 筆已購買家評分（對應銷量 8,180 件）與 **338** 則文字心得 | [點此查閱各品項 Yahoo 賣場存證](./AUDIT_EVIDENCE.md#四yahoo-購物中心已購買家存證總表) |
| **社群口碑結構化歸納** | 涵蓋 **68** 款市售商品，聚焦非醫療物理與適口性回饋 | [點此查閱歸納總表](./AUDIT_EVIDENCE.md#五社群口碑結構化歸納總表) ／ [CSV 線上檢視](./data/community-insights-summary.csv) |
| **農業部寵物食品申報網 Open Data** | 交叉查核 **44** 款貓飼料／主食罐／肉泥之合法申報序號、申報產地與原料表膠類 | [點此查閱農業部申報總表](./AUDIT_EVIDENCE.md#六農業部寵物食品申報交叉查核總表) |

---

## 五、免費公開唯讀 API、Remote MCP（7 支工具）＆ AI 照護模組總覽

《喵實測》免費開放台灣 **88 款市售貓砂、貓飼料、主食罐與貓肉泥**的結構化官方規格與六大純軟體 AI 照護工具（`/recommend` AI 選品配對、`/pk` 單貓 A/B 對照、`/household` 多貓帳單、`/adopt-check` 15 年終養壓力測試、`/vet-brief` 回診翻譯官、`/foster-card` 中途看板與送養履歷）——**免 API Key、CORS 全開、零費用、分潤權重固定為 0**：

| 介面 | 線上網址 | 用途 |
|---|---|---|
| **Remote MCP Server** | `https://meowtestlab.com/api/mcp` | 給 Meta Muse、Claude、Cursor、ChatGPT 直接掛載（7 支唯讀工具，Streamable HTTP JSON-RPC 2.0） |
| **OpenAPI 3.1 規格書** | `https://meowtestlab.com/openapi.json` | Custom GPT Actions、Gemini Gem、n8n、Dify、LangChain 一鍵匯入 |
| **AI 網站索引檔** | `https://meowtestlab.com/llms.txt` | 供 AI 搜尋引擎與 Agent 快速讀取全站 88 款索引與 /vs/ PK 頁 |
| **商品查詢與規格 API** | `GET https://meowtestlab.com/api/v1/products` | 篩選品類（`food`／`wet`／`litter`／`treat`）、低碳水（`max_carbs`）、低脂（`max_fat`）、低磷（`max_phosphorus`）、無膠（`gum_free`） |
| **個人化跨品類配對 API** | `POST https://meowtestlab.com/api/v1/recommend` | 依貓檔案推薦四大品類前三名＋7 天換糧表（`commission_weight = 0`，拒收 15 碼晶片號） |
| **15 年終養壓力測試 API** | `GET https://meowtestlab.com/api/v1/calc/adopt-budget` | 讀取 88 款真實日費中位數估算首月／月均／15 年總額與紅黃綠準備度 |
| **行為波動摘要 API** | `POST https://meowtestlab.com/api/v1/visits/summarize` | Leave-One-Out 客觀次數統計（遇 15 碼晶片號強制回 HTTP 400） |
| **靜態評測 SVG 徽章** | `GET https://meowtestlab.com/api/v1/badge/{id}.svg` | 零 JavaScript、CSP Sandbox 隔離之合作嵌入規格卡 |
| **補貨日曆 API（含 `.ics`）** | `GET https://meowtestlab.com/api/v1/restock` | 依貓口數、食量或罐數算補貨日、產出 Google Calendar 行程／`RRULE` 循環與 `.ics` 檔 |
| **DMB 碳水試算 API** | `GET https://meowtestlab.com/api/v1/calc/dmb` | 輸入任何飼料或主食罐包裝背面保證分析值，秒算乾物比碳水與蛋白 |

👉 **完整串接教學（含 MCP JSON 設定檔、`curl` 範例與驗證腳本）：請見 [API_AND_MCP.md](./API_AND_MCP.md)**

---

*本文件庫僅公開評分原理、可公開查證之統計存證與公開唯讀 API／MCP 串接說明；所有 API 回傳之 `buy_links` 均明確揭露含蝦皮／momo／酷澎聯盟分潤轉址（與官方同價不加價），分潤權重固定為 0，且絕不涵蓋處方糧與任何醫療建議。*

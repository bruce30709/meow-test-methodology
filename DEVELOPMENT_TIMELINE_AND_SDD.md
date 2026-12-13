# 喵實測（Meow Test Lab）SDD 規格與公開開發時間軸

> 快照更新日期：**2026-12-03** ｜ 真實 Git 提交總數：共 **328** 筆（含前期私有專案 **70** 筆 ＋ Web 平台 **258** 筆） ｜ 現有目錄商品數：**65** 款（深度口碑分析 **62** 款） ｜ [返回評分原理總覽](./README.md)

本文件公開 **《喵實測》([meowtestlab.com](https://meowtestlab.com))** 從構想到上線所採用的 **Spec-Driven Development（SDD，規格驅動開發）** 核心設計紀錄，以及完整 Git 提交時間軸（含去識別化隱私保護處理）。

---

## 一、起心動念、命名與公益初衷

1. **為何做這個網站**：由養貓工程師於業餘與自費時間開發，初衷是解決台灣飼主在挑選貓砂、主食罐、乾糧與肉泥時面對的「業配文充斥、成分表與乾物質碳水（DMB%）難以橫向比較、含爭議膠類／植物蛋白不易辨識」痛點。
2. **為何取名《喵實測》（Meow Test Lab）**：最初與 AI 討論品牌與網域命名時，考量純以 `Cat` 開頭較難產生記憶點與點擊動力，而 `Meow` 兼具親切感與辨識度，因此定名為 **Meow Test Lab（喵實測）**。這也說明為何在 AI 輔助開發時代，不同團隊若與 AI 共同收斂命名時可能會出現相近的思考脈絡。
3. **非營利初衷與立場承諾**：
   - **零業配、不接買榜**：所有評分與排行皆依公開演算法與可驗證事實計算，不接受任何廠商付費調高名次或刪除負評。
   - **導購分潤用途與盈餘回饋承諾**：**導購分潤優先支應伺服器與資料維運，未來若有盈餘計畫自發回饋台灣流浪動物並公開收據**。
   - **法規合規聲明**：上述盈餘回饋屬於**站長個人未來盈餘後的自發承諾，並非對外公開勸募（非《公益勸募條例》規範之募款行為）**，購買導購商品亦不會產生額外加價或對價募款義務。

---

## 二、Spec-Driven Development（SDD）核心架構與規格

開發流程自始採用「先定義規格、驗證資料邊界與合規條款，再實作介面與自動化管線」的 SDD 模式：

### 1. 資料結構與演算法規格
- **單一事實來源（Single Source of Truth）**：所有商品成分、重量／價格規格、台灣農業部（MOA）寵物食品申報資料與社群佐證均彙整為結構化 JSON Schema，建置前即透過型別與結構驗證確保欄位完整。
- **營養與安全量化規則**：
  - 主食罐與乾糧均自動換算 **DMB%（乾物質基準）碳水化合物、蛋白質、脂肪**，並標記人工增稠劑／爭議膠類（例如卡拉膠、瓜爾膠、三仙膠等）與植物性蛋白填充。
  - 評分採用 **貝氏平滑（Bayesian Smoothing）** 與多維度加權公式，避免少數極端評價扭曲總分；完整公式與查驗表皆開源於 [README.md](./README.md) 與 [AUDIT_EVIDENCE.md](./AUDIT_EVIDENCE.md)。
- **雙語化（i18n）與無障礙體驗**：支援繁體中文與英文即時切換（含互動體質測驗分享卡、法規條款、成分換算與五級距評分色彩）。

### 2. 資安強化與隱私合規規格（`SECURITY_HARDENING_SPEC` 摘要）
- **P0 資料層權限鎖定**：公開介面與 API 嚴格遵循最小權限原則（RLS 預設拒絕、匿名使用者僅限讀取去識別化統計與公開目錄、禁止任何未授權寫入或列舉使用者資料）。
- **P1 輸入驗證與防濫用**：聯絡／更正申請與社群互動皆導入 Cloudflare Turnstile 人機驗證、伺服器端結構化校驗與頻率限制；工作台介面強制驗證管理權限，絕不將私密金鑰或內部環境參數暴露於公開原始碼。
- **P2 傳輸與標頭安全**：強制 HTTPS、CSP 與安全回應標頭，並於公開匯出文件（本倉庫）執行自動去識別化遮罩（移除個人信箱、資料庫識別碼、分潤帳號參數與本機路徑）。

### 3. 開放資料與 AI 代理互通規格
- 全站提供**免費唯讀 REST API** 與 **Remote MCP Server**（詳見 [API_AND_MCP.md](./API_AND_MCP.md)），任何開發者、研究人員或 AI 助理皆可直接查詢商品成分、DMB% 與稽核來源。

---

## 三、可驗證之關鍵開發里程碑（UTC+8 台灣時間）

> 註：以下時間點皆取自本機原型檔時間戳記、Git 不可竄改歷史雜湊（SHA-1）及公開 GitHub API 建立紀錄，所有個人敏感資訊均已依安全規範去識別化。

| 時間 (ISO-8601 / UTC+8) | 里程碑說明 | 佐證來源 |
| :--- | :--- | :--- |
| `2026-06-24T01:38:44+08:00` | 早期寵物領域構想與前期私有專案開發啟動（2026-06-24 至 2026-08-23 累積 **70** 筆 Git 提交紀錄，當時尚未正式對外上線《喵實測》網站） | 前期私有專案真實 Git 提交紀錄（`6d2249c` 起，內容保留不公開） |
| `2026-11-02T07:17:46+08:00` | 最早期 Next.js 原型檔案建立（包含初期商品 API 與頁面雛型） | 原型歸檔 `meow-test.zip` 內部最早條目時間戳記 |
| `2026-11-02T22:56:37+08:00` | 主倉庫第一筆 Git Baseline 提交，正式進入版本控制與 SDD 迭代 | Git Commit `222ce34` |
| `2026-11-03T22:45:56+08:00` | 建立 GitHub 主開發倉庫，持續進行演算法、MOA 核對與資安規格落地 | GitHub Repository 建立紀錄（`2026-11-03T14:45:56Z`） |
| `2026-11-20T08:55:56+08:00` | 建立本公開開源方法論倉庫（`meow-test-methodology`），對外揭露公式與稽核來源 | GitHub Public Repo 建立紀錄（`2026-11-20T00:55:56Z`） |
| `2026-12-03` | 公開完整 SDD 規格紀錄、非營利承諾與累計 **328** 筆真實 Git 時間軸 | `scripts/export-methodology-docs.mjs` 自動產出 |

> 歡迎理性交流：若對早期開發紀錄、SDD 規格或評分公式有任何指教、核對需求或合作討論，歡迎透過站內聯絡窗口（[meowtestlab.com/contact](https://meowtestlab.com/contact)，送出後將直接通知站長）或於本倉庫發起 [GitHub Issue](https://github.com/bruce30709/meow-test-methodology/issues) 交流。

---

## 四、完整真實 Git 開發時間軸（共 328 筆提交，按時間正序排列）

> 說明：編號 #1–#70（2026-06 至 2026-08）為網站正式上線前之早期寵物領域私有專案真實 Git 時間紀錄（僅保留時間戳記與 Commit SHA，未對外上線且內容保留不公開）；編號 #71 起（2026-11 至今）為《喵實測》Web 平台由 `git log --reverse` 直接匯出之完整紀錄（個人信箱、資料庫識別碼、分潤參數與本機路徑已自動遮罩替換）。

| # | 提交時間 (ISO-8601) | Commit SHA | 提交摘要（已去識別化） |
| :--- | :--- | :--- | :--- |
| 1 | `2026-06-24T01:38:44+08:00` | `6d2249c` (`6d2249cd02b1`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 2 | `2026-06-24T01:46:03+08:00` | `7668937` (`766893717543`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 3 | `2026-06-24T01:47:48+08:00` | `f4dc65c` (`f4dc65c7193c`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 4 | `2026-06-24T01:53:18+08:00` | `25ba42e` (`25ba42ec1e4b`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 5 | `2026-06-24T01:57:31+08:00` | `bf643d1` (`bf643d1119cf`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 6 | `2026-06-24T02:09:33+08:00` | `a2d130a` (`a2d130a405da`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 7 | `2026-06-24T02:14:00+08:00` | `6c15919` (`6c1591992a03`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 8 | `2026-06-24T02:16:36+08:00` | `fc34a4c` (`fc34a4ce9b72`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 9 | `2026-06-24T02:23:16+08:00` | `a45b1e9` (`a45b1e95ee53`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 10 | `2026-06-24T02:25:14+08:00` | `50cbe5f` (`50cbe5f1241d`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 11 | `2026-06-24T02:32:26+08:00` | `e520988` (`e520988a8930`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 12 | `2026-06-24T02:38:27+08:00` | `f65959f` (`f65959f91a56`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 13 | `2026-06-24T10:05:22+08:00` | `735d64a` (`735d64a85ada`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 14 | `2026-06-24T10:23:35+08:00` | `d5a7f8a` (`d5a7f8ab6ec4`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 15 | `2026-06-24T10:54:44+08:00` | `f35a691` (`f35a691ce6bd`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 16 | `2026-06-24T11:37:05+08:00` | `9064584` (`90645843b120`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 17 | `2026-06-24T11:52:20+08:00` | `727abed` (`727abedec761`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 18 | `2026-06-24T11:59:51+08:00` | `1214037` (`1214037dde68`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 19 | `2026-06-24T12:00:19+08:00` | `2fbe144` (`2fbe1445096e`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 20 | `2026-06-24T12:02:16+08:00` | `178e265` (`178e26511c8b`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 21 | `2026-06-24T12:03:01+08:00` | `3f5a38e` (`3f5a38e339a1`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 22 | `2026-06-24T12:03:41+08:00` | `af8a7d4` (`af8a7d478079`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 23 | `2026-06-24T12:04:12+08:00` | `47c0d21` (`47c0d216245a`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 24 | `2026-06-24T12:04:52+08:00` | `770af49` (`770af492290f`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 25 | `2026-06-24T12:06:27+08:00` | `bfd9eee` (`bfd9eee1c5d3`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 26 | `2026-06-24T12:07:00+08:00` | `25d8c26` (`25d8c2642589`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 27 | `2026-06-24T12:07:41+08:00` | `769b066` (`769b0669921d`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 28 | `2026-06-25T14:10:22+08:00` | `443a274` (`443a27403c4d`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 29 | `2026-06-25T14:17:32+08:00` | `9f87a3a` (`9f87a3a394e7`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 30 | `2026-06-25T14:36:21+08:00` | `7c401b4` (`7c401b47d5c9`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 31 | `2026-06-25T14:51:23+08:00` | `2905cb6` (`2905cb664e4c`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 32 | `2026-06-25T15:02:44+08:00` | `ea8872b` (`ea8872b2cb6e`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 33 | `2026-06-25T16:00:24+08:00` | `d3003e5` (`d3003e5a8e43`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 34 | `2026-06-25T16:01:01+08:00` | `abde217` (`abde217284de`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 35 | `2026-06-29T14:09:55+08:00` | `23c6cc2` (`23c6cc2bdc41`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 36 | `2026-06-29T14:41:18+08:00` | `f6ba57d` (`f6ba57d449ed`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 37 | `2026-06-29T15:35:53+08:00` | `3d690e8` (`3d690e87d8f4`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 38 | `2026-07-18T18:47:51+08:00` | `af9cdfc` (`af9cdfc71fee`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 39 | `2026-07-18T21:00:42+08:00` | `006a8af` (`006a8afa14d5`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 40 | `2026-07-18T23:15:37+08:00` | `b52fa8c` (`b52fa8cb98c6`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 41 | `2026-07-19T23:29:15+08:00` | `bdd7c21` (`bdd7c21555e5`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 42 | `2026-07-19T23:52:28+08:00` | `17b8a9e` (`17b8a9ea61a4`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 43 | `2026-07-22T02:05:22+08:00` | `cb962e5` (`cb962e5e7a1b`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 44 | `2026-07-22T02:52:28+08:00` | `578bf10` (`578bf1067b50`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 45 | `2026-07-22T03:17:25+08:00` | `f6980da` (`f6980da63545`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 46 | `2026-07-28T01:52:57+08:00` | `87efb0d` (`87efb0db4f0e`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 47 | `2026-07-28T01:52:57+08:00` | `3fe0506` (`3fe0506d883c`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 48 | `2026-07-28T02:41:46+08:00` | `a67f4e3` (`a67f4e30b17a`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 49 | `2026-07-28T02:57:59+08:00` | `e66b54f` (`e66b54fcc606`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 50 | `2026-08-09T23:58:47+08:00` | `5e4ed14` (`5e4ed14177a5`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 51 | `2026-08-10T00:41:19+08:00` | `1820be9` (`1820be9ab569`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 52 | `2026-08-10T01:07:15+08:00` | `b90d0d6` (`b90d0d612d2f`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 53 | `2026-08-10T01:33:20+08:00` | `6485b76` (`6485b76e1635`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 54 | `2026-08-10T01:59:13+08:00` | `081c381` (`081c3810345b`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 55 | `2026-08-10T21:38:43+08:00` | `1fd5aa1` (`1fd5aa1b4eeb`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 56 | `2026-08-12T00:53:02+08:00` | `7fe4e21` (`7fe4e2148ae2`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 57 | `2026-08-23T19:51:28+08:00` | `284b3ea` (`284b3ea594db`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 58 | `2026-08-23T20:03:53+08:00` | `668ccb5` (`668ccb558ad0`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 59 | `2026-08-23T20:08:40+08:00` | `d13c480` (`d13c4805ffbf`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 60 | `2026-08-23T20:50:37+08:00` | `0a9e7a4` (`0a9e7a429f46`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 61 | `2026-08-23T20:59:48+08:00` | `d48bde4` (`d48bde41339e`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 62 | `2026-08-23T21:19:01+08:00` | `75a9442` (`75a9442ed8bd`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 63 | `2026-08-23T21:25:38+08:00` | `6189510` (`6189510ee01e`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 64 | `2026-08-23T21:33:44+08:00` | `c15a433` (`c15a433fb523`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 65 | `2026-08-23T21:43:39+08:00` | `75c33aa` (`75c33aa065e3`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 66 | `2026-08-23T21:45:23+08:00` | `77e50c8` (`77e50c8ad216`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 67 | `2026-08-23T21:47:08+08:00` | `94d18e4` (`94d18e478a71`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 68 | `2026-08-23T21:56:24+08:00` | `25dc07f` (`25dc07f20837`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 69 | `2026-08-23T22:37:24+08:00` | `2384472` (`23844724abfd`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 70 | `2026-08-23T23:27:59+08:00` | `aacdc8c` (`aacdc8ce8ea7`) | 前期寵物領域私有專案提交（未對外上線，摘要保留不公開） |
| 71 | `2026-11-02T22:56:37+08:00` | `222ce34` (`222ce340287e`) | baseline: meow-test.zip 原始版本 |
| 72 | `2026-11-02T23:14:30+08:00` | `feda5bc` (`feda5bc226e6`) | feat: 修復篩選空榜與OCR驗證漏洞、新增每貓每天成本計算機與台灣商品seed |
| 73 | `2026-11-02T23:33:35+08:00` | `a0a4d77` (`a0a4d77827d7`) | feat: add major cat food/litter brands, visual packaging/test photos, real community reviews, and full interactive local engine |
| 74 | `2026-11-02T23:42:17+08:00` | `8e490f3` (`8e490f3dd721`) | style & feat: clean light palette with 3-theme switcher, vendor-free Phase 1 notebook/reputation system, and Phase 2 IoT patch interactive preview |
| 75 | `2026-11-02T23:53:33+08:00` | `11a66d0` (`11a66d074709`) | style: soft pastel pink & warm cream palette with 100% custom SVG icons and zero emojis |
| 76 | `2026-11-02T23:54:08+08:00` | `db7fea1` (`db7fea1cfeff`) | fix: align Review fields in ReviewsSection with zero TypeScript errors |
| 77 | `2026-11-03T22:02:55+08:00` | `5667bc4` (`5667bc4e8a6e`) | feat: connect live Supabase cloud database ([redacted-db-ref]) with hybrid baseline stats |
| 78 | `2026-11-03T22:46:41+08:00` | `f46cf37` (`f46cf374aad3`) | feat: Meow-Test platform with pastel pink UI, zero-emoji custom SVG icons, Phase 2 IoT preview & Supabase integration |
| 79 | `2026-11-03T23:59:21+08:00` | `5d73715` (`5d737158b7c3`) | feat: split into clean User Edition vs IoT Dev Edition & wire full live Supabase R/W |
| 80 | `2026-11-04T14:49:00+08:00` | `bcafef5` (`bcafef50a19e`) | feat: completely remove IoT page and references, replace home card with standard submit test link |
| 81 | `2026-11-04T15:01:45+08:00` | `6279c39` (`6279c39f73b6`) | feat(ui): elevate visual polish on UAT with Japanese/Nordic warm editorial aesthetics, bespoke SVG packaging, and hero illustration |
| 82 | `2026-11-04T15:29:13+08:00` | `3356e15` (`3356e15efdcc`) | feat(uat): 100% focus on cat litter with 30s smart recommender wizard and text reduction |
| 83 | `2026-11-05T22:56:37+08:00` | `0b11140` (`0b1114060ab6`) | feat(uat): add public source links and real community big data |
| 84 | `2026-11-05T23:02:04+08:00` | `f0e38a1` (`f0e38a17348a`) | feat(uat): remove purchase proof friction, update method and add deep source links |
| 85 | `2026-11-07T14:56:48+08:00` | `af1be20` (`af1be207d923`) | feat(uat): add multi-perspective real community reviews from Dcard, PTT, Threads |
| 86 | `2026-11-15T16:59:22+08:00` | `7064ce2` (`7064ce2b5603`) | feat(v2): compliant food DMB ranking, meow soundboard, digital EXP unlock, Threads/LINE share, dual affiliate |
| 87 | `2026-11-15T17:23:03+08:00` | `abc81ab` (`abc81ab04fb7`) | fix(leaderboard): preserve food products on Supabase sync and surface leaderboard above quiz |
| 88 | `2026-11-15T21:28:35+08:00` | `5d2a6c6` (`5d2a6c6c24bc`) | refactor(ui): declutter text and simplify cards across leaderboard, quiz, soundboard, and product pages |
| 89 | `2026-11-16T10:54:14+08:00` | `a3e0703` (`a3e0703d1b1d`) | style(ui): refine editorial Japanese aesthetic, fix CSS tokens/buttons, add soundwave visualizer and DMB macro bar |
| 90 | `2026-11-16T11:00:34+08:00` | `e7296d5` (`e7296d5cc2f3`) | feat(ui): add matching mealtime watercolor illustration for food leaderboard tab |
| 91 | `2026-11-16T11:39:01+08:00` | `a3d3c55` (`a3d3c553a5ea`) | feat(food): add Hill's Science Diet Indoor and fix responsive viewport overflow across breakpoints |
| 92 | `2026-11-16T11:54:27+08:00` | `5f0160d` (`5f0160ddbe42`) | feat(ui): replace abstract SVG test diagrams with clear Japanese watercolor lab illustrations |
| 93 | `2026-11-16T13:11:49+08:00` | `724716b` (`724716b1fb0d`) | feat: add real cat vocal MP3 recordings and Cat Puree Treats (肉泥) leaderboard |
| 94 | `2026-11-16T13:47:35+08:00` | `2cb6c27` (`2cb6c27b8943`) | feat(affiliate): wire Shopee affiliate ID 16358470030 via an_redir with per-product sub_id |
| 95 | `2026-11-16T13:57:48+08:00` | `23993db` (`23993dbb6d42`) | feat(trust): Plan A honest labeling, remove unverified claims, clarify editorial vs user-submitted reviews |
| 96 | `2026-11-16T14:11:43+08:00` | `50b8c00` (`50b8c001e1c5`) | feat(evidence): Plan B live PTT cat board crawler, snapshot archive, verifiable thread citations & official spec links |
| 97 | `2026-11-16T14:28:29+08:00` | `ab517ba` (`ab517ba343e8`) | feat(plan-b+meow): scale verified PTT (3906 pushes) + Yahoo (594 buyer ratings/199 reviews) & add real cat trill/maow MP3s |
| 98 | `2026-11-16T15:02:30+08:00` | `5fee9b8` (`5fee9b88e7e7`) | fix(meow): replace noisy trill/purr clips and remove kitten/ASMR tiles |
| 99 | `2026-11-16T15:19:50+08:00` | `8d3edbd` (`8d3edbd38c3e`) | fix(meow): replace guruguruwa trill and purr with cleaner CC0 cat recordings |
| 100 | `2026-11-16T16:08:29+08:00` | `3499bbc` (`3499bbc4c019`) | feat(affiliate): wire first 5 verified momo affiliate links (pid=[redacted]) |
| 101 | `2026-11-16T16:20:25+08:00` | `9e58e33` (`9e58e3326f1b`) | feat(affiliate): complete all 17 verified momo affiliate links (pid=[redacted]) |
| 102 | `2026-11-16T16:35:46+08:00` | `e8ee62d` (`e8ee62d1619d`) | fix(meow): update guruguruwa trill to Sadiquecat CC0 Pearl mmrrovvv sound |
| 103 | `2026-11-16T16:51:35+08:00` | `f11e419` (`f11e41917391`) | chore(meow): remove cat-trill-gurren tile to keep 12 verified sounds (3x4 grid) |
| 104 | `2026-11-16T17:33:02+08:00` | `d91666f` (`d91666f2f383`) | feat(auth): implement Google OAuth PKCE and Email OTP/Magic Link on /me |
| 105 | `2026-11-17T01:08:31+08:00` | `dd01357` (`dd01357e0f40`) | feat(meow): move hiss up front, drop growl, add cheetah/caracal/lynx in Lv.2 |
| 106 | `2026-11-17T09:46:51+08:00` | `c4cf040` (`c4cf040461bf`) | fix(meow): replace cheetah and lynx with close-up instant-impact highlights |
| 107 | `2026-11-17T10:34:13+08:00` | `d3e93b5` (`d3e93b514da0`) | feat(me): add inline username editing and fix upsert conflict on user_id |
| 108 | `2026-11-17T11:36:16+08:00` | `1827711` (`1827711b2dce`) | fix(meow): replace lynx with studio Figshare WAV and lead cheetah with boosted meow+chirp |
| 109 | `2026-11-17T12:11:28+08:00` | `b441c1b` (`b441c1bdeb5c`) | feat(ui+meow): add global product search, custom feline icons, and non-screech lynx audio |
| 110 | `2026-11-19T22:23:10+08:00` | `2a1c446` (`2a1c4464516b`) | feat(launch): bind meowtestlab.com, multi-series catalog, quiz share card, Q&A/review rules, SEO & affiliate sync |
| 111 | `2026-11-19T22:54:58+08:00` | `9a88f7a` (`9a88f7a68e21`) | feat(analytics): embed GA4 G-XCJ94CQ4LT in head for production meowtestlab.com |
| 112 | `2026-11-19T23:10:44+08:00` | `0ef661b` (`0ef661b40bc0`) | feat(brands): add brand directory, 16 brand detail pages, homepage brand grouping, and dynamic category counts |
| 113 | `2026-11-19T23:45:48+08:00` | `e5d8f15` (`e5d8f1556951`) | feat(catalog): expand all 16 major brands to multi-series (45 SKUs) with smart momo fallback & binder CLI |
| 114 | `2026-11-20T04:40:48+08:00` | `d586311` (`d5863111df08`) | feat(affiliate): auto-generate and bind all 22 momo shortlinks for 44/44 dual-platform coverage |
| 115 | `2026-11-20T04:52:09+08:00` | `2f50225` (`2f5022561c38`) | docs(skill): add meow-test-catalog-release automated catalog, momo CDP, deploy, and GSC runbook |
| 116 | `2026-11-20T05:02:56+08:00` | `7a79bee` (`7a79bee58dea`) | docs+ui: persist project GEMINI.md rules, refine catalog skill, and add site-wide AI transparency disclosure |
| 117 | `2026-11-20T05:06:34+08:00` | `74857bc` (`74857bc7502f`) | feat(calc): add two-step Brand -> Series selector for both Daily Cost and DMB Carbs calculators |
| 118 | `2026-11-20T05:08:55+08:00` | `351602f` (`351602f9eb28`) | feat(forms): unify two-step Brand -> Series selector across /contact, /submit, and /purchase |
| 119 | `2026-11-20T05:16:48+08:00` | `f81829c` (`f81829c18fc6`) | chore(data): weekly PTT/Yahoo + LLM insights sync (2026-11-19, 38 products) |
| 120 | `2026-11-20T05:20:15+08:00` | `dc48c13` (`dc48c13bb8f3`) | refactor(contact): streamline contact page into dynamic minimal fields per inquiry type |
| 121 | `2026-11-20T05:21:55+08:00` | `1288a37` (`1288a37a1210`) | chore(data): weekly PTT/Yahoo + LLM insights sync (2026-11-19, 38 products) |
| 122 | `2026-11-20T05:24:57+08:00` | `cce91c2` (`cce91c20a9f0`) | chore(data): weekly PTT/Yahoo + LLM insights sync (2026-11-19, 38 products) |
| 123 | `2026-11-20T08:57:54+08:00` | `1513506` (`1513506f5013`) | refactor(method+sync): streamline /method with public GitHub docs repo and add 3-layer incremental cache |
| 124 | `2026-11-20T09:13:45+08:00` | `b0d43b0` (`b0d43b027592`) | fix(insights): preserve all 44/44 product insights in llm-structured-insights.json |
| 125 | `2026-11-20T09:30:15+08:00` | `b63705f` (`b63705ffc19c`) | feat(ui,inbox): slim verbose copy across site and add admin contact inbox + email alert |
| 126 | `2026-11-20T10:03:32+08:00` | `c456679` (`c456679dd23c`) | fix(quiz): add prominent retake controls and true random roast quotes across 72 pool |
| 127 | `2026-11-20T10:42:16+08:00` | `71de2be` (`71de2be0f64c`) | feat(affiliate): remove locked kg from shopee keywords and add dual small/large momo links for all 18 foods |
| 128 | `2026-11-20T11:12:04+08:00` | `8758ea2` (`8758ea2617fa`) | feat(catalog,food): add Royal Canin IN+7 with dual momo links and separate kitten foods from default adult ranking |
| 129 | `2026-11-20T11:58:53+08:00` | `9fe4c61` (`9fe4c613720b`) | fix(evidence): route Yahoo specs and PTT threads strictly by product series and label brand-level discussions |
| 130 | `2026-11-20T12:02:50+08:00` | `c5aa501` (`c5aa50161f9f`) | fix(evidence): exclude hydrolyzed-protein prescription threads from non-prescription food pages |
| 131 | `2026-11-20T12:09:10+08:00` | `45f54bf` (`45f54bffad54`) | chore(catalog): remove prescription product (royal-lp34) and prescription banners |
| 132 | `2026-11-20T12:11:56+08:00` | `d8e583f` (`d8e583f69ac2`) | feat(reviews): add color-coded sentiment bars, badges, and quick sentiment filters |
| 133 | `2026-11-20T14:13:26+08:00` | `e721dd2` (`e721dd268609`) | feat(scoring): adopt nutrition-camp-neutral food scoring, per-10g treat pricing, and calibrated litter costs |
| 134 | `2026-11-20T14:42:25+08:00` | `64c970f` (`64c970fe56b4`) | feat(ui): complete 9 unique quiz-card artworks, single-row mobile NavBar, and above-the-fold Hero fun strip |
| 135 | `2026-11-20T14:48:12+08:00` | `c407af8` (`c407af855622`) | style(hero): tighten mobile fun-strip subtitles to prevent ellipsis truncation on 390px viewports |
| 136 | `2026-11-20T15:49:38+08:00` | `f94efec` (`f94efec9b1b2`) | feat(auth,ui): enforce strict member-only EXP/leveling with cloud points sync and apply Shopee orange / momo magenta brand CTA colors |
| 137 | `2026-11-20T16:12:04+08:00` | `c6e0de4` (`c6e0de439394`) | security(hardening): add Cloudflare security headers, /api/contact anti-bot proxy, safe RPC reviews, XSS URL sanitization, and P0/P1 DB lockdown migrations |
| 138 | `2026-11-20T16:16:11+08:00` | `3efdc4e` (`3efdc4e72392`) | chore(db): sync applied restrictive RLS lockdown migration file with live Supabase history |
| 139 | `2026-11-20T16:16:39+08:00` | `e2d0aa6` (`e2d0aa6f7eec`) | fix(csp): allow Cloudflare Web Analytics beacon script and RUM telemetry on meowtestlab.com |
| 140 | `2026-11-20T16:32:01+08:00` | `a87ff4c` (`a87ff4c174aa`) | fix(ux,reviews): keep scroll position on filter/sort tags with scroll={false} and align sentiment classifier & ordering between insights and reviews |
| 141 | `2026-11-20T16:40:28+08:00` | `7347099` (`73470998fba2`) | Align /me email OTP input and copy with 8-digit Supabase OTP |
| 142 | `2026-11-20T17:23:29+08:00` | `0a93f40` (`0a93f4022dd9`) | compliance: add privacy/terms, per-track audio attribution, correct treat gum/starch labels and DMB specs, unified disclaimer, remove unverifiable treat SKUs, drop fake OCR/photo UI |
| 143 | `2026-11-20T23:48:32+08:00` | `7e905a6` (`7e905a61170f`) | ui: widen layout via --page-max (1280px), 2-col rank list at >=1200px, legal pages capped at 860px, normalize brand group key |
| 144 | `2026-11-23T09:26:29+08:00` | `260eb29` (`260eb29c77b9`) | feat(quiz,ui): 54 unique persona dex cards + 10 new watercolor cats, fix .seg button active state, fix 2-col metric-strip text overlap, fix calc hydration & brand monograms & SEO titles |
| 145 | `2026-11-23T12:08:07+08:00` | `1519f78` (`1519f784d2ca`) | feat(seo,guides): add 4 dynamic /guides/ SEO guide pages, site/product/article/FAQ JSON-LD, full canonical URLs, sitemap & internal links |
| 146 | `2026-11-23T14:18:21+08:00` | `b792351` (`b7923512f835`) | feat(i18n,quiz): add ZH/EN bilingual UI toggle (?lang=en) across core pages and complete full 27/27 bespoke watercolor cat deck |
| 147 | `2026-11-23T14:33:17+08:00` | `fb837ee` (`fb837ee79e04`) | feat(i18n): localize all 16 brands, 42 products/series, detail pages, and /me login & member dashboard |
| 148 | `2026-11-23T23:31:29+08:00` | `f075e47` (`f075e47cc3f5`) | fix(quiz): switch 9 default night-theme cards to warm light themes; add official Threads/IG/FB CLIs |
| 149 | `2026-11-24T10:35:22+08:00` | `57bb1f4` (`57bb1f4890a9`) | feat(chart): add dynamic 4-quadrant scatter chart on home and /calc |
| 150 | `2026-11-24T10:46:03+08:00` | `1ca0af8` (`1ca0af8fd698`) | feat(chart): make 4-quadrant value map friendlier and add prominent above-the-fold buttons |
| 151 | `2026-11-24T10:47:40+08:00` | `2cbf681` (`2cbf681896fa`) | chore(chart): replace dingbat close glyph with standard multiplication sign |
| 152 | `2026-11-24T10:54:05+08:00` | `dc4fa8d` (`dc4fa8d1fdd6`) | polish(chart): move sweet-spot toggle into filter bar and simplify explanations |
| 153 | `2026-11-24T11:01:55+08:00` | `f7e66bb` (`f7e66bb0d6fb`) | fix(chart): stack quadrant header cleanly on mobile and align 3-tab switchers |
| 154 | `2026-11-24T11:09:36+08:00` | `fc26794` (`fc26794bf65d`) | feat(nav): route value map CTA directly to /calc?tab=map and add floating back-to-top button |
| 155 | `2026-11-24T11:18:07+08:00` | `c05481f` (`c05481f27733`) | fix(chart): make food quadrant diet-neutral and weight treat axis by 0-gum clean label |
| 156 | `2026-11-24T11:34:52+08:00` | `ac1f944` (`ac1f9444f14f`) | assets(social): add verified 5-slide first-wave DMB carbs launch carousel |
| 157 | `2026-11-24T11:41:23+08:00` | `9f821d7` (`9f821d7bc992`) | feat(calc): add grams-based food restock calculator and direct affiliate Google Calendar reminders |
| 158 | `2026-11-24T11:45:24+08:00` | `67a2bf6` (`67a2bf6927f1`) | polish(calc): estimate reference price proportionally when switching small/large bag size chips |
| 159 | `2026-11-24T12:00:05+08:00` | `9e6000b` (`9e6000b96dc5`) | feat(calc): add usage-based restock calculator for litter/food/treats and persist state across Back navigation |
| 160 | `2026-11-24T12:11:47+08:00` | `0a37b45` (`0a37b45a2705`) | feat(product): add inline 3-second restock calendar card with direct Shopee/momo affiliate links on all product pages |
| 161 | `2026-11-24T15:06:14+08:00` | `4f14432` (`4f14432d7ef7`) | data(insights): weekly incremental PTT/Yahoo & Gemini sync (2026-11-24, 38 products) |
| 162 | `2026-11-24T15:17:37+08:00` | `c00c6e4` (`c00c6e4d3c92`) | feat(go): add branded /go/* 302 shortlinks for calendar affiliate redirects and social UTM campaigns |
| 163 | `2026-11-24T15:49:31+08:00` | `7ac6d06` (`7ac6d0697072`) | fix(catalog): verify Royal Canin & Hill's kibble sizes/shapes against official specs; stage Wave 2 shortlinks & slides |
| 164 | `2026-11-24T16:02:06+08:00` | `1826ffd` (`1826ffd57fe6`) | feat(go): repoint launch dmb shortlinks to interactive homepage + support HEAD |
| 165 | `2026-11-24T16:46:29+08:00` | `7a458bd` (`7a458bda6a1f`) | fix(css): fix active+hover text contrast on quadrant brand & sweet chips |
| 166 | `2026-11-24T17:23:24+08:00` | `f2ecff5` (`f2ecff5536d7`) | perf(seo,a11y): add favicons & OG images, optimize hero JPGs (-84%), fix homepage SSR CLS & WCAG AA contrast |
| 167 | `2026-11-24T19:33:14+08:00` | `b89f6ed` (`b89f6eddd7d2`) | feat(api): add public read-only Agent API (/api/v1/*), llms.txt & OpenAPI 3.1 + integrity-audited Wave 2 slides |
| 168 | `2026-11-24T21:02:27+08:00` | `5fe2cef` (`5fe2cef381f0`) | feat(mcp): add stateless Remote MCP server (/api/mcp) & sync methodology repo exporter |
| 169 | `2026-11-24T21:14:53+08:00` | `6d53569` (`6d5356953c16`) | Escape hyphens in Shields.io date badge and add MCP badge to methodology README |
| 170 | `2026-11-24T21:35:55+08:00` | `d5ab100` (`d5ab100a2d8f`) | seo: 301 redirect www to apex, unify Google Site Name, boost brand/product SERP CTR |
| 171 | `2026-11-24T23:33:02+08:00` | `95669e5` (`95669e5d756a`) | feat(social): upgrade wave 2-4 slides to zero-emoji watercolor & add automated social queue publisher |
| 172 | `2026-11-25T12:41:54+08:00` | `2ec04c9` (`2ec04c91398b`) | feat(seo): add /vs/ major-brand comparison hub and 8 head-to-head PK pages |
| 173 | `2026-11-25T13:21:26+08:00` | `370f07d` (`370f07dc1f5c`) | feat(catalog): add 14 major wet cat foods, /guides/wet-cat-food, and 1-to-1 /vs/ hub |
| 174 | `2026-11-25T13:27:08+08:00` | `669fef3` (`669fef3b58d4`) | docs(agent): add wet food params & 4 wet /vs/ links to llms.txt, openapi.json, and methodology export |
| 175 | `2026-11-25T14:20:55+08:00` | `e7fe65f` (`e7fe65f5b0ba`) | fix(wet): align quadrant sweet spot (<=10% DMB), unify gum-free labels & fix NT$ formatting |
| 176 | `2026-11-25T14:31:02+08:00` | `37aba91` (`37aba911aa64`) | chore(affiliate): upgrade all 14 wet cat food momo links to verified s.momoshop.com.tw shortlinks (56/56) |
| 177 | `2026-11-25T15:59:21+08:00` | `eaad125` (`eaad1250b244`) | perf(scripts): default colab_extract_reviews to gemini-3.5-flash-lite (500 RPD free tier) |
| 178 | `2026-11-25T16:29:54+08:00` | `8d48272` (`8d48272f7465`) | feat(i18n,moa): add full EN support for /vs/ & /guides/ and 41-SKU Taiwan MOA registry cross-audit |
| 179 | `2026-11-25T16:48:27+08:00` | `ed394fc` (`ed394fce9d52`) | social: align Wave 2-4 with MOA audit & /vs/ shortlinks + add Wave 5 wet food draft (pending_approval) |
| 180 | `2026-11-25T16:57:38+08:00` | `5b9ee0a` (`5b9ee0a453b7`) | social: approve Wave 5 wet cat food carousel for 2026-12-05 20:30 |
| 181 | `2026-11-25T20:44:13+08:00` | `6e160a6` (`6e160a6ab815`) | social: record Wave 2 published IDs across IG, FB, Threads |
| 182 | `2026-11-27T11:24:01+08:00` | `f94259a` (`f94259a343a7`) | social: add Reels + invisible Story mention + FB/Threads video publishing & schedule Reel 1 (11/27 20:30) |
| 183 | `2026-11-27T12:37:09+08:00` | `db16331` (`db16331f457e`) | feat(affiliate): integrate Coupang Partners TW (49/56 stocked SKUs), /go/c/* redirects & disclosures |
| 184 | `2026-11-27T12:48:04+08:00` | `a4db227` (`a4db22798166`) | seo: upgrade Product JSON-LD to editorial review schema, add 301 for royal-lp34, and normalize trailing-slash/nofollow links |
| 185 | `2026-11-27T12:49:02+08:00` | `721e1b9` (`721e1b92b8bc`) | social: highlight Shopee/momo/Coupang 3-channel compare in queued Reel 1 & Waves 3-5 |
| 186 | `2026-11-27T14:25:17+08:00` | `ccb4d07` (`ccb4d07be997`) | feat(coupang): add official Coupang Partners TW Open API HMAC-SHA256 CLI & update runbook |
| 187 | `2026-11-27T14:30:08+08:00` | `285dc79` (`285dc797d113`) | feat(i18n,ui,contact): full EN localization incl. persona card & legal/contact, 5-tier score colors, contact history & email fix |
| 188 | `2026-11-27T15:23:41+08:00` | `562ab14` (`562ab14e6f17`) | feat(shopee,social): bind 12 official Shopee Mall flagships (35/56 SKUs, 5%-13%) & queue Apple-style Waves 6-8 |
| 189 | `2026-11-27T16:01:58+08:00` | `e49b62e` (`e49b62e56e76`) | feat: SKU-level Shopee official flagship in-shop search, Orijen official naming & My Cat Hub auto-prefill |
| 190 | `2026-11-27T16:16:35+08:00` | `0adac53` (`0adac53bba34`) | feat(ux): replace free-text fields with selects/1-tap chips & add live My Cat Hub personalization on /me and Home |
| 191 | `2026-11-27T16:22:13+08:00` | `e320b43` (`e320b4303d1c`) | style(product): unify Shopee/momo/Coupang button colors on product pages to soft pastel + dot style |
| 192 | `2026-11-27T16:31:07+08:00` | `7d43aef` (`7d43aeff089e`) | fix(ui): full-site alignment pass - single-row 4-cat mobile tabs, unified pastel buttons/chips, small-btn height parity, wet calc bugfix & QuizShareCard My Cat Hub prefill |
| 193 | `2026-11-27T16:55:26+08:00` | `e80409c` (`e80409c87240`) | feat(hub): add cat diet mode (dry/mixed/wet), meds/hydration/low-P multi-tags, inline cat tag editor & guest My Cat Hub CTA |
| 194 | `2026-11-27T19:45:53+08:00` | `f5f1b1c` (`f5f1b1c6aea4`) | feat(catalog): add Vet Institute renal maintenance low-P wet food (vetlab-wet-renal) with MOA A20220800027 & Coupang shortlink |
| 195 | `2026-11-27T20:00:09+08:00` | `03e1699` (`03e1699d648c`) | chore(affiliate): bind official momo encrypted shortlink for vetlab-wet-renal (s.momoshop.com.tw/s/ypdX35Ci) |
| 196 | `2026-11-27T20:09:06+08:00` | `b7f143b` (`b7f143b3445d`) | feat(social): debut Mao Zhanzhang (毛站長) in Reel #1 video/copy + add automated FB Page Video Story publishing |
| 197 | `2026-11-27T20:45:59+08:00` | `7e0d8c0` (`7e0d8c065471`) | fix(social): prevent black Reel covers by defaulting IG thumb_offset=500ms and supporting cover_url |
| 198 | `2026-11-28T01:52:44+08:00` | `5012fd8` (`5012fd8ca7c3`) | feat(social): queue Reel #2 (Mao Zhanzhang meow soundboard, 12/04 20:30) + add /go/meow-* shortlinks |
| 199 | `2026-11-28T02:04:36+08:00` | `da2d6e5` (`da2d6e5bbbcc`) | feat(social): update Wave 5 to 15 wet cans (incl. Vet Institute) + rebuild Waves 6-8 with Mao Zhanzhang real photos |
| 200 | `2026-11-28T09:09:09+08:00` | `65e4651` (`65e4651fbb8f`) | feat(social): enrich Wave 7 & vetlab-wet-renal pros with 100kcal/2.8% low-carb, 0.07% low-Na, fish oil & taurine highlights |
| 201 | `2026-11-29T10:57:39+08:00` | `2e89c51` (`2e89c512ed67`) | feat(social): upgrade Wave 6 cover to Mao Zhanzhang hands-up toe-beans poster |
| 202 | `2026-11-29T15:27:43+08:00` | `6eaab97` (`6eaab9743870`) | feat(social): add UAT previews for Reel #3 (Quiz Card) & Reel #4 (Restock Calendar) + sync Wave 3 published status |
| 203 | `2026-11-29T15:49:07+08:00` | `912adf9` (`912adf99bf95`) | feat(quiz,social): add avatar zoom/pan to QuizShareCard + UAT previews for Reel #3 v2, Reel #5 (/me), Reel #6 (VetLab ASMR) |
| 204 | `2026-11-29T15:53:44+08:00` | `99319f6` (`99319f6ad936`) | fix(social): add hind-legs supported safety note to Reel #3 v2 & Wave 6 Slide 1 |
| 205 | `2026-11-29T16:15:23+08:00` | `b628433` (`b628433fec35`) | feat(social): lock Mon/Wed/Fri 1:1 interleaved schedule + campaign shortlinks for Reels #3/#5/#6 |
| 206 | `2026-11-29T18:41:38+08:00` | `94b4065` (`94b4065c180b`) | feat(social): upgrade Reel #4 v2 with real moving begging video (013346135) for UAT review |
| 207 | `2026-11-29T18:51:35+08:00` | `938cd5d` (`938cd5d5ffba`) | feat(social): approve Reel #4 v2 (real begging video) for 2026-12-16 20:30 Mon/Wed/Fri queue |
| 208 | `2026-11-29T19:22:19+08:00` | `370f870` (`370f870d73f8`) | feat(play): add cat-vision interactive screen game (/play) with 4 toys, cat-proof hold-to-exit, and 1080x1350 Hunter Report Card |
| 209 | `2026-11-29T20:29:01+08:00` | `c4b36bc` (`c4b36bc1169c`) | feat(nav): integrate Brand VS into Brand Hub (/brands+/vs) and unify Fun Hub (/play+/meow+/quiz) in 5-tab NavBar |
| 210 | `2026-11-29T20:35:56+08:00` | `84d624c` (`84d624c92602`) | polish(ui): symmetrical 2x2 toy grid, mobile-stacked FunHubTabs & ASCII chip quotes |
| 211 | `2026-11-29T21:22:10+08:00` | `863198d` (`863198dfdbe8`) | fix(mobile): keep Hero 4 shortcut cards in compact 2x2 grid (2 rows) on phones |
| 212 | `2026-11-29T22:11:16+08:00` | `c6f48a6` (`c6f48a66ae64`) | feat(play,home): add double-tap Exit + real cat-attracting audio; move Quiz exclusively to /quiz |
| 213 | `2026-11-29T22:20:55+08:00` | `7cc25f0` (`7cc25f0a19aa`) | feat(audio): continuous loop for /meow & Call Cat + theme soundscapes (water/bell/cricket/mouse) |
| 214 | `2026-11-29T22:35:00+08:00` | `4570786` (`4570786336a3`) | feat(differentiation): sharp Hero anchor + /vs & /quiz tool handoff links to /calc & /play |
| 215 | `2026-11-29T23:00:38+08:00` | `d4d9015` (`d4d9015f56e5`) | feat(social): build Reel #7 (/play cat screen game demo) for 11/30 pending approval & shift waves 12/02..12/23 |
| 216 | `2026-11-29T23:20:50+08:00` | `39eee34` (`39eee340cf70`) | fix(social): split Reel #7 laser & beetle into separate solo screens; swap 11/30=Reel#2 & 12/04=Reel#7 |
| 217 | `2026-11-29T23:30:19+08:00` | `3293670` (`3293670d6c26`) | chore(social): approve Reel #7 v2 for 2026-12-04 20:30 queue |
| 218 | `2026-11-29T23:30:24+08:00` | `be14a07` (`be14a073337e`) | feat(social): publish Reel #7 v2 media & lock 11-slot Mon/Wed/Fri schedule (11/30 Reel#2, 12/04 Reel#7) |
| 219 | `2026-11-29T23:34:19+08:00` | `fed8b5d` (`fed8b5d503fb`) | Merge branch 'main' into uat |
| 220 | `2026-11-29T23:41:32+08:00` | `0c357c9` (`0c357c9bd123`) | feat(trivia,home): launch Cat Trivia Challenge (/trivia, 40 Qs + Daily Exam + PNG Cert) + fix My Hub real filter/re-rank + surface PTT top cons on homepage cards |
| 221 | `2026-11-29T23:44:42+08:00` | `b023c1a` (`b023c1ad6a34`) | fix(hub-filter): match actual 'bentonite' litter_type enum so low-dust filter truly eliminates all 6 clay litters |
| 222 | `2026-11-29T23:53:31+08:00` | `e6c808e` (`e6c808ef7ac0`) | Simplify /trivia to single-mode 40-question random 10-question rush |
| 223 | `2026-11-30T00:01:52+08:00` | `7471f6e` (`7471f6e70119`) | Balance all 40 trivia options, shuffle A-D, and replace circle emojis with Cat Paw Stamps |
| 224 | `2026-11-30T00:04:48+08:00` | `d846cf4` (`d846cf4cc1a8`) | Keep all 10 Cat Paw Stamps in one crisp single row on mobile |
| 225 | `2026-11-30T00:23:10+08:00` | `eed8d43` (`eed8d43068de`) | Set Reel 6 (12/14) to pending_approval pending trivia rework |
| 226 | `2026-11-30T00:26:59+08:00` | `bf88fa3` (`bf88fa37595a`) | Add Reel 6 v2 (eating ASMR + /trivia quiz), pending approval |
| 227 | `2026-11-30T00:32:16+08:00` | `ac80d46` (`ac80d46153cf`) | Add leave-game confirm dialog for /play and /trivia; replace summon combo card with Call Cat hint |
| 228 | `2026-11-30T00:39:15+08:00` | `a84f0cd` (`a84f0cd8b03b`) | Reel 6 v2: fill empty frames with wet-food/treat knowledge; approve for 12/14 |
| 229 | `2026-12-01T14:49:45+08:00` | `3d9c48a` (`3d9c48a4f884`) | chore(data): weekly PTT/Yahoo + LLM insights sync (2026-11-29, 53 products) & wet/curated cache guard |
| 230 | `2026-12-01T14:59:37+08:00` | `13ca2d7` (`13ca2d7c68c2`) | chore(sync): add deterministic fallback & compliance audit to SUMMARY_JSON |
| 231 | `2026-12-01T15:09:43+08:00` | `c447870` (`c447870f2991`) | chore(sync): add guarded --push + Windows weekly sync wrapper & record Reel #2 publish |
| 232 | `2026-12-01T15:28:11+08:00` | `c8c1e24` (`c8c1e243ab6d`) | feat(sync): dynamically discover active Gemini text models via /v1beta/models |
| 233 | `2026-12-01T15:48:45+08:00` | `db4fa63` (`db4fa63584a5`) | Revamp /play UX (S/M/L prey size + live stage preview) & declutter homepage + Fun Hub |
| 234 | `2026-12-01T16:00:16+08:00` | `8fa113b` (`8fa113beb607`) | fix(play,home): eliminate mobile fullscreen bottom leak and restore all 4 quick-fun pills |
| 235 | `2026-12-01T16:54:58+08:00` | `1e3c450` (`1e3c4508f556`) | ux(home): single-row mobile fun pills, slimmer search/filter bars, and collapsible 10s guide |
| 236 | `2026-12-01T17:05:24+08:00` | `aa522d2` (`aa522d281a94`) | fix(home): make hero illustration full-width on mobile and remove redundant tag overlay |
| 237 | `2026-12-01T17:35:47+08:00` | `5cf8719` (`5cf8719bcacf`) | fix(i18n,brands): fix EN-mode Chinese leaks, colorize series score badges, and clean dead CSS |
| 238 | `2026-12-02T14:42:34+08:00` | `92742c1` (`92742c1dc5bd`) | feat(radar): add daily cat-owner Q&A radar with free Gemini drafting and Windows task |
| 239 | `2026-12-02T16:25:09+08:00` | `f9fa868` (`f9fa868213ca`) | feat(radar): switch daily radar to Threads-only mode via SerpApi monthly free tier |
| 240 | `2026-12-02T17:02:47+08:00` | `1d9f9be` (`1d9f9be379dd`) | ux(radar): simplify to single concise Threads reply per card and add --redraft |
| 241 | `2026-12-02T17:10:46+08:00` | `55fc1d0` (`55fc1d0bb700`) | ux(radar): harden file:// clipboard copy and add 1-click copy-and-open |
| 242 | `2026-12-02T17:14:32+08:00` | `9ba2183` (`9ba21830c586`) | feat(radar): include matched meowtestlab URL in copyable Threads replies |
| 243 | `2026-12-02T17:42:27+08:00` | `27cc3f4` (`27cc3f47fc30`) | feat(privacy,radar): de-identify community evidence, upgrade radar brain, and publish demand FAQs |
| 244 | `2026-12-02T18:06:32+08:00` | `9cd2638` (`9cd263813464`) | feat(ux,radar): add litter clumping score, /vs multi-select compare, 3.8+ routing & de-AI replies |
| 245 | `2026-12-02T18:24:50+08:00` | `6a1505c` (`6a1505c01796`) | feat(evidence,vs): rolling review replacement, recency drift badge & unified /vs hub |
| 246 | `2026-12-02T20:14:44+08:00` | `bb2721e` (`bb2721e2507d`) | ux(brands,vs,guides): remove cross-jump clutter, tighten hero subtitles & simplify guides cheat sheet |
| 247 | `2026-12-02T20:25:10+08:00` | `c7b4d8a` (`c7b4d8a4f567`) | feat(vs): dynamic same-category 1-on-1 & 2-4 SKU PK engine, remove All PK tab |
| 248 | `2026-12-02T20:38:21+08:00` | `831c263` (`831c2636cc3a`) | docs(methodology): note de-identification and rolling-window retention policy |
| 249 | `2026-12-02T21:23:38+08:00` | `afaaed9` (`afaaed943b87`) | feat(catalog): add Tier 1 dry cat foods Trilogy and GO! Solutions with verified affiliate links & MOA/community evidence |
| 250 | `2026-12-02T21:42:48+08:00` | `ab3e8b3` (`ab3e8b3a5b08`) | fix(vs): fit 4 category tabs in one row, split 1v1 vs multi-compare modes, remove swap button & sync brand count |
| 251 | `2026-12-02T21:55:41+08:00` | `ad4e1a8` (`ad4e1a896c9c`) | fix(ui): fix active mode-button hover contrast and remove all emojis sitewide |
| 252 | `2026-12-03T09:23:46+08:00` | `dcac891` (`dcac8910e3ff`) | feat(vs): highlight matching brand deep-dive guides for active PK selection |
| 253 | `2026-12-03T09:33:03+08:00` | `b30bf5a` (`b30bf5acc9a5`) | fix(vs): prevent guide badge text wrapping and squished multi-line pill on mobile |
| 254 | `2026-12-03T11:35:25+08:00` | `c89100d` (`c89100d6f376`) | feat(radar): enforce non-lite smart models and send daily Resend email digest |
| 255 | `2026-12-03T11:49:01+08:00` | `c3baf42` (`c3baf42fe154`) | feat(guides,copy,radar): unify guide hub, de-spam tables, add 1-tap email copy helper & upgrade Threads radar |
| 256 | `2026-12-03T12:21:24+08:00` | `2fc3cee` (`2fc3cee0c2ee`) | fix(radar): prioritize post title and single-category match in topic/URL guard |
| 257 | `2026-12-03T12:33:03+08:00` | `be40916` (`be4091629d98`) | refactor(radar): trust AI semantic topic classification and remove regex override |
| 258 | `2026-12-03T13:01:36+08:00` | `d896f68` (`d896f681b718`) | feat(radar): decode Threads post slug and differentiate replies vs catalog competitors |
| 259 | `2026-12-03T13:27:06+08:00` | `c519d0c` (`c519d0cf8bf8`) | feat(evidence): add momo buyer review harvester and integrate across sync pipeline and UI |
| 260 | `2026-12-03T13:52:47+08:00` | `7e2d928` (`7e2d928501c0`) | feat: add hills-salmon, fix /method links & cross-nav, refresh momo LLM insights, and add chief-notes form |
| 261 | `2026-12-03T14:15:24+08:00` | `af715b5` (`af715b5a8d33`) | feat(auth): restrict /chief-notes workbench to [admin-email] |
| 262 | `2026-12-03T14:32:26+08:00` | `9100a84` (`9100a846d95e`) | feat(evidence): add Dcard Pet Board harvester and integrate into pipeline and UI |
| 263 | `2026-12-03T15:19:58+08:00` | `b55ff7a` (`b55ff7a47904`) | chore(affiliate): bind hills-salmon momo and Shopee official mall shortlinks |
| 264 | `2026-12-03T15:21:43+08:00` | `8877c55` (`8877c55a249e`) | docs(mission): add nonprofit surplus pledge and SDD Git timeline export |
| 265 | `2026-12-03T15:35:06+08:00` | `15edfc4` (`15edfc4a43ba`) | docs(sdd): add verified June 2026 early pet-tech ideation Git milestone |
| 266 | `2026-12-03T15:42:20+08:00` | `97aa503` (`97aa5036bc64`) | feat(docs): include momo and Dcard audit tables in methodology export |
| 267 | `2026-12-03T15:45:23+08:00` | `b46cbbf` (`b46cbbf2b694`) | docs(sdd): add privacy-safe contact and discussion guide to timeline |
| 268 | `2026-12-03T15:50:21+08:00` | `67b56d1` (`67b56d15f30a`) | docs(sdd): add 70 de-identified June-Aug 2026 early pet-tech Git commits to timeline |
| 269 | `2026-12-03T15:54:18+08:00` | `7643b97` (`7643b9713368`) | docs(sdd): unify timeline table and redact early commit summaries |
| 270 | `2026-12-03T16:15:46+08:00` | `3b5ed1f` (`3b5ed1f7a2b8`) | feat(radar): exclude competitor/self-replied Threads posts and expand to 7 daily queries |
| 271 | `2026-12-03T16:49:37+08:00` | `9b91c06` (`9b91c06cad02`) | feat(seo): add Taiwan MOA long-tail lookup pages, dynamic sitemap, and shareable filter presets |
| 272 | `2026-12-03T17:03:22+08:00` | `18988a5` (`18988a513344`) | copy(i18n): include Dcard alongside PTT across subtitles, SEO metadata, and method/terms copy |
| 273 | `2026-12-03T19:45:46+08:00` | `d0646f4` (`d0646f45ca5b`) | ux(home,products,footer): fix filter layout, contextualize MOA links on product pages, and add FB/IG/Threads links |
| 274 | `2026-12-03T21:25:22+08:00` | `189c63f` (`189c63fc6e3d`) | refactor(moa): remove hosted /moa directory and keep minimal official portal ID link |
| 275 | `2026-12-04T17:25:39+08:00` | `6bb5577` (`6bb55777af28`) | feat(uat): MOA id copy-and-open link; quiz share links carry deep link + UTM |
| 276 | `2026-12-04T17:34:48+08:00` | `bb41588` (`bb41588a6483`) | feat(uat): MOA copy product name; quiz URL state + shared view + hard kibble filter + distinct top2; nowrap clear btn |
| 277 | `2026-12-04T23:11:56+08:00` | `485e374` (`485e3744fbab`) | feat: MOA copy model code/keyword, single retake btn, strip missing glyphs, calc date quick chips |
| 278 | `2026-12-06T10:06:44+08:00` | `1a6c9e6` (`1a6c9e669ae5`) | feat(ux): complete full UX spec — Guest Trial, Homepage Slim, Related Cards, ShareService, Map/EN/Nav/RWD, Edge OG |
| 279 | `2026-12-06T10:09:35+08:00` | `a72629c` (`a72629cb91ce`) | fix(ssr): extract pickRelatedProducts to server-safe lib module |
| 280 | `2026-12-06T11:36:21+08:00` | `81534c3` (`81534c3df85b`) | feat(play): redesign Meow Lab Hunt Studio mechanics & visuals; add threads reply & /moa redirect |
| 281 | `2026-12-06T12:21:03+08:00` | `7dd9ea6` (`7dd9ea666f66`) | feat(play): upgrade realistic canvas art & spine physics; remove bonus treat |
| 282 | `2026-12-06T12:51:24+08:00` | `69e858c` (`69e858cfad83`) | media(social): rebuild reel7 /play video with live redesigned scenes |
| 283 | `2026-12-06T15:17:01+08:00` | `fa04ff9` (`fa04ff96edb4`) | fix(quiz,home): enforce Stage 1 carb filter, preload card art, use SVG close icons |
| 284 | `2026-12-06T18:34:25+08:00` | `9651c34` (`9651c34d36ce`) | style(footer): organize links into 4 balanced groups and keep social pills single-row |
| 285 | `2026-12-06T21:56:47+08:00` | `7f93457` (`7f934577213d`) | content(chief-notes): add 22 verified hands-on product reviews |
| 286 | `2026-12-06T22:02:18+08:00` | `daca90c` (`daca90ce3cbd`) | content(chief-notes): add Nutram, Pidan mixed, and Lady N tofu notes (27 total) |
| 287 | `2026-12-06T22:17:23+08:00` | `9fe42dd` (`9fe42dd08854`) | feat(catalog): add 5 cat litters with affiliate links and chief notes (total 32) |
| 288 | `2026-12-06T22:34:59+08:00` | `e81981c` (`e81981cd9ec0`) | data(evidence): crawl PTT and Yahoo evidence for 5 new cat litters |
| 289 | `2026-12-06T22:52:59+08:00` | `aa8c55a` (`aa8c55aba610`) | fix(ui): fix /me nav active & auto-close drawer, show matched-category search labels |
| 290 | `2026-12-06T23:40:00+08:00` | `a14c90d` (`a14c90dc1be8`) | fix(auth): prevent Supabase Web Lock deadlock and cache household across nav |
| 291 | `2026-12-07T00:09:37+08:00` | `5211aa7` (`5211aa7ee641`) | fix(qa): resolve all 13 QA v2.0 issues across quiz, products, vs, map, home, and footer |
| 292 | `2026-12-07T00:14:53+08:00` | `93923f0` (`93923f0e89e4`) | fix(data): align remaining orijen-six-fish DMB 21.1% references |
| 293 | `2026-12-07T11:07:25+08:00` | `0a49d8e` (`0a49d8eb5438`) | feat(reviews): add anonymized cat trait matching & similarity badges (Stage 1) |
| 294 | `2026-12-07T11:58:56+08:00` | `bdfc780` (`bdfc7807dd82`) | feat(radar): integrate Gemini Decision 1 pre-screening & QA gate and fix PR alert crash |
| 295 | `2026-12-07T12:47:58+08:00` | `4ba3dae` (`4ba3daee7e11`) | feat(me): add Stage 2 personalized Top 3 picks & Cat Twin matching |
| 296 | `2026-12-07T13:49:18+08:00` | `266c92d` (`266c92d16f07`) | fix(uat): strip twin district tags, align mobile ecom buttons, promote CatTwinHub |
| 297 | `2026-12-07T13:59:14+08:00` | `b3d642c` (`b3d642c461d2`) | refactor(me): compact stats header, unified feature tabs, bottom logout |
| 298 | `2026-12-07T14:18:58+08:00` | `70edb6a` (`70edb6af8743`) | feat(twins): add Q&A cat tags (Option A) and 1-shot anonymous ask box (Option B) |
| 299 | `2026-12-07T14:29:23+08:00` | `2cf486d` (`2cf486db264f`) | style(mobile): align sub-series buy row & declutter product hero actions |
| 300 | `2026-12-07T14:39:41+08:00` | `d6728fd` (`d6728fd17496`) | fix(ui): compact mobile product hero grid and full-width specs bar |
| 301 | `2026-12-07T14:56:10+08:00` | `5e2ae3d` (`5e2ae3d43fe0`) | feat(icons,qa): unify whiskered cat brand icons and fix QA v2.0 findings |
| 302 | `2026-12-07T15:06:32+08:00` | `7e2ebb8` (`7e2ebb815c78`) | fix(icons,reel5): use exact whiskered cat icon asset and upgrade reel5 to Cat Twins v2 |
| 303 | `2026-12-07T15:26:11+08:00` | `8e408e5` (`8e408e5beb5d`) | fix(twins): match cats only without exposing owner names and fix ask label |
| 304 | `2026-12-07T15:41:18+08:00` | `55cdc2d` (`55cdc2dc53de`) | style(home): move Fun Hub strip to top and persist/redesign My Hub filter banner |
| 305 | `2026-12-07T15:56:22+08:00` | `4302cf6` (`4302cf6b6c7f`) | style(trivia): refine lobby layout, 2x2 topic grid, and replace SSS label |
| 306 | `2026-12-07T19:17:03+08:00` | `1a90166` (`1a901665c44e`) | feat(ui,copy,reel5): rename to 隱藏貓友 and add brand icons to Shopee/momo/Coupang/LINE/Threads buttons |
| 307 | `2026-12-07T19:39:33+08:00` | `97a2822` (`97a2822108c5`) | perf+feat(uat): slim JS bundle (-80% max chunk), follow cat pals + AI-moderated avatars, link icons, 66 OG PNGs |
| 308 | `2026-12-07T19:49:55+08:00` | `02ef167` (`02ef1674ffa9`) | fix(uat): switch avatar AI moderation to gemini-3.5-flash-lite and stack mobile cat card rows |
| 309 | `2026-12-07T19:55:11+08:00` | `c91b6b1` (`c91b6b1105b8`) | feat(uat): auto-discover Decisions API (gemini-decision-1) & isolated backup pools for avatar moderation |
| 310 | `2026-12-07T20:04:54+08:00` | `4a30455` (`4a304558dff8`) | feat(uat): pan/zoom avatar crop modal, cat-only pal names, and confirm/leave guards |
| 311 | `2026-12-07T20:14:12+08:00` | `714a42a` (`714a42a47781`) | feat(uat): enforce 5/day AI moderation quota, show quota badge, and animate upload progress |
| 312 | `2026-12-07T20:16:59+08:00` | `69f71dc` (`69f71dced3ca`) | feat(uat): hydrate chief & multi-cat avatar photos cleanly in Hidden Cat Pals |
| 313 | `2026-12-07T21:18:09+08:00` | `6cbd9e5` (`6cbd9e55f031`) | fix: exclude chief self-match in Cat Pals and move sign-out button to /me header |
| 314 | `2026-12-07T21:28:51+08:00` | `9ef1fe1` (`9ef1fe167e7f`) | fix: use real chief cat name and allow editing cat names in /me |
| 315 | `2026-12-08T09:14:37+08:00` | `81f1064` (`81f1064bb912`) | feat(brands,radar): add origin filters with shareable URLs and third-party comparison closing line |
| 316 | `2026-12-08T11:56:29+08:00` | `cf45415` (`cf454153a9c2`) | fix(radar): move third-party comparison intro to opening line of Threads replies |
| 317 | `2026-12-10T12:54:14+08:00` | `1ebfcaf` (`1ebfcaf1f5ea`) | feat(mcp): add Muse domain challenge and connector optimizations |
| 318 | `2026-12-10T13:01:49+08:00` | `899e21d` (`899e21d76da2`) | feat(mcp): add Muse domain challenge and connector optimizations |
| 319 | `2026-12-10T13:22:28+08:00` | `b65efc5` (`b65efc5a5998`) | feat(mcp): Muse annotations and optimizations |
| 320 | `2026-12-10T14:56:23+08:00` | `7865122` (`78651229ce39`) | feat(mcp): add src=mcp attribution, v1 rate limit, and AI assistant card |
| 321 | `2026-12-10T16:36:50+08:00` | `e71dc16` (`e71dc168755b`) | fix(calc): lock map tab & nowrap chips; feat(mcp): add /mcp guide and footer links |
| 322 | `2026-12-10T17:30:28+08:00` | `9f7ee32` (`9f7ee32cb665`) | polish: mcp en i18n, green copy state, footer openapi link |
| 323 | `2026-12-11T20:57:25+08:00` | `fcfb7b8` (`fcfb7b8b7408`) | docs(social): Muse handoff package; restore social-queue after duplicate-publish incident; record reel3 make-up publish |
| 324 | `2026-12-11T21:03:07+08:00` | `6347550` (`6347550302d4`) | docs(social): mark daily Threads radar as disabled in Muse handoff |
| 325 | `2026-12-12T01:50:20+08:00` | `5664545` (`566454527b69`) | chore(sync): stop weekly sync from auto-pushing; document data sources for Muse handoff |
| 326 | `2026-12-13T23:01:59+08:00` | `7968a9e` (`7968a9ed8044`) | chore(sync): restore --push for weekly sync and update Muse handoff |
| 327 | `2026-12-13T23:02:13+08:00` | `b908d2c` (`b908d2c6f2df`) | Merge branch 'main' into feat/spec-v14 |
| 328 | `2026-12-13T23:13:52+08:00` | `ee4b95e` (`ee4b95e67951`) | feat(spec-v14): implement P0 recommender, adopt-check, stateless APIs, and 7-tool MCP |

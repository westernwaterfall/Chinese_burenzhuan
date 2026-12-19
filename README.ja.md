<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · オープンデータベース" width="100%">
</p>

<h1 align="center">中国歴代卜人伝 · オープンデータベース</h1>

<p align="center"><strong>古代から民国まで、五千年にわたる天文・卜筮・人相術の人物総録。</strong><br>
袁樹珊『中国歴代卜人伝』を、検索でき、絞り込め、ダウンロードでき、校訂し続けられるオープンデータへ。</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <strong>日本語</strong> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <a href="README.ms.md">Bahasa Melayu</a> · <a href="README.th.md">ไทย</a>
</p>

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/"><img alt="Live Demo" src="https://img.shields.io/badge/Demo-Live-2F5D50?style=flat-square&logo=githubpages&logoColor=white"></a>
  <img alt="Data: CC BY 4.0" src="https://img.shields.io/badge/Data-CC%20BY%204.0-C4442C?style=flat-square">
  <img alt="Code: MIT" src="https://img.shields.io/badge/Code-MIT-181715?style=flat-square">
  <img alt="Records: 3,443" src="https://img.shields.io/badge/Records-3%2C443-2F5D50?style=flat-square">
  <img alt="Works: 1,368" src="https://img.shields.io/badge/Works-1%2C368-96672B?style=flat-square">
  <img alt="Places: 930" src="https://img.shields.io/badge/Places-930-C4442C?style=flat-square">
  <img alt="Languages: 8" src="https://img.shields.io/badge/README-8%20Languages-2F5D50?style=flat-square">
  <img alt="Offline Ready" src="https://img.shields.io/badge/Web-Offline%20Ready-2F5D50?style=flat-square">
</p>

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>オンライン検索</strong></a> ·
  <a href="data/"><strong>データダウンロード</strong></a> ·
  <a href="data/数据字典.md"><strong>データ辞書</strong></a>（中国語） ·
  <a href="CONTRIBUTING.md"><strong>コントリビューション</strong></a>（中国語） ·
  <a href="#お問い合わせ">お問い合わせ</a>
</p>

> 袁樹珊氏が編纂した『中国歴代卜人伝』は、中国歴代の術数人物を立伝する総録である。本プロジェクトは、**術数西川斎（术数西川斋）校訂の簡体字横組整理本（2026-12-18、PDF 1,487 頁）**を底本とし、一冊の本を「読める」状態から「検索でき、集計でき、検証でき、成長し続ける」オープンデータへと押し上げるものである。

これはスキャンして終わりの電子書籍ではない。ブラウザ上で人名・県名・時代・原文の術数タグ・引用書名から検索でき、SQLite / CSV / JSON をダウンロードして研究・可視化・二次開発に使える、実用的なオープンデータである。人物・地域・典籍の各記録は、整理本の該当物理ページへジャンプできる。

---

## なぜこのプロジェクトを作るのか

**この本自体に、まだ長い道のりがある。** 袁樹珊氏は多年をかけて『中国歴代卜人伝』を編んだが、依拠した地方志と文献は民国中期までにとどまり、地域的網羅性も十分ではない。地方志に眠る人物はまだ多く、民国中後期から現在までの約百年は空白のままである。この本は地図の初稿であり、終点ではない。

**この業を、真剣に扱う価値がある。** 伝統社会において術数は、天文観測・卜筮・日取り・人相見など、知識と生活の一部であった。流言や誤解と論争するより、実在の人物・出身地・師承・著作・文献出典を並べて見せるほうが強い。誰でも調べられ、検証できること自体が、最も説得力のある説明になる。

**開くことでのみ、長く育てられる。** 一人では校訂しきれず、一代でも終わらない。データ構造・項目規約・ビルドスクリプトをすべて公開することで、後の人が地方志・正史・術数文献から人物を追加できる。ゼロから始める必要はない。

## できること

- **繁簡・異体字を横断検索**：検索欄は繁体字・簡体字・異体字・任意文字に対応し、空白区切りは AND 検索。人名・字（あざな）・県名・現代地名・時代・原文術数タグ・引用書名を検索できる。姓名の完全一致を優先表示。字を持つ 1,614 件には「字」「姓＋字」の検索別名を自動生成（例：「張星元」で本名「張世宝」へ到達）。
- **地域から閲覧**：26 省・930 地域を省→県の順に閲覧。県名には古今の地名別名（例：江寧県→南京、南京市、江寧区）を付し、県の沿革小序と人物一覧を収録。巻首・列女・方外・補遺や小見出しのみの県名欠落項目も原文に基づき個別に省県へ帰属させた。3,434 人が具体的な省・県あり、4 人は原文が省名のみ（「県未詳」と表示）、5 人は手がかりなし（「籍貫待考」と表示）。章名を地域として扱わず、県名も捏造しない。
- **原文タグと典籍から探す**：巻末表「擅长术数」欄の原語 40 件（言い換え・分類し直しなし）と、典籍名 1,368 件。典籍ページでは関連人物と引用回数を表示し、原書目と本文補目の別を示す。
- **人物詳細を追跡可能に**：出典種別は「正文」「正文提及」「巻末表」の 3 種。中央に開く詳細パネルで原文・字・官職・巻末表の原文タグ・出典を表示し、整理本 PDF の該当ページへワンクリックで移動。機械抽出タグや Markdown の出典行、推測した書名は表示しない。
- **その場で訂正フィードバック**：人物・典籍・地域の詳細に「糾正 / 存疑」（訂正・疑問）ボタンを設置。記録 ID・原文抜粋・ページ・URL を自動入力し、問題種別と説明を選んで構造化テキストをワンクリックでコピー。WeChat 公式アカウント「术数西川斋」や GitHub Issue に貼り付けて送れる。ログインもサーバーも不要。
- **オフラインですぐ使える**：`index.html` に全データを内包。フォルダ構成を保ち、ダブルクリックするだけで開ける。サーバーもネット接続も不要。
- **データと画面を分離**：ブラウザの外に SQLite（11 テーブル）・CSV・JSON を用意。統計・地図可視化・知識グラフなどの派生プロジェクトに使える。
- **多言語ドキュメント**：README は簡体字中国語・英語・日本語・韓国語・フランス語・スペイン語・マレー語・タイ語の 8 言語。

## 画面プレビュー

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="検索サイトのトップページ" width="100%">
  </a>
</p>

<p align="center"><sub>トップページ：固定検索バー・Archive Index 統計台帳・原文術数タグ索引・地域分布</sub></p>

画面は **モダン・エディトリアル・アーカイブ（Editorial Archive）** のデザイン言語を採用。温かい紙色の背景、墨色の背表紙ナビ、朱砂赤と松緑のアクセント。角丸カード・影・グラデーションを排し、細線・番号・台帳風の行で情報を整理する。詳細は [`DESIGN.md`](DESIGN.md)（中国語）を参照。

## データ規模

**現在のビルド：2026-12-19**（数字はすべてデータベースとウェブサイトから同一生成）

| 指標 | 数値 | 説明 |
|---|---:|---|
| 人物記録総数 | 3,443 | 正文独立項目 2,636 ＋ 文内言及 24 ＋ 巻末表 783 |
| 氏名重複除去後 | 3,416 | 正文と巻末表を氏名で統合 |
| 正文人名索引 | 2,660 | 2,636 件の独立項目 ＋ 24 件の文内言及 |
| 巻末表人物 | 783 | 『中国歴代卜人表』からの転載、重複除去後 780 名 |
| 篇章・段落 | 2,619 | 正文と巻末表の解析段落 |
| 出典行 | 2,125 | 2,114 行を本文に関連付け、孤立 11 行は保持 |
| 典籍名 | 1,368 | 原書目 917 種 ＋ 本文補目 451 種。引用記録あり 1,084 種 |
| 地域 | 930 か所 | 26 省。3,434 人が省県あり、4 人は省のみ（県未詳）、5 人は籍貫待考 |
| 原文術数タグ | 40 語 | 巻末表「擅长术数」欄の原語。人物×タグは 865 件 |
| 整理本 PDF | 1,487 頁 | 物理ページ ＝ 書頁 ＋ 48 |

完全な統計と SHA-256 検証値は [`data/stats.json`](data/stats.json) を参照。

## クイックスタート

### 1. ローカルで開く（オフライン）

公開リポジトリには全データが内包されている。フォルダ構成を保ったまま、ルート直下の `index.html` をダブルクリックすればよい。サーバーもネット接続も不要。ローカルに `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf` があれば PDF リンクはローカル相対パスを使い、なければ整理本のオンライン版へ遷移する。

> 容量と著作権への配慮から、公開リポジトリには**整理本 PDF と `source/全书.md` の全文原稿は含まれない**。`book/` と `source/全书.md` は `.gitignore` に登録済み。

### 2. GitHub Pages へ公開

リポジトリ全体が静的サイトである。`index.html` がルートにあり、バックエンド不要。

1. このリポジトリを Fork；
2. **Settings → Pages → Build and deployment**；
3. Source を **Deploy from a branch**、Branch を `main` / `(root)` にして保存；
4. Pages のビルド完了を待つ。

> PDF のオンライン URL を変える場合は、`source/page_template.html` の `PDF_URL` を書き換えて `build_web.py` を再実行する。

### 3. SQLite で検索

主データベースは [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite)（11 テーブル）。江蘇省江寧県の人物を引く例：

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

項目の意味・列挙値・集計規約は [`data/数据字典.md`](data/数据字典.md)（中国語）を参照。

## リポジトリ構成

```text
中国历代卜人传_开源数据库/
├── index.html                   # オフライン単一ページ検索サイト（約 4.3 MiB）
├── README.md                    # 簡体字中国語（既定）
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # デザイン言語とコンポーネント規約
├── CONTRIBUTING.md              # コントリビューションガイド
├── CITATION.cff                 # 引用メタデータ
├── LICENSE
├── docs/
│   ├── cover.png                # README ヒーロー画像
│   ├── screenshot.png           # 検索サイトのスクリーンショット
│   ├── wechat-qr.jpg            # 西川斎の WeChat 二次元コード
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # 訂正・疑問フィードバック用 Issue テンプレート
├── data/
│   ├── 卜人传数据库.sqlite      # 主データベース（11 テーブル）
│   ├── web_data.json            # ウェブ埋め込みデータ
│   ├── stats.json               # 統計と SHA-256 検証値
│   ├── 数据字典.md              # データ辞書（中国語）
│   ├── 人物.csv                 # 人物 3,443 件
│   ├── 文内提及.csv             # 文内言及 24 件
│   ├── 篇章.csv
│   ├── 地域.csv                 # 地域 930 件
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # 原稿解析＋PDF ページ検証 → SQLite / CSV / JSON
    ├── locality_overrides.py    # 省県見出しのない項目の地域帰属表
    ├── page_template.html       # 検索サイトのテンプレート（__WEB_DATA__ プレースホルダ）
    └── build_web.py             # データを注入して index.html を生成
```

> 公開リポジトリに含まれないもの：`book/` の整理本 PDF と `source/全书.md` 標引原稿（`.gitignore` 済み）。ゼロから完全再構築する場合のみ必要で、画面の閲覧・データ検索・Pages 公開には不要。

## データモデル

データベースは `source/全书.md` の標引原稿から解析され、11 テーブルを持つ：

| テーブル | 役割 |
|---|---|
| `persons` | 人物 3,443 件。`uid` の接頭辞 `B`（正文）・`M`（文内言及）・`T`（巻末表）で出典を区別。`courtesy`（原文の字）と `search_aliases`（検索用別名）を含む |
| `person_specialties` | 人物×巻末表原文タグ、865 行。原語を保持（相人・星命・奇遁など） |
| `provinces` / `locations` | 26 省／930 地域。繁体名・古今別名・沿革小序・ページを含む |
| `passages` | 2,619 段落。巻次・見出し・本文・開始ページを保持 |
| `works` | 典籍 1,368 件。分類・原書目順・別名・引用回数を含む |
| `citations` / `citation_works` / `table_works` | 出典行と、本文／巻末表から典籍への関連付け |
| `inline_mentions` | 文内言及 24 件の文脈と所在ページ |
| `metadata` | 書名・版本・PDF 頁数・ページ偏移・原稿と PDF の SHA-256 |

```mermaid
flowchart LR
  A["source/全书.md<br>標引原稿"] --> B["build_database.py"]
  B --> C[("SQLite · 11 テーブル")]
  B --> D["CSV / JSON 出力"]
  B --> E["stats.json<br>統計・検証値"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>オフライン単一ページ"]
```

## 再構築と二次開発

環境：Python 3.10+、`pymupdf`（Fitz）、`opencc-python-reimplemented`。

```powershell
# リポジトリのルートで実行。Windows PowerShell では UTF-8 出力を推奨
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py` は `source/全书.md` と `book/` の整理本 PDF（いずれもローカルに用意）を読み、`data/` 以下の SQLite / CSV / JSON と `stats.json` を再生成する。
- `build_web.py` は `data/web_data.json` を `source/page_template.html` に注入し、`index.html` を生成する。
- 画面だけ変更する場合は `source/page_template.html` を編集して `build_web.py` のみ再実行。解析ロジックを変えた場合は両方再実行し、`data/stats.json` を照合する。
- 現在の検証値：原稿 SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e`；PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`。

## ロードマップ

このプロジェクトは「一冊の本のデータ化」で止まらず、長期的な公共アーカイブとして更新を続ける：

- [x] 整理本の構造化とオフライン検索サイトの公開
- [x] 184 件の地域帰属と重複県目の統合（検証可能な人物はすべて省／県へ）
- [x] サイト内ワンクリック訂正フォーム、GitHub Issue テンプレート、WeChat 公式アカウントのフィードバック経路
- [x] README 多言語化（8 言語）
- [ ] 地方志・正史・術数文献から未収録人物を追加
- [ ] 民国中後期から現在までの約百年の空白を埋める
- [ ] 歴史地名の沿革と古今地名対照の全面的な校訂
- [ ] 同書異名・叢書レベルの統合ルールの人手レビュー
- [ ] バージョン付き静的 JSON API と定期データリリース
- [ ] 追跡可能なコミュニティ改訂履歴と定期マージ公示
- [ ] 英語検索画面と UI の国際化

## コントリビューション

Issue や Pull Request を歓迎する。特に次の 4 分野：

1. **人物の追加**：本整理本に未収録の地方志・正史・術数文献の人物。出典・版本・ページを明記；
2. **異文と誤字**：原文・底本根拠・修正案を提示。伝聞のみで直さない；
3. **ページと出典**：整理本の物理ページと引用書の対応を検証；
4. **統合と地名**：同書異名、古今地名の別名、県沿革の補足・修正。

作業前に [`CONTRIBUTING.md`](CONTRIBUTING.md)（中国語）を読むこと。生成物の `index.html` や `data/` 配下のファイルを直接編集せず、原稿・テンプレート・ビルドスクリプトを直して再生成する。

### サイト内の訂正フィードバック（一般読者向け）

GitHub アカウント不要：人物・典籍・地域の詳細を開く →「糾错 / 存疑」（訂正・疑問）をクリック → 問題種別と説明を入力 →「一键复制反馈内容」（フィードバックをコピー）→ [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com) へのメール本文に貼り付け、または WeChat 公式アカウント「术数西川斋」に貼り付け、GitHub Issue を作成。**校訂フィードバックはメールでの送付を推奨します。** フォームは次のような構造化テキストを生成する：

```text
【《中国历代卜人传》勘误 / 存疑反馈】
类型：漏收人物
条目：张世宝（張世寶）
表字：星元
位置：B2635 · 正文 · 明 · 卷三十九 方外
页码：PDF 第 1417 页 / 书页 1369
原书出处：——《同治苏州府志》
原文摘录：张世宝，字星元，苏州人，随其父流寓苕上。……
问题说明：（请补充：哪里错 / 为何存疑 / 依据）
建议修改：（可选）
页面：https://westernwaterfall.github.io/burenzhuan/
```

サイトは完全な静的ページで、フォームデータを収集・保存しない。コピーはブラウザ内で完結する。オープンソースの協力者は GitHub の「勘误与建议」Issue テンプレートを利用できる。

## キーワード

**日本語**：中国歴代卜人伝、袁樹珊、術数、卜筮、堪輿、風水、人相術、命理、四柱推命、紫微斗数、奇門遁甲、六壬、太乙、択日、占候、星命、地方志、古籍デジタル化、人物データベース、歴史地理、デジタル・ヒューマニティーズ、民国、オープンデータ、静的サイト、SQLite。

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

## お問い合わせ / 校訂フィードバックと支援

本プロジェクトは **術数西川斎（术数西川斋）** が整理・維持している。データ、校訂、転載・連携のご相談を歓迎する。とくに各省・県の地方志データの追補を歓迎する。

### 校訂フィードバック（メール推奨）

校訂・誤り・追補のご連絡は、**できるだけメールで [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com) まで**お送りください。記録 UID または氏名、ページ、原文の根拠、修正案を添えてください。サイト内の「糾错 / 存疑」ボタンで構造化テキストを生成し、そのままメール本文に貼り付けられます。

その他の連絡先：

- **WeChat 公式アカウント**：`术数西川斋`（フォロー後にメッセージを送れます）
- **GitHub Issues**：[Issue を投稿](https://github.com/westernwaterfall/burenzhuan/issues)（公開議論と変更履歴に適しています）
- **WeChat**：`westernwaterfall`（追加時は「卜人传データについて」など用件を一言添えてください）

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="術数西川斎 WeChat 二次元コード" width="180">
</p>

**地方志データを募集**：各省・県の地方志に載る人物の手がかりや出典をとくに歓迎します。信頼できる手がかりを提供し、内容が確認・収録された方には、**必ず「感謝リスト」に氏名を追加**します（匿名希望の場合はその旨をお書きください）。

### プロジェクトを支援（Afdian / 愛発電）

本プロジェクトがお役に立ったら、「愛発電（Afdian）」からのご支援を歓迎します。支援はサーバー維持費と日々の運営に充てられます。あらゆるご支援に感謝します。

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="愛発電：西川斎" width="220">
</p>

## 謝辞とライセンス

### 感謝リスト

> 随時更新。信頼できる手がかりを提供し、確認・収録された方は本リストに記載します。

| 謝辞対象 | 貢献 |
|---|---|
| 凨镝 | 鮮明な版本の図書を提供し、逐頁の判読と検証を可能にした |

- **底本**：袁樹珊『中国歴代卜人伝』。
- **整理本**：術数西川斎校訂の簡体字横組整理本（2026-12-18）。
- **データと文書**（`data/`、`docs/`、`README.md` など）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；
- **ビルドスクリプトとウェブテンプレート**（`source/`）：[MIT License](LICENSE)；
- **原書本文と整理本 PDF**：公開リポジトリには含まれない。原書・底本に関する権利状態は利用者自身で確認し、適用法令を守ること。転載・再配布・派生データセットの作成時は、出典・校訂者署名（术数西川斋校对）・バージョン日付・鮮明版提供者への謝辞を保持すること。

推奨引用形式（詳細は [`CITATION.cff`](CITATION.cff)）：

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>観象・卜筮・相人 —— 資料を公共知へ戻す。</sub></p>
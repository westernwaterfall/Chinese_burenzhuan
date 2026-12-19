<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · Open Database" width="100%">
</p>

<h1 align="center">Biographies of Chinese Diviners Through the Ages</h1>

<p align="center"><strong>中国历代卜人传 · Open Database</strong><br>
Five thousand years of Chinese astronomers, diviners, and physiognomists — from antiquity to the Republic — turned into a searchable, verifiable, downloadable, and continuously revisable open dataset.</p>

<p align="center">
  <a href="README.md">简体中文</a> · <strong>English</strong> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <a href="README.ms.md">Bahasa Melayu</a> · <a href="README.th.md">ไทย</a>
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
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>Live Search</strong></a> ·
  <a href="data/"><strong>Download Data</strong></a> ·
  <a href="data/数据字典.md"><strong>Data Dictionary</strong></a> (Chinese) ·
  <a href="CONTRIBUTING.md"><strong>Contribute</strong></a> (Chinese) ·
  <a href="#contact">Contact</a>
</p>

> *Zhongguo Lidai Buren Zhuan* (《中国历代卜人传》), compiled by Yuan Shushan (袁树珊), is a comprehensive biographical record of diviners, astrologers, and physiognomists in Chinese history. This project is based on the **simplified-Chinese, horizontal-typeset edition proofread by Shushu Xichuanzhai (术数西川斋, 2026-12-18, 1,487 PDF pages)** and turns the book from something merely *readable* into a *searchable, quantifiable, verifiable, and extensible* open data layer.

This is not an e-book that ends with a scan. It is a working open dataset: search by name, county, dynasty, original specialty tag, or cited work in the browser, or download SQLite / CSV / JSON for research, visualization, and further development. Every person, locality, and cited work links back to its physical page in the proofread edition.

---

## Why This Project Exists

**The book itself still has a long way to go.** Yuan Shushan spent years compiling *Zhongguo Lidai Buren Zhuan*, yet the local gazetteers and sources he drew on stop in the mid-Republican period, and geographic coverage is far from complete. Many figures recorded in local gazetteers have never surfaced, and nearly a century of later history remains blank. This book is a first draft of a map, not its endpoint.

**This craft deserves to be taken seriously.** In traditional Chinese society, divination and related arts were part of knowledge and daily life — astronomy, milfoil and shell divination, date selection, physiognomy. Instead of arguing against rumor and misunderstanding, this project lays out real people, native places, teachers, writings, and bibliographic sources for anyone to check. Being verifiable is itself the strongest statement.

**Openness is how it grows.** No single person can proofread it all, nor can one generation finish it. By publishing the schema, conventions, and build scripts, later contributors can add figures from local gazetteers, dynastic histories, and divination texts on the same foundation instead of starting from zero.

## What You Can Do

- **Search across Traditional and Simplified Chinese**: one box accepts Traditional, Simplified, variant characters, and arbitrary strings, with space-separated AND terms. Search names, courtesy names, counties, modern place names, dynasties, original specialty tags, and cited works. Exact name matches rank first; 1,614 person records with courtesy names also get aliases (`courtesy name` and `surname + courtesy name`) — searching “张星元” finds 张世宝.
- **Browse by place**: 26 provinces and 930 localities, from province to county. County pages list historical and modern aliases (e.g. 江宁县 → 南京, 南京市, 江宁区) and preserve the original geographical preface and person list. Persons from the front matter, women's biographies, monks and recluses, addenda, and sections without county headings have been individually reassigned to provinces/counties: 3,434 have a specific province and county; 4 are only identified by province (“county unknown”); 5 have no locality clue (“hometown unknown”). No chapter title is used as a locality, and no county is invented.
- **Browse original tags and works**: 40 original specialty terms from the final *Buren Biao* table (kept verbatim, not normalized), and 1,368 cited work titles. Work pages list associated people and citation counts, marking whether a title comes from the original bibliography or was added from the main text.
- **Trace every detail**: three source types — main biography, inline mention, and final table. A centered detail panel shows the original text, courtesy name, official title, original table tags, and citations, with one-click jumps to the corresponding PDF page. Machine-generated tags, Markdown source lines, and inferred work titles are not shown.
- **One-click correction form**: every person, work, and locality has a “Correction / Query” button that prefills the record ID, excerpt, page, and URL. Choose an issue type, add notes, copy a structured report, and paste it into the WeChat official account “术数西川斋” or open a GitHub Issue — no login or backend required.
- **Works offline**: `index.html` embeds all data. Keep the folder structure and double-click it; no server or internet connection is needed.
- **Data separated from UI**: beyond the browser there are SQLite (11 tables), CSV, and JSON, ready for statistics, mapping, knowledge graphs, and other projects.
- **Multilingual documentation**: the README is available in Simplified Chinese, English, Japanese, Korean, French, Spanish, Malay, and Thai.

## Interface Preview

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="Open database search homepage" width="100%">
  </a>
</p>

<p align="center"><sub>Home page: sticky search bar · Archive Index ledger · original specialty index · geographic distribution</sub></p>

The interface follows an **Editorial Archive** design language: warm paper background, ink-black spine navigation, cinnabar red and pine-green accents, no rounded cards, shadows, or gradients — information is organized with hairline rules, numbering, and ledger-like rows. See [`DESIGN.md`](DESIGN.md) (Chinese) for the full design specification.

## Data at a Glance

**Current build: 2026-12-19** (all numbers are generated from the same database as the website)

| Metric | Value | Notes |
|---|---:|---|
| Person records | 3,443 | 2,636 main biographies + 24 inline mentions + 783 table entries |
| Unique names | 3,416 | Deduplicated across main text and final table |
| Main-text name index | 2,660 | 2,636 standalone entries + 24 inline mentions |
| Final-table entries | 783 | 780 unique names |
| Passages | 2,619 | Parsed from main text and final table |
| Citation lines | 2,125 | 2,114 attached; 11 isolated lines preserved |
| Cited works | 1,368 | 917 unique titles from the original bibliography + 451 added from main text; 1,084 with citations |
| Localities | 930 | 26 provinces; 3,434 persons with province + county, 4 province-only, 5 unknown |
| Original specialty tags | 40 | Verbatim terms from the final table's “擅长术数” column; 865 person-tag rows |
| Proofread PDF | 1,487 pages | Physical page = printed page + 48 |

Full statistics and SHA-256 checksums: [`data/stats.json`](data/stats.json).

## Quick Start

### 1. Open Locally (Offline)

All data is inlined in the public repository. Keep the folder structure and double-click `index.html`; no server or network is required. If `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf` is present locally, PDF links use the local relative path; otherwise links go to the online proofread edition.

> To limit repository size and copyright exposure, the public repository **does not include** the proofread PDF or the full `source/全书.md` source text. Both are listed in `.gitignore`.

### 2. Deploy to GitHub Pages

The whole repository is a static site: `index.html` sits at the root and needs no backend.

1. Fork this repository;
2. Go to **Settings → Pages → Build and deployment**;
3. Set Source to **Deploy from a branch**, branch `main`, folder `/(root)`, then save;
4. Wait for the Pages build to finish.

> To change the online PDF URL, edit `PDF_URL` in `source/page_template.html` and rerun `build_web.py`.

### 3. Query with SQLite

The main database is [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite) with 11 tables. Example — people from Jiangning County, Jiangsu:

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

Field definitions, enumerations, and statistical conventions are in [`data/数据字典.md`](data/数据字典.md) (Chinese).

## Repository Layout

```text
中国历代卜人传_开源数据库/
├── index.html                   # Offline single-page site (data inlined, ~4.3 MiB)
├── README.md                    # Simplified Chinese (default)
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # Design language and components
├── CONTRIBUTING.md              # Contribution guide
├── CITATION.cff                 # Citation metadata
├── LICENSE
├── docs/
│   ├── cover.png                # README hero
│   ├── screenshot.png           # Search homepage screenshot
│   ├── wechat-qr.jpg            # Author's WeChat QR code
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # Correction / query issue template
├── data/
│   ├── 卜人传数据库.sqlite      # Main database (11 tables)
│   ├── web_data.json            # Data inlined into the website
│   ├── stats.json               # Statistics and SHA-256 checksums
│   ├── 数据字典.md              # Data dictionary (Chinese)
│   ├── 人物.csv                 # 3,443 person records
│   ├── 文内提及.csv             # 24 inline mentions
│   ├── 篇章.csv
│   ├── 地域.csv                 # 930 localities
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # Parse source + verify PDF pages → SQLite / CSV / JSON
    ├── locality_overrides.py    # Manual locality assignments for missing/unheaded records
    ├── page_template.html       # Search-site template (__WEB_DATA__ placeholder)
    └── build_web.py             # Inject data into index.html
```

> Not included in the public repository: `book/` (proofread PDF) and `source/全书.md` (marked-up source text). They are required only for a full rebuild from scratch; viewing the site, querying data, or deploying Pages does not need them.

## Data Model

The database is parsed from the marked-up `source/全书.md` and has 11 tables:

| Table | Purpose |
|---|---|
| `persons` | 3,443 person records; `uid` prefixes `B` (main text), `M` (inline mention), `T` (final table); includes `courtesy` (original courtesy name) and `search_aliases` (search-only aliases) |
| `person_specialties` | Person × verbatim final-table specialty tag, 865 rows; labels are preserved as written (e.g. 相人, 星命, 奇遁) |
| `provinces` / `locations` | 26 provinces / 930 localities, with Traditional names, aliases, historical prefaces, and pages |
| `passages` | 2,619 passages with volume, heading, text, and start page |
| `works` | 1,368 cited titles with category, bibliography order, aliases, and citation counts |
| `citations` / `citation_works` / `table_works` | Citation lines and links between text/table and cited works |
| `inline_mentions` | Context and page for the 24 inline mentions |
| `metadata` | Book title, edition, PDF pages, page offset, source and PDF SHA-256 |

```mermaid
flowchart LR
  A["source/全书.md<br>marked-up source"] --> B["build_database.py"]
  B --> C[("SQLite · 11 tables")]
  B --> D["CSV / JSON exports"]
  B --> E["stats.json<br>statistics & checksums"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>offline single-page site"]
```

## Rebuild and Extend

Requirements: Python 3.10+; `pymupdf` (Fitz) and `opencc-python-reimplemented`.

```powershell
# Run from the repository root; use UTF-8 output on Windows PowerShell
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py` reads `source/全书.md` and the proofread PDF under `book/` (both must be supplied locally), then regenerates all SQLite / CSV / JSON files and `stats.json` under `data/`.
- `build_web.py` injects `data/web_data.json` into `source/page_template.html` to produce `index.html`.
- For UI-only changes, edit `source/page_template.html` and rerun `build_web.py`; when changing parsing logic, rerun both scripts and verify `data/stats.json`.
- Current checksums: source SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e`; PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`.

## Roadmap

This project is not meant to stop at “one book, digitized”; it is a long-term public archive:

- [x] Structure the proofread edition and publish the offline search site
- [x] Complete locality reassignment for 184 records and merge duplicate county headings; every person is mapped to a province/county where verifiable
- [x] One-click structured correction form, GitHub Issue template, and WeChat official-account feedback path
- [x] Multilingual README (8 languages)
- [ ] Add figures from local gazetteers, dynastic histories, and divination texts not covered by this book
- [ ] Fill the gap from the mid-Republican period to the present (nearly a century)
- [ ] Full historical place-name evolution and modern-name crosswalk
- [ ] Manual review of variant book titles and collection-level mergers
- [ ] Versioned static JSON API and periodic data releases
- [ ] Traceable community revision log and public merge notices
- [ ] English search interface and UI internationalization

## Contributing

Issues and Pull Requests are welcome, especially in four areas:

1. **New biographies**: figures from gazetteers, dynastic histories, or divination texts not in this edition — please include source, edition, and page;
2. **Textual variants and typos**: give the source text, witness evidence, and proposed correction; avoid changes based on secondary retellings;
3. **Pages and citations**: verify the mapping between physical PDF pages and bibliographic citations;
4. **Merging and place names**: variant titles of the same work, historical/modern place aliases, and county histories.

Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) (Chinese) first. Do not hand-edit generated `index.html` or generated files under `data/`; edit the source, template, or build scripts and rebuild.

### In-Site Corrections (General Readers)

No GitHub account is required: open any person, work, or locality → click “纠错 / 存疑” (Correction / Query) → choose an issue type and add notes → click “一键复制反馈内容” (Copy feedback) → paste it into an email to [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com), or into the WeChat official account “术数西川斋”, or open a GitHub Issue. **Email is the preferred channel for proofreading feedback.** The form generates a structured report like this:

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

The site is fully static and collects no form data; copying happens in the browser. Open-source contributors can use the “Correction & Suggestion” GitHub Issue template for public discussion and version history.

## Keywords

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

**中文**: 中国历代卜人传、袁树珊、术数、卜筮、堪舆、风水、相术、命理、八字、紫微斗数、奇门遁甲、六壬、太乙、择日、占候、星命、方志、古籍数字化、人物数据库、历史地理、数字人文、民国学术、开源数据、静态网站、SQLite。

## Contact / Proofreading Feedback & Support

This project is compiled and maintained by **术数西川斋** (Shushu Xichuanzhai). Questions about the data, proofreading, collaboration, or reuse are welcome — and contributions of local gazetteer data from different provinces and counties are especially welcome.

### Proofreading Feedback (Email Preferred)

For proofreading notes, errors, or additions, **please email [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com) if possible**. Include the record UID or name, page number, source evidence, and suggested change. The in-site “Correction / Query” button generates a structured report you can paste directly into your email.

Other channels:

- **WeChat Official Account**: `术数西川斋` (leave a message after following)
- **GitHub Issues**: [open an issue](https://github.com/westernwaterfall/burenzhuan/issues) (best for public discussion and version history)
- **WeChat**: `westernwaterfall` (please add a brief note, e.g. “Burenzhuan data”)

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="Shushu Xichuanzhai WeChat QR code" width="180">
</p>

**Local gazetteer data welcome**: figures, clues, and citations from local gazetteers of any province or county are warmly welcomed. Anyone who provides reliable leads that are verified and entered **will be added by name to the Acknowledgements list** (please say if you prefer to remain anonymous).

### Support the Project (Afdian)

If this project helps your work, you are welcome to support it through Afdian (爱发电). Donations go toward server maintenance and day-to-day work on the project. Thank you for every bit of support.

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="Afdian: Xichuanzhai" width="220">
</p>

## Acknowledgements and License

### Acknowledgements List

> Continuously updated; reliable leads that are verified and entered will be listed here.

| Contributor | Contribution |
|---|---|
| 凨镝 | Provided a clear copy of the book, enabling page-by-page verification |

- **Source text**: *Zhongguo Lidai Buren Zhuan* by Yuan Shushan (袁树珊).
- **Proofread edition**: simplified-Chinese, horizontal-typeset edition by 术数西川斋 (2026-12-18).
- **Data and documentation** (`data/`, `docs/`, `README.md`, etc.): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Build scripts and web template** (`source/`): [MIT License](LICENSE).
- **Original text and proofread PDF**: not distributed in this public repository. Users are responsible for checking and observing any applicable rights. When reusing or republishing, please retain the source attribution, editor credit (术数西川斋校对), version date, and acknowledgement of the clear-copy provider.

Suggested citation (full metadata in [`CITATION.cff`](CITATION.cff)):

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>Observe · Divine · Read the human face — returning the records to public knowledge.</sub></p>
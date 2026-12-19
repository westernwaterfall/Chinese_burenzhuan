<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · 开源数据库" width="100%">
</p>

<h1 align="center">中国历代卜人传 · 开源数据库</h1>

<p align="center"><strong>从上古到民国，五千年间观象、卜筮与相人的一部人物总录。</strong><br>
把袁树珊《中国历代卜人传》变成可检索、可筛选、可下载、可持续修订的开放数据层。</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <a href="README.ms.md">Bahasa Melayu</a> · <a href="README.th.md">ไทย</a>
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
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>在线检索</strong></a> ·
  <a href="data/"><strong>数据下载</strong></a> ·
  <a href="data/数据字典.md"><strong>数据字典</strong></a> ·
  <a href="CONTRIBUTING.md"><strong>参与校勘</strong></a> ·
  <a href="#联系西川斋"><strong>联系作者</strong></a>
</p>

> 袁树珊先生编纂的《中国历代卜人传》，是一部为中国历代术数人物立传的总录。本项目以 **术数西川斋校对简体横排整理本（2026-12-18，PDF 1,487 页）** 为底本，把这部书从「可读」推进到「可检索、可统计、可复核、可继续生长」。

这不是一份扫描完就结束的电子书，而是一套真正可用的开放数据：网页端可以直接按人名、县名、朝代、原文术数标签与古籍题名检索，也可以下载 SQLite / CSV / JSON 做研究、可视化与二次开发。每一条人物、县域和古籍记录，都能跳回整理本的对应物理页。

---

## 为什么做这个项目

**这部书本身还有很长的路。** 袁树珊先生编纂《中国历代卜人传》历时多年，但取材的方志与文献止于民国中期，地域覆盖也远未穷尽：仍有大量方志中的人物未曾浮出水面，民国中后期至今近百年的人物更是空白。它是一张地图的初稿，不是终点。

**这门行业值得被认真对待。** 术数在传统社会中介入观象、卜筮、择日、相人，是知识与生活的一部分。与其在流言与误解里争辩，不如把真实的人物、籍贯、师承、著作与文献出处摊开给人看——可查、可复核，本身就是最有分量的说明。

**开源，才能让它长久生长。** 一个人校不完，一代人也做不完。把数据结构、字段口径与构建脚本全部公开，后来者就可以在同一套基础上继续补录方志、正史与术数文献中的人物，而不必从零开始。

## 你可以用它做什么

- **繁简通搜**：一个搜索框同时支持繁体、简体、异体与任意字符，空格分词为 AND；可搜人名、字号、县名、今地名、朝代、原文术数标签与古籍题名。姓名精确命中的条目优先排列；含表字的 1,614 条人物记录另生成「表字 / 姓+表字」检索别名（如搜「张星元」可直接定位本名张世宝，朱行恕传中的张星元引文仍保留为关联结果）。
- **按地域浏览**：26 省 · 930 处地域，按省 → 县逐级浏览；县名下附古今地名别名（如江宁县 → 南京、南京市、江宁区），县详情保留原书沿革小序与人物列表。原书卷首、列女、方外、补遗及部分子目已逐条归位到具体省县；3,434 人有具体省县，4 人原文仅称省（页面标「县未详」），5 人无线索（页面标「籍贯待考」），不以章节名充当地域，也不臆造县名。
- **按原文标签与古籍查找**：40 个卷末表「擅长术数」栏原词（不改写归类）、1,368 个古籍题名；古籍详情列出关联人物与引用次数，并标注原书目与正文补目。
- **人物详情可追溯**：区分「正文」「正文提及」「卷末表」三种来源；居中展开的详情层展示原文、表字、官职、卷末表原文标签与原始出处，一键跳转整理本 PDF 对应页；不显示机器提取标签、MD 来源行或推导书名。
- **站内一键勘误**：人物、古籍、县邑详情均有「纠错 / 存疑」入口，自动带入条目编号、原文摘录、页码与页面链接；可选问题类型、填写意见后一键复制结构化文本，直接粘贴到公众号「术数西川斋」后台或提交到 GitHub Issues，无需登录与后端。
- **离线即开即用**：`index.html` 内联全部数据，无需后端、无需联网、无追踪；保持目录结构不变，双击即可打开。
- **数据与界面分离**：浏览器之外还有 SQLite（11 张表）、CSV 与 JSON；适合做量化统计、地图可视化、知识图谱与更多衍生项目。
- **文档多语言**：README 提供简体中文、English、日本語、한국어、Français、Español、Bahasa Melayu 与ไทย 八种语言版本，方便不同语言的研究者与读者了解和使用。

## 界面预览

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="中国历代卜人传检索站首页" width="100%">
  </a>
</p>

<p align="center"><sub>首页：粘性检索带 · Archive Index 统计账本 · 原文术数标签细线索引 · 地域分布</sub></p>

界面采用 **现代编辑式档案（Editorial Archive）** 设计语言：暖纸底、墨黑书脊导航、朱砂红与松绿点缀，去掉圆角卡片、投影和渐变，用细线、编号与账本式行来组织信息。完整设计规范见 [`DESIGN.md`](DESIGN.md)。

## 数据规模

**当前构建：2026-12-19**（所有数字由数据库与网页同源生成，随重建自动更新）

| 指标 | 数值 | 说明 |
|---|---:|---|
| 人物记录总数 | 3,443 | 正文独立条目 2,636 + 文内提及 24 + 卷末表 783 |
| 合并去重姓名 | 3,416 | 正文与卷末表按姓名去重 |
| 正文人名标引 | 2,660 | 2,636 条独立条目 + 24 处文内提及 |
| 卷末表人物 | 783 | 卷末《中国历代卜人表》过录，去重 780 名 |
| 篇章 / 段落 | 2,619 | 正文与卷末表解析段落 |
| 出处标引行 | 2,125 | 已挂接 2,114 行，孤立未挂接 11 行（保留） |
| 古籍题名 | 1,368 | 原书目去重 917 种 + 正文补目 451 种；有引用记录 1,084 种 |
| 地域 | 930 处 | 覆盖 26 省；3,434 人有具体省县，4 人仅标省（县未详）、5 人籍贯待考 |
| 原文术数标签 | 40 个 | 卷末《中国历代卜人表》「擅长术数」栏原词；按人物去重共 865 条 |
| 整理本 PDF | 1,487 页 | 物理页 = 书页 + 48 |

完整统计与 SHA-256 版本校验值见 [`data/stats.json`](data/stats.json)。

## 快速开始

### 1. 直接打开（离线）

公开仓库已内联全部数据；保持目录结构不变，双击根目录的 `index.html` 即可，不需要启动服务器，也不需要联网。若在本地同时放置了 `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf`，PDF 跳转走本地相对路径；否则在线预览与 GitHub Pages 的 PDF 跳转统一指向整理本在线页。

> 为控制体积与版权暴露，公开仓库**不包含**整理本 PDF 与 `source/全书.md` 全文源稿；`book/` 与 `source/全书.md` 已写入 `.gitignore`。

### 2. 发布到 GitHub Pages

整个仓库就是一个静态站点：`index.html` 位于根目录，无需后端，可直接部署。

1. Fork 本仓库；
2. 进入 **Settings → Pages → Build and deployment**；
3. Source 选择 **Deploy from a branch**，Branch 选择 `main` / `(root)`，保存；
4. 等待 Pages 构建完成即可访问。

> 若需要更换 PDF 在线地址，请把 `source/page_template.html` 里的 `PDF_URL` 改为你的地址，再重新运行 `build_web.py`。

### 3. 用 SQLite 查询

主数据库在 [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite)，共 11 张表。例如查询江苏省江宁县收录的人物：

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

字段含义、枚举值与统计口径见 [`data/数据字典.md`](data/数据字典.md)。

## 仓库结构

```text
中国历代卜人传_开源数据库/
├── index.html                   # 离线单页检索站（数据内联，约 4.3 MiB）
├── README.md                    # 简体中文说明（默认）
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # 设计语言与组件规范
├── CONTRIBUTING.md              # 贡献指南
├── CITATION.cff                 # GitHub 引用元数据
├── LICENSE
├── docs/
│   ├── cover.png                # README 头图
│   ├── screenshot.png           # 检索站首页截图
│   ├── wechat-qr.jpg            # 西川斋微信二维码
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # 勘误 / 存疑反馈 Issue 模板
├── data/
│   ├── 卜人传数据库.sqlite      # 主数据库（11 张表）
│   ├── web_data.json            # 网页内联数据
│   ├── stats.json               # 统计与版本校验值（SHA-256）
│   ├── 数据字典.md              # 字段、口径、已知边界
│   ├── 人物.csv                 # 3,443 条人物记录
│   ├── 文内提及.csv             # 24 条文内提及专表
│   ├── 篇章.csv
│   ├── 地域.csv                 # 930 处地域
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # 解析源稿 + 校验 PDF 页码 → SQLite / CSV / JSON
    ├── locality_overrides.py    # 非省县章节与缺县条目的地域归位表
    ├── page_template.html       # 检索站模板（__WEB_DATA__ 占位）
    └── build_web.py             # 注入数据生成 index.html
```

> 未包含在公开仓库：`book/` 整理本 PDF 与 `source/全书.md` 标引源稿（已列入 `.gitignore`）。`build_database.py` 的完整重建需要本地自备这两份文件；仅改界面、查询数据或部署站点不需要它们。

## 数据模型

数据库由 `source/全书.md` 的标引源稿解析而来，共 11 张表：

| 表 | 作用 |
|---|---|
| `persons` | 3,443 条人物主表；`uid` 以 `B`（正文）、`M`（文内提及）、`T`（卷末表）区分来源；含 `courtesy`（原文表字）与 `search_aliases`（表字 / 姓+表字检索别名） |
| `person_specialties` | 人物 × 卷末表原文术数标签，共 865 行；标签保留原词（如相人、星命、奇遁），不改写归类 |
| `provinces` / `locations` | 26 省 / 930 处地域；含繁体名、古今别名、沿革小序与页码 |
| `passages` | 2,619 个篇章段落，保留卷次、标题、正文与起始页 |
| `works` | 1,368 个古籍题名，含分类、原书目顺序、别名与引用计数 |
| `citations` / `citation_works` / `table_works` | 出处标引及正文/卷末表与古籍题名的关联 |
| `inline_mentions` | 24 条文内提及的上下文与所在页 |
| `metadata` | 书名、版本、PDF 页数、页码偏移、源稿与 PDF 的 SHA-256 |

```mermaid
flowchart LR
  A["source/全书.md<br>标引源稿"] --> B["build_database.py"]
  B --> C[("SQLite · 11 表")]
  B --> D["CSV / JSON 导出"]
  B --> E["stats.json<br>统计与校验值"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>离线单页站"]
```

## 重建与二次开发

环境：Python 3.10+；依赖 `pymupdf`（Fitz）与 `opencc-python-reimplemented`。

```powershell
# 在项目根目录执行；Windows PowerShell 下建议先设置 UTF-8 输出
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py` 读取 `source/全书.md` 与 `book/` 下的整理本 PDF（两份文件不随公开仓库分发，需自备），重新生成 `data/` 下全部 SQLite / CSV / JSON 以及 `stats.json`。
- `build_web.py` 把 `data/web_data.json` 注入 `source/page_template.html`，生成根目录 `index.html`。
- 只改界面时，修改 `source/page_template.html` 后重跑 `build_web.py`；改动解析逻辑时，两个脚本都要重跑并复核 `data/stats.json`。
- 当前版本校验值：源稿 SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e`；PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`。

## 长期路线图

这个项目不打算停在「一本书的数据化」，而是作为长期公共档案持续迭代：

- [x] 完成《中国历代卜人传》整理本的结构化与离线检索站
- [x] 完成 184 条地域归位与重复县目合并，人物地域全部落到省 / 县（无法考实者明确标注）
- [x] 建立站内一键结构化勘误、GitHub Issue 模板与公众号反馈路径
- [x] README 多语言（8 种语言）
- [ ] 从方志、正史与术数文献中补录整理本未覆盖的人物
- [ ] 接续民国中后期至今近百年的人物空白
- [ ] 全量历史地名沿革与古今地名对照校订
- [ ] 古籍同书异名、丛书本合并规则的人工复核
- [ ] 发布版本化的静态 JSON API 与定期数据包
- [ ] 建立可追溯的社区修订记录与定期合并公示
- [ ] 英文检索界面与国际化

## 参与贡献

欢迎通过 Issue 或 Pull Request 参与，尤其是以下四类修订：

1. **人物补录**：整理本未收录的方志、正史、术数文献人物，请附原文出处、版本与页码；
2. **异文与错字**：指出原文、底本依据与建议改法，不凭二手转述径改；
3. **页码与出处**：核验整理本物理页与引书标引的对应关系；
4. **归并与地名**：古籍同书异名、古今地名别名、县邑沿革的补充与纠正。

操作前请先读 [`CONTRIBUTING.md`](CONTRIBUTING.md)。请勿直接手改生成的 `index.html` 或 `data/` 中的由脚本生成文件；应修改源稿、模板或构建脚本后重新生成。

### 站内勘误与反馈（普通读者）

无需 GitHub 账号：打开任意人物、古籍或县邑详情 → 点击「纠错 / 存疑」→ 选择问题类型、填写说明 → 「一键复制反馈内容」→ 粘贴到邮件正文发送至 [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com)，或粘贴到公众号「术数西川斋」后台对话框，也可到 GitHub 仓库提交 Issue。**校对反馈最好通过邮件发送。** 表单会自动生成如下结构化文本，省去截图与反复定位：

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

站点为纯静态页面，不收集、不保存任何表单数据；复制与反馈均在浏览器本地完成。开源协作者可在 GitHub 使用「勘误与建议」Issue 模板提交，便于公开讨论与版本留痕。

## 关键词 / Keywords

**中文**：中国历代卜人传、袁树珊、术数、卜筮、堪舆、风水、相术、命理、八字、紫微斗数、奇门遁甲、六壬、太乙、择日、占候、星命、方志、古籍数字化、人物数据库、历史地理、数字人文、民国学术、开源数据、静态网站、SQLite。

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

<a id="联系西川斋"></a>

## 联系西川斋 / 校对反馈与支持

本项目由 **术数西川斋** 整理与维护。欢迎交流古籍数字化、术数文献校勘、数据补录与转载合作，也特别欢迎补充不同省、县的地方志数据。

### 校对反馈（推荐邮件）

校对、错漏、补录建议**最好通过邮件发送**：[westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com)。邮件中请尽量写明条目 UID 或姓名、页码、原文依据与建议；站内「纠错 / 存疑」按钮可一键生成结构化文本，直接粘贴到邮件正文即可。

其他联系方式：

- **微信公众号**：`术数西川斋`（关注后在后台留言）
- **GitHub Issues**：[提交 Issue](https://github.com/westernwaterfall/burenzhuan/issues)（适合公开讨论与版本留痕）
- **微信**：`westernwaterfall`（添加时请简单说明来意，如「卜人传数据交流」）

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="术数西川斋微信二维码" width="180">
</p>

**欢迎补充地方志数据**：尤其欢迎不同省、县的地方志人物线索与出处。凡是提供可靠线索并经核实录入的，**一定会在「感谢名单」中增加姓名**（如希望匿名请注明）。

### 支持项目（爱发电）

如果这个项目对你有帮助，欢迎通过「爱发电」打赏支持，用于服务器维护与日常工作。感谢每一份支持。

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="爱发电：西川斋" width="220">
</p>

## 致谢与许可

### 感谢名单

> 持续更新；提供可靠线索并经核实录入者，将列入本名单。

| 致谢对象 | 贡献 |
|---|---|
| 凨镝 | 提供清晰版本图书，使逐页辨识与复核得以完成 |

- **底本**：袁树珊《中国历代卜人传》。
- **整理本**：术数西川斋校对简体横排整理本（2026-12-18）。
- **数据与文档**（`data/`、`docs/`、`README.md` 等）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；
- **构建脚本与网页模板**（`source/`）：[MIT License](LICENSE)；
- **原书文本与整理本 PDF**：不随公开仓库分发；原书及底本可能存在的权利状态请使用者自行核查并遵守适用法律。转载、再发布或衍生数据集时，请保留出处、整理者署名（术数西川斋校对）、版本日期与清晰版本提供者致谢。

建议引用格式（完整元数据见 [`CITATION.cff`](CITATION.cff)）：

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>观象 · 卜筮 · 相人 —— 让资料回到公共知识之中。</sub></p>
<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · 오픈 데이터베이스" width="100%">
</p>

<h1 align="center">중국역대복인전 · 오픈 데이터베이스</h1>

<p align="center"><strong>상고에서 민국까지, 5천 년에 걸친 천문·복서·관상의 인물 총람.</strong><br>
위안수산(袁树珊)의 『중국역대복인전(中国历代卜人传)』을 검색하고, 필터링하고, 내려받고, 계속 교정할 수 있는 오픈 데이터로.</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <strong>한국어</strong> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <a href="README.ms.md">Bahasa Melayu</a> · <a href="README.th.md">ไทย</a>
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
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>온라인 검색</strong></a> ·
  <a href="data/"><strong>데이터 다운로드</strong></a> ·
  <a href="data/数据字典.md"><strong>데이터 사전</strong></a>(중국어) ·
  <a href="CONTRIBUTING.md"><strong>기여하기</strong></a>(중국어) ·
  <a href="#문의">문의</a>
</p>

> 위안수산 선생이 편찬한 『중국역대복인전』은 중국 역대 술수(術數) 인물을 위한 인물 총록이다. 본 프로젝트는 **술수서천재(术数西川斋) 교정 간체자 횡서 정리본(2026-12-18, PDF 1,487쪽)**을 저본으로 삼아, 한 권의 책을 ‘읽을 수 있는’ 단계에서 ‘검색하고, 집계하고, 검증하고, 계속 성장할 수 있는’ 오픈 데이터 계층으로 끌어올린다.

이것은 스캔하고 끝나는 전자책이 아니라 실제로 쓸 수 있는 오픈 데이터다. 브라우저에서 인명·현명·시대·원문 술수 태그·인용 서명으로 검색할 수 있고, SQLite / CSV / JSON을 내려받아 연구·시각화·2차 개발에 활용할 수 있다. 인물·지역·고적 기록은 모두 정리본 PDF의 해당 물리 쪽으로 바로 이동한다.

---

## 왜 만드는가

**이 책 자체가 아직 갈 길이 멀다.** 위안수산 선생은 오랜 세월에 걸쳐 『중국역대복인전』을 편찬했지만, 활용한 지방지와 문헌은 민국 중기에서 멈추었고 지역적 포괄성도 멀었다. 지방지에 잠들어 있는 인물이 아직 많으며, 민국 중후기부터 현재까지 약 100년은 공백이다. 이 책은 지도의 초고이지 종착점이 아니다.

**이 업을 진지하게 다룰 가치가 있다.** 전통 사회에서 술수는 천문 관측, 복서, 택일, 관상 등 지식과 생활의 일부였다. 유언비어와 오해로 논쟁하기보다는 실제 인물·출신지·사승·저작·문헌 출처를 펼쳐 보이는 편이 훨씬 강하다. 누구나 찾아보고 검증할 수 있다는 사실 자체가 가장 설득력 있는 설명이다.

**열려 있어야 오래 자란다.** 혼자서는 다 교정할 수 없고, 한 세대로도 끝나지 않는다. 데이터 구조·필드 규칙·빌드 스크립트를 모두 공개하면 후대가 지방지·정사·술수 문헌에서 인물을 계속 보탤 수 있다. 처음부터 다시 시작할 필요가 없다.

## 무엇을 할 수 있나

- **번체·간체·이체자 통합 검색**: 검색창 하나로 번체·간체·이체자·임의 문자를 입력할 수 있으며, 공백으로 구분하면 AND 검색. 인명·자(字)·현명·현대 지명·시대·원문 술수 태그·인용 서명을 검색한다. 성명 완전 일치를 우선 정렬하고, 자가 있는 1,614건에는 ‘자 / 성+자’ 검색 별칭을 생성한다(예: ‘張星元’으로 본명 ‘張世宝’ 찾기).
- **지역별 탐색**: 26개 성 · 930개 지역을 성 → 현 순으로 탐색. 현 이름 아래에 고금 지명 별칭(예: 江宁县 → 南京, 南京市, 江宁区)을 붙이고, 현의 연혁 소서와 인물 목록을 보존한다. 권수·열녀·방외·보유 및 현명이 비어 있는 하위 항목도 원문에 근거해 개별적으로 성·현에 배정했다. 3,434명은 구체적 성·현이 있고, 4명은 원문이 성명만 있어 ‘현 미상’, 5명은 단서가 없어 ‘향리 미상’으로 표시한다. 장(章) 제목을 지역으로 쓰지 않으며 현명을 지어내지 않는다.
- **원문 태그와 고적으로 찾기**: 권말표 ‘擅长术数’ 항의 원어 40개(개서·재분류 없음), 고적명 1,368개. 고적 상세에서는 관련 인물과 인용 횟수를 보여주고, 원서목과 본문 보목을 구분한다.
- **인물 상세 추적 가능**: 출처 유형은 ‘正文’, ‘正文提及’, ‘卷末表’ 세 가지. 화면 중앙에 열리는 상세 패널에 원문·자·관직·권말표 원문 태그·출처를 표시하고, 정리본 PDF의 해당 쪽으로 원클릭 이동한다. 기계 추출 태그, Markdown 출처 줄, 추정 서명은 표시하지 않는다.
- **사이트 내 원클릭 교정**: 인물·고적·지역 상세마다 ‘糾错 / 存疑’(교정/의문) 버튼이 있어 기록 ID·원문 발췌·쪽·URL을 자동으로 채운다. 문제 유형과 설명을 고른 뒤 구조화된 텍스트를 원클릭으로 복사해 위챗 공식계정 ‘术数西川斋’ 또는 GitHub Issue에 붙여 보낼 수 있다. 로그인과 백엔드가 필요 없다.
- **오프라인 즉시 사용**: `index.html`에 모든 데이터가 내장되어 있다. 폴더 구조를 유지하고 더블클릭하면 서버나 네트워크 없이 열린다.
- **데이터와 화면 분리**: 브라우저 밖에 SQLite(11개 테이블), CSV, JSON이 있어 통계·지도 시각화·지식 그래프 등 파생 프로젝트에 쓸 수 있다.
- **다국어 문서**: README는 간체 중국어·영어·일본어·한국어·프랑스어·스페인어·말레이어·태국어 8개 언어.

## 화면 미리보기

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="검색 사이트 첫 화면" width="100%">
  </a>
</p>

<p align="center"><sub>첫 화면: 고정 검색 바 · Archive Index 통계 원장 · 원문 술수 태그 색인 · 지역 분포</sub></p>

화면은 **현대 편집 아카이브(Editorial Archive)** 디자인 언어를 따른다. 따뜻한 종이색 배경, 먹색 책등 내비게이션, 주사홍과 송록 포인트, 둥근 카드·그림자·그라데이션 제거, 가는 선·번호·원장식 행으로 정보를 정리한다. 전체 규격은 [`DESIGN.md`](DESIGN.md)(중국어) 참조.

## 데이터 규모

**현재 빌드: 2026-12-19** (모든 숫자는 데이터베이스와 웹사이트에서 동일하게 생성)

| 지표 | 수치 | 설명 |
|---|---:|---|
| 인물 기록 총수 | 3,443 | 본문 독립 항목 2,636 + 문중 언급 24 + 권말표 783 |
| 중복 제거 성명 | 3,416 | 본문과 권말표를 성명으로 통합 |
| 본문 인명 색인 | 2,660 | 독립 항목 2,636 + 문중 언급 24 |
| 권말표 인물 | 783 | 『중국역대복인표』 전재, 중복 제거 후 780명 |
| 편장 / 단락 | 2,619 | 본문과 권말표 해석 단락 |
| 출처 표시 줄 | 2,125 | 2,114줄 연결, 고립 11줄 보존 |
| 고적명 | 1,368 | 원서목 917종 + 본문 보목 451종, 인용 기록 1,084종 |
| 지역 | 930곳 | 26개 성. 3,434명 성·현 있음, 4명 성만(현 미상), 5명 향리 미상 |
| 원문 술수 태그 | 40개 | 권말표 ‘擅长术数’ 항 원어. 인물×태그 865건 |
| 정리본 PDF | 1,487쪽 | 물리 쪽 = 책 쪽 + 48 |

전체 통계와 SHA-256 검증값은 [`data/stats.json`](data/stats.json) 참고.

## 빠른 시작

### 1. 로컬에서 열기(오프라인)

공개 저장소에는 모든 데이터가 내장되어 있다. 폴더 구조를 유지한 채 루트의 `index.html`을 더블클릭하면 서버나 네트워크 없이 열린다. 로컬에 `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf`가 있으면 PDF 링크는 로컬 상대 경로를 쓰고, 없으면 온라인 정리본으로 이동한다.

> 용량과 저작권 노출을 줄이기 위해 공개 저장소에는 **정리본 PDF와 `source/全书.md` 전체 원고가 포함되지 않는다**. `book/`와 `source/全书.md`는 `.gitignore`에 등록되어 있다.

### 2. GitHub Pages에 배포

저장소 전체가 정적 사이트다. `index.html`이 루트에 있고 백엔드가 필요 없다.

1. 이 저장소를 Fork;
2. **Settings → Pages → Build and deployment**;
3. Source를 **Deploy from a branch**, Branch를 `main` / `(root)`로 설정 후 저장;
4. Pages 빌드 완료를 기다린다.

> 온라인 PDF 주소를 바꾸려면 `source/page_template.html`의 `PDF_URL`을 수정하고 `build_web.py`를 다시 실행한다.

### 3. SQLite로 조회

주 데이터베이스는 [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite)(11개 테이블). 장쑤성 장닝현 인물 조회 예:

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

필드 의미·열거값·집계 규칙은 [`data/数据字典.md`](data/数据字典.md)(중국어) 참고.

## 저장소 구조

```text
中国历代卜人传_开源数据库/
├── index.html                   # 오프라인 단일 페이지 검색 사이트(약 4.3 MiB)
├── README.md                    # 간체 중국어(기본)
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # 디자인 언어와 컴포넌트 규격
├── CONTRIBUTING.md              # 기여 가이드
├── CITATION.cff                 # 인용 메타데이터
├── LICENSE
├── docs/
│   ├── cover.png                # README 대표 이미지
│   ├── screenshot.png           # 검색 사이트 첫 화면
│   ├── wechat-qr.jpg            # 서천재 위챗 QR 코드
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # 교정·의문 피드백 Issue 템플릿
├── data/
│   ├── 卜人传数据库.sqlite      # 주 데이터베이스(11개 테이블)
│   ├── web_data.json            # 웹 내장 데이터
│   ├── stats.json               # 통계 및 SHA-256 검증값
│   ├── 数据字典.md              # 데이터 사전(중국어)
│   ├── 人物.csv                 # 인물 3,443건
│   ├── 文内提及.csv             # 문중 언급 24건
│   ├── 篇章.csv
│   ├── 地域.csv                 # 지역 930건
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # 원고 파싱 + PDF 쪽 검증 → SQLite / CSV / JSON
    ├── locality_overrides.py    # 성·현 제목이 없는 항목의 지역 배정표
    ├── page_template.html       # 검색 사이트 템플릿(__WEB_DATA__ 자리표시자)
    └── build_web.py             # 데이터를 주입해 index.html 생성
```

> 공개 저장소에 없는 것: `book/` 정리본 PDF와 `source/全书.md` 표지 원고(`.gitignore` 처리). 처음부터 전체를 재구축할 때만 필요하며, 사이트 열람·데이터 조회·Pages 배포에는 필요 없다.

## 데이터 모델

데이터베이스는 `source/全书.md` 표지 원고에서 파싱되며 11개 테이블로 구성된다:

| 테이블 | 역할 |
|---|---|
| `persons` | 인물 3,443건. `uid` 접두사 `B`(본문)·`M`(문중 언급)·`T`(권말표)로 출처 구분. `courtesy`(원문 자)와 `search_aliases`(검색 별칭) 포함 |
| `person_specialties` | 인물 × 권말표 원문 태그, 865행. 원어 유지(相人, 星命, 奇遁 등) |
| `provinces` / `locations` | 26개 성 / 930개 지역. 번체명·고금 별칭·연혁 소서·쪽 포함 |
| `passages` | 2,619개 단락. 권차·제목·본문·시작 쪽 보존 |
| `works` | 고적 1,368건. 분류·원서목 순서·별칭·인용 횟수 포함 |
| `citations` / `citation_works` / `table_works` | 출처 줄과 본문/권말표-고적 연결 |
| `inline_mentions` | 문중 언급 24건의 문맥과 소재 쪽 |
| `metadata` | 서명·판본·PDF 쪽수·쪽 오프셋·원고와 PDF의 SHA-256 |

```mermaid
flowchart LR
  A["source/全书.md<br>표지 원고"] --> B["build_database.py"]
  B --> C[("SQLite · 11 테이블")]
  B --> D["CSV / JSON 내보내기"]
  B --> E["stats.json<br>통계·검증값"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>오프라인 단일 페이지"]
```

## 재구축과 2차 개발

환경: Python 3.10+, `pymupdf`(Fitz), `opencc-python-reimplemented`.

```powershell
# 저장소 루트에서 실행. Windows PowerShell에서는 UTF-8 출력 권장
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py`는 `source/全书.md`와 `book/` 아래 정리본 PDF(둘 다 로컬에 준비)를 읽어 `data/` 아래 SQLite / CSV / JSON과 `stats.json`을 재생성한다.
- `build_web.py`는 `data/web_data.json`을 `source/page_template.html`에 주입해 `index.html`을 생성한다.
- 화면만 고칠 때는 `source/page_template.html`을 수정한 뒤 `build_web.py`만 다시 실행하고, 파싱 로직을 고칠 때는 둘 다 실행해 `data/stats.json`을 대조한다.
- 현재 검증값: 원고 SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e`; PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`.

## 로드맵

이 프로젝트는 ‘한 권의 책을 데이터화’하는 데서 멈추지 않고 장기 공공 아카이브로 계속 업데이트한다:

- [x] 정리본 구조화와 오프라인 검색 사이트 공개
- [x] 지역 배정 184건 및 중복 현 항목 병합(검증 가능한 인물 전원 성/현 배정)
- [x] 사이트 내 원클릭 교정 양식, GitHub Issue 템플릿, 위챗 공식계정 피드백 경로
- [x] README 다국어(8개 언어)
- [ ] 지방지·정사·술수 문헌에서 미수록 인물 보충
- [ ] 민국 중후기부터 현재까지 약 100년 공백 채우기
- [ ] 전면적 역사 지명 연혁과 고금 지명 대조 교정
- [ ] 동서 이명·총서급 병합 규칙 수동 검토
- [ ] 버전화된 정적 JSON API와 정기 데이터 릴리스
- [ ] 추적 가능한 커뮤니티 수정 이력과 정기 병합 공지
- [ ] 영어 검색 화면과 UI 국제화

## 기여하기

Issue와 Pull Request를 환영한다. 특히 네 분야:

1. **인물 보충**: 이 정리본에 없는 지방지·정사·술수 문헌 인물. 출처·판본·쪽 명기;
2. **이문과 오자**: 원문·저본 근거·수정안 제시. 전언만으로 고치지 말 것;
3. **쪽과 출처**: 정리본 물리 쪽과 인용서 대응 검증;
4. **병합과 지명**: 동서 이명, 고금 지명 별칭, 현 연혁 보완·수정.

작업 전 [`CONTRIBUTING.md`](CONTRIBUTING.md)(중국어)를 먼저 읽는다. 생성된 `index.html`이나 `data/` 아래 생성 파일을 직접 고치지 말고, 원고·템플릿·빌드 스크립트를 수정한 뒤 재생성한다.

### 사이트 내 교정 피드백(일반 독자)

GitHub 계정 불필요: 인물·고적·지역 상세 열기 → ‘糾错 / 存疑’ 클릭 → 문제 유형과 설명 입력 → ‘一键复制反馈内容’(피드백 복사) → [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com)로 보내는 메일 본문에 붙여 넣거나, 위챗 공식계정 ‘术数西川斋’에 붙여 넣거나, GitHub Issue를 생성. **교정 피드백은 이메일로 보내는 것을 권장한다.** 양식은 아래 같은 구조화 텍스트를 생성한다:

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

사이트는 완전 정적이며 양식 데이터를 수집·저장하지 않는다. 복사는 브라우저에서 처리된다. 오픈소스 협력자는 GitHub ‘勘误与建议’ Issue 템플릿을 이용할 수 있다.

## 키워드

**한국어**: 중국역대복인전, 위안수산, 술수, 복서, 감여, 풍수, 관상, 명리, 사주팔자, 자미두수, 기문둔갑, 육임, 태을, 택일, 점후, 성명, 지방지, 고적 디지털화, 인물 데이터베이스, 역사 지리, 디지털 인문학, 민국, 오픈 데이터, 정적 사이트, SQLite.

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

## 문의 / 교정 피드백 및 후원

이 프로젝트는 **술수서천재(术数西川斋)**가 정리·유지한다. 데이터·교정·재배포·협력 문의를 환영하며, 특히 여러 성·현의 지방지 데이터 보완을 환영한다.

### 교정 피드백 (이메일 권장)

교정·오류·보충 제안은 **가능하면 이메일 [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com)으로** 보내 주세요. 항목 UID 또는 성명, 쪽수, 원문 근거, 수정안을 함께 적어 주세요. 사이트 내 ‘糾错 / 存疑’ 버튼으로 구조화 텍스트를 만들어 메일 본문에 그대로 붙여 넣을 수 있다.

다른 연락처:

- **위챗 공식계정**: `术数西川斋` (팔로우 후 메시지로 문의)
- **GitHub Issues**: [Issue 작성](https://github.com/westernwaterfall/burenzhuan/issues) (공개 논의와 변경 이력에 적합)
- **위챗**: `westernwaterfall` (추가 시 ‘卜人传 데이터’ 등 간단한 용건을 적어 주세요)

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="술수서천재 위챗 QR 코드" width="180">
</p>

**지방지 데이터 환영**: 여러 성·현의 지방지에 수록된 인물 단서와 출처를 특히 환영한다. 신뢰할 수 있는 단서를 제공해 확인 후 수록된 분은 **반드시 ‘감사 명단’에 성명을 올린다**(익명을 원하면 적어 주세요).

### 프로젝트 후원 (아이파뎬 / 爱发电)

이 프로젝트가 도움이 되었다면 ‘아이파뎬(爱发电)’을 통한 후원을 환영한다. 후원금은 서버 유지비와 일상 운영에 사용된다. 모든 후원에 감사한다.

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="아이파뎬: 서천재" width="220">
</p>

## 감사와 라이선스

### 감사 명단

> 지속 업데이트; 신뢰할 수 있는 단서를 제공해 확인·수록된 분은 본 명단에 올린다.

| 감사 대상 | 기여 |
|---|---|
| 凨镝 | 선명한 판본 도서를 제공해 쪽별 판독과 검증이 가능하도록 함 |

- **저본**: 위안수산 『중국역대복인전』.
- **정리본**: 술수서천재 교정 간체자 횡서 정리본(2026-12-18).
- **데이터와 문서**(`data/`, `docs/`, `README.md` 등): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
- **빌드 스크립트와 웹 템플릿**(`source/`): [MIT License](LICENSE);
- **원서 본문과 정리본 PDF**: 공개 저장소에 포함되지 않는다. 원서·저본의 권리 상태는 이용자가 직접 확인하고 적용 법령을 준수해야 한다. 전재·재배포·파생 데이터셋 작성 시 출처, 교정자 서명(术数西川斋校对), 버전 날짜, 선명본 제공자 감사를 보존한다.

권장 인용 형식(전체 메타데이터는 [`CITATION.cff`](CITATION.cff)):

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>관상(觀象) · 복서(卜筮) · 상인(相人) —— 자료를 공공 지식으로 되돌리다.</sub></p>
<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · Pangkalan Data Terbuka" width="100%">
</p>

<h1 align="center">Biografi Ahli Ramal China Sepanjang Zaman</h1>

<p align="center"><strong>中国历代卜人传 · Pangkalan Data Terbuka</strong><br>
Lima ribu tahun ahli astronomi, peramal dan pembaca wajah China — dari zaman purba hingga Republik — dijadikan data terbuka yang boleh dicari, disahkan, dimuat turun dan terus dikembangkan.</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <strong>Bahasa Melayu</strong> · <a href="README.th.md">ไทย</a>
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
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>Carian dalam talian</strong></a> ·
  <a href="data/"><strong>Muat turun data</strong></a> ·
  <a href="data/数据字典.md"><strong>Kamus data</strong></a> (Cina) ·
  <a href="CONTRIBUTING.md"><strong>Sumbang</strong></a> (Cina) ·
  <a href="#hubungi">Hubungi</a>
</p>

> *Zhongguo Lidai Buren Zhuan* (《中国历代卜人传》), disusun oleh Yuan Shushan (袁树珊), ialah himpunan biografi tokoh ramalan, astrologi dan fisiognomi dalam sejarah China. Projek ini berdasarkan **edisi bahasa Cina Ringkas, susunan mendatar, disemak oleh Shushu Xichuanzhai (术数西川斋, 2026-12-18, 1,487 halaman PDF)** dan menukar buku ini daripada sekadar *boleh dibaca* kepada lapisan data terbuka yang *boleh dicari, dikira, disahkan dan terus berkembang*.

Ini bukan e-buku yang berhenti pada imbasan. Ini set data terbuka yang benar-benar berguna: di web anda boleh mencari mengikut nama, daerah, dinasti, label bidang asal atau tajuk kitab yang dipetik; di luar web tersedia SQLite / CSV / JSON untuk penyelidikan, visualisasi dan pembangunan lanjut. Setiap rekod tokoh, tempat dan kitab dipautkan semula ke halaman fizikal dalam edisi tersemak.

---

## Mengapa projek ini wujud

**Buku ini sendiri masih jauh daripada lengkap.** Yuan Shushan mengambil masa bertahun-tahun menyusun *Zhongguo Lidai Buren Zhuan*, tetapi gazetier tempatan dan sumber yang digunakan berhenti pada pertengahan zaman Republik, dan liputan geografinya masih belum menyeluruh. Banyak tokoh dalam gazetier tempatan belum muncul, dan hampir satu abad selepas itu masih kosong. Buku ini ialah draf pertama sebuah peta, bukan garisan penamat.

**Bidang ini wajar diberi perhatian serius.** Dalam masyarakat China tradisional, seni ramalan — pemerhatian astronomi, ramalan tulang dan milfoil, pemilihan tarikh, fisiognomi — ialah sebahagian daripada ilmu dan kehidupan. Daripada berdebat dengan khabar angin dan salah faham, lebih baik memaparkan tokoh sebenar, tempat asal, guru, karya dan sumber rujukan untuk diperiksa sesiapa sahaja. Boleh disemak dan disahkan itu sendiri ialah hujah paling kuat.

**Hanya dengan terbuka ia boleh terus subur.** Seorang tidak mampu menyemak semuanya, satu generasi juga tidak akan selesai. Dengan menerbitkan skema data, konvensyen medan dan skrip binaan, penyumbang kemudian boleh menambah tokoh daripada gazetier, sejarah dinasti dan teks ramalan di atas asas yang sama, tanpa bermula dari sifar.

## Apa yang boleh anda lakukan

- **Carian rentas Tradisional / Ringkas**: satu kotak carian menerima aksara Tradisional, Ringkas, varian dan sebarang rentetan; istilah dipisahkan ruang sebagai DAN. Cari nama, nama kehormatan, daerah, nama tempat moden, dinasti, label bidang asal dan tajuk kitab. Padanan nama tepat diutamakan; 1,614 rekod tokoh dengan nama kehormatan mendapat alias carian (`nama kehormatan`, `nama keluarga + nama kehormatan`) — contohnya «张星元» terus menemui 张世宝.
- **Semak mengikut tempat**: 26 wilayah dan 930 lokaliti, dari wilayah ke daerah. Halaman daerah menyertakan alias lama dan moden (cth. 江宁县 → 南京, 南京市, 江宁区), serta pengenalan geografi asal dan senarai tokoh. Rekod daripada mukadimah, biografi wanita, rahib dan pertapa, tambahan serta bahagian tanpa nama daerah telah ditetapkan satu per satu kepada wilayah/daerah: 3,434 orang mempunyai wilayah dan daerah khusus; 4 orang hanya wilayah («daerah tidak diketahui»); 5 orang tiada petunjuk («asal tidak diketahui»). Tajuk bab tidak digunakan sebagai tempat, dan nama daerah tidak direka.
- **Cari mengikut label asal dan kitab**: 40 istilah bidang asal daripada lajur «擅长术数» jadual akhir (dikekalkan verbatim, tanpa normalisasi) dan 1,368 tajuk kitab yang dipetik. Halaman kitab menyenaraikan tokoh berkaitan dan bilangan petikan, serta membezakan bibliografi asal daripada tajuk tambahan teks utama.
- **Jejaki setiap butiran**: tiga jenis sumber — biografi utama, sebutan dalam teks, jadual akhir. Panel di tengah memaparkan teks asal, nama kehormatan, jawatan, label asal dan petikan, dengan pautan sekali klik ke halaman PDF berkenaan. Label janaan mesin, baris sumber Markdown dan tajuk kitab yang diandaikan tidak dipaparkan.
- **Borang pembetulan sekali klik**: setiap tokoh, kitab dan lokaliti mempunyai butang «糾错 / 存疑» (Pembetulan / Keraguan) yang mengisi ID rekod, petikan, halaman dan URL secara automatik. Pilih jenis masalah, tambah nota, salin laporan berstruktur dan tampal ke akaun WeChat «术数西川斋» atau buka GitHub Issue — tanpa log masuk dan tanpa backend.
- **Sedia luar talian**: `index.html` mengandungi semua data. Kekalkan struktur folder dan klik dua kali; tiada pelayan atau internet diperlukan.
- **Data berasingan daripada antara muka**: selain pelayar, tersedia SQLite (11 jadual), CSV dan JSON untuk statistik, peta, graf pengetahuan dan projek lain.
- **Dokumentasi berbilang bahasa**: README tersedia dalam Cina Ringkas, Inggeris, Jepun, Korea, Perancis, Sepanyol, Melayu dan Thai.

## Pratonton antara muka

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="Halaman utama carian" width="100%">
  </a>
</p>

<p align="center"><sub>Halaman utama: bar carian melekit · lejar statistik Archive Index · indeks label bidang asal · taburan geografi</sub></p>

Antara muka menggunakan bahasa reka bentuk **Editorial Archive**: latar kertas suam, navigasi tulang buku dakwat hitam, aksen merah sinabar dan hijau pain, tanpa kad bersudut bulat, bayang atau gradien; maklumat disusun dengan garis halus, nombor dan baris gaya lejar. Spesifikasi penuh dalam [`DESIGN.md`](DESIGN.md) (Cina).

## Data sepintas lalu

**Binaan semasa: 2026-12-19** (semua angka dijana daripada pangkalan data yang sama dengan laman web)

| Penunjuk | Nilai | Nota |
|---|---:|---|
| Rekod tokoh | 3,443 | 2,636 biografi utama + 24 sebutan dalam teks + 783 entri jadual akhir |
| Nama unik | 3,416 | Nyahpendua antara teks utama dan jadual akhir |
| Indeks nama teks utama | 2,660 | 2,636 entri berasingan + 24 sebutan dalam teks |
| Entri jadual akhir | 783 | 780 nama unik |
| Petikan | 2,619 | Dihurai daripada teks utama dan jadual akhir |
| Baris petikan | 2,125 | 2,114 dipautkan; 11 baris terasing dikekalkan |
| Kitab dipetik | 1,368 | 917 tajuk unik daripada bibliografi asal + 451 tambahan teks utama; 1,084 mempunyai petikan |
| Lokaliti | 930 | 26 wilayah; 3,434 tokoh ada wilayah + daerah, 4 wilayah sahaja, 5 tidak diketahui |
| Label bidang asal | 40 | Istilah verbatim lajur «擅长术数»; 865 baris tokoh–label |
| PDF tersemak | 1,487 halaman | Halaman fizikal = halaman cetak + 48 |

Statistik penuh dan checksum SHA-256: [`data/stats.json`](data/stats.json).

## Mula pantas

### 1. Buka secara setempat (luar talian)

Semua data telah disematkan dalam repositori awam. Kekalkan struktur folder dan klik dua kali `index.html`; tiada pelayan atau rangkaian diperlukan. Jika `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf` ada secara setempat, pautan PDF menggunakan laluan relatif setempat; jika tidak, pautan pergi ke edisi tersemak dalam talian.

> Untuk mengekalkan saiz dan mengawal pendedahan hak cipta, repositori awam **tidak menyertakan** PDF tersemak atau teks sumber penuh `source/全书.md`. Kedua-duanya tersenarai dalam `.gitignore`.

### 2. Terbitkan ke GitHub Pages

Seluruh repositori ialah laman statik: `index.html` berada di akar dan tidak memerlukan backend.

1. Fork repositori ini;
2. Pergi ke **Settings → Pages → Build and deployment**;
3. Pilih Source **Deploy from a branch**, Branch `main` / `(root)`, kemudian simpan;
4. Tunggu binaan Pages selesai.

> Untuk menukar URL PDF dalam talian, ubah `PDF_URL` dalam `source/page_template.html` dan jalankan semula `build_web.py`.

### 3. Query dengan SQLite

Pangkalan data utama ialah [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite), dengan 11 jadual. Contoh untuk daerah Jiangning, Jiangsu:

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

Definisi medan, enumerasi dan konvensyen statistik: [`data/数据字典.md`](data/数据字典.md) (Cina).

## Struktur repositori

```text
中国历代卜人传_开源数据库/
├── index.html                   # Laman carian luar talian (data disemat, ~4.3 MiB)
├── README.md                    # Cina Ringkas (lalai)
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # Bahasa reka bentuk dan komponen
├── CONTRIBUTING.md              # Panduan menyumbang
├── CITATION.cff                 # Metadata sitasi
├── LICENSE
├── docs/
│   ├── cover.png                # Imej utama README
│   ├── screenshot.png           # Tangkapan skrin halaman utama
│   ├── wechat-qr.jpg            # Kod QR WeChat pengarang
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # Templat Issue pembetulan / keraguan
├── data/
│   ├── 卜人传数据库.sqlite      # Pangkalan data utama (11 jadual)
│   ├── web_data.json            # Data disemat ke laman web
│   ├── stats.json               # Statistik dan checksum SHA-256
│   ├── 数据字典.md              # Kamus data (Cina)
│   ├── 人物.csv                 # 3,443 rekod tokoh
│   ├── 文内提及.csv             # 24 sebutan dalam teks
│   ├── 篇章.csv
│   ├── 地域.csv                 # 930 lokaliti
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # Hurai sumber + sahkan halaman PDF → SQLite / CSV / JSON
    ├── locality_overrides.py    # Jadual penetapan lokaliti bagi rekod tanpa wilayah/daerah
    ├── page_template.html       # Templat laman carian (placeholder __WEB_DATA__)
    └── build_web.py             # Suntik data ke index.html
```

> Tidak termasuk dalam repositori awam: `book/` (PDF tersemak) dan `source/全书.md` (teks sumber bertanda). Kedua-duanya hanya diperlukan untuk binaan semula penuh dari awal; melihat laman, query data atau deploy Pages tidak memerlukannya.

## Model data

Pangkalan data dihurai daripada `source/全书.md` bertanda dan mempunyai 11 jadual:

| Jadual | Fungsi |
|---|---|
| `persons` | 3,443 rekod; awalan `uid`: `B` (teks utama), `M` (sebutan dalam teks), `T` (jadual akhir); mengandungi `courtesy` (nama kehormatan asal) dan `search_aliases` (alias carian) |
| `person_specialties` | Tokoh × label verbatim jadual akhir, 865 baris; label dikekalkan seperti asal (相人, 星命, 奇遁…) |
| `provinces` / `locations` | 26 wilayah / 930 lokaliti; nama Tradisional, alias, pengenalan sejarah dan halaman |
| `passages` | 2,619 petikan; jilid, tajuk, teks dan halaman mula |
| `works` | 1,368 tajuk dipetik; kategori, susunan bibliografi, alias dan bilangan petikan |
| `citations` / `citation_works` / `table_works` | Baris petikan dan pautan teks/jadual kepada kitab |
| `inline_mentions` | Konteks dan halaman bagi 24 sebutan dalam teks |
| `metadata` | Tajuk, edisi, halaman PDF, offset halaman, SHA-256 sumber dan PDF |

```mermaid
flowchart LR
  A["source/全书.md<br>teks sumber bertanda"] --> B["build_database.py"]
  B --> C[("SQLite · 11 jadual")]
  B --> D["Eksport CSV / JSON"]
  B --> E["stats.json<br>statistik & checksum"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>laman luar talian"]
```

## Bina semula dan kembangkan

Keperluan: Python 3.10+, `pymupdf` (Fitz) dan `opencc-python-reimplemented`.

```powershell
# Jalankan dari akar repositori; di Windows PowerShell gunakan output UTF-8
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py` membaca `source/全书.md` dan PDF tersemak di bawah `book/` (kedua-duanya perlu disediakan setempat), kemudian menjana semula semua SQLite / CSV / JSON di `data/` serta `stats.json`.
- `build_web.py` menyuntik `data/web_data.json` ke `source/page_template.html` untuk menghasilkan `index.html`.
- Untuk perubahan antara muka sahaja, sunting `source/page_template.html` dan jalankan `build_web.py` semula; jika logik penghuraian berubah, jalankan kedua-duanya dan semak `data/stats.json`.
- Checksum semasa: sumber SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e`; PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`.

## Peta jalan

Projek ini tidak mahu berhenti pada «satu buku didigitalkan», tetapi menjadi arkib awam jangka panjang:

- [x] Strukturkan edisi tersemak dan terbitkan laman carian luar talian
- [x] Tetapkan lokaliti 184 rekod dan gabungkan daerah berganda; semua tokoh yang boleh disahkan mempunyai wilayah/daerah
- [x] Borang pembetulan berstruktur sekali klik, templat Issue GitHub dan laluan maklum balas akaun WeChat
- [x] README berbilang bahasa (8 bahasa)
- [ ] Tambah tokoh daripada gazetier tempatan, sejarah dinasti dan teks ramalan yang belum diliputi
- [ ] Isi kekosongan pertengahan zaman Republik hingga kini (hampir satu abad)
- [ ] Evolusi lengkap toponim sejarah dan padanan nama moden
- [ ] Semakan manual tajuk kitab varian dan penggabungan koleksi
- [ ] API JSON statik berversi dan pelepasan data berkala
- [ ] Log semakan komuniti yang boleh dijejak dan notis gabungan berkala
- [ ] Antara muka carian bahasa Inggeris dan pengantarabangsaan UI

## Menyumbang

Issue dan Pull Request dialu-alukan, terutamanya dalam empat bidang:

1. **Biografi baharu**: tokoh daripada gazetier, sejarah dinasti atau teks ramalan yang tiada dalam edisi ini — sertakan sumber, edisi dan halaman;
2. **Varian teks dan salah cetak**: berikan teks asal, bukti saksi dan cadangan pembetulan; jangan ubah berdasarkan cerita tangan kedua;
3. **Halaman dan petikan**: sahkan padanan halaman fizikal PDF dengan rujukan kitab;
4. **Penggabungan dan toponim**: tajuk varian bagi kitab yang sama, alias lama/moden dan sejarah daerah.

Baca [`CONTRIBUTING.md`](CONTRIBUTING.md) (Cina) dahulu. Jangan sunting terus `index.html` atau fail janaan di bawah `data/`; ubah sumber, templat atau skrip binaan kemudian bina semula.

### Pembetulan dalam laman (pembaca umum)

Tiada akaun GitHub diperlukan: buka mana-mana tokoh, kitab atau lokaliti → klik «纠错 / 存疑» → pilih jenis masalah dan tambah nota → «一键复制反馈内容» (salin maklum balas) → tampal ke dalam e-mel kepada [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com), atau ke akaun WeChat «术数西川斋», atau buka GitHub Issue. **E-mel ialah saluran pilihan untuk maklum balas semakan.** Borang menghasilkan teks berstruktur seperti:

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

Laman ini statik sepenuhnya dan tidak mengumpul atau menyimpan data borang; salinan berlaku dalam pelayar. Penyumbang sumber terbuka boleh menggunakan templat Issue GitHub «勘误与建议».

## Kata kunci

**Bahasa Melayu**: ramalan Cina, astrologi Cina, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomansi, fisiognomi, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, sejarah China, pangkalan data biografi, prosopografi, kemanusiaan digital, data terbuka, SQLite, laman statik.

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

## Hubungi / Maklum Balas Semakan & Sokongan

Projek ini disusun dan diselenggara oleh **术数西川斋** (Shushu Xichuanzhai). Pertanyaan tentang data, semakan, kerjasama atau penggunaan semula dialu-alukan — terutamanya data gazetier tempatan daripada pelbagai wilayah dan daerah.

### Maklum Balas Semakan (E-mel Diutamakan)

Untuk pembetulan, ralat atau tambahan, **sila e-mel kepada [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com) jika boleh**. Sertakan UID atau nama rekod, nombor halaman, bukti sumber dan cadangan perubahan. Butang «纠错 / 存疑» di laman menghasilkan teks berstruktur yang boleh ditampal terus ke dalam e-mel.

Saluran lain:

- **Akaun rasmi WeChat**: `术数西川斋` (tinggalkan mesej selepas mengikuti)
- **GitHub Issues**: [buka isu](https://github.com/westernwaterfall/burenzhuan/issues) (sesuai untuk perbincangan awam dan jejak versi)
- **WeChat**: `westernwaterfall` (nyatakan tujuan secara ringkas, cth. «data Burenzhuan»)

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="Kod QR WeChat Shushu Xichuanzhai" width="180">
</p>

**Data gazetier tempatan dialu-alukan**: petunjuk dan petikan daripada gazetier mana-mana wilayah atau daerah amat dialu-alukan. Sesiapa yang memberikan petunjuk boleh dipercayai yang disahkan dan dimasukkan **akan ditambah namanya ke dalam senarai penghargaan** (nyatakan jika ingin kekal tanpa nama).

### Sokong Projek (Afdian)

Jika projek ini membantu anda, anda dialu-alukan menyokongnya melalui Afdian (爱发电). Sumbangan digunakan untuk penyelenggaraan pelayan dan kerja harian projek. Terima kasih atas setiap sokongan.

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="Afdian: Xichuanzhai" width="220">
</p>

## Penghargaan dan lesen

### Senarai Penghargaan

> Dikemas kini berterusan; petunjuk boleh dipercayai yang disahkan dan dimasukkan akan disenaraikan di sini.

| Penyumbang | Sumbangan |
|---|---|
| 凨镝 | Menyediakan salinan buku yang jelas, membolehkan semakan halaman demi halaman |

- **Teks sumber**: *Zhongguo Lidai Buren Zhuan* oleh Yuan Shushan (袁树珊).
- **Edisi tersemak**: edisi Cina Ringkas, susunan mendatar, oleh 术数西川斋 (2026-12-18).
- **Data dan dokumentasi** (`data/`, `docs/`, `README.md`, dll.): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
- **Skrip binaan dan templat web** (`source/`): [MIT License](LICENSE);
- **Teks asal dan PDF tersemak**: tidak diedarkan dalam repositori awam ini. Pengguna perlu menyemak status hak yang mungkin terpakai dan mematuhi undang-undang. Semasa menggunakan semula atau menerbitkan set data terbitan, kekalkan sumber, kredit penyunting (术数西川斋校对), tarikh versi dan penghargaan kepada penyedia salinan jelas.

Sitasi cadangan (metadata penuh dalam [`CITATION.cff`](CITATION.cff)):

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>Melihat · Meramal · Membaca wajah — mengembalikan sumber kepada ilmu awam.</sub></p>
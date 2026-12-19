<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · Base de données ouverte" width="100%">
</p>

<h1 align="center">Biographies des devins chinois à travers les âges</h1>

<p align="center"><strong>中国历代卜人传 · Base de données ouverte</strong><br>
Cinq mille ans d’astronomes, de devins et de physionomistes chinois — de l’Antiquité à la République — transformés en données ouvertes interrogeables, vérifiables, téléchargeables et enrichissantes.</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <strong>Français</strong> · <a href="README.es.md">Español</a> · <a href="README.ms.md">Bahasa Melayu</a> · <a href="README.th.md">ไทย</a>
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
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>Recherche en ligne</strong></a> ·
  <a href="data/"><strong>Télécharger les données</strong></a> ·
  <a href="data/数据字典.md"><strong>Dictionnaire des données</strong></a> (chinois) ·
  <a href="CONTRIBUTING.md"><strong>Contribuer</strong></a> (chinois) ·
  <a href="#contact">Contact</a>
</p>

> *Zhongguo Lidai Buren Zhuan* (《中国历代卜人传》), compilé par Yuan Shushan (袁树珊), est un répertoire biographique des devins, astrologues et physionomistes de l’histoire chinoise. Ce projet s’appuie sur **l’édition en chinois simplifié, composée horizontalement et relue par Shushu Xichuanzhai (术数西川斋, 2026-12-18, 1 487 pages PDF)**. Il fait passer ce livre du statut de simple ouvrage lisible à celui de couche de données ouvertes : interrogeable, quantifiable, vérifiable et extensible.

Ce n’est pas un livre numérisé qui s’arrête à la page scannée, mais un jeu de données réellement utilisable : le web permet de chercher par nom, comté, dynastie, étiquette métier d’origine ou titre cité ; SQLite / CSV / JSON permettent l’analyse, la visualisation et le développement. Chaque personne, localité ou œuvre renvoie à la page physique correspondante de l’édition relue.

---

## Pourquoi ce projet

**Le livre est encore un chantier.** Yuan Shushan a consacré des années à compiler *Zhongguo Lidai Buren Zhuan*, mais les gazetiers locaux et les sources mobilisés s’arrêtent au milieu de la période républicaine, et la couverture géographique reste incomplète. Beaucoup de figures mentionnées dans les gazetiers n’ont pas encore refait surface, et près d’un siècle d’histoire postérieure demeure vide. Ce livre est une première esquisse de carte, pas un aboutissement.

**Ce métier mérite d’être pris au sérieux.** Dans la société chinoise traditionnelle, la divination et les arts associés — observation astronomique, tirage au sort, choix des dates, physiognomonie — faisaient partie des savoirs et de la vie quotidienne. Plutôt que d’opposer des arguments aux rumeurs et aux malentendus, ce projet expose des personnes réelles, leurs origines, leurs maîtres, leurs œuvres et leurs sources bibliographiques : que chacun puisse vérifier est en soi l’argument le plus fort.

**L’ouverture est la condition de la durée.** Une personne ne peut pas tout relire, une génération non plus. En publiant le schéma, les conventions de champs et les scripts de construction, les contributeurs suivants pourront ajouter des figures issues des gazetiers, des histoires dynastiques et des textes de divination sur la même base, sans repartir de zéro.

## Ce que vous pouvez faire

- **Recherche transcrite traditionnel / simplifié** : un seul champ accepte les caractères traditionnels, simplifiés, variantes et toute chaîne ; les termes séparés par des espaces sont combinés en ET. On peut chercher un nom, un prénom de courtoisie, un comté, un toponyme moderne, une dynastie, une étiquette métier d’origine ou un titre cité. Les correspondances exactes de nom passent en premier ; 1 614 notices avec prénom de courtoisie reçoivent des alias de recherche (`prénom de courtoisie`, `nom + prénom de courtoisie`) — par exemple « 张星元 » retrouve 张世宝.
- **Parcourir par lieu** : 26 provinces et 930 localités, de la province au comté. Chaque comté porte des alias anciens et modernes (ex. 江宁县 → 南京, 南京市, 江宁区) et conserve la notice géographique d’origine et la liste des personnes. Les notices du début du livre, des femmes, des moines et reclus, des addenda ou des sections sans nom de comté ont été rattachées une par une à une province et à un comté : 3 434 personnes ont une province et un comté précis ; 4 ne sont identifiées que par leur province (« comté inconnu ») ; 5 n’ont aucun indice de lieu (« origine inconnue »). Aucun titre de chapitre n’est utilisé comme lieu, aucun comté n’est inventé.
- **Chercher par étiquettes d’origine et œuvres** : 40 termes métiers d’origine du tableau final *Buren Biao* (conservés tels quels, sans normalisation) et 1 368 titres d’œuvres citées. La fiche d’une œuvre indique les personnes associées et le nombre de citations, en distinguant la bibliographie d’origine des titres ajoutés depuis le texte.
- **Tracer chaque notice** : trois types de source — biographie principale, mention dans le texte, tableau final. Un panneau centré affiche le texte original, le prénom de courtoisie, la fonction, l’étiquette d’origine et les citations, avec un lien vers la page PDF correspondante. Les étiquettes générées par machine, les lignes de source Markdown et les titres déduits ne sont pas affichés.
- **Formulaire de correction en un clic** : chaque personne, œuvre ou localité dispose du bouton « 糾错 / 存疑 » (Correction / Doute) qui préremplit l’identifiant, l’extrait, la page et l’URL. Choisissez un type de problème, ajoutez une note, copiez un rapport structuré et collez-le dans le compte WeChat « 术数西川斋 » ou ouvrez une issue GitHub — sans connexion ni backend.
- **Utilisable hors ligne** : `index.html` contient toutes les données. Conservez l’arborescence et double-cliquez : aucun serveur ni réseau n’est nécessaire.
- **Données séparées de l’interface** : SQLite (11 tables), CSV et JSON sont fournis pour les statistiques, la cartographie, les graphes de connaissances et tout autre usage.
- **Documentation multilingue** : README disponible en chinois simplifié, anglais, japonais, coréen, français, espagnol, malais et thaï.

## Aperçu de l’interface

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="Page d’accueil du site de recherche" width="100%">
  </a>
</p>

<p align="center"><sub>Accueil : barre de recherche fixe · registre Archive Index · index des étiquettes d’origine · répartition géographique</sub></p>

L’interface suit le langage **Editorial Archive** : fond papier chaud, navigation dos de livre à l’encre noire, accents vermillon et vert pin, sans cartes arrondies, ombres ni dégradés ; l’information est structurée par filets fins, numérotation et lignes de registre. Voir [`DESIGN.md`](DESIGN.md) (chinois) pour le cahier des charges complet.

## Données en un coup d’œil

**Version actuelle : 2026-12-19** (tous les chiffres proviennent de la même base que le site)

| Indicateur | Valeur | Notes |
|---|---:|---|
| Notices de personnes | 3 443 | 2 636 biographies principales + 24 mentions dans le texte + 783 entrées du tableau final |
| Noms uniques | 3 416 | Dédupliqués entre texte principal et tableau final |
| Index nominal du texte | 2 660 | 2 636 entrées autonomes + 24 mentions dans le texte |
| Entrées du tableau final | 783 | 780 noms uniques |
| Passages | 2 619 | Extraits du texte principal et du tableau final |
| Lignes de citation | 2 125 | 2 114 rattachées ; 11 lignes isolées conservées |
| Œuvres citées | 1 368 | 917 titres uniques de la bibliographie d’origine + 451 ajoutés depuis le texte ; 1 084 avec citations |
| Localités | 930 | 26 provinces ; 3 434 personnes avec province + comté, 4 province seule, 5 inconnues |
| Étiquettes métiers d’origine | 40 | Termes verbatim de la colonne « 擅长术数 » ; 865 lignes personne-étiquette |
| PDF relu | 1 487 pages | Page physique = page imprimée + 48 |

Statistiques complètes et empreintes SHA-256 : [`data/stats.json`](data/stats.json).

## Démarrage rapide

### 1. Ouvrir localement (hors ligne)

Toutes les données sont intégrées au dépôt public. Conservez l’arborescence et double-cliquez sur `index.html` ; aucun serveur ni connexion n’est requis. Si `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf` est présent localement, les liens PDF utilisent le chemin relatif local ; sinon ils pointent vers l’édition relue en ligne.

> Pour limiter le volume et l’exposition des droits, le dépôt public **ne contient pas** le PDF relu ni le texte source complet `source/全书.md`. Les deux figurent dans `.gitignore`.

### 2. Publier sur GitHub Pages

Le dépôt entier est un site statique : `index.html` se trouve à la racine, sans backend.

1. Forkez ce dépôt ;
2. **Settings → Pages → Build and deployment** ;
3. Source : **Deploy from a branch** ; Branch : `main` / `(root)` ; enregistrez ;
4. Attendez la fin du déploiement Pages.

> Pour changer l’URL PDF en ligne, modifiez `PDF_URL` dans `source/page_template.html` puis relancez `build_web.py`.

### 3. Interroger avec SQLite

La base principale est [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite), avec 11 tables. Exemple pour le comté de Jiangning (Jiangsu) :

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

Définitions des champs, énumérations et conventions de calcul : [`data/数据字典.md`](data/数据字典.md) (chinois).

## Arborescence du dépôt

```text
中国历代卜人传_开源数据库/
├── index.html                   # Site de recherche hors ligne (données intégrées, ~4,3 Mio)
├── README.md                    # Chinois simplifié (par défaut)
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # Langage de design et composants
├── CONTRIBUTING.md              # Guide de contribution
├── CITATION.cff                 # Métadonnées de citation
├── LICENSE
├── docs/
│   ├── cover.png                # Bannière du README
│   ├── screenshot.png           # Capture de la page d’accueil
│   ├── wechat-qr.jpg            # QR code WeChat de l’auteur
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # Modèle d’issue correction / doute
├── data/
│   ├── 卜人传数据库.sqlite      # Base principale (11 tables)
│   ├── web_data.json            # Données intégrées au site
│   ├── stats.json               # Statistiques et empreintes SHA-256
│   ├── 数据字典.md              # Dictionnaire des données (chinois)
│   ├── 人物.csv                 # 3 443 notices de personnes
│   ├── 文内提及.csv             # 24 mentions dans le texte
│   ├── 篇章.csv
│   ├── 地域.csv                 # 930 localités
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # Analyse du texte + vérification des pages PDF → SQLite / CSV / JSON
    ├── locality_overrides.py    # Rattachement manuel des notices sans province/comté
    ├── page_template.html       # Modèle du site (placeholder __WEB_DATA__)
    └── build_web.py             # Injecte les données dans index.html
```

> Non inclus dans le dépôt public : `book/` (PDF relu) et `source/全书.md` (texte source annoté). Ils ne sont nécessaires que pour une reconstruction complète depuis zéro ; consulter le site, interroger les données ou déployer Pages n’en a pas besoin.

## Modèle de données

La base est obtenue à partir de `source/全书.md` annoté et comporte 11 tables :

| Table | Rôle |
|---|---|
| `persons` | 3 443 notices ; préfixe `uid` : `B` (texte principal), `M` (mention dans le texte), `T` (tableau final) ; contient `courtesy` (prénom de courtoisie d’origine) et `search_aliases` (alias de recherche) |
| `person_specialties` | Personne × étiquette métier verbatim du tableau final, 865 lignes ; libellés conservés tels quels (相人, 星命, 奇遁…) |
| `provinces` / `locations` | 26 provinces / 930 localités ; noms traditionnels, alias, notices historiques et pages |
| `passages` | 2 619 passages ; volume, titre, texte et page de départ |
| `works` | 1 368 titres cités ; catégorie, ordre bibliographique, alias et nombre de citations |
| `citations` / `citation_works` / `table_works` | Lignes de citation et liens texte/tableau vers les œuvres |
| `inline_mentions` | Contexte et page des 24 mentions dans le texte |
| `metadata` | Titre, édition, pages PDF, décalage de pagination, SHA-256 du texte source et du PDF |

```mermaid
flowchart LR
  A["source/全书.md<br>texte source annoté"] --> B["build_database.py"]
  B --> C[("SQLite · 11 tables")]
  B --> D["Exports CSV / JSON"]
  B --> E["stats.json<br>statistiques et empreintes"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>site hors ligne"]
```

## Reconstruction et développements

Prérequis : Python 3.10+, `pymupdf` (Fitz) et `opencc-python-reimplemented`.

```powershell
# À exécuter à la racine du dépôt ; sortie UTF-8 conseillée sous Windows PowerShell
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py` lit `source/全书.md` et le PDF relu sous `book/` (à fournir localement), puis régénère tous les fichiers SQLite / CSV / JSON de `data/` ainsi que `stats.json`.
- `build_web.py` injecte `data/web_data.json` dans `source/page_template.html` pour produire `index.html`.
- Pour une modification d’interface, modifiez `source/page_template.html` et relancez seulement `build_web.py` ; pour la logique d’analyse, relancez les deux scripts et vérifiez `data/stats.json`.
- Empreintes actuelles : source SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e` ; PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`.

## Feuille de route

Le projet ne s’arrête pas à « un livre numérisé » : c’est une archive publique de long terme.

- [x] Structurer l’édition relue et publier le site de recherche hors ligne
- [x] Rattacher 184 notices à une province/comté et fusionner les entrées de comté en double ; chaque personne est située quand c’est vérifiable
- [x] Formulaire de correction structuré en un clic, modèle d’issue GitHub et retour via compte WeChat
- [x] README multilingue (8 langues)
- [ ] Ajouter les figures des gazetiers, histoires dynastiques et textes de divination non couverts
- [ ] Combler le vide du milieu de la période républicaine à nos jours (près d’un siècle)
- [ ] Évolution complète des toponymes historiques et correspondance avec les noms modernes
- [ ] Révision manuelle des titres variantes et des regroupements de collections
- [ ] API JSON statique versionnée et livraisons périodiques de données
- [ ] Journal des révisions communautaires traçable et avis de fusion réguliers
- [ ] Interface de recherche en anglais et internationalisation de l’UI

## Contribuer

Les Issues et Pull Requests sont bienvenues, en particulier sur quatre axes :

1. **Nouvelles biographies** : figures de gazetiers, histoires dynastiques ou textes de divination absentes de cette édition — indiquez la source, l’édition et la page ;
2. **Variantes et coquilles** : fournissez le texte source, la preuve du témoin et la correction proposée ; pas de correction sur simple récit secondaire ;
3. **Pages et citations** : vérifier la correspondance entre pages physiques du PDF et références bibliographiques ;
4. **Fusion et toponymes** : titres variantes d’une même œuvre, alias anciens/modernes, histoire des comtés.

Lisez d’abord [`CONTRIBUTING.md`](CONTRIBUTING.md) (chinois). Ne modifiez pas directement `index.html` ni les fichiers générés sous `data/` ; modifiez la source, le modèle ou les scripts puis régénérez.

### Corrections depuis le site (lecteurs)

Aucun compte GitHub nécessaire : ouvrez une fiche personne, œuvre ou localité → cliquez sur « 纠错 / 存疑 » → choisissez le type de problème et ajoutez une note → « 一键复制反馈内容 » (copier le retour) → collez le texte dans un e-mail à [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com), dans le compte WeChat « 术数西川斋 », ou ouvrez une issue GitHub. **L’e-mail est le canal privilégié pour les retours de relecture.** Le formulaire produit un texte structuré comme ci-dessous :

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

Le site est entièrement statique et ne collecte aucune donnée de formulaire ; la copie se fait dans le navigateur. Les contributeurs open source peuvent utiliser le modèle d’issue GitHub « 勘误与建议 ».

## Mots-clés

**Français** : divination chinoise, astrologie chinoise, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, géomancie, physiognomonie, Yi Jing, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, histoire chinoise, base de données biographique, prosopographie, humanités numériques, données ouvertes, SQLite, site statique.

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

## Contact / Retours de relecture et soutien

Projet compilé et maintenu par **术数西川斋** (Shushu Xichuanzhai). Échanges sur les données, la relecture ou la réutilisation bienvenus — les données de gazetiers locaux de différentes provinces et comtés sont particulièrement recherchées.

### Retours de relecture (e-mail privilégié)

Pour toute correction, erreur ou ajout, **merci d’écrire de préférence à [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com)**. Indiquez l’UID ou le nom de la fiche, la page, la source originale et la correction proposée. Le bouton « 纠错 / 存疑 » du site génère un texte structuré à coller directement dans le message.

Autres canaux :

- **Compte officiel WeChat** : `术数西川斋` (laisser un message après abonnement)
- **GitHub Issues** : [ouvrir une issue](https://github.com/westernwaterfall/burenzhuan/issues) (pour les échanges publics et l’historique des versions)
- **WeChat** : `westernwaterfall` (merci d’indiquer brièvement le motif, p. ex. « données Burenzhuan »)

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="QR code WeChat de Shushu Xichuanzhai" width="180">
</p>

**Appel aux données de gazetiers locaux** : les leads et citations issus des gazetiers de toute province ou comté sont vivement bienvenus. Toute personne fournissant des pistes fiables vérifiées et intégrées **sera ajoutée par son nom à la liste des remerciements** (précisez si vous préférez rester anonyme).

### Soutenir le projet (Afdian)

Si ce projet vous est utile, vous pouvez le soutenir via Afdian (爱发电). Les dons servent à l’hébergement du serveur et au travail quotidien sur le projet. Merci pour chaque soutien.

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="Afdian : Xichuanzhai" width="220">
</p>

## Remerciements et licence

### Liste des remerciements

> Mise à jour continue ; les pistes fiables vérifiées et intégrées seront ajoutées ici.

| Contributeur | Contribution |
|---|---|
| 凨镝 | Exemplaire clair du livre fourni, permettant la vérification page par page |

- **Texte source** : *Zhongguo Lidai Buren Zhuan* de Yuan Shushan (袁树珊).
- **Édition relue** : édition en chinois simplifié, composition horizontale, par 术数西川斋 (2026-12-18).
- **Données et documentation** (`data/`, `docs/`, `README.md`, etc.) : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ;
- **Scripts et modèle web** (`source/`) : [MIT License](LICENSE) ;
- **Texte original et PDF relu** : non distribués dans ce dépôt public. Les droits éventuels doivent être vérifiés par l’utilisateur, dans le respect des lois applicables. En cas de reprise ou de publication dérivée, conservez la source, la mention de l’éditeur (术数西川斋校对), la date de version et les remerciements au fournisseur de l’exemplaire lisible.

Citation suggérée (métadonnées complètes dans [`CITATION.cff`](CITATION.cff)) :

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>Observer · Diviner · Lire le visage — rendre les sources au savoir public.</sub></p>
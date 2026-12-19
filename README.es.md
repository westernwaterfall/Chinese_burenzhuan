<p align="center">
  <img src="docs/cover.png" alt="中国历代卜人传 · Base de datos abierta" width="100%">
</p>

<h1 align="center">Biografías de adivinos chinos a lo largo de las dinastías</h1>

<p align="center"><strong>中国历代卜人传 · Base de datos abierta</strong><br>
Cinco mil años de astrónomos, adivinos y fisonomistas chinos — de la Antigüedad a la República — convertidos en datos abiertos consultables, verificables, descargables y ampliables.</p>

<p align="center">
  <a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.fr.md">Français</a> · <strong>Español</strong> · <a href="README.ms.md">Bahasa Melayu</a> · <a href="README.th.md">ไทย</a>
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
  <a href="https://westernwaterfall.github.io/burenzhuan/"><strong>Búsqueda en línea</strong></a> ·
  <a href="data/"><strong>Descargar datos</strong></a> ·
  <a href="data/数据字典.md"><strong>Diccionario de datos</strong></a> (chino) ·
  <a href="CONTRIBUTING.md"><strong>Contribuir</strong></a> (chino) ·
  <a href="#contacto">Contacto</a>
</p>

> *Zhongguo Lidai Buren Zhuan* (《中国历代卜人传》), compilado por Yuan Shushan (袁树珊), es un repertorio biográfico de los adivinos, astrólogos y fisonomistas de la historia china. Este proyecto parte de la **edición en chino simplificado, compuesta horizontalmente y revisada por Shushu Xichuanzhai (术数西川斋, 2026-12-18, 1,487 páginas PDF)** y la convierte de un libro simplemente legible en una capa de datos abiertos: consultable, cuantificable, verificable y ampliable.

No es un libro escaneado que termina en la página digitalizada, sino un conjunto de datos realmente utilizable: en la web se busca por nombre, condado, dinastía, etiqueta original de oficio o título citado; SQLite / CSV / JSON permiten estadísticas, visualización y desarrollo posterior. Cada persona, localidad u obra enlaza con la página física correspondiente de la edición revisada.

---

## Por qué existe este proyecto

**El libro todavía tiene mucho camino por delante.** Yuan Shushan dedicó años a compilar *Zhongguo Lidai Buren Zhuan*, pero las gacetas locales y fuentes empleadas se detienen a mediados del período republicano y la cobertura geográfica dista mucho de ser completa. Muchas figuras registradas en gacetas locales aún no han salido a la luz, y casi un siglo posterior sigue en blanco. El libro es un primer borrador de mapa, no un punto final.

**Este oficio merece tomarse en serio.** En la sociedad china tradicional, la adivinación y las artes afines —observación astronómica, adivinación con milenrama, elección de fechas, fisonomía— formaban parte del saber y de la vida cotidiana. En lugar de discutir con rumores y malentendidos, este proyecto expone personas reales, sus lugares de origen, maestros, obras y fuentes bibliográficas para que cualquiera pueda verificarlas. Poder comprobarlo es, en sí mismo, el argumento más sólido.

**Solo abriéndolo puede crecer.** Una persona no puede revisarlo todo, ni una generación terminarlo. Al publicar el esquema, las convenciones de campos y los scripts de construcción, quienes vengan después podrán añadir figuras de gacetas locales, historias dinásticas y textos de adivinación sobre la misma base, sin empezar de cero.

## Qué puedes hacer

- **Búsqueda unificada tradicional / simplificado**: un solo campo acepta caracteres tradicionales, simplificados, variantes y cualquier cadena; los términos separados por espacios se combinan con Y. Busca nombres, nombres de cortesía, condados, topónimos modernos, dinastías, etiquetas originales de oficio y títulos citados. Las coincidencias exactas de nombre van primero; 1,614 registros con nombre de cortesía reciben alias de búsqueda (`nombre de cortesía`, `apellido + nombre de cortesía`), por ejemplo «张星元» localiza a 张世宝.
- **Navegar por lugar**: 26 provincias y 930 localidades, de provincia a condado. Cada condado incluye alias históricos y modernos (p. ej. 江宁县 → 南京, 南京市, 江宁区), la introducción geográfica original y la lista de personas. Los registros de preliminares, biografías femeninas, monjes y reclusos, apéndices o secciones sin nombre de condado se reasignaron uno a uno a provincia y condado: 3,434 personas tienen provincia y condado concretos; 4 solo provincia («condado desconocido»); 5 no tienen pista geográfica («origen desconocido»). No se usa el título de capítulo como lugar ni se inventan condados.
- **Explorar por etiquetas originales y obras**: 40 términos de oficio de la columna «擅长术数» del cuadro final (conservados tal cual, sin normalizar) y 1,368 títulos citados. La ficha de una obra muestra personas asociadas y número de citas, distinguiendo la bibliografía original de los títulos añadidos desde el texto.
- **Trazabilidad de cada ficha**: tres tipos de fuente —biografía principal, mención en el texto y cuadro final—. Un panel centrado muestra el texto original, el nombre de cortesía, el cargo, la etiqueta original y las citas, con salto de un clic a la página correspondiente del PDF. No se muestran etiquetas generadas por máquina, líneas de origen Markdown ni títulos inferidos.
- **Formulario de corrección en un clic**: cada persona, obra o localidad tiene un botón «糾错 / 存疑» (Corrección / Duda) que rellena el identificador, el extracto, la página y la URL. Elige el tipo de problema, escribe una nota, copia un informe estructurado y pégalo en la cuenta de WeChat «术数西川斋» o abre un Issue de GitHub, sin inicio de sesión ni backend.
- **Listo sin conexión**: `index.html` incorpora todos los datos. Conserva la estructura de carpetas y haz doble clic; no requiere servidor ni internet.
- **Datos separados de la interfaz**: además del navegador hay SQLite (11 tablas), CSV y JSON para estadísticas, mapas, grafos de conocimiento y otros proyectos.
- **Documentación multilingüe**: README en chino simplificado, inglés, japonés, coreano, francés, español, malayo y tailandés.

## Vista previa de la interfaz

<p align="center">
  <a href="https://westernwaterfall.github.io/burenzhuan/">
    <img src="docs/screenshot.png" alt="Página de inicio del buscador" width="100%">
  </a>
</p>

<p align="center"><sub>Inicio: barra de búsqueda fija · registro Archive Index · índice de etiquetas originales · distribución geográfica</sub></p>

La interfaz sigue el lenguaje **Editorial Archive**: fondo de papel cálido, navegación de lomo en negro tinta, acentos bermellón y verde pino, sin tarjetas redondeadas, sombras ni degradados; la información se organiza con líneas finas, numeración y filas de registro. Especificación completa en [`DESIGN.md`](DESIGN.md) (chino).

## Datos de un vistazo

**Compilación actual: 2026-12-19** (todas las cifras se generan desde la misma base de datos que el sitio)

| Indicador | Valor | Notas |
|---|---:|---|
| Registros de personas | 3,443 | 2,636 biografías principales + 24 menciones en el texto + 783 entradas del cuadro final |
| Nombres únicos | 3,416 | Deduplicados entre texto principal y cuadro final |
| Índice nominal del texto | 2,660 | 2,636 entradas independientes + 24 menciones en el texto |
| Entradas del cuadro final | 783 | 780 nombres únicos |
| Pasajes | 2,619 | Extraídos del texto principal y del cuadro final |
| Líneas de cita | 2,125 | 2,114 vinculadas; 11 líneas aisladas conservadas |
| Obras citadas | 1,368 | 917 títulos únicos de la bibliografía original + 451 añadidos desde el texto; 1,084 con citas |
| Localidades | 930 | 26 provincias; 3,434 personas con provincia + condado, 4 solo provincia, 5 sin datos |
| Etiquetas originales | 40 | Términos literales de la columna «擅长术数»; 865 filas persona-etiqueta |
| PDF revisado | 1,487 páginas | Página física = página impresa + 48 |

Estadísticas completas y resúmenes SHA-256: [`data/stats.json`](data/stats.json).

## Inicio rápido

### 1. Abrir en local (sin conexión)

Todos los datos están incorporados en el repositorio público. Conserva la estructura de carpetas y haz doble clic en `index.html`; no hace falta servidor ni conexión. Si `book/中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf` está presente en local, los enlaces PDF usan la ruta relativa local; si no, apuntan a la edición revisada en línea.

> Para limitar el tamaño y la exposición de derechos, el repositorio público **no incluye** el PDF revisado ni el texto fuente completo `source/全书.md`. Ambos están en `.gitignore`.

### 2. Publicar en GitHub Pages

Todo el repositorio es un sitio estático: `index.html` está en la raíz y no necesita backend.

1. Haz un fork del repositorio;
2. **Settings → Pages → Build and deployment**;
3. Source: **Deploy from a branch**; Branch: `main` / `(root)`; guarda;
4. Espera a que termine la compilación de Pages.

> Para cambiar la URL del PDF en línea, edita `PDF_URL` en `source/page_template.html` y vuelve a ejecutar `build_web.py`.

### 3. Consultar con SQLite

La base principal es [`data/卜人传数据库.sqlite`](data/卜人传数据库.sqlite), con 11 tablas. Ejemplo para el condado de Jiangning (Jiangsu):

```sql
SELECT uid, name, dynasty, province, county, page_physical
FROM persons
WHERE province = '江苏省'
  AND county = '江宁县'
ORDER BY source_type, page_physical
LIMIT 20;
```

Definiciones de campos, enumeraciones y convenciones estadísticas: [`data/数据字典.md`](data/数据字典.md) (chino).

## Estructura del repositorio

```text
中国历代卜人传_开源数据库/
├── index.html                   # Sitio de búsqueda sin conexión (datos integrados, ~4,3 MiB)
├── README.md                    # Chino simplificado (predeterminado)
├── README.en.md / .ja.md / .ko.md
├── README.fr.md / .es.md / .ms.md / .th.md
├── DESIGN.md                    # Lenguaje de diseño y componentes
├── CONTRIBUTING.md              # Guía de contribución
├── CITATION.cff                 # Metadatos de cita
├── LICENSE
├── docs/
│   ├── cover.png                # Cabecera del README
│   ├── screenshot.png           # Captura del buscador
│   ├── wechat-qr.jpg            # Código QR de WeChat del autor
│   └── afdian-qr.jpg            # Afdian / 爱发电 QR
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── correction.yml       # Plantilla de Issue de corrección / duda
├── data/
│   ├── 卜人传数据库.sqlite      # Base principal (11 tablas)
│   ├── web_data.json            # Datos integrados en la web
│   ├── stats.json               # Estadísticas y SHA-256
│   ├── 数据字典.md              # Diccionario de datos (chino)
│   ├── 人物.csv                 # 3,443 registros de personas
│   ├── 文内提及.csv             # 24 menciones en el texto
│   ├── 篇章.csv
│   ├── 地域.csv                 # 930 localidades
│   ├── 省份.csv
│   ├── 古籍.csv
│   ├── 出处标引.csv
│   ├── 术数分类.csv
│   └── 引用书目_原目.csv
└── source/
    ├── build_database.py        # Analiza la fuente + verifica páginas PDF → SQLite / CSV / JSON
    ├── locality_overrides.py    # Asignación manual de localidad para registros sin provincia/condado
    ├── page_template.html       # Plantilla del sitio (marcador __WEB_DATA__)
    └── build_web.py             # Inyecta los datos en index.html
```

> No incluidos en el repositorio público: `book/` (PDF revisado) y `source/全书.md` (texto fuente anotado). Solo hacen falta para reconstruir todo desde cero; ver el sitio, consultar datos o desplegar Pages no los requiere.

## Modelo de datos

La base se obtiene de `source/全书.md` anotado y tiene 11 tablas:

| Tabla | Función |
|---|---|
| `persons` | 3,443 registros; prefijos de `uid`: `B` (texto principal), `M` (mención en el texto), `T` (cuadro final); incluye `courtesy` (nombre de cortesía original) y `search_aliases` (alias de búsqueda) |
| `person_specialties` | Persona × etiqueta literal del cuadro final, 865 filas; etiquetas conservadas tal cual (相人, 星命, 奇遁…) |
| `provinces` / `locations` | 26 provincias / 930 localidades; nombres tradicionales, alias, reseñas históricas y páginas |
| `passages` | 2,619 pasajes; volumen, título, texto y página de inicio |
| `works` | 1,368 títulos citados; categoría, orden bibliográfico, alias y número de citas |
| `citations` / `citation_works` / `table_works` | Líneas de cita y vínculos texto/cuadro → obras |
| `inline_mentions` | Contexto y página de las 24 menciones en el texto |
| `metadata` | Título, edición, páginas PDF, desplazamiento de página, SHA-256 de fuente y PDF |

```mermaid
flowchart LR
  A["source/全书.md<br>texto fuente anotado"] --> B["build_database.py"]
  B --> C[("SQLite · 11 tablas")]
  B --> D["Exportaciones CSV / JSON"]
  B --> E["stats.json<br>estadísticas y hashes"]
  D --> F["build_web.py<br>+ page_template.html"]
  F --> G["index.html<br>sitio sin conexión"]
```

## Reconstrucción y desarrollo

Requisitos: Python 3.10+, `pymupdf` (Fitz) y `opencc-python-reimplemented`.

```powershell
# Ejecutar en la raíz del repositorio; en Windows PowerShell conviene salida UTF-8
$env:PYTHONIOENCODING = 'utf-8'
python source/build_database.py
python source/build_web.py
```

- `build_database.py` lee `source/全书.md` y el PDF revisado en `book/` (ambos deben aportarse en local) y regenera todos los SQLite / CSV / JSON de `data/` y `stats.json`.
- `build_web.py` inyecta `data/web_data.json` en `source/page_template.html` para generar `index.html`.
- Para cambios solo de interfaz, edita `source/page_template.html` y ejecuta solo `build_web.py`; si cambias el análisis, ejecuta ambos y verifica `data/stats.json`.
- Hashes actuales: fuente SHA-256 `23fa86e11160cd8bbbef4d8a99a04d7942b0bac8f3e4410ec43d68e920cb693e`; PDF SHA-256 `c9f1b11ee43a4661d2380ae3ad9730f38dd20ef38c2d81ab69e943643da3b62a`.

## Hoja de ruta

El proyecto no pretende quedarse en «un libro digitalizado», sino ser un archivo público de largo plazo:

- [x] Estructurar la edición revisada y publicar el buscador sin conexión
- [x] Reasignar 184 registros a provincia/condado y fusionar condados duplicados; toda persona verificable queda situada
- [x] Formulario estructurado de corrección en un clic, plantilla de Issue de GitHub y retorno por cuenta de WeChat
- [x] README multilingüe (8 idiomas)
- [ ] Añadir figuras de gacetas locales, historias dinásticas y textos de adivinación no cubiertos
- [ ] Cubrir el vacío desde mediados del período republicano hasta hoy (casi un siglo)
- [ ] Evolución completa de topónimos históricos y equivalencia con nombres modernos
- [ ] Revisión manual de títulos variantes y fusiones de colecciones
- [ ] API JSON estática versionada y entregas periódicas de datos
- [ ] Registro comunitario de revisiones trazable y avisos periódicos de fusión
- [ ] Interfaz de búsqueda en inglés e internacionalización de la UI

## Contribuir

Se agradecen Issues y Pull Requests, sobre todo en cuatro áreas:

1. **Nuevas biografías**: figuras de gacetas, historias dinásticas o textos de adivinación ausentes en esta edición; indica fuente, edición y página;
2. **Variantes y erratas**: aporta el texto original, la evidencia del testimonio y la corrección propuesta; evita cambios basados en relatos secundarios;
3. **Páginas y citas**: verificar la correspondencia entre páginas físicas del PDF y referencias bibliográficas;
4. **Fusiones y topónimos**: títulos variantes de una misma obra, alias antiguos/modernos e historia de los condados.

Lee primero [`CONTRIBUTING.md`](CONTRIBUTING.md) (chino). No edites directamente `index.html` ni los archivos generados en `data/`; modifica la fuente, la plantilla o los scripts y vuelve a generar.

### Correcciones desde el sitio (lectores)

No hace falta cuenta de GitHub: abre una ficha de persona, obra o localidad → pulsa «纠错 / 存疑» → elige el tipo de problema y añade una nota → «一键复制反馈内容» (copiar respuesta) → pega el texto en un correo a [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com), en la cuenta de WeChat «术数西川斋» o abre un Issue de GitHub. **El correo electrónico es el canal preferido para los comentarios de revisión.** El formulario genera un texto estructurado como este:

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

El sitio es completamente estático y no recopila ni guarda datos de formularios; la copia ocurre en el navegador. Los colaboradores de código abierto pueden usar la plantilla de Issue «勘误与建议».

## Palabras clave

**Español**: adivinación china, astrología china, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancia, fisonomía, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, historia china, base de datos biográfica, prosopografía, humanidades digitales, datos abiertos, SQLite, sitio estático.

**English**: Chinese divination, Chinese astrology, *Zhongguo Lidai Buren Zhuan*, Yuan Shushan, feng shui, geomancy, physiognomy, I Ching, Bazi, Zi Wei Dou Shu, Qimen Dunjia, Da Liu Ren, Chinese history, biographical database, prosopography, digital humanities, open data, SQLite, static site.

## Contacto / Comentarios de revisión y apoyo

Proyecto compilado y mantenido por **术数西川斋** (Shushu Xichuanzhai). Son bienvenidas las consultas sobre datos, revisión o reutilización, y en especial los datos de gacetas locales de distintas provincias y condados.

### Comentarios de revisión (correo preferido)

Para correcciones, errores o añadidos, **envía preferentemente un correo a [westernwaterfall@gmail.com](mailto:westernwaterfall@gmail.com)**. Incluye el UID o nombre del registro, la página, la fuente original y el cambio propuesto. El botón «纠错 / 存疑» del sitio genera un texto estructurado que puedes pegar directamente en el correo.

Otros canales:

- **Cuenta oficial de WeChat**: `术数西川斋` (deja un mensaje tras seguirla)
- **GitHub Issues**: [abrir un Issue](https://github.com/westernwaterfall/burenzhuan/issues) (para discusión pública e historial de versiones)
- **WeChat**: `westernwaterfall` (indica brevemente el motivo, p. ej. «datos de Burenzhuan»)

<p align="center">
  <img src="docs/wechat-qr.jpg" alt="Código QR de WeChat de Shushu Xichuanzhai" width="180">
</p>

**Se buscan datos de gacetas locales**: son muy bienvenidas las pistas y citas de gacetas locales de cualquier provincia o condado. Quien aporte pistas fiables que sean verificadas e incorporadas **será añadido por su nombre a la lista de agradecimientos** (indica si prefieres el anonimato).

### Apoyar el proyecto (Afdian)

Si este proyecto te resulta útil, puedes apoyarlo mediante Afdian (爱发电). Las donaciones se destinan al mantenimiento del servidor y al trabajo cotidiano del proyecto. Gracias por cada apoyo.

<p align="center">
  <img src="docs/afdian-qr.jpg" alt="Afdian: Xichuanzhai" width="220">
</p>

## Agradecimientos y licencia

### Lista de agradecimientos

> Actualización continua; las pistas fiables verificadas e incorporadas se añadirán aquí.

| Colaborador | Contribución |
|---|---|
| 凨镝 | Facilitó un ejemplar claro del libro, haciendo posible la verificación página a página |

- **Texto fuente**: *Zhongguo Lidai Buren Zhuan* de Yuan Shushan (袁树珊).
- **Edición revisada**: edición en chino simplificado, composición horizontal, por 术数西川斋 (2026-12-18).
- **Datos y documentación** (`data/`, `docs/`, `README.md`, etc.): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
- **Scripts y plantilla web** (`source/`): [MIT License](LICENSE);
- **Texto original y PDF revisado**: no se distribuyen en este repositorio público. El usuario debe comprobar los derechos aplicables y cumplir la legislación vigente. Al reutilizar o publicar datos derivados, conserva la fuente, el crédito del editor (术数西川斋校对), la fecha de versión y el agradecimiento al proveedor del ejemplar claro.

Cita sugerida (metadatos completos en [`CITATION.cff`](CITATION.cff)):

```text
术数西川斋. (2026). 中国历代卜人传 · 开源数据库 (Version 2026-12-19) [Data set].
```

<p align="center"><sub>Observar · Adivinar · Leer el rostro — devolver las fuentes al conocimiento público.</sub></p>
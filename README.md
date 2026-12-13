# Awesome Shift Work Schedules & ICS Templates

> A curated, multilingual directory of global 24/7 shift work schedules, ready-to-import RFC 5545 `.ics` calendar files, spreadsheet `.csv` templates, and free, local-first shift planning resources for nurses, ICU teams, firefighters, clinicians, and shift workers worldwide.
>
> 面向全球护士、ICU/急诊医护、消防与 24 小时倒班人群的开源倒班模板库：收录 8 套经格式校验的国际经典倒班 `.csv` 与 `.ics` 日历模板，以及免费、无广告、本地优先的在线排班工具与多语种指南索引。

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![RFC 5545](https://img.shields.io/badge/iCalendar-RFC%205545-green.svg)](#included-csv--ics-templates)

---

## Multilingual Quick Index / 多语种快速索引

| Language | Regional Hub | Focus |
| --- | --- | --- |
| **English (EN)** | [Global Shift Tools](https://jipaiban.junshian.cn/en/tools/) · [Shift Templates](https://jipaiban.junshian.cn/en/templates/) · [Home](https://jipaiban.junshian.cn/en/) | Panama 2-2-3, DuPont 12h, Pitman, 24/48 Firefighter, Nursing 12h `.ics` generators |
| **中文 (ZH)** | [在线倒班工具](https://jipaiban.junshian.cn/tools/) · [倒班模板库](https://jipaiban.junshian.cn/templates/) · [排班表样例](https://jipaiban.junshian.cn/rosters/) · [倒班指南](https://jipaiban.junshian.cn/guides/) | 四班三倒、ICU 两班倒（白夜休休）、三班倒、纸质排班表核对导入 |
| **日本語 (JA)** | [日本語ハブ (二交代・三交代)](https://jipaiban.junshian.cn/ja/) | 看護師の二交代制（16時間夜勤・明け・公休）・三交代制（日勤・準夜勤・深夜勤） |
| **Español (ES)** | [Guía en Español](https://jipaiban.junshian.cn/es/) | Turnos rotativos de enfermería, cuarto turno, 12x24 y calendarios `.ics` |
| **Deutsch (DE)** | [Übersicht auf Deutsch](https://jipaiban.junshian.cn/de/) | Schichtdienstplan für Pflege, 3-Schicht-System (Früh/Spät/Nacht) & `.ics` Export |
| **한국어 (KO)** | [한국어 안내 (3교대)](https://jipaiban.junshian.cn/ko/) | 간호사 3교대 (Day / Evening / Night) 및 교대근무 달력 |
| **Français (FR)** | [Guide en Français](https://jipaiban.junshian.cn/fr/) | Planning 3x8, gardes hospitalières en 12h et export calendrier `.ics` |
| **Português (PT)** | [Guia em Português](https://jipaiban.junshian.cn/pt/) | Escala 12x36, plantões de enfermagem e exportação de calendário `.ics` |

**New in this release / 本次更新**: [dynamic `.ics` shift hub](https://jipaiban.junshian.cn/en/shift-hub/) · [24 careers × 8 patterns × 8 languages career-pattern pages (1,536 pages)](#career--pattern-fit-pages-1536) · [2027 single-holiday duty matrix (1,128 pages)](#2027-single-holiday-duty-matrix-1128-pages) · [2027 12-country × 21-pattern × 8-language `.ics` matrix (2,016 pages)](#2027-12-country--21-pattern--8-language-holiday-overlap-ics-matrix-2016-pages) · [2027 monthly printable calendars](https://jipaiban.junshian.cn/calendars-2027/month/2027-01/) · [210 pairwise shift-pattern comparisons × 8 languages](#pairwise-shift-pattern-comparisons-1680-pages) · [96 country index pages](#country-index-pages-96) · [24 global shift-work careers × 8 languages (192 guides)](#global-shift-work-careers-library-256-pages) · [fair leave & duty draw tools](https://jipaiban.junshian.cn/tools/lucky-draw/) · [63 open-source ecosystem repositories](#open-source-repositories-in-this-ecosystem--本生态的-63-个开源仓库) · [MCP v2.3.0: 44 tools + 8 datasets](#ai-agent--mcp-integration)

**Live scale (2026-12-13) / 线上规模**: **618,956 pages** = 609,758 SSR shift URLs + 9,198 static pages, across 40 countries, 21 shift cycles and 2026–2029. Part of a **24,697,728-URL**, 8-language network across 4 domains (12,658,347 unique canonical URLs). Dynamic entry: [jipaiban.junshian.cn/en/shift-hub/](https://jipaiban.junshian.cn/en/shift-hub/); machine-readable [OpenAPI](https://global.jikeyan.cn/api/v1/openapi.json).

线上规模 **618,956 页** = 609,758 条 Go SSR 排班 URL + 9,198 条静态页，覆盖 40 国、21 套班制与 2026–2029，属于 **24,697,728 条** 4 域名 8 语种页面网络（唯一规范 URL 12,658,347）；动态入口为 `/en/shift-hub/`。

---

## Included CSV & ICS Templates

All 8 templates in [`schedules/`](schedules/) are provided in **both `.csv` (spreadsheet-ready) and `.ics` (RFC 5545 iCalendar)** formats using floating local wall-clock times so they import cleanly into Apple Calendar, Google Calendar, Outlook, and Thunderbird in any time zone.

| # | Shift Pattern | Cycle | Avg Hrs/Wk | Typical Use | CSV Template | ICS Calendar |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **China Four-Crew Three-Shift (四班三倒)** | 8 days | 42 h | Hospital nursing, energy, continuous ops (2D-2E-2N-2O) | [CSV](schedules/01-china-four-crew-three-shift.csv) | [ICS](schedules/01-china-four-crew-three-shift.ics) |
| 2 | **ICU 12-Hour Two-Shift (两班倒 白夜休休)** | 4 days | 42 h | ICU & critical care nursing (Day 12h, Night 12h, 2 Off) | [CSV](schedules/02-icu-12h-two-shift.csv) | [ICS](schedules/02-icu-12h-two-shift.ics) |
| 3 | **Panama 2-2-3 (12h)** | 14 days | 42 h | Nursing, 24/7 ops, law enforcement (every other weekend 3 days off) | [CSV](schedules/03-panama-2-2-3.csv) | [ICS](schedules/03-panama-2-2-3.ics) |
| 4 | **DuPont 12-Hour Rotating** | 28 days | 42 h | Continuous manufacturing & 24/7 teams (includes 7-day break) | [CSV](schedules/04-dupont-12h.csv) | [ICS](schedules/04-dupont-12h.ics) |
| 5 | **Pitman 12-Hour Fixed-Shift** | 14 days | 42 h | Fixed-day or fixed-night crews using the 2-2-3 cadence | [CSV](schedules/05-pitman-12h.csv) | [ICS](schedules/05-pitman-12h.ics) |
| 6 | **Japan Two-Shift & Three-Shift (二交代・三交代)** | 14 days | 40 h | Japanese hospital nursing (Week 1: 二交代; Week 2: 三交代 reference) | [CSV](schedules/06-japan-two-and-three-shift.csv) | [ICS](schedules/06-japan-two-and-three-shift.ics) |
| 7 | **Brazil 12x36 (Escala 12x36)** | 2 days | 42 h | Brazilian hospitals, nursing, and security (12h on / 36h off) | [CSV](schedules/07-brazil-12x36.csv) | [ICS](schedules/07-brazil-12x36.ics) |
| 8 | **Firefighter 24/48** | 3 days | 56 h | 3-platoon Fire & EMS (24h on duty, 48h off duty) | [CSV](schedules/08-firefighter-24-48.csv) | [ICS](schedules/08-firefighter-24-48.ics) |

### Validating Templates Locally

You can run the included zero-dependency Python 3 validator to verify CSV schema consistency and RFC 5545 `.ics` compliance (CRLF endings, 75-octet line folding, balanced `VCALENDAR`/`VEVENT` blocks, and unique `UID`s):

```bash
python3 scripts/validate_templates.py
```

---

## 2027 12-Country × 21-Pattern × 8-Language Holiday-Overlap `.ics` Matrix (2,016 Pages)

The repository templates are reusable patterns. The **2027 matrix** expands them into a full year of dated, importable events: **12 countries × 21 shift patterns × 8 languages = 2,016 pages**, each overlaying that country's 2027 public holidays on a specific rotating pattern, with a printable month grid and a downloadable RFC 5545 `.ics` whose `VEVENT`s already carry the correct 2027 dates.

本仓库的 8 套模板是可复用范式；**2027 矩阵**把同一批范式展开成整年带日期的可导入事件：**12 国 × 21 班制 × 8 语种 = 2,016 页**，每页把该国 2027 法定节假日叠加到具体轮转班制上，既有可打印月历，也有已写入 2027 正确日期的 RFC 5545 `.ics` 下载。

| Language | 2027 Calendar Hub | Highlights |
| --- | --- | --- |
| **中文 (ZH)** | [jipaiban.junshian.cn/calendars-2027/](https://jipaiban.junshian.cn/calendars-2027/) | 四班三倒、ICU 两班倒（白夜休休）、三班倒、做二休二、24/48 消防 |
| **English (EN)** | [/calendars-2027/en/](https://jipaiban.junshian.cn/calendars-2027/en/) | Panama 2-2-3, DuPont 12h, Pitman, 12h ICU, 24/48 firefighter |
| **日本語 (JA)** | [/calendars-2027/ja/](https://jipaiban.junshian.cn/calendars-2027/ja/) | 二交代（16 時間夜勤）・三交代（日勤・準夜勤・深夜勤） |
| **Español (ES)** | [/calendars-2027/es/](https://jipaiban.junshian.cn/calendars-2027/es/) | Turnos 12h, cuarto turno, 12x36, calendario `.ics` anual |
| **Deutsch (DE)** | [/calendars-2027/de/](https://jipaiban.junshian.cn/calendars-2027/de/) | 3-Schicht-System, 12-Stunden-Dienst, Schichtplan als `.ics` |
| **한국어 (KO)** | [/calendars-2027/ko/](https://jipaiban.junshian.cn/calendars-2027/ko/) | 3교대, 2교대, 12시간 근무 연간 달력 |
| **Français (FR)** | [/calendars-2027/fr/](https://jipaiban.junshian.cn/calendars-2027/fr/) | 3x8, gardes 12h, planning annuel `.ics` |
| **Português (PT)** | [/calendars-2027/pt/](https://jipaiban.junshian.cn/calendars-2027/pt/) | Escala 12x36, plantões 12h, calendário anual `.ics` |

- **Country and language are both first-class**: a nurse in Brazil can open the `pt` 12x36 calendar with Brazilian holidays; a team in Germany can open the `de` 3-shift calendar with German holidays. The dates differ by country; only labels differ by language.
- **Dated, not theoretical**: each file places every shift on the real weekday it falls on, so a reader can subscribe on 1 January and see the whole year.
- **Print + digital from one page**: the printable grid is for the ward noticeboard; the `.ics` is for Apple Calendar, Google Calendar, Outlook and Thunderbird.
- **Same validator, same guarantees**: files follow the same CRLF, 75-octet folding, balanced `VCALENDAR`/`VEVENT` and unique-`UID` rules enforced by [`scripts/validate_templates.py`](scripts/validate_templates.py).

> Scope: personal and team **schedule planning** only. These calendars record which shift falls on which day and where public holidays overlap; they do not compute pay, overtime or allowances.

## 2027 Monthly Printable Calendars (2,016 Pages)

Wave-18 adds a month-by-month printable layer on top of the annual matrix: **12 months × 21 shift patterns × 8 languages = 2,016 monthly pages**, plus **96 month-comparison index pages** (12 months × 8 languages). Each page is a print-ready month grid for one pattern, with the same dated shifts and holiday overlay as the annual `.ics`.

Wave-18 在全年矩阵之上增加逐月可打印层：**12 月 × 21 班制 × 8 语种 = 2,016 个月度页面**，另有 **96 个月度对比索引页**（12 月 × 8 语种）。每页是单一班制的可打印月历，班次日期与节假日叠加口径和年度 `.ics` 一致。

| Entry Point | Example | Coverage |
| --- | --- | --- |
| Monthly calendars | [/calendars-2027/month/2027-01/](https://jipaiban.junshian.cn/calendars-2027/month/2027-01/) | January 2027, all patterns and languages; change the month segment for the other 11 months |

**Site total**: the shift site now publishes **618,956 pages** = 609,758 Go SSR shift URLs + 2,016 annual matrix + 2,016 monthly pattern pages + 1,680 pairwise comparison pages + 1,128 single-holiday duty-matrix pages + 1,536 career × pattern pages + 96 country indexes + 192 career guides + 8 career indexes + 56 career categories + 366 retained legacy tool pages + 96 month-comparison indexes + 8 comparison index pages. Dynamic `.ics` entry: [jipaiban.junshian.cn/en/shift-hub/](https://jipaiban.junshian.cn/en/shift-hub/).

**站点合计**：倒班站现为 **618,956 页** = 609,758 条 Go SSR 排班 URL + 2,016 年度矩阵 + 2,016 逐月班制页 + 1,680 班制两两对比页 + 1,128 单节假日值班矩阵页 + 1,536 职业 × 班制适配页 + 96 国家索引 + 192 职业指南 + 8 职业索引 + 56 职业分类 + 366 保留旧工具页 + 96 月度对比索引 + 8 对比索引页；动态 `.ics` 入口为 `/en/shift-hub/`。

## Pairwise Shift-Pattern Comparisons (1,680 Pages)

Wave-19 adds the full pairwise comparison matrix across the 21 shift patterns: **C(21, 2) = 210 pairs × 8 languages = 1,680 comparison pages**, plus 8 language index pages. Each page puts two patterns side by side — cycle length, average weekly hours, night-shift load, weekend rest, holiday overlap — so a team choosing between, for example, Panama 2-2-3 and DuPont 12h can compare them on the dimensions that actually differ.

Wave-19 增加 21 种班制的全量两两对比矩阵：**C(21,2) = 210 对 × 8 语种 = 1,680 个对比页**，另有 8 个语种索引页。每页并列两种班制的周期长度、周均工时、夜班负荷、周末休息与节假日重叠，方便在 Panama 2-2-3 与 DuPont 12h 这类候选之间按真实差异做选择。

| Entry Point | Example | Coverage |
| --- | --- | --- |
| Comparison hub | [/compare/](https://jipaiban.junshian.cn/compare/) | All 210 pairs, 8 languages |
| Single comparison | [/compare/dupont-12h-vs-panama-2-2-3/](https://jipaiban.junshian.cn/compare/dupont-12h-vs-panama-2-2-3/) | Two patterns side by side, printable |

> Scope: comparisons describe schedule structure only. They do not rank patterns as better or worse, and they do not compute pay, overtime or allowances.

## 2027 Single-Holiday Duty Matrix (1,128 Pages)

Wave-20 drills the holiday layer down to one page per public holiday: **12 countries × 141 real 2027 public holidays × 8 languages = 1,128 single-holiday duty-matrix pages**. Each page takes one statutory holiday and shows, for all 21 patterns, which shift code falls on that date, whether it is on duty or off, and the day / mid / night / rest split, with direct links to the pattern page, the monthly page and the app deep link.

Wave-20 把节假日层下钻到「一个节假日一页」：**12 国 × 141 个 2027 真实法定节假日 × 8 语种 = 1,128 个单节假日值班矩阵页**。每页针对一个法定节假日，列出 21 套班制当天落在哪个班次、是否在岗，以及白/中/夜/休的分布，并直链到对应班制页、当月逐月页与 App 深链。

| Entry Point | Example | Coverage |
| --- | --- | --- |
| Holiday duty hub | [/calendars-2027/country/china/](https://jipaiban.junshian.cn/calendars-2027/country/china/) | 12 countries × 8 languages, each holiday listed with its own page |
| Single-holiday matrix | [/calendars-2027/country/china/holiday/](https://jipaiban.junshian.cn/calendars-2027/country/china/holiday/) | One statutory holiday × 21 patterns, printable |

- **Every page recomputes the shift**: the date-to-cycle mapping is recomputed from the catalog and checked in the test suite against an independent implementation, so a page cannot silently disagree with the `.ics`.
- **Nine hreflang links, zero dead links**: each page carries 8 locales plus `x-default`, and the whole 1,128-page set is checked for internal-link and hreflang integrity.
- **Still schedule-only**: the matrix shows which shift lands on a holiday and whether it is on duty; it does not compute holiday pay, overtime or allowances.

> Scope: these pages exist **only for shift scheduling and rest-day planning**. They do not compute salary, wages, overtime pay or holiday allowances.

## Career × Pattern Fit Pages (1,536)

Wave-21 connects the careers library to the pattern library: **24 careers × 8 adapted patterns × 8 languages = 1,536 pages** at `/careers/<career>/<pattern>/`. Each page explains why a specific rotation fits (or does not fit) a specific occupation — rest-day structure, night-shift load, holiday collision and handover cadence — and links back to the career guide, the pattern page and the dated 2027 calendar.

Wave-21 把职业库与班制库连起来：**24 职业 × 8 个适配班制 × 8 语种 = 1,536 页**，路径为 `/careers/<career>/<pattern>/`。每页说明某一班制为何适配（或不适合）某一职业——休息结构、夜班负荷、节假日冲突与交接节奏——并回链到职业指南、班制页与带日期的 2027 日历。

| Entry Point | Example | Coverage |
| --- | --- | --- |
| Career-pattern hub (中文) | [/careers/icu-nurse/two-shift-12h-2on2off/](https://jipaiban.junshian.cn/careers/icu-nurse/two-shift-12h-2on2off/) | 24 careers × 8 patterns, 8 languages |
| Career-pattern hub (EN) | [/en/careers/icu-nurse/two-shift-12h-2on2off/](https://jipaiban.junshian.cn/en/careers/icu-nurse/two-shift-12h-2on2off/) | The same 1,536 pages in English and the other six locales |

- **Fit, not ranking**: a page states the structural match between one occupation and one pattern; it does not score patterns or recommend one as universally better.
- **Same scope boundary**: scheduling and rest-day planning only — no pay, overtime, allowance or staffing automation.
- **Verified set**: 296/296 tests pass and the full 1,536-page set is checked for internal links and nine hreflang links per page.

## Country Index Pages (96)

Each of the 12 countries has a landing page in each of the 8 languages: **12 × 8 = 96 country index pages**. The index lists every pattern available for that country and links to the dated page and `.ics` download.

| Country | Index | Country | Index |
| --- | --- | --- | --- |
| China | [/calendars-2027/country/china/](https://jipaiban.junshian.cn/calendars-2027/country/china/) | Brazil | [/calendars-2027/country/brazil/](https://jipaiban.junshian.cn/calendars-2027/country/brazil/) |
| United States | [/calendars-2027/country/usa/](https://jipaiban.junshian.cn/calendars-2027/country/usa/) | Canada | [/calendars-2027/country/canada/](https://jipaiban.junshian.cn/calendars-2027/country/canada/) |
| United Kingdom | [/calendars-2027/country/uk/](https://jipaiban.junshian.cn/calendars-2027/country/uk/) | Australia | [/calendars-2027/country/australia/](https://jipaiban.junshian.cn/calendars-2027/country/australia/) |
| Japan | [/calendars-2027/country/japan/](https://jipaiban.junshian.cn/calendars-2027/country/japan/) | Singapore | [/calendars-2027/country/singapore/](https://jipaiban.junshian.cn/calendars-2027/country/singapore/) |
| Germany | [/calendars-2027/country/germany/](https://jipaiban.junshian.cn/calendars-2027/country/germany/) | South Korea | [/calendars-2027/country/south-korea/](https://jipaiban.junshian.cn/calendars-2027/country/south-korea/) |
| France | [/calendars-2027/country/france/](https://jipaiban.junshian.cn/calendars-2027/country/france/) | Spain | [/calendars-2027/country/spain/](https://jipaiban.junshian.cn/calendars-2027/country/spain/) |

- **Holiday layer is separate from the shift layer**: the `.ics` carries holiday events as distinct entries, so you can toggle the holiday calendar on or off without losing your roster.
- **Built for the swap conversation**: the overlap pages show exactly which public holidays land on a working day and which land on an off day, which is the point where most manual roster errors happen.
- **Metro holidays included where they change coverage**: regional and city-level holidays that commonly affect staffing are noted per country page.
- **National rules vary and change**: treat the holiday dates as a planning starting point and confirm against the official gazette for your province, state or municipality.

> **Explicit scope boundary**: these calendars exist **only for shift scheduling and rest-day / make-up-day planning**. They do not compute salary, wages, overtime pay or holiday allowances, and they are not an HR or payroll system.

## Global Shift-Work Careers Library (256 Pages)

Beyond raw calendars, the site now documents **24 global shift-work occupations** in 8 languages: **24 × 8 = 192 career guides + 8 career index pages + 56 career category pages = 256 pages**. Each guide describes the typical rotation, the rest-day pattern, the holidays that most often collide with shifts, and the calendar template that fits the role.

| Entry Point | Language | Coverage |
| --- | --- | --- |
| [jipaiban.junshian.cn/careers/](https://jipaiban.junshian.cn/careers/) | 中文 | 24 类全球倒班职业指南 + 职业索引 + 分类页 |
| [jipaiban.junshian.cn/en/careers/](https://jipaiban.junshian.cn/en/careers/) | English | The same 24 occupations in English, with index and category pages |

Roles covered include ICU and emergency nursing, ward nursing, midwifery, resident on-call, firefighter and EMS, police shift work, security, air traffic and ground crew, rail and transit operations, long-haul drivers, manufacturing continuous ops, power-plant operations, mining, offshore crews, hospitality, retail, call centres, data-centre operations and other 24/7 roles.

- **Role-first navigation**: readers start from their job, not from a pattern name they have never heard of.
- **Same scope boundary**: these guides discuss scheduling and rest-day planning only; they do not discuss pay, overtime rules or staffing automation.
- **Linked to the calendar matrix**: every career guide points at the country-specific 2027 `.ics` pages for its typical patterns.

---

## AI Agent & MCP Integration

The shift library is readable by AI assistants as structured data, so a planning agent can pick a pattern, generate a dated `.ics` and reason about holiday overlap without parsing HTML.

| Surface | Endpoint | What an Agent Gets |
| --- | --- | --- |
| **LLM full-text corpus** | [jipaiban.junshian.cn/llms-full.txt](https://jipaiban.junshian.cn/llms-full.txt) | Every pattern, cycle length, shift definition and locale variant in one plain-text file |
| **Agent manifest** | [/.well-known/agent.json](https://jipaiban.junshian.cn/.well-known/agent.json) | Capabilities, entry points and the scope statement an agent should respect |
| **Shift template catalog** | [/catalog/shift-templates.json](https://jipaiban.junshian.cn/catalog/shift-templates.json) | Machine-readable list of all 21 templates: id, cycle days, shift codes, hours, `.csv` / `.ics` URLs |

**MCP tool**: [`generate_shift_cycle`](https://github.com/871922384/jikeyan-research-mcp) in the MIT-licensed **`jikeyan-research-mcp` v2.3.0** server turns a pattern, a start date and a team index into a valid RFC 5545 calendar — the same generator that produced the 2027 pages above. v2.1.0 exposes **37 tools and 8 CC-BY-4.0 datasets** with 220/220 tests, including `get_2027_holiday_shift_calendar` for the 12-country holiday overlay, `lookup_clinical_glossary` for 120 bilingual clinical-research terms, multi-source literature search, lawful open-access full-text slicing and reference verification, and the clinical engines for Table 2 regression, RCT randomization, agreement/reliability, GRADE, Rubin's Rules, multiple testing, competing-risks CIF, network meta-analysis, prediction calibration, cluster-RCT ICC, interrupted time series and nonparametric exact tests.

```bash
npx -y github:871922384/jikeyan-research-mcp
```

```jsonc
// tools/call
{
  "name": "generate_shift_cycle",
  "arguments": { "pattern": "panama-2-2-3", "start_date": "2027-01-01", "team": 2 }
}
```

- **Why expose it as a tool**: "give me team B's 2027 Panama calendar, skipping the May holidays" is a multi-step reasoning task for an agent and a five-second tool call. No login, no API key.
- **Deterministic output**: the tool returns the cycle map plus the `.ics` body, so a caller can diff two calendars instead of trusting prose.
- **Scope is encoded, not implied**: the agent manifest states that the data is for scheduling only and must not be presented as payroll or staffing automation.

### Open-source repositories in this ecosystem / 本生态的 63 个开源仓库

All repositories are public, free to use without an account, and state their own scope. The four live sites publish **24,697,728 indexable URLs across 4 domains and 8 languages** (12,658,347 unique canonical URLs); the shift site alone is **618,956 pages** across 40 countries, 21 shift cycles and 2026–2029.

以下仓库全部公开、免账号，并各自写明适用范围。四个线上站点合计 **24,697,728 条 4 域名 8 语种可索引 URL**（唯一规范 URL 12,658,347）；倒班站单独 **618,956 页**，覆盖 40 国、21 套班制与 2026–2029。

| Repository | Version | What it provides |
| --- | --- | --- |
| [`jikeyan-research-mcp`](https://github.com/871922384/jikeyan-research-mcp) | `v2.3.0` | 44 no-auth MCP tools and 8 CC-BY-4.0 datasets, including `generate_shift_cycle` and `get_2027_holiday_shift_calendar`; optional Academic BYOK; 249/249 tests |
| [`jikeyan-agent-skills`](https://github.com/871922384/jikeyan-agent-skills) | `v1.7.0` | 26 cross-platform agent skills; 33/33 tests + 1 live, 75 HTTP-200 endpoints; `npx skills add 871922384/jikeyan-agent-skills` |
| [`open-biomedical-oa-journals`](https://github.com/871922384/open-biomedical-oa-journals) | `v1.0.0` | 7,500 DOAJ + OpenAlex biomedical OA journals across 41 subjects |
| [`clinical-research-figure-templates`](https://github.com/871922384/clinical-research-figure-templates) | `v1.0.0` | 12 publication-grade figure types: zero-dependency Python SVG CLI plus 12 R and 12 Python templates |
| [`medical-sample-size-calculator`](https://github.com/871922384/medical-sample-size-calculator) | `v1.0.0` | 15 clinical sample-size and power formulas; zero-dependency Python package, CLI and R reference |
| [`clinical-biostatistics-and-reporting-checklists`](https://github.com/871922384/clinical-biostatistics-and-reporting-checklists) | `v1.0.0` | 6 reporting standards, 204 bilingual checklist items, 49 statistical rules, 120 terms |
| [`pubmed-doi-open-access-cli`](https://github.com/871922384/pubmed-doi-open-access-cli) | `v1.0.0` | Zero-dependency DOI / PMID / PMCID lookup, BibTeX and RIS export, lawful OA search |
| [`global-shift-calendars-2027-ics`](https://github.com/871922384/global-shift-calendars-2027-ics) | `v1.0.0` | 273 RFC 5545 2027 `.ics` calendars: 12 countries × 21 patterns plus 21 generic calendars, 24 career guides |
| [`shift-work-ics-mcp`](https://github.com/871922384/shift-work-ics-mcp) | `v1.0.0` | Zero-auth, zero-dependency MCP server with 10 shift tools: 13 patterns, day-by-day schedules, RFC 5545 `.ics`, 2026–2027 holiday collisions across nine countries, night-shift sleep plans, Dinic annual-leave allocation, SHA-256 duty draws and shift-swap summaries; 147/147 tests |
| [`meta-analysis-calculator-cli`](https://github.com/871922384/meta-analysis-calculator-cli) | `v1.0.0` | Zero-dependency `meta-calc` for pooled effect sizes, heterogeneity, Egger and forest/funnel SVG |
| [`diagnostic-test-accuracy-cli`](https://github.com/871922384/diagnostic-test-accuracy-cli) | `v1.0.0` | Zero-dependency `dta-calc` for 2×2 accuracy, DeLong ROC, decision curves and calibration |
| [`survival-analysis-km-logrank-cli`](https://github.com/871922384/survival-analysis-km-logrank-cli) | `v1.0.0` | Zero-dependency `surv-calc` for Kaplan-Meier, log-rank, Cox, C-index and RMST |
| [`propensity-score-matching-cli`](https://github.com/871922384/propensity-score-matching-cli) | `v1.0.0` | Zero-dependency `psm-calc` for propensity-score matching, IPTW, balance diagnostics and Love plots |
| [`clinical-propensity-score-matching-cli`](https://github.com/871922384/clinical-propensity-score-matching-cli) | `v1.0.0` | Zero-dependency `clinical-psm` for propensity-score matching with calipers, IPTW / ATT / overlap weights, SMD and variance-ratio balance with Love and PS-mirror SVGs; R 4.6.1 `glm` parity within 1e-8; 399/399 tests |
| [`clinical-table1-baseline-cli`](https://github.com/871922384/clinical-table1-baseline-cli) | `v1.0.0` | Zero-dependency `table1-calc` for clinical Table 1 baselines with SMD and six publication-grade exports |
| [`clinical-regression-models-cli`](https://github.com/871922384/clinical-regression-models-cli) | `v1.0.0` | Zero-dependency `reg-table2` for clinical Table 2: OLS with VIF, logistic and Zou 2004 modified Poisson, crude vs adjusted tables and forest plot |
| [`clinical-trial-randomization-cli`](https://github.com/871922384/clinical-trial-randomization-cli) | `v1.0.0` | Zero-dependency `rct-rand` for simple, block, stratified and Pocock–Simon minimization allocation with SHA-256 audit manifests |
| [`clinical-agreement-reliability-cli`](https://github.com/871922384/clinical-agreement-reliability-cli) | `v1.0.0` | Zero-dependency `agree-calc` for κ, Gwet AC1, six ICC forms, Lin's CCC, Bland–Altman and Cronbach α |
| [`clinical-evidence-grading-grade-cli`](https://github.com/871922384/clinical-evidence-grading-grade-cli) | `v1.0.0` | Zero-dependency `grade-sof` for GRADE certainty and Summary of Findings with absolute risk, Altman NNT, OIS and six exports |
| [`missing-data-rubins-rules-cli`](https://github.com/871922384/missing-data-rubins-rules-cli) | `v1.0.0` | Missing-data audit, Rubin's Rules with Barnard–Rubin df/FMI and tipping-point sensitivity heatmaps |
| [`clinical-multiple-testing-fdr-cli`](https://github.com/871922384/clinical-multiple-testing-fdr-cli) | `v1.0.0` | Seven FWER/FDR methods, Storey q-values and Lan-DeMets group-sequential boundaries |
| [`clinical-missing-data-imputation-cli`](https://github.com/871922384/clinical-missing-data-imputation-cli) | `v1.0.0` | Zero-dependency MICE / PMM multiple imputation with chained equations, missingness diagnostics and Rubin's Rules pooling; 77-item R 4.6.1 `mice` reconciliation, maximum relative difference 1.20e-14; 447/447 tests |
| [`clinical-competing-risks-cif-cli`](https://github.com/871922384/clinical-competing-risks-cif-cli) | `v1.0.0` | Zero-dependency `cif-calc` for Aalen-Johansen CIF with Aalen influence-function SEs and log-log CIs, Gray (1988) test, cause-specific Cox and Fine-Gray IPCW subdistribution hazards, number-at-risk SVG; R 4.6.1 `cmprsk` / `survival` parity; 488/488 tests |
| [`clinical-competing-risks-cli`](https://github.com/871922384/clinical-competing-risks-cli) | `v1.0.0` | `clinical-competing-risks`: Aalen–Johansen cumulative incidence for K ≥ 2 causes with Aalen delta-method variance and log-log / linear CIs, Gray (1988) K-sample test, Fine–Gray subdistribution hazard regression and naive `1−KM` comparison, with a self-contained SVG report; NumPy-only; R 4.6.1 `cmprsk 2.2-12` parity under 1e-15; 400 tests (358 pure Python + 42 R parity) |
| [`clinical-network-meta-analysis-cli`](https://github.com/871922384/clinical-network-meta-analysis-cli) | `v1.0.0` | Zero-dependency Rücker (2012) graph-theoretical network meta-analysis with league table, P-scores and node-splitting; R `netmeta 3.9.0` maximum absolute difference 1.07e-14; 413/413 tests |
| [`clinical-meta-regression-cli`](https://github.com/871922384/clinical-meta-regression-cli) | `v1.0.0` | Zero-dependency `clinical-metareg` for study-level meta-regression: FE / DerSimonian–Laird / REML fits, Knapp–Hartung tests, residual `Q_E` / `I²_res`, `R²` and `Q_M`, deterministic permutation test, influence diagnostics and bubble-plot SVG; R 4.6.1 `metafor 5.2.1` 126-check reconciliation, maximum absolute difference 1.26e-10; 343/343 tests |
| [`clinical-diagnostic-meta-cli`](https://github.com/871922384/clinical-diagnostic-meta-cli) | `v1.0.0` | Zero-dependency `clinical-dta` for Diagnostic Test Accuracy (DTA) bivariate meta-analysis: Reitsma (2005) random-effects model, ML / REML fits, bivariate prediction region, SROC / AUC and Deeks' funnel-plot asymmetry test; R 4.6.1 `metafor::rma.mv(..., struct = "UN")` spot-check to at least eight decimal places; 462/462 tests |
| [`clinical-trial-sequential-analysis-cli`](https://github.com/871922384/clinical-trial-sequential-analysis-cli) | `v1.0.0` | Zero-dependency `clinical-tsa` for Trial Sequential Analysis: Required Information Size (RIS) with `D²` diversity inflation, Lan–DeMets O'Brien–Fleming / Pocock / Kim–DeMets alpha-spending and futility boundaries and cumulative Z-curve SVG; base-R 4.6.1 cross-verification with maximum absolute difference ≤ 3e-9; 390/390 tests |
| [`clinical-mendelian-randomization-cli`](https://github.com/871922384/clinical-mendelian-randomization-cli) | `v1.0.0` | Zero-dependency `clinical-mr` for two-sample Mendelian randomization: allele harmonisation with strand flips, IVW fixed and random effects, MR-Egger with intercept pleiotropy test, weighted / simple median, weighted mode, Cochran's *Q*, leave-one-out, single-SNP and MR-Steiger directionality with scatter / forest / funnel SVGs; parity with an independent R 4.6.1 implementation to 7.1e-15; 358/358 tests, 96% coverage |
| [`jikeyan-open-api-sdk`](https://github.com/871922384/jikeyan-open-api-sdk) | `v1.4.0` | Zero-dependency Python and Node SDK plus CLI for the public REST API; 10 endpoints, eight-language MeSH × design links and the hosted manuscript-review tools; 132 Python + 78 Node tests |
| [`clinical-study-protocol-generator-cli`](https://github.com/871922384/clinical-study-protocol-generator-cli) | `v1.1.0` | `clinical-protocol`: scaffolds all 10 study designs in Chinese or English and Markdown / JSON / LaTeX; 60/60 tests |
| [`pubmed-mesh-clinical-queries-cli`](https://github.com/871922384/pubmed-mesh-clinical-queries-cli) | `v1.0.0` | `pubmed-query`: balanced PubMed / Europe PMC / OpenAlex searches for 10 designs with PICO and PRISMA-S; 103/103 tests |
| [`medical-systematic-review-prisma-cli`](https://github.com/871922384/medical-systematic-review-prisma-cli) | `v1.0.0` | `prisma-review`: PRISMA 2020 SVG flow, three-level de-duplication, RoB 2 plots and a 27-item checklist; 141/141 tests |
| [`clinical-biostatistics-r-templates`](https://github.com/871922384/clinical-biostatistics-r-templates) | `v1.0.0` | 16 independent R clinical-biostatistics scripts with synthetic data and a base-R verification suite; 71/71 tests |
| [`clinical-research-latex-templates`](https://github.com/871922384/clinical-research-latex-templates) | `v1.0.0` | Eight journal-neutral LaTeX templates, all compiling with `pdflatex`; 43/43 tests |
| [`clinical-epidemiology-calculators-cli`](https://github.com/871922384/clinical-epidemiology-calculators-cli) | `v1.0.0` | `clinical-epi`: stratified MH OR/RR, CMH, ASR / SMR, incidence, PAF, McNemar and R0; 136/136 tests |
| [`clinical-pharmacokinetics-nca-cli`](https://github.com/871922384/clinical-pharmacokinetics-nca-cli) | `v1.0.0` | `clinical-pk`: non-compartmental analysis, bioequivalence TOST, one-compartment models and SVG profiles; 189/189 tests |
| [`clinical-prediction-model-calibration-cli`](https://github.com/871922384/clinical-prediction-model-calibration-cli) | `v1.0.0` | `clinical-predcal`: calibration, Brier, ICI / E50 / E90, Hosmer-Lemeshow, DeLong AUC, DCA and NRI / IDI; 313/313 tests |
| [`clinical-longitudinal-lmm-cli`](https://github.com/871922384/clinical-longitudinal-lmm-cli) | `v1.0.0` | `clinical-lmm`: REML/ML linear mixed models, ICC, repeated-measures ANOVA and cluster-trial power; 295/295 tests |
| [`clinical-dose-response-curves-cli`](https://github.com/871922384/clinical-dose-response-curves-cli) | `v1.0.0` | `clinical-dr`: 4PL/5PL Hill curves, ED50, Michaelis-Menten and Bliss/HSA/Loewe synergy; 251/251 tests |
| [`clinical-parametric-survival-aft-cli`](https://github.com/871922384/clinical-parametric-survival-aft-cli) | `v1.0.0` | `clinical-aft`: Weibull / exponential / log-normal / log-logistic / Gompertz MLE, AFT and RMST; 409/409 tests |
| [`clinical-quasi-experimental-its-did-cli`](https://github.com/871922384/clinical-quasi-experimental-its-did-cli) | `v1.0.0` | `clinical-its-did`: segmented ITS, Newey-West HAC, AR(1) GLS, controlled ITS and TWFE DiD; 312/312 tests |
| [`clinical-nonparametric-exact-tests-cli`](https://github.com/871922384/clinical-nonparametric-exact-tests-cli) | `v1.0.0` | `clinical-nonparam`: Mann-Whitney, signed-rank, Kruskal-Wallis, Friedman, exact tests and Hodges-Lehmann intervals; 361/361 tests |
| [`clinical-bayesian-trial-design-cli`](https://github.com/871922384/clinical-bayesian-trial-design-cli) | `v1.0.0` | `clinical-bayes-trial`: Beta-Binomial posterior, PPoS, Simon two-stage, BOIN and O'Hagan assurance; 297/297 tests |
| [`clinical-bayesian-meta-cli`](https://github.com/871922384/clinical-bayesian-meta-cli) | `v1.0.0` | `clinical-bayes-meta`: Bayesian hierarchical random-effects meta-analysis with exact 2D Gauss–Legendre quadrature, Turner / Half-Normal / Half-Cauchy priors, exact posterior intervals, a Savage–Dickey `BF10` for heterogeneity and study-level shrinkage; independent R 4.6.1 parity on 329 checks to about 1e-12; 822 pytest checks |
| [`clinical-causal-mediation-cli`](https://github.com/871922384/clinical-causal-mediation-cli) | `v1.0.0` | `clinical-mediation`: causal mediation analysis and Imai sensitivity analysis with natural indirect (ACME) and direct (ADE) effects, Sobel / delta-method / Monte-Carlo / bootstrap inference and a residual-correlation sensitivity curve with exact zero crossing `rho*`; 17-check base-R 4.6.1 parity to 1.1e-14; 489 pytest tests |
| [`clinical-ipd-reconstruction-cli`](https://github.com/871922384/clinical-ipd-reconstruction-cli) | `v1.0.0` | Zero-dependency `clinical-ipd` for Guyot (2012) individual-patient-data reconstruction from digitized Kaplan–Meier curves with number-at-risk intervals, Cox proportional hazards, log-rank / Wilcoxon / Tarone–Ware tests, RMST difference and overlay / risk-table SVGs; R 4.6.1 `survival 3.8.6` cross-verification to 7.3e-14; 278 pytest tests |
| [`clinical-calibration-nomogram-cli`](https://github.com/871922384/clinical-calibration-nomogram-cli) | `v1.0.0` | Zero-dependency `clinical-calibration` for prediction-model calibration and clinical utility: CITL and calibration slope, O/E, Brier and scaled Brier / IPA, LOESS ICI / E50 / E90, Hosmer–Lemeshow, DeLong AUC and decision curve analysis, with calibration-curve and DCA SVGs; base-R 4.6.1 `glm` / `pchisq` parity to 8.5e-12; 361 pytest tests |
| [`clinical-landmark-immortal-cli`](https://github.com/871922384/clinical-landmark-immortal-cli) | `v1.0.0` | Landmark and immortal-time survival analysis: naive KM / Cox versus landmark analysis, Simon–Makuch and Mantel–Byar adjusted survival, counting-process time-dependent Cox and an immortal person-time ledger; R 4.6.1 `survival 3.8.6` parity under 1e-11; 497 pytest tests (424 pure Python + 73 R parity) |
| [`clinical-bland-altman-ccc-cli`](https://github.com/871922384/clinical-bland-altman-ccc-cli) | `v1.0.0` | Bland–Altman bias and 95% LoA confidence intervals, proportional bias, Lin's CCC (ρc, r, Cb) and Passing–Bablok / Deming regression; R 4.6.1 parity ≤ 1e-15; 597 pytest tests (515 pure Python + 82 R parity) |
| [`clinical-roc-dca-auc-cli`](https://github.com/871922384/clinical-roc-dca-auc-cli) | `v1.0.0` | Empirical ROC with trapezoidal AUC, exact DeLong variance and CIs, paired and unpaired DeLong tests, Youden / Closest-TopLeft / cost-weighted cutoffs, continuous and categorical NRI and IDI, and decision curve analysis with net benefit and net reduction; 614 pytest tests (355 pure Python + 259 R 4.6.1 `pROC` / `dcurves` / `Hmisc::improveProb` parity, maximum absolute difference 3.3e-13) |
| [`clinical-subgroup-interaction-forest-cli`](https://github.com/871922384/clinical-subgroup-interaction-forest-cli) | `v1.0.0` | `clinical-subgroup`: 2×2 subgroup effects, Cochran Q / Breslow-Day / Gail-Simon interaction tests, multiplicity-adjusted p-values, arm × subgroup regression and forest-plot SVG; 619/619 tests |
| [`clinical-causal-mediation-analysis-cli`](https://github.com/871922384/clinical-causal-mediation-analysis-cli) | `v1.0.0` | `clinical-mediation`: Imai–Keele–Tingley ACME/ADE decomposition, Sobel / Aroian / Goodman tests, Monte-Carlo inference, IKY sensitivity analysis and SVG output; 352/352 tests |
| [`jikeyan-scholar-workbench`](https://github.com/871922384/jikeyan-scholar-workbench) | `v1.0.0` | Local-first, zero-auth research workbench with multi-registry search, lawful open-access reading, citation graph, reference verification and a local SQLite store; 295/295 tests |
| [`dsh-jikeyan-scholar`](https://github.com/871922384/dsh-jikeyan-scholar) | `v1.0.0` | DeepSeek Harness native Cordis bundle plugin: 12 zero-auth tools for literature search, open-access full text, citation graph and verification; zero runtime dependencies; 79/79 tests |
| [`jikeyan-plugin-codex`](https://github.com/871922384/jikeyan-plugin-codex) | `v1.0.0` | Multi-harness plugin for Codex, Claude Code, OpenClaw, Cursor, Windsurf, VS Code / Cline and A2A runtimes: 8 workflow skills over the 44-tool MCP server; 13/13 tests |
| [`dify-plugin-jikeyan-scholar`](https://github.com/871922384/dify-plugin-jikeyan-scholar) | `v1.0.0` | Dify / Coze / Custom GPT `.difypkg` plus OpenAPI 3.1 spec with 8 research tools; 181/181 tests |
| [`jikeyan-ide-extensions`](https://github.com/871922384/jikeyan-ide-extensions) | `v1.0.0` | Extension and installer pack for VS Code, Open VSX, ByteDance Trae, Tencent WorkBuddy / CodeBuddy, Coder, Cursor, Windsurf, Cline, Roo, Kiro and Zed; 23/23 tests; release also ships `jikeyan-scholar-1.0.0.vsix` |
| [`jikeyan-scholar-extension`](https://github.com/871922384/jikeyan-scholar-extension) | `v1.0.0` | Manifest V3 companion for Chrome, Edge, Brave, Arc and Firefox: one-click DOI capture into the workbench, lawful open-access lookup and copy-ready citations with only `activeTab` + `storage`; 46/46 tests |
| [`awesome-free-clinical-research-tools`](https://github.com/871922384/awesome-free-clinical-research-tools) | — | Free clinical research tools, 7,500 OA journals, a 968-page 8-language glossary, 400 biostatistics guides and checklists |
| [`awesome-shift-work-schedules-and-ics-templates`](https://github.com/871922384/awesome-shift-work-schedules-and-ics-templates) | — | This directory: global shift templates, the 618,956-page calendar site, country indexes and career guides |
| [`clinical-research-and-shift-templates`](https://github.com/871922384/clinical-research-and-shift-templates) | — | Downloadable `.csv` templates for both research projects and shift rotations |
| [`871922384`](https://github.com/871922384/871922384) | — | GitHub Profile hub: all 63 public repositories, one-line install commands, the four live sites and the compliance boundary |

---

## Free Online Shift Tools & Guides

Browser-based tools and reference guides hosted on **极排班 / Tembri** — 55 free browser tools across the four live sites, with no mandatory login required. Every page carries a floating Feedback entry wired to a live SMTP notification pipeline, so a tool issue reaches the maintainer without an account:

| Resource | Language | What It Covers | Link |
| --- | --- | --- | --- |
| **Shift Cycle Generator & Web Tools** | EN | Interactive cycle preview, custom 1–31 day patterns, and `.ics` export | [jipaiban.junshian.cn/en/tools/](https://jipaiban.junshian.cn/en/tools/) |
| **Global Shift Templates Library** | EN | Visual breakdowns of Panama, DuPont, Pitman, ICU 12h, and 24/48 schedules | [jipaiban.junshian.cn/en/templates/](https://jipaiban.junshian.cn/en/templates/) |
| **在线倒班工具集合** | ZH | 倒班周期生成器、班次日历预览与 `.ics` 导出工具 | [jipaiban.junshian.cn/tools/](https://jipaiban.junshian.cn/tools/) |
| **中文倒班模板库** | ZH | 四班三倒、两班倒、三班倒、做二休二等常见倒班模板 | [jipaiban.junshian.cn/templates/](https://jipaiban.junshian.cn/templates/) |
| **科室与个人排班表样例** | ZH | 常见护理与倒班排班表结构示例 | [jipaiban.junshian.cn/rosters/](https://jipaiban.junshian.cn/rosters/) |
| **倒班日历实用指南** | ZH | 班次标注、日历导入、个人倒班记录整理说明 | [jipaiban.junshian.cn/guides/](https://jipaiban.junshian.cn/guides/) |
| **Annual-Leave Lottery** | ZH | 公开可复核的年假时段抽签，结果可截图存档；不涉及算薪与科室自动排班 | [jipaiban.junshian.cn/tools/annual-leave-lottery/](https://jipaiban.junshian.cn/tools/annual-leave-lottery/) |
| **Lucky Draw** | ZH | 通用公开抽签工具，用于班次、奖品或任务分配，过程可复核 | [jipaiban.junshian.cn/tools/lucky-draw/](https://jipaiban.junshian.cn/tools/lucky-draw/) |
| **Fair Duty Draw** | ZH | 节假日与夜班的值班公平抽签，公开透明、可复现；不做科室自动排班 | [jipaiban.junshian.cn/tools/fair-duty-draw/](https://jipaiban.junshian.cn/tools/fair-duty-draw/) |
| **Night-Shift Sleep Planner** | EN | Sleep windows around a night rotation, built from your own shift calendar; no wage or roster automation | [jipaiban.junshian.cn/en/tools/night-shift-sleep-planner/](https://jipaiban.junshian.cn/en/tools/night-shift-sleep-planner/) |
| **Printable Shift Calendar** | EN | 2027 monthly shift calendar, print-ready, with shift labels you choose | [jipaiban.junshian.cn/en/tools/printable-shift-calendar/](https://jipaiban.junshian.cn/en/tools/printable-shift-calendar/) |
| **Holiday Shift Checker** | EN | Flags public holidays that collide with on-duty days in your pattern | [jipaiban.junshian.cn/en/tools/holiday-shift-checker/](https://jipaiban.junshian.cn/en/tools/holiday-shift-checker/) |
| **Shift Swap Card** | EN | Shareable card that states the exact dates, times and hours being swapped; it records a swap, it does not roster a department | [jipaiban.junshian.cn/en/tools/shift-swap-card/](https://jipaiban.junshian.cn/en/tools/shift-swap-card/) |
| **Shift Overlap Finder** | EN | Compares two shift patterns and lists the dates where on-duty days overlap, so a swap or joint coverage can be checked before it is agreed; no wage or roster automation | [jipaiban.junshian.cn/en/tools/shift-overlap-finder/](https://jipaiban.junshian.cn/en/tools/shift-overlap-finder/) |
| **Crew Roster Poster** | EN | Turns a chosen pattern and crew list into a printable roster poster for the wall; it formats a plan you already made, and does not auto-roster a department or compute wages | [jipaiban.junshian.cn/en/tools/crew-roster-poster/](https://jipaiban.junshian.cn/en/tools/crew-roster-poster/) |
| **Shift Swap Fairness** | EN | Checks a proposed swap for fairness balance and an `<11h` minimum rest window between shifts; it audits a swap, it does not roster a department or compute wages | [jipaiban.junshian.cn/en/tools/shift-swap-fairness/](https://jipaiban.junshian.cn/en/tools/shift-swap-fairness/) |
| **Night-Shift Quota Tracker** | EN | Tracks annual night-shift and weekend counts against a team quota; keep-count only, no wage or allowance calculation | [jipaiban.junshian.cn/en/tools/night-shift-quota/](https://jipaiban.junshian.cn/en/tools/night-shift-quota/) |
| **Handover Board** | EN | Multi-timezone crew and on-call handover board for passing context across shifts; no payroll and no departmental auto-rostering | [jipaiban.junshian.cn/en/tools/handover-board/](https://jipaiban.junshian.cn/en/tools/handover-board/) |
| **Shift Pattern Library** | EN | Global shift-pattern library with `.ics` deep links for each pattern; reference and export only, no wage or roster automation | [jipaiban.junshian.cn/en/tools/shift-pattern-library/](https://jipaiban.junshian.cn/en/tools/shift-pattern-library/) |
| **Shift Break Planner** | EN | Staggered-break and meal-coverage planner for 8 / 10 / 12-hour shifts; shows minimum on-duty cover per window, no wage or roster automation | [jipaiban.junshian.cn/en/tools/shift-break-planner/](https://jipaiban.junshian.cn/en/tools/shift-break-planner/) |
| **Circadian Shift Planner** | EN | Circadian light-anchor routine planner for 2026–2027 built around your own rotation; sleep and light cues only, not medical advice | [jipaiban.junshian.cn/en/tools/circadian-shift-planner/](https://jipaiban.junshian.cn/en/tools/circadian-shift-planner/) |
| **PTO Bridge Optimizer** | EN | Turns the fewest leave days into the longest continuous break by bridging leave across weekends and holidays; planning only, no payroll | [jipaiban.junshian.cn/en/tools/pto-bridge-optimizer/](https://jipaiban.junshian.cn/en/tools/pto-bridge-optimizer/) |
| **Team Fair Draw** | EN | Auditable team draw for holiday duty, PTO order and prize tiers with weighted fair tickets; records a draw, does not roster a department or compute wages | [jipaiban.junshian.cn/en/tools/team-fair-draw/](https://jipaiban.junshian.cn/en/tools/team-fair-draw/) |
| **Shift Fatigue Score Checker** | EN | Scores a 28-day / 56-day / 2026–2027 roster for fatigue load and recovery risk — consecutive shifts and nights, `<11h` quick returns, `12h+` blocks, weeks above 48 hours and short night-block recovery — with CSV / `.ics` flags and an SVG curve; planning aid only, not a medical assessment | [jipaiban.junshian.cn/en/tools/shift-fatigue-score/](https://jipaiban.junshian.cn/en/tools/shift-fatigue-score/) |
| **On-Call & Weekend Call Fairness Allocator** | EN | Turns a date window, 2–20 people and carry-over into a balanced on-call draft across US / UK / CA / AU / DE / JP / CN calendars, avoids back-to-back calls, shows a Gini and max-min fairness chart and exports Slack / WeCom, CSV and per-person `.ics`; no payroll and no departmental auto-rostering | [jipaiban.junshian.cn/en/tools/oncall-rotation-fairness/](https://jipaiban.junshian.cn/en/tools/oncall-rotation-fairness/) |
| **24/7 Shift Staffing & FTE Calculator** | EN | Estimates the shift relief factor, net productive hours per FTE per year, minimum required FTEs and rounded rotating-crew headcount for 24/7 or custom coverage with PTO / holiday / training shrinkage across 8-hour 3/4/5-crew, 12-hour Pitman / DuPont / Panama and 24/48 schedules, with a capacity SVG, scenario table, CSV and planning summary; capacity estimation only, no payroll or HR automation | [jipaiban.junshian.cn/en/tools/shift-staffing-calculator/](https://jipaiban.junshian.cn/en/tools/shift-staffing-calculator/) |
| **2026–2030 Long-Horizon Shift `.ics` Generator** | EN | Generates 1–5 year (2026–2030) RFC 5545 `.ics` shift calendars with 75-octet folding, CRLF endings, deterministic UIDs and Apple / Google / Outlook compatibility across 8+ rotating patterns or a custom `D/E/N/24/O` sequence, with optional rest-day exclusion, `VALARM` reminders, yearly chunk summaries, a timeline SVG and CSV export; schedule planning only, no wage or roster automation | [jipaiban.junshian.cn/en/tools/long-horizon-ics/](https://jipaiban.junshian.cn/en/tools/long-horizon-ics/) |
| **Commute & Sleep Window Calculator** | EN | Subtracts one-way commute and wind-down time from the gap between every pair of shifts to show the sleep opportunity left, flags a sleep pinch under 7 hours of net sleep and a quick return under 11 hours of gross rest across Pitman / DuPont / Panama / 3x12 / two-shift / custom patterns, and exports a sleep-budget SVG, CSV and `.ics` wind-down reminders; a personal time-budgeting aid, not medical advice | [jipaiban.junshian.cn/en/tools/commute-sleep-window/](https://jipaiban.junshian.cn/en/tools/commute-sleep-window/) |
| **Shift-Team Skill-Mix & Backup Matrix** | EN | Maps 4–16 team members across 2–6 rotating crews on Pitman 2-2-3, DuPont 12h, Panama, 24/48 or a custom cycle, checks every day and night block for a required Charge / Senior / Specialist, lists coverage gaps with off-duty backups, and exports a role-matrix SVG, CSV, RFC 5545 `.ics` or a Slack / WeCom summary; coverage planning only, no payroll and no departmental auto-rostering | [jipaiban.junshian.cn/en/tools/skill-mix-matrix/](https://jipaiban.junshian.cn/en/tools/skill-mix-matrix/) |
| **Rotating Roster Equity Auditor** | EN | Audits a 4–24 person rotating roster over 14–90 days for weekend, public-holiday and night load — per-person counts, consecutive-night streaks, Gini, coefficient of variation, min–max spread and a 0–100 fairness index, with a suggested next block — and exports a grouped-bar SVG, CSV, Markdown report or Slack / WeCom summary; it audits a roster, it does not compute wages or auto-roster a department | [jipaiban.junshian.cn/en/tools/roster-equity-audit/](https://jipaiban.junshian.cn/en/tools/roster-equity-audit/) |
| **Multi-Timezone Shift Handover Planner** | EN | Plans a follow-the-sun handover for 2–6 hubs in different IANA time zones, maps every 30-minute UTC slot, finds coverage gaps and overlap windows with per-hub local times, picks a recommended handover slot and exports vector SVG, CSV, a recurring RFC 5545 `.ics` calendar or a Slack / WeCom summary; planning only, no payroll and no departmental auto-rostering | [jipaiban.junshian.cn/en/tools/timezone-handover-planner/](https://jipaiban.junshian.cn/en/tools/timezone-handover-planner/) |
| **Shift Pattern Comparator** | EN | Compares two or three rotating shift patterns over 28–84 days — duty days, night blocks, full weekends off, longest run, quick turnarounds and a recovery score — with side-by-side delta highlights; exports vector SVG, CSV, a Markdown report and an `.ics` calendar for the chosen pattern | [jipaiban.junshian.cn/en/tools/shift-pattern-comparator/](https://jipaiban.junshian.cn/en/tools/shift-pattern-comparator/) |
| **New-Hire Shift Onboarding & 90-Day Packet** | EN | Turns a new-hire rotation into a printable packet: a first-cycle cheat sheet with day-by-day codes, handoff reminder checkpoints, a 90-day grid, a one-page A4 vector sheet, a 90-day RFC 5545 `.ics` calendar, CSV and a Slack / WeCom welcome card, with four role presets and crew letters A–D | [jipaiban.junshian.cn/en/tools/shift-onboarding-packet/](https://jipaiban.junshian.cn/en/tools/shift-onboarding-packet/) |
| **Zero-PHI SBAR Shift Handover Checklist** | EN | Runs a structured SBAR handover with Situation, Background, Assessment and Recommendation checklists for ICU, ER, operations desks and laboratories, scores completeness, flags critical blockers, prints a one-page A4 card and exports CSV, Markdown or a Slack / WeCom message; operational items only, with zero patient identifiers | [jipaiban.junshian.cn/en/tools/shift-handover-sbar/](https://jipaiban.junshian.cn/en/tools/shift-handover-sbar/) |
| **Team Leave & Holiday Coverage Gap Matrix** | EN | Maps on-duty, leave, training and off days for 4–24 people over 14–90 days, shows the daily seat gap against your minimum, every understaffed day, the peak leave day and per-member leave totals, and exports a heatmap SVG, CSV, gap-alert `.ics` calendar or a Slack / WeCom digest | [jipaiban.junshian.cn/en/tools/leave-coverage-matrix/](https://jipaiban.junshian.cn/en/tools/leave-coverage-matrix/) |
| **Multi-Ward Float Pool Allocator** | EN | Detects ward coverage shortfalls across 3–12 units × 7–14 days with day and night shift windows, then dispatches a 2–20 person cross-trained float pool under eligible-unit tags, one shift per day and balanced load, reporting pre/post coverage percentages, remaining critical gaps and per-member dispatch counts; exports a coverage-uplift SVG, a CSV dispatch ledger, RFC 5545 `.ics` float assignments and a Slack / WeCom dispatch notice | [jipaiban.junshian.cn/en/tools/float-pool-allocator/](https://jipaiban.junshian.cn/en/tools/float-pool-allocator/) |
| **Standby On-Call Escalation Tree** | EN | Builds a Primary → Secondary Standby → Escalation Lead → Ops Duty Manager ladder from ICU / clinical desk, ER / rapid response, 24/7 SRE / NOC and laboratory presets across day, evening, night and weekend windows with acknowledgement SLA targets, validates single-point-of-failure gaps, and exports an escalation-ladder SVG with an SLA timeline, a CSV matrix, RFC 5545 `.ics` standby windows, a Markdown runbook snippet and a Slack / WeCom notice | [jipaiban.junshian.cn/en/tools/standby-escalation-tree/](https://jipaiban.junshian.cn/en/tools/standby-escalation-tree/) |

---

## Local-First iOS Companion App: Tembri (极排班)

- **App Store (iOS)**: [Tembri: Shift Planner / 极排班](https://apps.apple.com/app/id6785038517)
- **Website**: [https://jipaiban.junshian.cn/en/](https://jipaiban.junshian.cn/en/) (中文: [https://jipaiban.junshian.cn/](https://jipaiban.junshian.cn/))

**Factual summary**:
- **Free, ad-free, and local-first**: Personal schedules (day, night, rest, and one-off entries) are stored on your iPhone without requiring sign-in first. The app remains fully functional and free without ads (with an optional voluntary tip jar).
- **Custom cycles & views**: Week and month calendar views, plus custom 1–31 day repeating cycles with built-in presets (such as two-shift / 两班倒 and four-crew three-shift / 四班三倒).
- **Photo import with manual review**: Photograph a paper or image roster, confirm your name, review each day, and decide whether to import.
- **On-device statistics & reminders**: Local reminders, shift counts, days worked/off, estimated hours based on your local roster, and Excel workload export.
- **Languages**: Chinese and English UI.

> **Scope & Disclaimer**: Templates and tools in this repository are for personal schedule planning and calendar organization only. Neither this repository nor Tembri provides automated department staffing, official payroll calculation, medical/health advice, or hospital endorsement.

---

## How to Import `.ics` Files

- **Apple Calendar (macOS / iOS)**: Download any `.ics` file from [`schedules/`](schedules/) and open it directly to add events to a dedicated calendar (recommended: create a separate "Shift Work" calendar first so you can toggle or delete it cleanly).
- **Google Calendar**: Open **Settings → Import & export → Import**, select the `.ics` file, and choose your target calendar.
- **Microsoft Outlook**: Open **Calendar → Add calendar → Upload from file**, then select the `.ics` file.

---

## Contributing

Pull requests adding regional shift work templates (with both `.csv` and RFC 5545 `.ics` files) are welcome! Please run `python3 scripts/validate_templates.py` before submitting.

## License

Released under the [MIT License](LICENSE).

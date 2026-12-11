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

## Free Online Shift Tools & Guides

Browser-based tools and reference guides hosted on **极排班 / Tembri** (no mandatory login required):

| Resource | Language | What It Covers | Link |
| --- | --- | --- | --- |
| **Shift Cycle Generator & Web Tools** | EN | Interactive cycle preview, custom 1–31 day patterns, and `.ics` export | [jipaiban.junshian.cn/en/tools/](https://jipaiban.junshian.cn/en/tools/) |
| **Global Shift Templates Library** | EN | Visual breakdowns of Panama, DuPont, Pitman, ICU 12h, and 24/48 schedules | [jipaiban.junshian.cn/en/templates/](https://jipaiban.junshian.cn/en/templates/) |
| **在线倒班工具集合** | ZH | 倒班周期生成器、班次日历预览与 `.ics` 导出工具 | [jipaiban.junshian.cn/tools/](https://jipaiban.junshian.cn/tools/) |
| **中文倒班模板库** | ZH | 四班三倒、两班倒、三班倒、做二休二等常见倒班模板 | [jipaiban.junshian.cn/templates/](https://jipaiban.junshian.cn/templates/) |
| **科室与个人排班表样例** | ZH | 常见护理与倒班排班表结构示例 | [jipaiban.junshian.cn/rosters/](https://jipaiban.junshian.cn/rosters/) |
| **倒班日历实用指南** | ZH | 班次标注、日历导入、个人倒班记录整理说明 | [jipaiban.junshian.cn/guides/](https://jipaiban.junshian.cn/guides/) |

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

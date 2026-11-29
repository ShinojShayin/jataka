<p align="center"><img src="jataka-logo.svg" alt="Jataka" width="420"></p>
# Jataka: a South Indian birth chart, explained in plain language
 
Jataka is a single-page web app that calculates a Vedic (sidereal, Lahiri) birth chart entirely in the browser. It shows the chart in the South Indian square format and explains it in plain English, Kannada (ಕನ್ನಡ), Malayalam (മലയാളം) or Tamil (தமிழ்). It needs no server, no account and no build tools to run: GitHub Pages serves one `index.html`.
 
- **What a visitor gets:** birth chart (D1), marriage chart (D9) and career chart (D10); a 45-day favourable/neutral/challenging calendar; rule-based guidance for living well, things to avoid and career; 33 classical yoga checks with their cancellation rules; Vimshottari life periods with ages; and a "How sure is this?" panel showing how sensitive each result is to birth time.
- **What it is not:** a substitute for an experienced astrologer, or for medical, legal, financial or marriage advice. See [Disclaimer](#disclaimer).
- **Current version:** 1.4 (shown in the page footer).
> **For AI assistants and new contributors:** read [Section 12: Guide for LLMs and AI assistants](#12-guide-for-llms-and-ai-assistants) before changing anything. Never edit `index.html` by hand; edit `src/` and run `python3 build.py`.
 
---
 
## Contents
 
1. [Core philosophy](#1-core-philosophy)
2. [Features](#2-features)
3. [Quick start](#3-quick-start)
4. [Repository layout](#4-repository-layout)
5. [Architecture](#5-architecture)
6. [Calculation method (astronomy)](#6-calculation-method-astronomy)
7. [Jyotisha rules](#7-jyotisha-rules)
8. [Yoga catalogue](#8-yoga-catalogue)
9. [Plain-language layer and guidance](#9-plain-language-layer-and-guidance)
10. [Language system (i18n)](#10-language-system-i18n)
11. [Optional AI layer](#11-optional-ai-layer)
12. [Guide for LLMs and AI assistants](#12-guide-for-llms-and-ai-assistants)
13. [Share previews](#13-share-previews-whatsapp-and-social) · [Security, privacy and storage](#13a-security-privacy-and-storage)
14. [Testing](#14-testing)
15. [Decision log](#15-decision-log)
16. [References](#16-references)
17. [Changelog](#17-changelog)
18. [Disclaimer](#disclaimer)
19. [Licence and credits](#licence-and-credits)
---
 
## 1. Core philosophy
 
These principles shaped every design decision. Changes that break them should be rejected or discussed first.
 
| # | Principle | What it means in practice |
|---|---|---|
| 1 | **A map, not a destiny** | Jyotisha is presented like Google Maps: it shows the road (smooth stretches, traffic, sharp turns), but the person chooses the route. Tendencies are never framed as fixed fate. Values, choices, effort, devotion and spiritual practice can change how they unfold. The disclaimer quotes Gurudev Sri Sri Ravi Shankar: "Astrology is not fatalistic." |
| 2 | **Maths is deterministic; AI only narrates** | Every planetary position, yoga, day rating and life period comes from tested, deterministic code. The optional AI never calculates anything. It only rewrites already-computed facts into prose, and is told never to invent positions, yogas or dates. |
| 3 | **Plain language first, tradition on request** | Every result leads with everyday meaning ("Intellect and luck support each other"). The Sanskrit term and the classical rule sit behind "Show astrology detail" or "Why". |
| 4 | **Honest uncertainty** | Each statement is labelled *Calculated*, *Traditional reading* or *Possible*. The app shows how many seconds or minutes of birth-time error would change each key result. Borderline cases are marked "Too close to call", not guessed. |
| 5 | **Privacy by design** | Birth details are calculated in the browser and never sent or stored. The only network calls are fonts, an anonymous page-view counter, and an AI provider only if the user sets one up. |
| 6 | **No fear language** | Days are *Favourable / Neutral / Challenging*, not good/bad. Doshas are explained as traditional matching customs, not predictions of trouble. No gemstone or paid-ritual recommendations. |
| 7 | **Respect the tradition** | Classical Parashari rules (BPHS, Phaladeepika, Laghu Parashari) are applied as written, including cancellation conditions. Where texts disagree, the README says which formulation was used. |
| 8 | **Works for everyone, everywhere** | Mobile-first, works offline once loaded, has no dependencies, and is usable by keyboard and screen reader. |
 
---
 
## 2. Features
 
| Area | Details |
|---|---|
| **First visit** | Language picker (English, ಕನ್ನಡ, മലയാളം, தமிழ்), then a must-read disclaimer in that language. "Continue" stays locked until the box is ticked; "Back" returns to the picker. |
| **Input** | Name (optional), date, time with seconds, place (about 70 Indian cities, or custom latitude/longitude), time zone at birth (with warnings for India's 1942–45 war time and pre-1955 Bombay / pre-1948 Calcutta local time), and where the person lives now (for the calendar). |
| **Mantra** | On "Calculate", ॐ गं गणपतये नमः is shown word by word in the chosen script, with a lamp animation. Continue unlocks after the last word. It respects reduced-motion settings and can be turned off in Settings. |
| **Overview** | Today's rating with its reason, next favourable day, current life period, biggest strength, main caution, career in one line, D1 chart and key facts. |
| **45 days** | List view (default on phones) with filters, or a calendar grid. Ratings cover 09:30–18:30 local time, with the time a rating changes. |
| **Guidance** | Living well / Avoid / Career as cards: a headline, one plain sentence, and a "Why" with the confidence label and astrology term. Phones show one group at a time with a switcher. |
| **Yogas** | 33 checks in 8 groups (wealth, power, great-person, Moon-based, Sun-based, learning, special, cautions), with filters for Present / Partly or cancelled / Absent. |
| **Charts** | D1, D9 and D10 in South Indian format. Tap a sign for details; a "List view" covers screen readers. Planet table on desktop, planet cards on phones. |
| **Life periods** | Vimshottari Mahadashas with ages, a timeline with a "you are here" marker, and the current Antardashas. |
| **Accuracy** | Birth-time sensitivity for the rising sign, D9/D10 rising signs, Moon's nakshatra and pada. |
| **Header** | Logo and name link home. **Reset** clears everything saved in the browser (two-tap confirm). **Settings** turns into **Back** while open. Both labels always stay in English. |
| **Settings** | Language, disclaimer, mantra on/off, and "Advanced: AI advice (optional)". |
| **Optional AI** | Off by default on GitHub Pages. Providers: Anthropic, OpenAI, Google Gemini, any OpenAI-compatible service (OpenRouter, Groq, LM Studio), and Ollama on the user's computer. Built-in Claude when running inside claude.ai. |
 
---
 
## 3. Quick start
 
**Deploy on GitHub Pages**
1. Push this repository (public) with `index.html`, `favicon.svg`, `jataka-logo.svg` and `og-image.png` at the root. The site uses the custom domain `jataka.shinojs.in`: keep the `CNAME` file GitHub created, or the domain stops working.
2. Settings → Pages → *Deploy from a branch* → `main` / `(root)`.
3. Open `https://<username>.github.io/<repo>/`. The footer should show the current version.
**Run locally:** open `index.html` in Chrome, Edge, Firefox or Safari. It works from `file://`, though fonts need internet.
 
**Rebuild after editing `src/`:**
```bash
python3 build.py            # writes index.html, dist/jataka-claude-artifact.html, translations.csv
node tests/engine.test.js   # astronomy + rules regression (needs Node.js 18+)
pip install playwright && playwright install chromium
python3 tests/ui_test.py    # browser suite: desktop, mobile, languages, disclaimer, reset, AI (mocked)
```
 
`build.py` uses only the Python standard library; Node.js is needed only to export `translations.csv` and run the engine tests.
 
---
 
## 4. Repository layout
 
```
index.html                      BUILT. GitHub Pages serves this. Never edit by hand.
favicon.svg  jataka-logo.svg    Ganapathi logo (original line art)
og-image.png                    1200×630 share-preview image (WhatsApp, Facebook, X); referenced by og:image
CNAME                           Custom domain (jataka.shinojs.in), created by GitHub Pages; keep it
build.py                        src/ → index.html (+ claude.ai variant, + translations.csv)
translations.csv                BUILT. All UI strings × 4 languages for native-speaker review
AGENTS.md                       Short "read this first" for AI coding assistants
LICENSE                         MIT
src/
  template.html                 Page markup, all CSS, script placeholders (/*__NAME__*/)
  engine.js       Engine        Astronomy: Julian day, ΔT, nutation, Lahiri, Sun, Moon, planets, nodes, lagna, sunrise
  jyotish.js      Jyotish       Chart building, vargas, dignity, aspects, Vimshottari, 33 yogas, calendar, gochar, sensitivity
  plain.js        Plain         Plain-English names, house meanings, yoga explanations, status labels
  advice.js       Advice        Rule-based guidance (living well / avoid / career) + at-a-glance summary
  i18n.js         I18N          Language state, localised names, translator (exact + templates), DOM observer, dates
  dict/*.js       I18N_DICT     Translation dictionary: rows of [English, Kannada, Malayalam, Tamil]
  llm.js          LLM           AI provider adapters, settings storage, JSON extraction
  ui.js                         Everything on screen: form, mantra, tabs, calendar, cards, settings, disclaimer, reset
tests/
  engine.test.js                Meeus worked examples + neutral reference chart regression
  ui_test.py                    Playwright browser suite
dist/jataka-claude-artifact.html  BUILT. Same app without the security rule and analytics (for claude.ai artifacts)
```
 
---
 
## 5. Architecture
 
```mermaid
flowchart LR
  A[Form: date, time, place, time zone] --> B[engine.js<br/>sidereal positions, lagna]
  B --> C[jyotish.js<br/>chart, vargas, dasha,<br/>33 yogas, calendar, gochar]
  C --> D[plain.js + advice.js<br/>plain-English text<br/>and guidance]
  D --> E[ui.js<br/>renders English DOM]
  E --> F[i18n.js observer<br/>translates DOM to<br/>kn / ml / ta]
  C -. optional, computed facts only .-> G[llm.js<br/>AI provider]
  G -. JSON advice .-> E
```
 
**Key ideas**
- **One page, one inline script.** `build.py` injects the modules into `template.html` in this order: dictionary → `i18n` → `engine` → `jyotish` → `plain` → `advice` → `llm` → `ui`. Each module is an IIFE exposing one global (`Engine`, `Jyotish`, `Plain`, `Advice`, `LLM`, `I18N`). The core modules also `module.exports` so Node tests can `require` them.
- **The UI always renders English.** A `MutationObserver` in `i18n.js` translates every new text node and attribute (`aria-label`, `title`, `placeholder`) into the chosen language. Originals are remembered, so switching language re-translates from English. This keeps the logic modules language-agnostic.
- **DOM is built only with `el(tag, props, ...children)`**, which uses `textContent`. No `innerHTML` with dynamic data anywhere; AI output is plain text.
- **Two outputs.** `index.html` (GitHub Pages: with security rule and GoatCounter) and `dist/jataka-claude-artifact.html` (claude.ai: the host provides its own security, and only built-in Claude is available).
---
 
## 6. Calculation method (astronomy)
 
All functions are in `src/engine.js` and are pure (no I/O).
 
| Quantity | Method | Accuracy (verified) |
|---|---|---|
| Time scales | Local time → UT via the chosen offset; TT = UT + ΔT using the Espenak & Meeus polynomial expressions | ΔT error of a few seconds, which has a negligible effect |
| Moon | Meeus, *Astronomical Algorithms* ch. 47 (ELP-2000/82 truncated: 60 longitude terms + additive terms), plus nutation in longitude | Reproduces Meeus Example 47.a to within 0.1″ |
| Sun | Meeus ch. 25 (apparent longitude, with aberration and nutation) | About 0.01° |
| Mercury–Saturn | Keplerian elements of date (Schlyter), with Jupiter/Saturn mutual perturbations and light-time correction; cross-checked against JPL approximate elements | Mercury, Venus, Mars within 0.1′ of JPL elements; Jupiter about 2′; Saturn about 4′; Meeus Example 33.a (Venus) within 0.001° |
| Rahu / Ketu | Mean lunar node (Meeus); Ketu = Rahu + 180° | Mean node (the true node can differ by up to about 1.5°) |
| Ayanamsa | Lahiri (Chitrapaksha), anchored to Swiss Ephemeris: 23.245524743° at JD 2435553.5, precessed with the IAU 1976 general precession | 23.857092° at J2000, matching Swiss Ephemeris |
| Lagna | Apparent sidereal time (GMST + equation of the equinoxes) → RAMC → ascendant | Same model as the Moon test |
| Sunrise | Bisection on solar altitude = −0.8333° (upper limb with refraction) | About 1 minute |
| Speed / retrograde | Central difference over ±12 hours | — |
 
**Conventions:** sidereal longitudes are apparent tropical minus mean Lahiri ayanamsa; houses are whole-sign from the lagna; Dasha years are 365.25 days. Results can differ from other software by a few arc-seconds (positions) or days (Dasha dates). [Certain] The worked-example tests in `tests/engine.test.js` enforce the accuracy figures above.
 
---
 
## 7. Jyotisha rules
 
All rules are in `src/jyotish.js` unless noted.
 
| Topic | Rule used | Notes |
|---|---|---|
| Signs, nakshatras, padas | 12 × 30°; 27 × 13°20′; pada = 3°20′ | |
| Navamsa (D9) | sign = floor(λ × 9 / 30) mod 12 | Standard Parashari navamsa |
| Dashamsa (D10) | Odd signs count from the same sign; even signs from the 9th; 3° parts | BPHS |
| Dignity | Exaltation, debilitation, moolatrikona (degree ranges), own sign, then natural friend/neutral/enemy of the sign lord | Natural friendships per BPHS |
| Combustion | Moon 12°, Mars 17°, Mercury 14° (12° retrograde), Jupiter 11°, Venus 10° (8° retrograde), Saturn 15° | Surya Siddhanta orbs |
| Aspects | Every planet 7th; Mars also 4th and 8th; Jupiter 5th and 9th; Saturn 3rd and 10th; nodes have no aspects | Sign-based (rashi drishti of graha) |
| Relationships (sambandha) | Conjunction, mutual aspect, exchange (strong); one-way aspect (partial) | |
| Functional nature | Laghu Parashari: trikona lords benefic; lords of 3, 6, 11 and dusthanas malefic; kendra-only natural benefics neutral, kendra-only natural malefics benefic; kendra + trikona lord = yogakaraka | `functionalNature()` |
| Vimshottari | Nakshatra lord sequence Ke, Ve, Su, Mo, Ma, Ra, Ju, Sa, Me (7, 20, 6, 10, 7, 18, 16, 19, 17 years); balance from the Moon's traversed fraction; Antardasha = MD × AD / 120 | |
| Day rating (Muhurta) | **Tara Bala:** the day's nakshatra counted from the birth nakshatra (mod 9). Janma = neutral; Sampat, Kshema, Sadhana, Mitra, Parama Mitra = favourable; Vipat, Pratyak, Naidhana = challenging. **Chandra Bala:** transiting Moon's house from the birth Moon; 1, 3, 6, 7, 10, 11 favourable; 2, 5, 9 neutral; 4, 8 (Chandrashtama), 12 challenging. Day = challenging if either is challenging, favourable if both are favourable, otherwise neutral. Rated every 5 minutes from 09:30 to 18:30, taking the majority. | "Hardest" = Naidhana tara plus a challenging Moon house; "best for starts" = Sadhana tara on a favourable day |
| Gochar | Current Saturn, Jupiter, Rahu, Ketu from the Moon and lagna; Sade Sati = Saturn 12th, 1st or 2nd from the Moon; Ashtama Shani (8th); Kantaka Shani (4th) | `gochar()` |
| Birth-time sensitivity | Bisection (±1 hour) for the time at which the rising sign, D9/D10 rising sign, Moon pada and Moon nakshatra change | `sensitivity()`; results under 5 minutes are flagged |
 
---
 
## 8. Yoga catalogue
 
Each check returns `{name, status, conf, how, effect, kind, cat, ...}`. `status` is one of *Formed, Partial, Formed cancelled, Formed weak, Present, Present mitigated, Borderline, Not formed, Not present, Not applicable*. The plain-English title and explanation come from `Plain.yoga()`.
 
| Group | Yoga (kind) | Formation | Cancellation / weakening | Formulation |
|---|---|---|---|---|
| Wealth | Dhana (`dhana`) | Sambandha between lords of houses 1, 2, 5, 9, 11 (each pair); or one planet ruling two of 2, 5, 9, 11 | One-way aspect = Partial | BPHS dhana yoga chapter |
| Wealth | Lakshmi (`lakshmi`) | 9th lord in own/exalted/moolatrikona in a kendra or trikona, and lagna lord not debilitated or combust | | Common formulation |
| Wealth | Daridra (`daridra`) | 11th lord in 6, 8 or 12 (and not also the lagna lord) | Jupiter aspects or joins it → mitigated | Common formulation |
| Power | Raja (`raja`) | Kendra lord (1, 4, 7, 10) with trikona lord (5, 9; lagna as trikona is marked weaker) | One-way aspect = Partial; flags 6/8/12 ownership | BPHS |
| Power | Yogakaraka (`yogakaraka`) | One planet owning both a kendra and a trikona | | Laghu Parashari |
| Power | Dharma-Karmadhipati (`dkay`) | 9th and 10th lords in sambandha | | BPHS |
| Power | Amala (`amala`) | Only natural benefics in the 10th from lagna or the Moon | | Phaladeepika |
| Great-person | Ruchaka, Bhadra, Hamsa, Malavya, Shasha (`mahapurusha`) | Mars, Mercury, Jupiter, Venus or Saturn in own/exalted/moolatrikona sign in a kendra from lagna | | BPHS / Phaladeepika |
| Moon | Gaja Kesari (`gaja`) | Jupiter in a kendra from the Moon | Weak if Jupiter is debilitated, combust or in an enemy sign | Common formulation |
| Moon | Chandra-Mangala (`chandramangala`) | Moon and Mars together or 7th from each other | | Common formulation |
| Moon | Adhi (`adhi`) | Benefics (Mercury, Jupiter, Venus) 6th, 7th, 8th from the Moon; two or more houses = Formed | One house = Partial | Phaladeepika |
| Moon | Sunapha / Anapha / Durudhara (`moonflank`) | Planets (not Sun or nodes) 2nd / 12th / both from the Moon | | Phaladeepika |
| Moon | Kemadruma (`kemadruma`) | No planet 2nd, 12th or with the Moon | Cancelled if planets are in kendras from lagna or the Moon, or Jupiter aspects the Moon | Phaladeepika |
| Sun | Budha-Aditya (`budha`) | Sun and Mercury in the same sign | Weak if Mercury is combust | Common formulation |
| Sun | Vesi / Vasi / Ubhayachari (`sunflank`) | Planets (not Moon or nodes) 2nd / 12th / both from the Sun | Weak (mixed) if Mars or Saturn is involved | Phaladeepika |
| Learning | Saraswati (`saraswati`) | Jupiter, Venus, Mercury all in kendras, trikonas or the 2nd, with Jupiter strong | Weak if any of them is combust | Common formulation |
| Special | Parivartana (`parivartana`) | Two planets in each other's signs: Maha (both houses good), Khala (3rd involved), Dainya (6/8/12 involved) | | Phaladeepika |
| Special | Neecha Bhanga (`neecha`) | For each debilitated planet: debilitation-sign lord or exaltation-sign lord in a kendra from lagna/Moon; aspected by its sign lord; exalted in D9 | No condition met = not cancelled | Common formulation |
| Special | Vipareeta Raja (`vipareeta`) | Lord of 6 (Harsha), 8 (Sarala) or 12 (Vimala) placed in 6, 8 or 12 | Excluded if that planet also rules the lagna | BPHS |
| Special | Shubha / Papa Kartari (`kartari`) | Benefics / malefics in both the 2nd and 12th from lagna | | Common formulation |
| Caution | Kuja dosha (`kuja`) | Mars in 1, 2, 4, 7, 8, 12 from lagna, Moon or Venus | Popular South Indian sign exemptions (e.g. 7th in Makara/Karka), Mars in own/exalted sign, Simha/Kumbha, Jupiter or Moon aspect/conjunction | **South Indian popular list**; texts vary |
| Caution | Kala Sarpa (`kalasarpa`) | All seven planets on one side of the Rahu–Ketu axis | | Modern formulation |
| Caution | Guru Chandala (`chandala`) | Jupiter with Rahu | | Common formulation |
| Caution | Grahan (`grahan`) | Sun or Moon with Rahu or Ketu | | Common formulation |
| Caution | Shakata (`shakata`) | Moon 6th, 8th or 12th from Jupiter | Cancelled if the Moon is in a kendra from lagna | Phaladeepika |
| Caution | Gandanta Moon (`gandanta`) | Moon in the last 3°20′ of a water sign or the first 3°20′ of a fire sign | Within 3′ of the edge = Borderline ("Too close to call") | **Broad definition**; narrower ones exist |
| Caution | Asta (`asta`) | Mars–Saturn combust (orbs above) | | Surya Siddhanta |
 
Categories map `kind → cat` at the end of `yogas()` and drive the Yogas tab groups (`Plain.CATS`).
 
---
 
## 9. Plain-language layer and guidance
 
- **`plain.js`:**
  - English names: `EN`, `FULL` ("Moon (Chandra)").
  - House meanings: `HOUSE` (12) and short words `HSHORT`.
  - Tara meanings, status labels, confidence labels: `CONF` maps Certain → *Calculated*, Likely → *Traditional reading*, Guessing → *Possible*.
  - Saturn phases.
  - `yoga(y, chart)` returns `{title, text}` per yoga `kind`.
- **`advice.js`, `build(chart, calendar, gochar)`**, returns `{life, avoid, career, glance}`. Each item is `{conf, head, text, detail}`.
  - **Living well:** rising-sign traits; lagna lord's house; Moon strength (waxing, Jupiter support); current Dasha themes; present positive yogas.
  - **Avoid:**
    - risky sub-periods (Rahu, Ketu, or dusthana lords);
    - Sade Sati or Ashtama Shani;
    - Kuja dosha;
    - combust planets;
    - Chandrashtama dates and "hardest" days in the next 45 days;
    - the Rahu/Ketu axis.
  - **Career:** 10th lord's house; top three planets by `careerScores()` with their field lists; partnership or employment preference from 7th-house affliction; next Mahadasha.
  - **Career scoring:**
    - +3 for the 10th lord;
    - +2 for a planet in the 10th;
    - +1.5 for aspecting the 10th;
    - +1 for the lagna lord;
    - +1 for own/exalted sign;
    - +1 for a D10 kendra, and +1 more for the D10 10th;
    - +1 for being strong in D10;
    - −1 if combust or debilitated.
---
 
## 10. Language system (i18n)
 
**How it works** (`src/i18n.js`)
1. `ui.js` renders everything in English.
2. A `MutationObserver` calls `tr(text)` on every added text node and on `aria-label`, `title` and `placeholder`.
3. `tr()` tries the following in order:
   1. an exact dictionary match, also trying a capitalisation variant and a trailing full stop;
   2. ordinals ("5th" → "5ನೇ", "5-ാം", "5வது");
   3. "Planet 12°34′ R" chart labels;
   4. templates, tried longest-literal first and bucketed by their first four characters;
   5. sign and planet names in brackets;
   6. stripping trailing punctuation;
   7. " · "-separated parts;
   8. splitting into sentences.
4. **Templates** use `{a}`, `{b}`… placeholders. Captured values are themselves translated: names, house meanings, lists split on "; ", " or ", ", " and " and ". The localised word for "and" comes from `LANGS[lang].and`.
5. **Originals are remembered** (`WeakMap`), and the observer ignores its own writes, so switching language always re-translates from English. Version 1.4 fixed a bug here.
6. **Dates** use `Intl.DateTimeFormat` with `kn-IN`, `ml-IN` or `ta-IN`. **Names** of planets, signs and nakshatras use traditional local forms (Malayalam uses Kerala names such as മേടം and അശ്വതി).
**Dictionary format** (`src/dict/*.js`, concatenated in filename order):
```js
I18N_DICT.push(
  ["English source text", "ಕನ್ನಡ", "മലയാളം", "தமிழ்"],
  ["Sub-period until {a} ›", "{a} ವರೆಗೆ ಭುಕ್ತಿ ›", "{a} വരെ അപഹാരം ›", "{a} வரை புக்தி ›"],
);
```
- The English must match what the UI renders **exactly**, including curly apostrophes (’), en dashes (–) and the › character.
- Placeholders may be reordered in a translation to fit grammar. Keep names in nominative form inside templates, because the translator inserts them as-is.
- Avoid very generic templates such as `"{a} {b}."`: they swallow unrelated sentences. Give every template a distinctive literal.
**Deliberately not translated** (`data-noi18n` or absent from the dictionary):
- the labels **Settings** and **Reset** (so anyone can recover from a wrong language);
- the brand name;
- the "Show astrology detail" bodies, which are technical and English by design;
- Gurudev's quotes, kept in his original English with the meaning shown below;
- city names, AI provider names, and the chart marks R, c, ex, deb, vg.
**Adding a string:** add a row to the right `src/dict/` file, rebuild, and run `tests/ui_test.py`. The language scan fails if any visible English is left untranslated.
 
**Adding a language** (for example Telugu):
1. Add it to `LANGS` with its locale and "and" word.
2. Add its column to every dictionary row.
3. Add its names to `NAMES` and its `MANTRA` script.
4. Add a picker button in `template.html`.
5. Add a Google Fonts family and a `:lang(te)` CSS rule.
6. Add its column to `translations.csv` export and to `build()` in `i18n.js`. The `['kn','ml','ta']` loops must include it.
---
 
## 11. Optional AI layer
 
- **Off by default** on GitHub Pages. Turned on in Settings → *Advanced: AI advice (optional)*. Inside claude.ai, built-in Claude is enabled by default and needs no key.
- **Providers** (`src/llm.js`, one adapter each):
| Provider | Endpoint |
|---|---|
| Anthropic | `/v1/messages`, with the browser-access header |
| OpenAI | `/v1/chat/completions` with `max_completion_tokens` |
| Gemini | `:generateContent` |
| OpenAI-compatible | base URL + `/chat/completions` |
| Ollama | `/api/chat`, `format: json` |
 
- **Prompt contract:**
  - The AI receives only `chartSummary()`: positions, houses, yogas, Dasha, transits, uncertainty flags. It never receives the name or birthplace.
  - It is told to write in the chosen language for a non-expert, to never invent data, and to avoid medical, lifespan, fear and gemstone content.
  - It must return JSON: `{life_advice[], avoid[], career{summary, paths[], timing[]}}`, with `head`, `text` and `confidence` fields.
- **Rendering:** the output is validated, truncated and shown as plain text in the same card layout, with a provider badge.
- **Key storage:** in memory by default; saved in `localStorage` only if the user ticks "Remember on this device". Cleared by "Clear saved settings" or **Reset**.
---
 
## 12. Guide for LLMs and AI assistants
 
### 12.1 Ground rules (never break these)
 
1. **Never edit `index.html`, `dist/` or `translations.csv` directly.** Edit `src/`, then run `python3 build.py`.
2. **Engine and rules are regression-tested.** After any change to `engine.js` or `jyotish.js`, run `node tests/engine.test.js`. If a result changes *on purpose*, update `REF` in the test and explain why in the commit message.
3. **Every visible English string needs translations** in all three languages (`src/dict/`). Run `python3 tests/ui_test.py`; its language scan fails on leftovers.
4. **Build DOM only with `el()`** and `textContent`. Never use `innerHTML` with chart data, user input or AI output.
5. **AI never calculates.** Don't move any computation into prompts. Don't send names, birthplaces or raw birth times to providers.
6. **Never store birth data.** The only storage keys are listed in [Section 13a](#13a-security-privacy-and-storage).
7. **Keep the disclaimer gating** (must tick before Continue) and keep "Settings" and "Reset" in English.
8. **No new external scripts or network hosts** without updating the security rule in `build.py` (`CSP`) and this README.
9. **Keep the philosophy** ([Section 1](#1-core-philosophy)): plain language, no fear words, honest confidence labels.
10. **Bump `VERSION`** in `build.py`, the footer in `template.html` and the [Changelog](#17-changelog) for user-visible changes.
### 12.2 Recipes
 
| Task | Steps |
|---|---|
| **Add a yoga** | (1) In `jyotish.js → yogas()`, call `add(name, status, conf, how, effect, {kind:'newkind', ...})`. (2) Map `newkind` to a group in the `CAT` table. (3) Add a `case 'newkind'` in `Plain.yoga()` returning `{title, text}`. (4) Optionally add the kind to the positive-yoga list in `advice.js`. (5) Add dictionary rows for every new title and sentence. (6) Add a row to the [Yoga catalogue](#8-yoga-catalogue). (7) Rebuild and run both test suites. |
| **Change UI text** | Edit the English in `ui.js`, `plain.js` or `advice.js`; update the matching dictionary row (same English key) in `src/dict/`; rebuild; run the UI tests. |
| **Add a city** | Add `['Name', lat, lon]` to `CITIES` in `ui.js`. City names are not translated. |
| **Change day-rating rules** | Edit `TARA_RATE` / `CB_RATE` / `calendar()` in `jyotish.js`; update [Section 7](#7-jyotisha-rules) and the explanation strings (and their dictionary rows). |
| **Add an AI provider** | Add an entry to `LLM.PROVIDERS` and a `case` in `LLM.call()`; add its host to `CSP` `connect-src` in `build.py`; add a mock to `tests/ui_test.py`. |
| **Change styles** | All CSS is in `src/template.html`. Colours are CSS variables on `:root`, with dark mode under `prefers-color-scheme` and `[data-theme]`. Check phones at 360 px. |
| **Update the disclaimer** | Edit the markup in `template.html` (`#disclaimer`) and its rows in `src/dict/04-disclaimer-and-controls.js`; keep the quotes short and attributed, with links. |
 
### 12.3 Starter prompt for a new session
 
> You are editing **Jataka**, a static single-page Vedic astrology web app. Read `README.md` fully, especially Sections 1, 5, 10 and 12, and `AGENTS.md`. Source code is in `src/`; `index.html` is generated by `python3 build.py` and must never be edited directly. Keep the core philosophy (map not destiny, deterministic maths, plain language, privacy, honest confidence labels). For any change: (1) state which files and functions you will change and why; (2) make the change in `src/`; (3) add or update translations in `src/dict/` for Kannada, Malayalam and Tamil; (4) run `python3 build.py`, `node tests/engine.test.js` and `python3 tests/ui_test.py`; (5) update the README sections affected, the version and the changelog. My change request is: …
 
---
 
## 13. Share previews (WhatsApp and social)
 
`src/template.html` carries Open Graph and Twitter tags (title, description, `og:image` = `https://jataka.shinojs.in/og-image.png`, 1200×630 PNG). WhatsApp ignores SVG, so the PNG is required. WhatsApp caches previews: after changing the image or text, share `https://jataka.shinojs.in/?v=N` with a new N once. If the domain changes, update `og:url` and both image URLs.
 
## 13a. Security, privacy and storage
 
**Security rule** (`CSP` in `build.py`, added only to `index.html`)
 
| Directive | Allows | Why |
|---|---|---|
| `script-src` | `'unsafe-inline'`, `https://gc.zgo.at` | The app's own inline script, plus the GoatCounter script. A hash would break whenever line endings change (seen in testing). Outside scripts remain blocked. |
| `style-src` / `font-src` | inline styles, Google Fonts | Fonts: Mukta, Tiro Devanagari Sanskrit, Noto Sans Kannada / Malayalam / Tamil |
| `img-src` | `'self'`, `data:`, GoatCounter | Favicon, inline logo, counter pixel |
| `connect-src` | The listed AI providers, GoatCounter, `localhost` | Optional AI calls and anonymous counting only |
| `base-uri`, `form-action`, `object-src` | none | Hardening |
 
To use another OpenAI-compatible host, add its `https://` origin to `connect-src` and rebuild.
 
**Analytics:** GoatCounter (`shinojs.goatcounter.com`) counts page views anonymously, with no cookies and no birth data. It's loaded over `https://`; the protocol-relative `//` form breaks on `file://`. To remove it, delete `GOATCOUNTER` from `build.py`. *Hardening idea:* pin GoatCounter's versioned script with its published integrity hash.
 
**Browser storage** (all cleared by **Reset**)
 
| Key | Contents |
|---|---|
| `jataka.lang.v1` | Chosen language code |
| `jataka.disclaimer.v1` | Languages whose disclaimer was accepted, e.g. `["en","ml"]` |
| `jataka.llm.v1` | AI settings (provider, model, endpoint, length) and API key, only if "Remember on this device" is ticked |
| `jataka.ui.v1` | Display preferences (mantra on/off) |
 
Birth details, charts and AI responses are never stored.
 
---
 
## 14. Testing
 
| Suite | Command | What it proves |
|---|---|---|
| Engine | `node tests/engine.test.js` | Meeus Example 47.a (Moon, within 0.0001°); Example 33.a (Venus); Lahiri at J2000 = 23.857092°; the neutral reference chart reproduces lagna, all nine grahas (sign, degree, nakshatra-pada, house), Mahadasha dates and the yoga set |
| Browser | `python3 tests/ui_test.py` | Mantra gating; desktop tabs and keyboard; Settings ↔ Back; logo home link; mobile at 360, 390 and 414 px (bottom nav, guidance switcher, day list, yogas, More sheet, tap targets ≥ 44 px, no sideways scroll); no untranslated English in Kannada, Malayalam and Tamil; the disclaimer correct in every language-switch order; disclaimer gating and Back; Reset; five AI providers with mocked replies; no page errors |
 
**Reference chart (neutral test data, not a real person):** 1 January 2000, 12:00 IST, New Delhi (28.6139° N, 77.2090° E). Expected values, for example lagna Meena 13°11′07″ and Moon Tula 16°42′28″ in Swati pada 4, are stored in `tests/engine.test.js`.
 
---
 
## 15. Decision log
 
| Decision | Alternatives considered | Reason |
|---|---|---|
| Own astronomy engine (Meeus + Schlyter + JPL elements) | Swiss Ephemeris, server APIs | Swiss Ephemeris is AGPL or a paid licence and needs data files; APIs would send birth data off-device. The chosen models reach arc-second (Moon) to arc-minute (planets) accuracy, which is enough for signs, nakshatras and padas; borderline cases are flagged instead. |
| Single self-contained `index.html` | Multi-file site, framework, build tools | Works on GitHub Pages, `file://` and claude.ai artifacts alike, with nothing to install. |
| English-first rendering + DOM translation | Translating inside every function | Keeps the calculation and rules code language-agnostic; one dictionary file per area; an automated leftover scan. |
| Rule-based guidance as the default; AI optional | AI-first | Deterministic, free, private and testable; AI only rephrases. |
| Whole-sign houses, mean node, 365.25-day Dasha year | Bhava chalit, true node, 360-day year | The most common South Indian practice; documented so they can be changed knowingly. |
| Inline-script security rule (no hash) | Hash-pinned script | A hash broke the page whenever line endings changed; outside scripts remain blocked. |
| Lamp in the mantra screen; original Ganapathi line art for the logo | Deity image on the mantra screen; stock art | Respectful and original, with no copyright concerns. |
| Neutral reference chart in tests | A real person's chart | Keeps personal birth data out of a public repository. |
| "Settings" and "Reset" always in English | Translating them | Lets anyone recover from choosing the wrong language. |
 
---
 
## 16. References
 
**Astronomy**
- Jean Meeus, *Astronomical Algorithms*, 2nd ed., Willmann-Bell, 1998: chapters 12 (sidereal time), 22 (nutation), 25 (Sun), 33 (planets, Example 33.a), 47 (Moon, Example 47.a).
- Paul Schlyter, *How to compute planetary positions*: https://stjarnhimlen.se/comp/ppcomp.html, with a worked tutorial at https://stjarnhimlen.se/comp/tutorial.html and rise/set times at https://stjarnhimlen.se/comp/riset.html.
- NASA JPL Solar System Dynamics, *Approximate Positions of the Planets* (Keplerian elements, 1800–2050): https://ssd.jpl.nasa.gov/planets/approx_pos.html
- F. Espenak and J. Meeus, *Polynomial Expressions for Delta T* (Five Millennium Canon of Solar Eclipses): https://eclipse.gsfc.nasa.gov/SEcat5/deltatpoly.html
- Astrodienst, *Swiss Ephemeris documentation*, §2.8.5 "The Spica/Citra tradition and the Lahiri ayanamsha" (anchor value used here): https://www.astro.com/swisseph/swisseph.htm
- J. H. Lieske et al. (1977), IAU 1976 precession constants (general precession in longitude).
**Jyotisha (classical texts; any standard translation)**
- *Brihat Parashara Hora Shastra* (BPHS): houses, vargas, dignity, aspects, Vimshottari, raja/dhana/mahapurusha yogas.
- Mantreswara, *Phaladeepika*: parivartana types, Kemadruma and its cancellation, Adhi, Sunapha/Anapha/Durudhara, Vesi/Vasi/Ubhayachari, Amala, Shakata.
- *Laghu Parashari* (Jataka Chandrika): functional benefics/malefics and yogakaraka.
- *Saravali*, *Jataka Parijata*: cross-checks for yoga formulations.
- *Surya Siddhanta*: combustion orbs.
- Muhurta tradition (e.g. *Muhurta Chintamani*): Tara Bala, Chandra Bala, Chandrashtama.
**Philosophy and disclaimer sources**
- Gurudev Sri Sri Ravi Shankar, Art of Living Wisdom Q&A, 10 May 2015 ("Astrology is not fatalistic"): https://www.artofliving.org/wisdom-q-a-10-may-2015-qa-16
- Gurudev Sri Sri Ravi Shankar, Art of Living Wisdom Q&A, 30 June 2012 (practices as checks and balances; "sadhana brings freedom, to a great extent"): https://www.artofliving.org/wisdom-q-a-30-june-2012-qa2
**Tools and services**
- Google Fonts: Mukta, Tiro Devanagari Sanskrit, Noto Sans Kannada, Noto Sans Malayalam, Noto Sans Tamil (SIL Open Font License).
- GoatCounter (privacy-friendly analytics): https://www.goatcounter.com/
- Playwright (browser tests): https://playwright.dev/
---
 
## 17. Changelog
 
Versions before 1.4 are labelled retroactively from the build history.
 
| Version | Changes |
|---|---|
| 1.4.1 | Share preview for WhatsApp and social apps (Open Graph tags + og-image.png); README updated for the custom domain |
| 1.4 | Logo and name as a home link; disclaimer Back button; Settings turns into Back while open; Reset (two-tap) clears all saved data; AI optional and off by default (Advanced section); fixed language switching leaving text in the previous language; version stamp in the footer; modular repository with build script and tests |
| 1.3 | Must-read disclaimer in four languages, with Gurudev quotes and sources |
| 1.2 | Kannada, Malayalam and Tamil; first-visit language picker; Ganapathi logo; GoatCounter |
| 1.1 | Mobile redesign (bottom navigation, guidance switcher, day list); Yogas tab with 12 new yogas (33 checks) |
| 1.0 | Mantra screen; tabbed layout and at-a-glance overview; plain-English layer; AI settings with five providers; GitHub Pages build |
 
---
 
## Disclaimer
 
> **This is a high-level overview.** Jataka gives a broad, rule-based reading of your birth chart from classical Jyotisha texts. It is not a complete reading by an experienced astrologer.
>
> **Jyotisha is like Google Maps, not a fixed destiny.** A map shows the road ahead: smooth stretches, traffic, sharp turns. But you choose the route and how you drive. In the same way, the tendencies in your Jataka are not absolute. Your values, choices, effort, devotion and spiritual practice can change how they unfold.
>
> In Gurudev Sri Sri Ravi Shankar's words: "Astrology is not fatalistic." He also teaches that practices like meditation, satsang and chanting act as checks and balances on planetary effects, and that "sadhana brings freedom, to a great extent."
>
> **Not professional advice.** Don't rely on this alone for medical, legal, financial or marriage decisions. Consult qualified professionals and people you trust. **Accuracy depends on your birth time.** **Your birth details stay in your browser and are never stored.**
 
---
 
## Licence and credits
 
- **Code:** MIT. See `LICENSE`.
- **Logo:** original Ganapathi line art created for this project (same licence).
- **Fonts:** SIL Open Font License, via Google Fonts.
- **Quotes:** short excerpts attributed to Gurudev Sri Sri Ravi Shankar, with links to Art of Living's official pages. For commercial use, consider asking Art of Living for permission.
- **Translations:** machine-assisted, and need native-speaker review. Use `translations.csv`, which has a `review_notes` column.
 

# AGENTS.md: read this first (for ChatGPT, Claude, Copilot and other AI coding assistants)
 
**Project:** Jataka, a static single-page Vedic astrology app (South Indian chart, Lahiri ayanamsa, Vimshottari dasha) in English, Kannada, Malayalam and Tamil. GitHub Pages serves `index.html`.
 
**Before changing anything, read `README.md` Sections 1 (philosophy), 5 (architecture), 10 (i18n) and 12 (LLM guide).**
 
## Non-negotiable rules
1. `index.html`, `dist/` and `translations.csv` are **generated**. Edit `src/`, then run `python3 build.py`.
2. Run `node tests/engine.test.js` after touching `src/engine.js` or `src/jyotish.js`. Results must not change unless intended and explained.
3. Every visible English string needs a row in `src/dict/*.js` with Kannada, Malayalam and Tamil. `python3 tests/ui_test.py` fails on untranslated text.
4. Build DOM with `el()` and `textContent` only. Never use `innerHTML` with data, user input or AI output.
5. AI never calculates. Never send names, birthplaces or raw birth times to AI providers. Never store birth data.
6. Keep the disclaimer gate, and keep the "Settings" and "Reset" labels in English.
7. New network hosts must be added to `CSP` in `build.py` and documented in README Section 13a.
8. Plain language first, no fear words, keep the Calculated / Traditional reading / Possible confidence labels.
9. User-visible change? Bump `VERSION` in `build.py`, the footer version in `src/template.html`, and the README changelog.
## Map
| File | Role |
|---|---|
| `src/engine.js` | Astronomy (Moon, Sun, planets, nodes, lagna, sunrise, Lahiri, ΔT) |
| `src/jyotish.js` | Chart, vargas, dignity, aspects, dasha, 33 yogas, day ratings, transits, sensitivity |
| `src/plain.js` | Plain-English names, house meanings, yoga explanations |
| `src/advice.js` | Rule-based guidance and the at-a-glance summary |
| `src/i18n.js` + `src/dict/` | Translator (exact + `{a}` templates) and dictionaries |
| `src/llm.js` | Optional AI providers |
| `src/ui.js` | All UI behaviour |
| `src/template.html` | Markup and CSS |
 
## Workflow
State the files and functions you'll change → edit `src/` → update `src/dict/` → `python3 build.py` → `node tests/engine.test.js` → `python3 tests/ui_test.py` → update README and changelog.
 

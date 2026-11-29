#!/usr/bin/env python3
"""Build Jataka from src/ into a single self-contained index.html (GitHub Pages) and a claude.ai artifact variant.
Usage: python3 build.py          (no dependencies beyond the Python standard library)"""
import json, pathlib, re, subprocess, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / 'src'
ORDER = [('DICT', None), ('I18N', 'i18n.js'), ('ENGINE', 'engine.js'), ('JYOTISH', 'jyotish.js'),
         ('PLAIN', 'plain.js'), ('ADVICE', 'advice.js'), ('LLM', 'llm.js'), ('UI', 'ui.js')]
VERSION = '1.4'

CSP = ("default-src 'none'; script-src 'unsafe-inline' https://gc.zgo.at; style-src 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com; img-src 'self' data: https://shinojs.goatcounter.com; "
       "connect-src https://api.anthropic.com https://api.openai.com https://generativelanguage.googleapis.com https://openrouter.ai "
       "https://api.groq.com https://shinojs.goatcounter.com http://localhost:* http://127.0.0.1:*; base-uri 'none'; form-action 'none'; object-src 'none'")
GOATCOUNTER = '<script data-goatcounter="https://shinojs.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'

def dict_source():
    files = sorted((SRC / 'dict').glob('*.js'))
    return ''.join(f.read_text(encoding='utf-8') for f in files)

def assemble():
    t = (SRC / 'template.html').read_text(encoding='utf-8')
    for key, name in ORDER:
        code = dict_source() if name is None else (SRC / name).read_text(encoding='utf-8')
        if '</script' in code.lower():
            raise SystemExit(f'{name}: contains </script>, which would break the inline script')
        marker = f'/*__{key}__*/'
        if marker not in t:
            raise SystemExit(f'template.html is missing {marker}')
        t = t.replace(marker, code)
    return t

def static_variant(page):
    page = page.replace('<meta charset="utf-8">',
        f'<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="{CSP}">\n<meta name="referrer" content="no-referrer">', 1)
    page = page.replace('<link rel="icon" href="data:image/svg+xml,',
        '<link rel="icon" type="image/svg+xml" href="favicon.svg">\n<link rel="alternate icon" href="data:image/svg+xml,', 1)
    return page.replace('</body>', GOATCOUNTER + '\n</body>', 1)

def translations_csv():
    """Export every dictionary entry for native-speaker review (uses Node if available)."""
    js = dict_source() + ';process.stdout.write(JSON.stringify(I18N_DICT))'
    try:
        rows = json.loads(subprocess.run(['node'], input=js, capture_output=True, text=True, check=True).stdout)
    except Exception as e:
        print('translations.csv skipped (Node.js not found):', e); return
    seen, out = set(), [['english', 'kannada', 'malayalam', 'tamil', 'review_notes']]
    for r in rows:
        if r[0] in seen: continue
        seen.add(r[0]); out.append(r + [''])
    q = lambda s: '"' + str(s).replace('"', '""') + '"'
    (ROOT / 'translations.csv').write_text('\ufeff' + '\r\n'.join(','.join(q(c) for c in r) for r in out), encoding='utf-8')
    print('translations.csv rows:', len(out) - 1)

if __name__ == '__main__':
    page = assemble()
    (ROOT / 'index.html').write_text(static_variant(page), encoding='utf-8')
    (ROOT / 'dist').mkdir(exist_ok=True)
    (ROOT / 'dist' / 'jataka-claude-artifact.html').write_text(page, encoding='utf-8')
    translations_csv()
    print(f'Built index.html (v{VERSION}) and dist/jataka-claude-artifact.html')

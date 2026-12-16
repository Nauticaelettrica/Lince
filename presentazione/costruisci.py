# Inserisce presentazione/sorgente.html dentro src/worker.js (rotta /presentazione).
# Uso: python3 presentazione/costruisci.py   (da rilanciare dopo ogni modifica a sorgente.html)
import json, pathlib, re
qui = pathlib.Path(__file__).resolve().parent
w = qui.parent / 'src' / 'worker.js'
page = (qui / 'sorgente.html').read_text(encoding='utf-8')
src = w.read_text(encoding='utf-8')
m = re.search(r'^const PAGE=.*$', src, flags=re.M)
assert m, 'PAGE non trovata in src/worker.js'
nuova = 'const PAGE=' + json.dumps(page, ensure_ascii=False).replace('</', '<\\/') + ';'
src = src[:m.start()] + nuova + src[m.end():]
w.write_text(src, encoding='utf-8')
print('ok', w, len(src))

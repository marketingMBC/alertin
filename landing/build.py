# Arma index.html (autocontenido) desde src.html + conectores.json. Uso: python3 build.py
import json, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'src.html'), encoding='utf-8').read()
conn = json.load(open(os.path.join(here, 'conectores.json'), encoding='utf-8'))
data = json.dumps(conn, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
out = src.replace('__CONN__', data)
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(out)
print(f'index.html: {len(out):,} bytes, {len(conn)} conectores')

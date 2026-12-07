# Solo lectura: mide remisiones explícitas en corpus-legal/articulos/*.jsonl
import json, re, sys, glob, os, collections
D = sys.argv[1]; HEUR = len(sys.argv)>2
HMAP={'oguc-ds-47':'lguc-dfl-458','ley-21718':'lguc-dfl-458','ley-21826':'lguc-dfl-458','ley-20016':'lguc-dfl-458','ley-21561':'codigo-del-trabajo','ley-20123':'codigo-del-trabajo','ley-21855':'ley-21719','ds-76-mintrab':'ley-16744','ds-44-2024-mintrab':'ley-16744'}
SLUG = {}  # slug -> set of article ids normalized
recs = []
for f in sorted(glob.glob(os.path.join(D, '*.jsonl'))):
    slug = os.path.basename(f)[:-6]
    for l in open(f, encoding='utf-8'):
        r = json.loads(l); r['slug'] = slug; recs.append(r)
def norm_id(a):
    if not a: return None
    a = re.sub(r'\(DEL ART\. PRIMERO\)', '', a, flags=re.I)
    a = a.strip().rstrip('.').strip().lower()
    a = re.sub(r'\s+', ' ', a).replace('°','').replace('º','')
    return a
ids = collections.defaultdict(set)
for r in recs:
    n = norm_id(r.get('articulo'))
    if n: ids[r['slug']].add(n)
# external norm cues -> slug
EXT = [
 (r'ley general de urbanismo y construcciones|ley general de urbanismo|\bdfl\.? n?[°º]? ?458', 'lguc-dfl-458'),
 (r'ordenanza general', 'oguc-ds-47'),
 (r'c[óo]digo del trabajo', 'codigo-del-trabajo'),
 (r'ley n?[°º.]* ?16\.744', 'ley-16744'), (r'ley n?[°º.]* ?19\.628', 'ley-19628'),
 (r'ley n?[°º.]* ?21\.719', 'ley-21719'), (r'ley n?[°º.]* ?20\.123', 'ley-20123'),
 (r'ley n?[°º.]* ?21\.442', 'ley-21442'), (r'ley n?[°º.]* ?21\.718', 'ley-21718'),
 (r'ley n?[°º.]* ?21\.826', 'ley-21826'), (r'ley n?[°º.]* ?21\.561', 'ley-21561'),
 (r'ley n?[°º.]* ?20\.016', 'ley-20016'), (r'ley n?[°º.]* ?21\.305', 'ley-21305'),
 (r'decreto supremo n?[°º.]* ?594|d\.?s\.? n?[°º.]* ?594', 'ds-594-minsal'),
 (r'ley n?[°º.]* ?[\d.]+|decreto (con fuerza de ley|supremo|ley)? ?n?[°º.]* ?[\d.]+|c[óo]digo (civil|penal|de procedimiento)', 'EXTERNA'),
]
SUF = r'(?:\s*(?:bis|ter|qu[áa]ter|quinquies|sexies|septies|octies|nonies|novies|decies|undecies|duodecies))?'
NUMX = r'\d+(?:\.\d+)*(?:\.?\s?[°º]|\.o\b)?' + SUF + r'(?:\s*-\s*[a-z]\b)?'
ART = re.compile(r'\b(art[íi]culos?|arts?\.)\s+(' + NUMX + r'(?:\s*(?:,|y|e|al|a)\s+' + NUMX + r')*)', re.I)
ONE = re.compile(NUMX, re.I)
INC = re.compile(r'\bincisos?\s+(anterior|precedente|siguiente|primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|final|\d+)', re.I)
NOTA = re.compile(r'(?<![a-záéíóú] )\b(?:L\.|LEY|D\.L\.|DL)\s*N?[°º.]*\s*\d{1,2}\.?\d{3}\b')
LET = re.compile(r'\bletras?\s+[a-zñ]\)', re.I)
NUM = re.compile(r'\b(n[úu]meros?|numerales?)\s+\d+', re.I)
stats = collections.Counter(); target = collections.Counter(); bynorm = collections.Counter()
srcper = collections.Counter(); inc_kind = collections.Counter(); unresolved = collections.Counter()
for r in recs:
    if r.get('derogado'): continue
    t = re.sub(r'\s+', ' ', r.get('texto') or '')
    t = ' ' + re.sub(r'\s+', ' ', t)
    stats['registros_vigentes'] += 1
    nr = 0
    stats['notas_modificacion'] += len(NOTA.findall(t))
    for m in ART.finditer(t):
        pre = t[max(0,m.start()-30):m.start()]
        if re.search(r'\b(LEY|DL|DFL|D\.S\.|DS|Ley)\s*N?[°º.]*\s*[\d.]+\s*,?\s*$', pre):
            continue
        if m.start() < 3: continue
        if m.group(1) == 'Art.':
            stats['marca_Art_abreviada_nota'] += 1; continue
        tail = t[m.end():m.end()+90].lower()
        dest = r['slug']; ext = False
        mm = re.match(r'\s*(?:,\s*)?(?:inciso \w+,?\s*)?(?:letra \w\),?\s*)?(?:n[úu]mero \d+,?\s*)?(de la|del|de esta|de este|de dicha|de dicho|de la presente|del presente)\s', tail)
        if mm:
            if re.match(r'\s*(?:,\s*)?(?:inciso \w+,?\s*)?(?:letra \w\),?\s*)?(?:n[úu]mero \d+,?\s*)?(de esta|de este|de la presente|del presente)', tail):
                dest = r['slug']
            else:
                dest = None
                for pat, s in EXT:
                    if re.search(pat, tail[:80]): dest = s; break
                if dest is None: dest = 'OTRA'
        for n in ONE.findall(m.group(2)):
            nid = re.sub(r'\s+', ' ', re.sub(r'\.?\s?[°º]|\.o\b','',n.strip().lower())).replace(' - ', '-').replace(' -','-').replace('- ','-')
            if nid == norm_id(r.get('articulo')):
                stats['autorreferencia_excluida'] += 1; continue
            stats['ref_articulo'] += 1; nr += 1
            if dest in ('EXTERNA','OTRA'):
                stats['ref_a_norma_fuera_corpus'] += 1; continue
            if HEUR and dest == r['slug'] and r['slug'] in HMAP and nid not in ids[dest]:
                d2 = HMAP[r['slug']]
                if d2 == 'lguc-dfl-458' and r['slug']=='oguc-ds-47' and '.' in nid: d2 = dest
                dest_eff = d2
            else: dest_eff = dest
            if nid in ids[dest_eff]:
                dest = dest_eff
                stats['ref_resuelta_en_corpus'] += 1
                if dest != r['slug']: stats['ref_inter_norma_resuelta'] += 1
                target[(dest, nid)] += 1; bynorm[dest] += 1
            else:
                stats['ref_no_resuelta'] += 1; unresolved[(dest, nid)] += 1
    for m in INC.finditer(t):
        stats['ref_inciso'] += 1; inc_kind[m.group(1).lower()] += 1; nr += 1
    stats['ref_letra'] += len(LET.findall(t)); nr += len(LET.findall(t))
    stats['ref_numero'] += len(NUM.findall(t))
    if nr: stats['registros_con_remision'] += 1
    srcper[r['slug']] += nr
print(json.dumps(stats, indent=1))
print('TOP destinos:'); [print(c, d, n) for (d,n),c in target.most_common(15)]
print('Por norma destino:', bynorm.most_common())
print('Por norma origen (todas las marcas):', srcper.most_common())
print('Incisos:', inc_kind.most_common(8))
print('No resueltas top:', unresolved.most_common(10))

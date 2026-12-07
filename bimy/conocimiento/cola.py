"""cola.py done <slug> [nuevo1 nuevo2 ...]  |  cola.py next  |  cola.py stats"""
import sys,re,os,datetime
B=os.path.dirname(os.path.abspath(__file__));P=B+'/BACKLOG.md'
s=open(P).read()
AREA={'Normativa':'normativa','Industria':'industria-chile','Oficio':'oficio','Inmobiliario':'inmobiliario','Tipos':'proyectos','Ciencia':'ciencia'}
def area_of(slug):
    cur=None
    for l in s.splitlines():
        if l.startswith('## '):
            cur=next((v for k,v in AREA.items() if k in l),cur)
        m=re.match(r'- \[.\] P\d (\S+)',l)
        if m and m.group(1)==slug:
            a=re.search(r'\(area: (\S+)\)',l); return a.group(1) if a else cur
    return None
cmd=sys.argv[1]
if cmd=='done':
    slug=sys.argv[2];ar=area_of(slug) or 'oficio'
    s=re.sub(r'- \[~\] (P\d '+re.escape(slug)+' )',r'- [x] \1',s)
    known=set(re.findall(r'- \[.\] P\d (\S+)',s));add=[n for n in sys.argv[3:] if n not in known]
    if add:
        if '## Nuevos (propuestos por fichas)' not in s: s+='\n## Nuevos (propuestos por fichas)\n'
        s+=''.join(f'- [ ] P1 {n} — propuesto por {slug} (area: {ar})\n' for n in add)
    open(P,'w').write(s);print('done',slug,'nuevos',len(add))
elif cmd=='next':
    for pr in ('P0','P1','P2'):
        for l in s.splitlines():
            m=re.match(r'- \[ \] '+pr+r' (\S+) — (.*)',l)
            if m:
                slug=m.group(1);ar=area_of(slug)
                if len(sys.argv)>2 and ar!=sys.argv[2]: continue
                s=s.replace(l,l.replace('- [ ]','- [~]',1),1);open(P,'w').write(s)
                print(f'{slug}\t{ar}\t{re.sub(r" \(area: \S+\)","",m.group(2))}');sys.exit()
    print('VACIO')
elif cmd=='stats':
    print({k:len(re.findall(r'- \['+k+r'\]',s)) for k in [' ','~','x']})

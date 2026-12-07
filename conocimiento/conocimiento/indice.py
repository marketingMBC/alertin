import os,re,json,glob
B=os.path.dirname(os.path.abspath(__file__))
rows=[];nq=0;nt=0
for f in sorted(glob.glob(B+'/fichas/*/*.md')):
    t=open(f).read();title=(re.search(r'^# (.+)',t,re.M) or [None,os.path.basename(f)])[1]
    conf=(re.search(r'Confianza:\s*(\w+)',t) or [None,'?'])[1]
    slug=os.path.basename(f)[:-3];q=B+f'/preguntas-eval/{slug}.jsonl'
    n=sum(1 for l in open(q) if l.strip()) if os.path.exists(q) else 0;nq+=n
    rows.append(f"| {f.split('/')[-2]} | [{title}](fichas/{f.split('/')[-2]}/{slug}.md) | {conf} | {n} |")
for g in glob.glob(B+'/glosario/*.md'): nt+=sum(1 for l in open(g) if l.startswith('- **'))
out=f"# Índice del conocimiento de Alertín\n\n{len(rows)} fichas · {nq} preguntas de evaluación · {nt} términos de glosario\n\n| Área | Ficha | Confianza | Preguntas |\n|---|---|---|---|\n"+"\n".join(rows)+"\n"
open(B+'/INDICE.md','w').write(out);print(out.splitlines()[2])

"""Junta os resumos aprofundados (pessoal/gaby/revisao/<dia>/resumo-aprofundado_*.md) numa apostila única (HTML para wkhtmltopdf). Uso: python3 tools/apostila_resumos.py e depois wkhtmltopdf."""
import sys,re,html,glob
sys.path.insert(0,"tools")
from correcao_html import CSS, inline, md
fs=sorted(glob.glob("pessoal/gaby/revisao/2026-*/resumo-aprofundado_*.md"))
parts=[];toc=[]
for i,f in enumerate(fs):
    t=open(f,encoding="utf-8").read()
    m=re.search(r"^# (.+)$",t,re.M); title=m.group(1).strip(); body=t.replace(m.group(0),"",1)
    title=title.replace("Resumo de estudo — ","").replace("Resumo aprofundado — ","")
    toc.append(f'<li><a href="#d{i}">{inline(title)}</a></li>')
    parts.append(f'<section class="dia" id="d{i}"><h1>{inline(title)}</h1><div class="card">{md(body)}</div></section>')
extra="""
body{background:#fff!important;color:#111!important}
.dia{page-break-before:always}
.capa{height:900px;display:flex;flex-direction:column;justify-content:center}
.capa h1{font-size:34px;margin:0 0 12px}
.capa p{font-size:16px;color:#333}
.toc li{margin:5px 0;font-size:14px}
.theme{display:none}
"""
page=f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Apostila COFEN 2026 — Cargo 407</title>
<style>{CSS}{extra}</style></head><body><main>
<div class="capa"><div class="eyebrow">COFEN 2026 · Cargo 407 · Analista de TIC · Quadrix</div>
<h1>Apostila de estudo com fontes oficiais</h1>
<p>Resumos dos assuntos estudados de 27/11 a 23/12/2026, um por dia do cronograma, com a letra da lei conferida no Planalto e no site do Cofen, normas técnicas e documentação oficial, jurisprudência que cai em concursos, pegadinhas da Quadrix e quadros de memorização.</p>
<p>Gaby · versão gerada pelo tools/apostila_resumos.py. Nada aqui substitui o texto oficial: cada resumo traz os links das fontes.</p></div>
<section class="dia"><h1>Sumário</h1><ol class="toc">{''.join(toc)}</ol></section>
{''.join(parts)}
</main></body></html>"""
open("pessoal/gaby/resumos/apostila_cofen-2026_cargo-407.html","w",encoding="utf-8").write(page)
print(len(fs))

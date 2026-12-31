#!/usr/bin/env python3
"""Monta o site "Material de estudo" de uma pessoa: uma página com todos os dias.

Uso (da raiz do repositório):
    python3 tools/material_site.py <pessoa> <pasta-de-saída>

Para cada pasta `pessoal/<pessoa>/revisao/AAAA-MM-DD_tema/`, grava `dias/AAAA-MM-DD.json`
(textos do dia em HTML: resumo aprofundado, folha, gabarito, padrão de resposta, roteiro,
correção) e copia para `f/AAAA-MM-DD/` os arquivos para baixar (PDFs, flashcards, fonte do
áudio). Grava também `dias.json` (índice) e copia `tools/material_site.html` como index.html.
Os .md do repositório continuam sendo a fonte: mudou o .md, rodar de novo e republicar.
"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from correcao_html import inline, md  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ORDEM = [  # (prefixo do arquivo, rótulo da aba)
    ("resumo-aprofundado_", "Resumo aprofundado"),
    ("folha-de-estudo_", "Folha do dia"),
    ("roteiro_", "Roteiro"),
    ("padrao-de-resposta_", "Padrão de resposta"),
    ("gabarito-do-teste-se_", "Gabarito do Teste-se"),
]


def parte(path, rotulo):
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^# (.+)$", text, re.M)
    titulo = m.group(1).strip() if m else path.stem
    body = text.replace(m.group(0), "", 1) if m else text
    return {"id": re.sub(r"[^a-z0-9]+", "-", rotulo.lower()).strip("-"), "rotulo": rotulo,
            "titulo": inline(titulo), "html": md(body)}


def main():
    pessoa, out = sys.argv[1], Path(sys.argv[2])
    base = ROOT / "pessoal" / pessoa
    out.mkdir(parents=True, exist_ok=True)
    (out / "dias").mkdir(exist_ok=True)
    if (out / "f").exists():
        shutil.rmtree(out / "f")
    indice = []
    for pasta in sorted((base / "revisao").glob("20??-??-??_*")):
        d = pasta.name[:10]
        partes, baixar = [], []
        for pref, rot in ORDEM:
            for f in sorted(pasta.glob(pref + "*.md")):
                partes.append(parte(f, rot))
        corr = base / "respostas" / pasta.name / "correcao.md"
        if not corr.exists():
            corr = next(iter(sorted((base / "respostas").glob(d + "_*/correcao.md"))), None)
        if corr and corr.exists():
            partes.append(parte(corr, "Correção"))
        if not partes:
            continue
        dest = out / "f" / d
        dest.mkdir(parents=True)
        arquivos = sorted(pasta.glob("*.pdf"))
        if corr and corr.with_suffix(".pdf").exists():
            arquivos.append(corr.with_suffix(".pdf"))
        arquivos += sorted((base / "flashcards").glob(d + "_*"))
        arquivos += sorted((base / "audio" / "notebooklm").glob(d + "_*.md"))
        for f in arquivos:
            shutil.copy2(f, dest / f.name)
            if f.suffix == ".pdf":
                tipo = "PDF"
            elif f.suffix == ".tsv":
                tipo = "Flashcards · Anki"
            elif "flashcards" in f.parts:
                tipo = "Flashcards · NotebookLM"
            else:
                tipo = "Fonte do áudio · NotebookLM"
            rot = next((r for pf, r in ORDEM if f.name.startswith(pf)), None)
            if f.name == "correcao.pdf":
                rot = "Correção"
            rotulo = f"{rot} (PDF)" if rot and tipo == "PDF" else tipo
            baixar.append({"nome": f.name, "rotulo": rotulo, "tipo": tipo, "kb": max(1, round(f.stat().st_size / 1024))})
        principal = next((p for p in partes if p["rotulo"] in ("Folha do dia", "Roteiro")), partes[0])
        titulo = re.sub(r"<[^>]+>", "", principal["titulo"])
        titulo = re.sub(r"^(Folha de estudo|Roteiro|Revisão|Resumo aprofundado)\s*[—-]\s*", "", titulo)
        titulo = re.sub(r"^\d{2}/\d{2}(/\d{4})?\s*(\([^)]*\))?\s*[—·-]\s*", "", titulo)
        dia = {"d": d, "titulo": titulo, "partes": partes, "arquivos": baixar}
        (out / "dias" / f"{d}.json").write_text(json.dumps(dia, ensure_ascii=False), encoding="utf-8")
        indice.append({"d": d, "titulo": titulo, "abas": [p["rotulo"] for p in partes]})
    (out / "dias.json").write_text(json.dumps(indice, ensure_ascii=False), encoding="utf-8")
    shutil.copy2(ROOT / "tools" / "material_site.html", out / "index.html")
    print(f"ok: {len(indice)} dias em {out}")


if __name__ == "__main__":
    main()

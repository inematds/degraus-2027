#!/usr/bin/env python3
"""Confere o resumo.md contra o pedidos.csv e escreve a prova.md. Sai com 1 se algo não bater."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
with (AQUI / "pedidos.csv").open(encoding="utf-8") as f:
    pedidos = list(csv.DictReader(f))
resumo = (AQUI / "resumo.md").read_text(encoding="utf-8")
produto, vezes = Counter(p["produto"] for p in pedidos).most_common(1)[0]


def linha(comeco):
    m = re.search(rf"^- {comeco}: (.+)$", resumo, re.M)
    return m.group(1).strip() if m else "(linha não encontrada)"


testes = [
    ("pedidos", linha("Pedidos"), str(len(pedidos))),
    ("soma dos valores", linha("Soma dos valores"), f"R$ {sum(int(p['valor']) for p in pedidos)}"),
    ("produto que mais saiu", linha("Produto que mais saiu"), f"{produto} ({vezes} pedidos)"),
]
prova = [f"{'OK' if tem == certo else 'FALHOU'} {nome}: resumo diz {tem}, o arquivo dá {certo}"
         for nome, tem, certo in testes]
(AQUI / "prova.md").write_text("\n".join(prova) + "\n", encoding="utf-8")
print("\n".join(prova))
sys.exit(any(p.startswith("FALHOU") for p in prova))

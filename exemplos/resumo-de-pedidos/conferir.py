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
    achadas = re.findall(rf"^\s*[-*]?\s*{comeco}:\s*(.+)$", resumo, re.M | re.I)
    if len(achadas) != 1:
        return f"({len(achadas)} linhas de {comeco.lower()}; tem de ser uma só)"
    return achadas[0].strip()


def igual(tem, certo):
    """R$ 215,00 e R$ 215 são o mesmo valor; maiúscula e espaço a mais não contam."""
    def limpo(t):
        return re.sub(r",00$", "", re.sub(r"\s+", "", t.lower()).rstrip("."))
    return limpo(tem) == limpo(certo)


testes = [
    ("pedidos", linha("Pedidos"), str(len(pedidos))),
    ("soma dos valores", linha("Soma dos valores"), f"R$ {sum(int(p['valor']) for p in pedidos)}"),
    ("produto que mais saiu", linha("Produto que mais saiu"), f"{produto} ({vezes} pedidos)"),
]
prova = [f"{'OK' if igual(tem, certo) else 'FALHOU'} {nome}: resumo diz {tem}, o arquivo dá {certo}"
         for nome, tem, certo in testes]
(AQUI / "prova.md").write_text("\n".join(prova) + "\n", encoding="utf-8")
print("\n".join(prova))
sys.exit(any(p.startswith("FALHOU") for p in prova))

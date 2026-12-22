#!/usr/bin/env python3
"""Subiu? — diz em que degrau da escada uma tarefa sua está, pela prova que existe na pasta dela.

  python3 subiu.py escada                      mostra os degraus e a aula de cada subida
  python3 subiu.py novo minhas-tarefas/<nome>  cria a pasta da tarefa com os modelos
  python3 subiu.py ver <pasta>                 diz o degrau, o que falta e a próxima aula
  python3 subiu.py ver <pasta> --idioma en     o mesmo, com as aulas em inglês (es: espanhol)
  python3 subiu.py anotar <pasta> --prova sim --corrigi nao --presente sim [--quem ia] [--data AAAA-MM-DD]

O programa confere se a prova existe e tem a forma certa. Ele não julga se o trabalho ficou bom: isso é com você.
Só usa a biblioteca padrão do Python 3.8+, não usa IA nem internet.
"""
import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

CURSO = "https://inematds.github.io/do-chat-ao-agente-{}-v72/aulas/{}/"
DEGRAUS = {
    1: ("Você faz tudo", "sem IA"),
    2: ("A IA ajuda, você copia e cola", "no chat"),
    3: ("Construindo", "a IA faz a tarefa na sua pasta e você aprova"),
    4: ("Monitorando", "a IA faz e traz a prova; você só confere a prova"),
    5: ("A IA fazendo o que você fazia", "roda no horário e só chama você se falhar"),
}
AULAS = {  # aula do Do chat ao agente que ajuda a chegar a cada degrau
    2: [("A pasta é o contexto", CURSO.format("terminal", "pasta"))],
    3: [("Primeiro o agente lê, depois ele muda", CURSO.format("terminal", "primeira-tarefa"))],
    4: [("AGENTS.md, Skills e memória que dá para conferir", CURSO.format("terminal", "agents-md")),
        ("Onde ficam os portões", CURSO.format("filas", "portoes"))],
    5: [("Agenda com portão", CURSO.format("redes", "agenda-e-portao")),
        ("O dia seguinte: conferir e medir", CURSO.format("filas", "dia-seguinte"))],
}
CAMPOS = ["data", "quem_fez", "prova_passou", "precisei_corrigir", "eu_estava_presente"]
RODADAS_4, DIAS_5 = 3, 7
MODELOS = {
    "ficha.txt": "tarefa: <TROCAR: o nome da tarefa, ex.: resumo semanal dos pedidos>\n"
                 "critica: <TROCAR: sim ou nao. sim = mexe com dinheiro, cliente, saúde, contrato ou publicação>\n"
                 "entrega: <TROCAR: o arquivo que a tarefa produz, ex.: resumo.md>\n",
    "pedido.md": "<TROCAR: cole aqui o pedido que você já usa no chat e que deu certo>\n",
    "AGENTS.md": "# Regras desta tarefa\n\n- <TROCAR: uma regra que dá para conferir, ex.: todo número do resumo existe em pedidos.csv>\n"
                 "- <TROCAR: segunda regra>\n- <TROCAR: terceira regra>\n",
}


class Erro(Exception):
    """Problema na pasta que a pessoa precisa corrigir."""


def texto(p):
    return p.read_text(encoding="utf-8-sig").strip() if p.is_file() else ""


def preenchido(t):
    return bool(t) and "<TROCAR" not in t


def sim_nao(v, onde):
    v = (v or "").strip().lower().replace("ã", "a")
    if v not in ("sim", "nao"):
        raise Erro(f"{onde}: escreva sim ou nao (está '{v}')")
    return v == "sim"


def ler_ficha(pasta):
    bruto = texto(pasta / "ficha.txt")
    if not bruto:
        raise Erro(f"não achei {pasta / 'ficha.txt'}; crie a pasta com: python3 subiu.py novo {pasta}")
    if not preenchido(bruto):
        raise Erro("ficha.txt ainda tem <TROCAR…>; preencha as três linhas")
    f = dict((k.strip().lower(), v.strip()) for k, v in (l.split(":", 1) for l in bruto.splitlines() if ":" in l))
    faltam = [k for k in ("tarefa", "critica", "entrega") if not f.get(k)]
    if faltam:
        raise Erro("ficha.txt sem: " + ", ".join(faltam))
    entrega = Path(f["entrega"])
    if entrega.is_absolute() or ".." in entrega.parts:
        raise Erro("entrega: use um arquivo de dentro da pasta da tarefa")
    f["critica"] = sim_nao(f["critica"], "ficha.txt, critica")
    return f


def ler_diario(pasta):
    p = pasta / "diario.csv"
    if not p.is_file():
        return []
    linhas = []
    with p.open(encoding="utf-8-sig", newline="") as arq:
        leitor = csv.DictReader(arq)
        if leitor.fieldnames != CAMPOS:
            raise Erro("diario.csv: a primeira linha tem de ser " + ",".join(CAMPOS))
        for n, l in enumerate(leitor, 2):
            onde = f"diario.csv, linha {n}"
            try:
                dia = date.fromisoformat((l["data"] or "").strip())
            except ValueError:
                raise Erro(f"{onde}: data no formato AAAA-MM-DD") from None
            quem = (l["quem_fez"] or "").strip().lower()
            if quem not in ("ia", "eu"):
                raise Erro(f"{onde}: quem_fez é ia ou eu")
            if dia > date.today():
                raise Erro(f"{onde}: a data {dia.isoformat()} ainda não chegou")
            linhas.append(dict(data=dia, ia=quem == "ia", prova=sim_nao(l["prova_passou"], onde),
                               corrigi=sim_nao(l["precisei_corrigir"], onde), presente=sim_nao(l["eu_estava_presente"], onde)))
    return sorted(linhas, key=lambda x: x["data"])


def limpa(r):
    return r["ia"] and r["prova"] and not r["corrigi"]


def dias_limpos(diario):
    """Dias diferentes, do mais novo para trás, até a primeira rodada com problema."""
    dias = set()
    for r in reversed(diario):
        if not limpa(r):
            # um dia com qualquer rodada ruim não conta
            dias.discard(r["data"])
            break
        dias.add(r["data"])
    return len(dias)


def conferir(pasta):
    """Devolve (ficha, degrau, {degrau: [(passou, texto)]})."""
    f, diario = ler_ficha(pasta), ler_diario(pasta)
    regras = [l for l in texto(pasta / "AGENTS.md").splitlines() if re.match(r"\s*([-*]|\d+[.)])\s+\S", l) and "<TROCAR" not in l]
    # toda linha (menos título) tem de começar com OK, e FALHOU em qualquer lugar da prova segura a subida
    bruta = texto(pasta / "prova.md")
    prova = [l for l in bruta.splitlines() if l.strip() and not l.startswith("#")]
    prova_ok = bool(prova) and "falhou" not in bruta.lower() and all(re.match(r"\s*([-*]\s+)?OK\b", l, re.I) for l in prova)
    alarme = texto(pasta / "alarme-testado.txt")
    ultimas = diario[-RODADAS_4:]
    n = dias_limpos(diario)
    testes = {
        2: [(preenchido(texto(pasta / "pedido.md")), "o pedido que funciona está guardado em pedido.md")],
        3: [(bool(texto(pasta / f["entrega"])), f"a entrega está na pasta ({f['entrega']})"),
            (any(r["ia"] for r in diario), "o diario.csv tem pelo menos 1 rodada feita pela IA")],
        4: [(len(regras) >= 3, f"o AGENTS.md tem 3 regras ou mais, em lista (tem {len(regras)})"),
            (prova_ok, "na prova.md, toda linha começa com OK e nenhuma tem FALHOU"),
            (len(ultimas) == RODADAS_4 and all(limpa(r) for r in ultimas),
             f"as últimas {RODADAS_4} rodadas foram da IA, passaram na prova e não precisaram de correção")],
        5: [(n >= DIAS_5, f"{DIAS_5} dias diferentes de rodada sem correção (tem {n})"),
            ("FALHOU" in alarme, "o alarme foi testado: alarme-testado.txt guarda o aviso de FALHOU que chegou a você"),
            (bool(diario) and limpa(diario[-1]) and not diario[-1]["presente"], "a última rodada aconteceu sem você por perto")],
    }
    degrau = 1
    for d in (2, 3, 4) + (() if f["critica"] else (5,)):
        if not all(ok for ok, _ in testes[d]):
            break
        degrau = d
    return f, degrau, testes


def link(url, idioma):
    """As aulas existem em português, inglês (en/) e espanhol (es/)."""
    return url if idioma == "pt" else url.replace("/aulas/", f"/{idioma}/aulas/")


def mostrar(pasta, idioma="pt"):
    f, degrau, testes = conferir(pasta)
    nome, onde = DEGRAUS[degrau]
    print(f"Tarefa: {f['tarefa']}\nDegrau {degrau}: {nome} ({onde})\n")
    if degrau == 5:
        print("Subiu até o fim. Continue anotando: a primeira falha faz a tarefa voltar a ser acompanhada por você.")
        return 0
    if degrau == 4 and f["critica"]:
        print("Este é o teto certo: a tarefa é crítica, então a IA prepara e você confere sempre.")
        return 0
    alvo = degrau + 1
    print(f"Para subir ao degrau {alvo} ({DEGRAUS[alvo][0]}):")
    for ok, t in testes[alvo]:
        print(f"  [{'OK' if ok else 'falta'}] {t}")
    print("\nAula que ajuda:")
    for t, u in AULAS[alvo]:
        print(f"  {t}: {link(u, idioma)}")
    return 0


def novo(pasta):
    if pasta.exists() and any(pasta.iterdir()):
        raise Erro(f"{pasta} já existe e tem arquivos; escolha outro nome")
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, t in MODELOS.items():
        (pasta / nome).write_text(t, encoding="utf-8")
    (pasta / "diario.csv").write_text(",".join(CAMPOS) + "\n", encoding="utf-8")
    print(f"Pasta criada: {pasta}\nPreencha ficha.txt e pedido.md e rode: python3 subiu.py ver {pasta}")
    return 0


def anotar(pasta, a):
    ler_ficha(pasta)
    ler_diario(pasta)  # não acrescenta em diário quebrado
    try:
        dia = date.fromisoformat(a.data) if a.data else date.today()
    except ValueError:
        raise Erro("--data no formato AAAA-MM-DD") from None
    if dia > date.today():
        raise Erro(f"a data {dia.isoformat()} ainda não chegou")
    p = pasta / "diario.csv"
    atual = p.read_text(encoding="utf-8-sig") if p.is_file() else ",".join(CAMPOS) + "\n"
    if not atual.endswith("\n"):
        atual += "\n"
    p.write_text(atual + ",".join([dia.isoformat(), a.quem, a.prova, a.corrigi, a.presente]) + "\n", encoding="utf-8")
    print(f"Anotado: {dia.isoformat()}")
    return 0


def escada(idioma="pt"):
    for d, (nome, onde) in DEGRAUS.items():
        print(f"Degrau {d}: {nome} ({onde})")
        for t, u in AULAS.get(d, []):
            print(f"    para chegar aqui: {t}: {link(u, idioma)}")
    print("\nO degrau é da tarefa, não da pessoa. Tarefa crítica para no degrau 4.")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Diz em que degrau da escada uma tarefa sua está.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--idioma", choices=["pt", "en", "es"], default="pt", help="idioma das aulas nos links")
    sub.add_parser("escada", help="mostra os degraus e as aulas", parents=[comum])
    for c, h in (("novo", "cria a pasta da tarefa"), ("ver", "diz o degrau e o que falta"), ("anotar", "registra uma rodada")):
        s = sub.add_parser(c, help=h, parents=[comum] if c == "ver" else [])
        s.add_argument("pasta", type=Path)
    s.add_argument("--quem", choices=["ia", "eu"], default="ia")
    for o in ("prova", "corrigi", "presente"):
        s.add_argument(f"--{o}", choices=["sim", "nao"], required=True)
    s.add_argument("--data")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "escada":
            return escada(a.idioma)
        if a.cmd == "novo":
            return novo(a.pasta)
        return mostrar(a.pasta, a.idioma) if a.cmd == "ver" else anotar(a.pasta, a)
    except Erro as e:
        print(f"Atenção: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

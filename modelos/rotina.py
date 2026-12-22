#!/usr/bin/env python3
"""Rotina do degrau 5: a IA faz a tarefa, o conferidor confere e, se algo falhar, você é avisado.

Fica na pasta da tarefa. O que ela usa está em rotina.txt:
  agente: claude ou codex
  aviso: tela (janela de aviso do computador) ou um comando seu, que recebe a mensagem no fim

  python3 rotina.py                  uma rodada completa
  python3 rotina.py --testar-alarme  provoca uma falha, sem chamar a IA, para você ver o aviso chegar
"""
import os
import platform
import shlex
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

PASTA = Path(__file__).resolve().parent
LIMITE = 30 * 60  # segundos para a IA terminar
PEDIDO = ("Siga o AGENTS.md e faça a tarefa do pedido.md nesta pasta, do começo, a partir dos dados. "
          "Grave de novo o arquivo da entrega. Não mude os dados, o conferir.py nem a rotina.")
AGENTES = {
    "claude": ["claude", "-p", PEDIDO, "--permission-mode", "acceptEdits"],
    "codex": ["codex", "exec", "--skip-git-repo-check", "-s", "workspace-write", PEDIDO],
}


def campos(nome):
    p = PASTA / nome
    linhas = p.read_text(encoding="utf-8-sig").splitlines() if p.is_file() else []
    return {k.strip().lower(): v.strip() for k, v in (l.split(":", 1) for l in linhas if ":" in l)}


def diario_da_rotina(texto):
    with (PASTA / "rotina.log").open("a", encoding="utf-8") as f:
        f.write(texto.rstrip() + "\n")


def avisar(mensagem, aviso):
    """Devolve True se o aviso saiu. O ALARME.txt é gravado antes, de qualquer jeito."""
    sistema, ambiente = platform.system(), dict(os.environ)
    if aviso != "tela":
        cmd = shlex.split(aviso, posix=sistema != "Windows") + [mensagem]
    elif sistema == "Darwin":
        cmd = ["osascript", "-e", "on run a", "-e", 'display notification (item 1 of a) with title "Alarme da tarefa" sound name "Basso"',
               "-e", "end run", mensagem]
    elif sistema == "Windows":
        cmd = ["msg", "*", "/time:0", mensagem]
    else:
        # a agenda (cron) não conhece a sua tela; este é o endereço padrão dela no Linux
        ambiente.setdefault("DBUS_SESSION_BUS_ADDRESS", f"unix:path=/run/user/{os.getuid()}/bus")
        cmd = ["notify-send", "-u", "critical", "Alarme da tarefa", mensagem]
    try:
        return subprocess.run(cmd, env=ambiente, timeout=60, capture_output=True).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def alarme(motivo, aviso):
    mensagem = f"{datetime.now():%Y-%m-%d %H:%M} FALHOU: {motivo} (pasta {PASTA.name})"
    with (PASTA / "ALARME.txt").open("a", encoding="utf-8") as f:
        f.write(mensagem + "\n")
    saiu = avisar(mensagem, aviso)
    diario_da_rotina(mensagem + ("" if saiu else " | o aviso NÃO saiu, só o ALARME.txt"))
    print(mensagem)
    print("Aviso enviado. Confira se você viu." if saiu else
          "O aviso não saiu neste computador: só gravei ALARME.txt. Troque a linha aviso: do rotina.txt.", file=sys.stderr)
    return 1


def rodada(agente, aviso):
    if agente not in AGENTES:
        return alarme("rotina.txt: escreva agente: claude ou agente: codex", aviso)
    entrega = PASTA / campos("ficha.txt").get("entrega", "")
    if not (PASTA / "conferir.py").is_file() or not entrega.name or entrega == PASTA:
        return alarme("falta conferir.py ou a linha entrega: na ficha.txt", aviso)
    caminhos = [str(Path.home() / d) for d in (".local/bin", ".npm-global/bin")] + ["/usr/local/bin", "/opt/homebrew/bin"]
    os.environ["PATH"] = os.pathsep.join([os.environ.get("PATH", "")] + caminhos)
    programa = shutil.which(agente)
    if not programa:
        return alarme(f"não achei o programa {agente}", aviso)
    antes = entrega.stat().st_mtime_ns if entrega.is_file() else None
    diario_da_rotina(f"===== {datetime.now():%Y-%m-%d %H:%M} {agente}")
    try:
        r = subprocess.run([programa] + AGENTES[agente][1:], cwd=PASTA, stdin=subprocess.DEVNULL, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=LIMITE)
    except subprocess.TimeoutExpired:
        return alarme(f"a IA passou de {LIMITE // 60} minutos", aviso)
    diario_da_rotina((r.stdout or "")[-4000:] + (r.stderr or "")[-1000:])
    if r.returncode:
        return alarme("a IA saiu com erro; veja rotina.log", aviso)
    if not entrega.is_file() or entrega.stat().st_mtime_ns == antes:
        return alarme(f"a IA não gravou {entrega.name} nesta rodada", aviso)
    c = subprocess.run([sys.executable, str(PASTA / "conferir.py")], cwd=PASTA, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    diario_da_rotina(c.stdout + c.stderr)
    if c.returncode:
        return alarme("a entrega não passou na prova; veja prova.md", aviso)
    diario_da_rotina(f"{datetime.now():%Y-%m-%d %H:%M} OK")
    print("OK: a IA fez e a prova passou.")
    return 0


def main():
    cfg = campos("rotina.txt")
    aviso = cfg.get("aviso") or "tela"
    if sys.argv[1:] == ["--testar-alarme"]:
        return alarme("teste do alarme", aviso)
    if sys.argv[1:]:
        print(__doc__)
        return 2
    return rodada(cfg.get("agente", "").lower(), aviso)


if __name__ == "__main__":
    sys.exit(main())

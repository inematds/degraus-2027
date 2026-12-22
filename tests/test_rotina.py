"""A rotina com uma IA de mentira: um programa chamado claude ou codex que grava (ou não) o resumo."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CERTO = (RAIZ / "exemplos/resumo-de-pedidos/resumo.md").read_text(encoding="utf-8")


@unittest.skipIf(os.name == "nt", "a IA de mentira é um script de Linux/Mac")
class Rotina(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.p, self.bin = Path(t.name) / "tarefa", Path(t.name) / "bin"
        shutil.copytree(RAIZ / "exemplos/resumo-de-pedidos", self.p)
        shutil.copy(RAIZ / "modelos/rotina.py", self.p)
        self.bin.mkdir()
        self.aviso = Path(t.name) / "aviso.txt"
        self.script("avisador", f'echo "$1" > "{self.aviso}"')

    def script(self, nome, corpo):
        f = self.bin / nome
        f.write_text("#!/bin/sh\n" + corpo + "\n", encoding="utf-8")
        f.chmod(0o755)

    def rodar(self, agente="codex", *args):
        (self.p / "rotina.txt").write_text(f"agente: {agente}\naviso: {self.bin / 'avisador'}\n", encoding="utf-8")
        env = {**os.environ, "PATH": f"{self.bin}:/usr/bin:/bin", "HOME": str(self.bin)}
        return subprocess.run([sys.executable, str(self.p / "rotina.py"), *args], env=env, capture_output=True).returncode

    def ia(self, nome, texto):
        self.script(nome, f"cat > resumo.md <<'FIM'\n{texto}\nFIM")

    def test_rodada_boa_com_os_dois_agentes(self):
        for a in ("claude", "codex"):
            self.ia(a, CERTO)
            self.assertEqual(self.rodar(a), 0)
        self.assertFalse((self.p / "ALARME.txt").exists())

    def test_entrega_errada_avisa(self):
        self.ia("codex", CERTO.replace("215", "250"))
        self.assertEqual(self.rodar(), 1)
        self.assertIn("não passou na prova", self.aviso.read_text(encoding="utf-8"))
        self.assertIn("FALHOU", (self.p / "ALARME.txt").read_text(encoding="utf-8"))

    def test_ia_que_nao_grava_avisa_mesmo_com_resumo_antigo_certo(self):
        self.script("codex", "exit 0")
        self.assertEqual(self.rodar(), 1)
        self.assertIn("não gravou", self.aviso.read_text(encoding="utf-8"))

    def test_ia_com_erro_ou_agente_desconhecido_avisa(self):
        self.script("codex", "exit 3")
        self.assertEqual(self.rodar(), 1)
        self.assertEqual(self.rodar("outro"), 1)

    def test_testar_alarme(self):
        self.assertEqual(self.rodar("codex", "--testar-alarme"), 1)
        self.assertIn("FALHOU: teste do alarme", self.aviso.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

import contextlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
import subiu  # noqa: E402


def rodar(*args):
    s, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(s), contextlib.redirect_stderr(e):
        c = subiu.main([str(a) for a in args])
    return c, s.getvalue() + e.getvalue()


class Subiu(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.p = Path(self.t.name) / "tarefa"
        rodar("novo", self.p)
        self.ficha()

    def ficha(self, critica="nao", entrega="resumo.md"):
        self.g("ficha.txt", f"tarefa: teste\ncritica: {critica}\nentrega: {entrega}\n")

    def g(self, nome, t):
        (self.p / nome).write_text(t, encoding="utf-8")

    def rodada(self, dia, prova="sim", corrigi="nao", presente="sim", quem="ia"):
        c, s = rodar("anotar", self.p, "--data", f"2026-12-{dia:02}", "--prova", prova, "--corrigi", corrigi,
                     "--presente", presente, "--quem", quem)
        self.assertEqual(c, 0, s)

    def degrau(self):
        return subiu.conferir(self.p)[1]

    def ate3(self):
        self.g("pedido.md", "faça o resumo")
        self.g("resumo.md", "pronto")

    def ate4(self):
        self.ate3()
        self.g("AGENTS.md", "- a\n- b\n- c\n")
        self.g("prova.md", "OK total confere\n")

    def test_pasta_nova_sem_preencher_avisa(self):
        q = Path(self.t.name) / "outra"
        rodar("novo", q)
        c, s = rodar("ver", q)
        self.assertEqual(c, 2)
        self.assertIn("TROCAR", s)

    def test_novo_nao_sobrescreve(self):
        self.assertEqual(rodar("novo", self.p)[0], 2)

    def test_sem_pedido_guardado_e_degrau_1(self):
        self.assertEqual(self.degrau(), 1)

    def test_pedido_guardado_e_degrau_2(self):
        self.g("pedido.md", "faça o resumo")
        self.assertEqual(self.degrau(), 2)

    def test_entrega_feita_por_mim_nao_sobe(self):
        self.ate3()
        self.rodada(1, quem="eu")
        self.assertEqual(self.degrau(), 2)

    def test_entrega_da_ia_e_degrau_3(self):
        self.ate3()
        self.rodada(1, corrigi="sim")
        self.assertEqual(self.degrau(), 3)

    def test_tres_rodadas_limpas_com_prova_e_degrau_4(self):
        self.ate4()
        for d in (1, 2, 3):
            self.rodada(d)
        self.assertEqual(self.degrau(), 4)

    def test_prova_com_falha_segura_no_3(self):
        self.ate4()
        self.g("prova.md", "OK total\nFALHOU produto\n")
        for d in (1, 2, 3):
            self.rodada(d)
        self.assertEqual(self.degrau(), 3)

    def sete(self):
        self.ate4()
        for d in range(1, 8):
            self.rodada(d, presente="nao")

    def test_sete_dias_sem_alarme_fica_no_4(self):
        self.sete()
        self.assertEqual(self.degrau(), 4)

    def test_sete_dias_com_alarme_e_degrau_5(self):
        self.sete()
        self.g("alarme-testado.txt", "2026-12-07 FALHOU: teste do alarme")
        self.assertEqual(self.degrau(), 5)

    def test_sete_rodadas_no_mesmo_dia_nao_contam_como_sete_dias(self):
        self.ate4()
        self.g("alarme-testado.txt", "FALHOU: teste")
        for _ in range(7):
            self.rodada(1, presente="nao")
        self.assertEqual(self.degrau(), 4)

    def test_correcao_no_meio_zera_a_conta(self):
        self.sete()
        self.g("alarme-testado.txt", "FALHOU: teste")
        self.rodada(8, corrigi="sim", presente="nao")
        self.assertEqual(self.degrau(), 3)

    def test_presente_na_ultima_nao_e_5(self):
        self.sete()
        self.g("alarme-testado.txt", "FALHOU: teste")
        self.rodada(8, presente="sim")
        self.assertEqual(self.degrau(), 4)

    def test_critica_para_no_4(self):
        self.sete()
        self.g("alarme-testado.txt", "FALHOU: teste")
        self.ficha(critica="sim")
        self.assertEqual(self.degrau(), 4)
        self.assertIn("teto certo", rodar("ver", self.p)[1])

    def test_nao_com_acento_vale(self):
        self.ficha(critica="Não")
        self.assertFalse(subiu.ler_ficha(self.p)["critica"])

    def test_entrega_fora_da_pasta_recusada(self):
        self.ficha(entrega="../fora.md")
        self.assertEqual(rodar("ver", self.p)[0], 2)

    def test_diario_quebrado_diz_a_linha(self):
        self.g("diario.csv", ",".join(subiu.CAMPOS) + "\n18/12/2026,ia,sim,nao,sim\n")
        c, s = rodar("ver", self.p)
        self.assertEqual(c, 2)
        self.assertIn("linha 2", s)

    def test_exemplo_do_repo_esta_no_3_e_mostra_a_aula(self):
        c, s = rodar("ver", RAIZ / "exemplos/resumo-de-pedidos")
        self.assertEqual(c, 0)
        self.assertIn("Degrau 3: Construindo", s)
        self.assertIn("agents-md", s)

    def test_conferidor_do_exemplo_aprova_o_certo_e_pega_o_errado(self):
        q = Path(self.t.name) / "ex"
        shutil.copytree(RAIZ / "exemplos/resumo-de-pedidos", q)
        cmd = [sys.executable, str(q / "conferir.py")]
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        r = q / "resumo.md"
        r.write_text(r.read_text(encoding="utf-8").replace("215", "250"), encoding="utf-8")
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 1)
        self.assertIn("FALHOU soma", (q / "prova.md").read_text(encoding="utf-8"))

    def test_conferidor_aceita_centavos_e_recusa_linha_repetida(self):
        q = Path(self.t.name) / "ex"
        shutil.copytree(RAIZ / "exemplos/resumo-de-pedidos", q)
        cmd, r = [sys.executable, str(q / "conferir.py")], q / "resumo.md"
        r.write_text(r.read_text(encoding="utf-8").replace("R$ 215", "R$ 215,00"), encoding="utf-8")
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        r.write_text(r.read_text(encoding="utf-8") + "- Pedidos: 999\n", encoding="utf-8")
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 1)

    def test_prova_com_falhou_minusculo_ou_nao_ok_segura(self):
        self.ate4()
        for d in (1, 2, 3):
            self.rodada(d)
        self.assertEqual(self.degrau(), 4)
        for ruim in ("OK total\nFalhou produto\n", "NÃO OK\n", "OK total\n## FALHOU produto\n", "OK total | FALHOU produto\n"):
            self.g("prova.md", ruim)
            self.assertEqual(self.degrau(), 3, ruim)

    def test_data_futura_recusada(self):
        c, s = rodar("anotar", self.p, "--data", "2099-01-01", "--prova", "sim", "--corrigi", "nao", "--presente", "nao")
        self.assertEqual(c, 2)
        self.g("diario.csv", ",".join(subiu.CAMPOS) + "\n2099-01-01,ia,sim,nao,nao\n")
        self.assertEqual(rodar("ver", self.p)[0], 2)

    def test_regras_numeradas_valem(self):
        self.ate4()
        self.g("AGENTS.md", "1. a\n2. b\n3) c\n")
        for d in (1, 2, 3):
            self.rodada(d)
        self.assertEqual(self.degrau(), 4)

    def test_idioma_troca_o_link_da_aula(self):
        c, t = rodar("ver", RAIZ / "exemplos/resumo-de-pedidos", "--idioma", "en")
        self.assertEqual(c, 0)
        self.assertIn("-terminal-v72/en/aulas/agents-md/", t)

    def test_escada(self):
        c, s = rodar("escada")
        self.assertEqual(c, 0)
        self.assertIn("Monitorando", s)


if __name__ == "__main__":
    unittest.main()

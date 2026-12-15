"""Instalador com CLI falsa, sem tocar no Codex nem nas skills da máquina."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

INSTALADOR = Path(__file__).resolve().parents[1] / "instalar_codex.py"


class InstaladorCodexTest(unittest.TestCase):
    def executar(self, *, existe=False, falha_add=False, falha_list=False):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            skills = raiz / "pacote" / "skills" / "ac-exemplo"
            skills.mkdir(parents=True)
            (skills / "SKILL.md").write_text("---\nname: ac-exemplo\n---\n", encoding="utf-8")
            binario = raiz / "bin"
            binario.mkdir()
            cli = binario / "codex"
            cli.write_text(
                "#!/bin/sh\n"
                "printf '%s\\n' \"$*\" >> \"$FAKE_LOG\"\n"
                "if [ \"$2\" = list ]; then\n"
                "  if [ \"$FAKE_LIST_FAIL\" = 1 ]; then echo LIST_ERROR >&2; exit 7; fi\n"
                "  if [ \"$FAKE_EXISTS\" = 1 ]; then echo academia-de-contadores; fi\n"
                "elif [ \"$2\" = add ]; then\n"
                "  echo LOGIN_LINK_VISIVEL\n"
                "  if [ \"$FAKE_ADD_FAIL\" = 1 ]; then echo ADD_ERROR >&2; exit 9; fi\n"
                "fi\n", encoding="utf-8")
            cli.chmod(0o755)
            env = os.environ.copy()
            env.update(PATH=str(binario) + os.pathsep + env.get("PATH", ""), FAKE_LOG=str(raiz / "log"),
                       FAKE_EXISTS="1" if existe else "0", FAKE_ADD_FAIL="1" if falha_add else "0",
                       FAKE_LIST_FAIL="1" if falha_list else "0")
            resultado = subprocess.run(
                [sys.executable, str(INSTALADOR), "--pasta", str(raiz / "pacote"),
                 "--dest", str(raiz / "dest")], capture_output=True, text=True, env=env)
            chamadas = (raiz / "log").read_text(encoding="utf-8").splitlines()
            instalada = (raiz / "dest" / "ac-exemplo" / "SKILL.md").exists()
            return resultado, chamadas, instalada

    def test_aviso_antes_do_link_e_saida_ao_vivo(self):
        resultado, chamadas, instalada = self.executar()
        self.assertEqual(resultado.returncode, 0)
        self.assertTrue(instalada)
        self.assertEqual(chamadas, ["mcp list", "mcp add academia-de-contadores --url https://executor.alltius.dev/mcp"])
        self.assertLess(resultado.stdout.index("Acompanhe o link"), resultado.stdout.index("LOGIN_LINK_VISIVEL"))
        self.assertIn("Conector academia-de-contadores ligado", resultado.stdout)

    def test_erro_no_add_nao_declara_sucesso(self):
        resultado, chamadas, _ = self.executar(falha_add=True)
        self.assertEqual(resultado.returncode, 9)
        self.assertIn("LOGIN_LINK_VISIVEL", resultado.stdout)
        self.assertIn("ADD_ERROR", resultado.stderr)
        self.assertNotIn("Conector academia-de-contadores ligado", resultado.stdout)
        self.assertEqual(len(chamadas), 2)

    def test_conector_existente_nao_repete_add(self):
        resultado, chamadas, _ = self.executar(existe=True)
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(chamadas, ["mcp list"])
        self.assertIn("já estava ligado", resultado.stdout)
        self.assertIn("Se o Codex solicitar autenticação", resultado.stdout)

    def test_erro_no_list_interrompe_instalacao_do_conector(self):
        resultado, chamadas, _ = self.executar(falha_list=True)
        self.assertEqual(resultado.returncode, 7)
        self.assertEqual(chamadas, ["mcp list"])
        self.assertIn("LIST_ERROR", resultado.stderr)


if __name__ == "__main__":
    unittest.main()

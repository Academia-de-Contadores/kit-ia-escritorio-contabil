import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("gerador", ROOT / "scripts/gerar_zip_chatgpt.py")
gerador = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gerador)


class PackageTests(unittest.TestCase):
    def test_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp).resolve() / "a.zip", Path(tmp).resolve() / "b.zip"
            receipt = gerador.build(ROOT, a)
            gerador.build(ROOT, b)
            self.assertEqual(a.read_bytes(), b.read_bytes())
            self.assertEqual(receipt["zip_sha256"], gerador.digest(a.read_bytes()))
            with zipfile.ZipFile(a) as z:
                names = z.namelist()
                self.assertEqual(sum(n.endswith("/SKILL.md") for n in names), 27)
                for name in names:
                    self.assertNotIn("..", Path(name).parts)
                    entry = receipt["files"][name]
                    self.assertEqual(z.read(name), (ROOT / entry["source"]).read_bytes())
                manifest = json.loads(z.read(".codex-plugin/plugin.json"))
                interface = manifest["interface"]
                self.assertEqual(interface["displayName"], "Kit CEO Contábil com IA")
                self.assertEqual(interface["developerName"], "Academia de Contadores")
                self.assertEqual(interface["category"], "Productivity")
                self.assertTrue(interface["capabilities"])
                for key in ("logo", "composerIcon"):
                    self.assertIn(interface[key].removeprefix("./"), names)
                self.assertLessEqual(len(interface["displayName"]), 30)
                self.assertLessEqual(len(interface["shortDescription"]), 30)
                mcp = json.loads(z.read(".mcp.json"))["mcpServers"]["academia-de-contadores"]
                self.assertNotIn("type", mcp)
                self.assertEqual(mcp["url"], "https://executor.alltius.dev/mcp")
                self.assertEqual(mcp["extensions"]["com.openai"]["auth"]["client"]["mode"], "dcr")

    def test_filter_and_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            import shutil
            (root / "docs").mkdir()
            shutil.copy(ROOT / "docs/INSTALAR-NO-CHATGPT.md", root / "docs/INSTALAR-NO-CHATGPT.md")
            shutil.copytree(ROOT / "plugin/skills", root / "plugin/skills")
            shutil.copytree(ROOT / "distribuicao/chatgpt", root / "distribuicao/chatgpt")
            skill = root / "plugin/skills/ac-assistente-escritorio"
            (skill / ".env").write_text("secret")
            (skill / "secret.txt").write_text("secret")
            (skill / "private.json").write_text("secret")
            (skill / "cache.pyc").write_bytes(b"junk")
            (skill / "__pycache__").mkdir()
            (skill / "__pycache__/ignored.md").write_text("junk")
            files = gerador.collect(root)
            self.assertFalse(any(".env" in n or "__pycache__" in n or n.endswith(".pyc") for n in files))
            self.assertFalse(any(n.endswith(("secret.txt", "private.json")) for n in files))
            (skill / "link.md").symlink_to(skill / "SKILL.md")
            with self.assertRaises(ValueError):
                gerador.collect(root)

    def test_reject_non_zip_output(self):
        with self.assertRaises(ValueError):
            gerador.build(ROOT, ROOT / "README.md")

    def test_reject_source_output(self):
        with self.assertRaises(ValueError):
            gerador.build(ROOT, ROOT / "plugin/output.zip")


if __name__ == "__main__":
    unittest.main()

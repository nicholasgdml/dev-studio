"""Testes locais. Execute python testar.py com Node.js 20+ disponível."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parent


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.studio = self.root / ".dev-studio"

    def command(self, *args, code=0):
        result = run(args, cwd=self.root, capture_output=True)
        self.assertEqual(result.returncode, code, result.stderr + result.stdout)
        return result.stdout

    def install(self, *args, code=0):
        return self.command(sys.executable, ROOT / "instalar.py", self.root, *args, code=code)

    def test_novo(self):
        folder = self.root / "Meu projeto"
        create = (sys.executable, ROOT / "instalar.py", folder, "--novo")
        self.command(*create, "--dry-run")
        self.assertFalse(folder.exists())
        self.command(*create)
        self.assertTrue((folder / ".dev-studio/AGENTS.md").is_file())
        page = folder / "index.html"
        self.assertEqual(page.read_bytes(), (ROOT / "modulos/exemplos/catalogo.html").read_bytes())
        page.write_bytes(b"custom")
        self.command(*create, code=2)
        self.command(sys.executable, ROOT / "instalar.py", folder, "--remove")
        self.assertEqual(page.read_bytes(), b"custom")

    def test_local(self):
        self.install("--dry-run")
        self.assertFalse(self.studio.exists())
        self.install()
        self.assertIn(b"0 altera", self.install("--dry-run"))
        note = self.studio / "PROJECT.md"
        note.write_bytes(b"custom")
        self.install()
        self.install("--remove")
        self.assertEqual(note.read_bytes(), b"custom")
        self.assertFalse((self.studio / "visual").exists())

    def test_conflict(self):
        self.studio.mkdir()
        (self.studio / "AGENTS.md").write_bytes(b"other")
        self.install(code=2)
        self.assertEqual(len(list(self.studio.iterdir())), 1)

    def test_bots(self):
        bots = self.root / "bots"
        for name in "atlas arch forge pixel scout sentinel mentor".split():
            path = bots / name
            path.mkdir(parents=True)
            (path / "SOUL.md").write_bytes(b"original")
        self.install("--bots", bots)
        self.assertIn(b"0 altera", self.install("--bots", bots, "--dry-run"))
        self.install("--bots", bots, "--remove")
        for path in bots.glob("*/SOUL.md"):
            self.assertEqual(path.read_bytes(), b"original")

    def test_visual(self):
        self.install()
        v = self.studio / "visual"
        draw = ("node", v / "desenhar.mjs", v / "exemplos/catalogo.json", "demo")
        self.command(*draw)
        self.assertTrue(Path(self.root / "demo.svg").is_file())
        self.command(*draw, code=1)
        audit = ("node", v / "auditar.mjs")
        scene = "demo.excalidraw"
        matrix = self.root / "matrix.json"
        self.command(*audit, "iniciar", matrix)
        self.command(*audit, "iniciar", matrix, code=1)
        self.assertIn(b"busca_text", self.command(*audit, "procurar", scene))
        self.command(*audit, "verificar", scene, matrix, code=2)
        actions = [{"id":"teste","acao":"Teste","termos":["buscar"],"obrigatoria":True}]
        Path(self.root / "list.json").write_text(json.dumps(actions))
        self.command(*audit, "iniciar", "custom.json", "list.json")
        m = json.loads((self.root / "custom.json").read_bytes())
        m.update(escopo="mock", revisor="mock", inventarioConferido=True)
        row = m["itens"][0]
        row.update(fonte="mock", destino="manter", perfil="mock", condicao="mock",
                   confirmacao="mock", falha="mock", retorno="mock")
        for device, start, end in [("desktop","a","b"), ("celular","c","d")]:
            row[device].update(caminho="mock", revisao="mock", validado=True,
                               inicio=start, resultado=end)
        fake = [dict(id=x, width=1, height=1) for x in "abcd"]
        (self.root / "mock.json").write_text(json.dumps(dict(type="excalidraw", elements=fake)))
        matrix.write_text(json.dumps(m))
        check = (*audit, "verificar", "mock.json", matrix, "list.json")
        self.command(*check)
        row["celular"]["inicio"] = "a"
        matrix.write_text(json.dumps(m))
        self.command(*check, code=2)


if __name__ == "__main__":
    unittest.main()

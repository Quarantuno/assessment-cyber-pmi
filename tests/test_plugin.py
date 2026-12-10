import json
import unittest
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
NAME = "assessment-cyber-pmi"


class PluginDistribuito(unittest.TestCase):
    def test_catalogo_e_pacchetti(self):
        catalogo = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        voce, = catalogo["plugins"]
        plugin = ROOT / voce["source"]["path"]
        manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text())
        self.assertEqual(voce["name"], manifest["name"])
        self.assertEqual(manifest["name"], NAME)
        ui = manifest["interface"]
        self.assertLessEqual(len(ui["shortDescription"]), 30)
        self.assertLessEqual(len(ui["displayName"]), 30)
        self.assertTrue(all(len(p) <= 128 for p in ui["defaultPrompt"]))
        for campo in ("logo", "composerIcon"):
            self.assertTrue((plugin / ui[campo]).is_file())
        version = manifest["version"]
        expected = {p.relative_to(plugin).as_posix(): p for p in plugin.rglob("*")
                    if p.is_file() and "__pycache__" not in p.parts}
        with ZipFile(ROOT / "dist" / f"{NAME}-plugin-{version}.zip") as archive:
            self.assertIsNone(archive.testzip())
            self.assertCountEqual(archive.namelist(), expected.keys())
            for name, path in expected.items():
                self.assertEqual(archive.read(name), path.read_bytes(), name)
        bundled = plugin / manifest["skills"] / NAME
        standalone = ROOT / NAME
        with ZipFile(ROOT / "dist" / f"{NAME}.zip") as archive:
            for name in archive.namelist():
                rel = Path(name).relative_to(NAME)
                self.assertEqual(archive.read(name), (standalone / rel).read_bytes())
                self.assertEqual(archive.read(name), (bundled / rel).read_bytes())

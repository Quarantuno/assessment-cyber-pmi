import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "assessment-cyber-pmi"
SCRIPT = SKILL / "scripts/copertura.py"


class Verifica(unittest.TestCase):
    def esegui(self, inventario, evidenze, *extra, valido=True):
        with tempfile.TemporaryDirectory() as cartella:
            i = Path(cartella, "i.csv")
            e = Path(cartella, "e.csv")
            i.write_text(inventario, encoding="utf-8")
            e.write_text(evidenze, encoding="utf-8")
            run = subprocess.run([sys.executable, SCRIPT, i, e, *extra], capture_output=True, text=True)
            self.assertEqual(i.read_text(), inventario)
            self.assertEqual(e.read_text(), evidenze)
        if valido:
            self.assertEqual(run.returncode, 0, run.stderr)
            return json.loads(run.stdout)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(run.stdout)

    def test_esempio(self):
        cartella = SKILL / "assets/esempio"
        r = self.esegui((cartella / "inventario.csv").read_text(), (cartella / "mfa.csv").read_text())
        self.assertEqual(r["asset_attesi"], 5)
        self.assertEqual(r["copertura_esiti_determinati_pct"], 40)
        self.assertEqual(set(r["conteggi"].values()), {1})
        self.assertEqual(r["righe_evidenze_fuori_perimetro"], 1)
        self.assertNotIn("EST01", json.dumps(r))
        self.assertEqual(r["dettaglio"][0]["righe_evidenze_per_esito"], {"applicato": [2, 3]})

    def test_duplicati_e_incerto(self):
        r = self.esegui("asset\n01\n01\n1\n", "asset,esito\n01,incerto\n01,applicato\n1,carente\n")
        self.assertEqual(r["righe_inventario_duplicate"], 1)
        self.assertEqual(r["asset_attesi"], 2)
        self.assertEqual(r["conteggi"]["incerto"], 1)
        self.assertEqual(r["conteggi"]["carente"], 1)
        self.assertEqual(r["conteggi"]["discordante"], 0)

    def test_delimitatori_bom_e_campi_quotati(self):
        for separatore, nome in [(";", "punto-e-virgola"), ("\t", "tab")]:
            with self.subTest(separatore=nome):
                r = self.esegui('\ufeffasset\n"AZ;1"\n', f'asset{separatore}esito\n"AZ;1"{separatore}Applicato\n',
                                "--separatore", nome)
                self.assertEqual(r["copertura_esiti_determinati_pct"], 100)

    def test_popolazione_vuota(self):
        r = self.esegui("asset\n", "asset,esito\nALTRUI,incerto\n")
        self.assertIsNone(r["copertura_esiti_determinati_pct"])
        self.assertEqual(r["asset_attesi"], 0)

    def test_evidenze_vuote(self):
        r = self.esegui("asset\nA1\n", "asset,esito\n")
        self.assertEqual(r["copertura_esiti_determinati_pct"], 0)
        self.assertEqual(r["conteggi"]["senza_evidenza"], 1)

    def test_input_malformato(self):
        for e in ["", "asset,asset,esito\n", "asset,score\n", "asset,esito\nA1,basso\n",
                  'asset,esito\n"A1,x', "asset,esito\nA1\n", "asset,esito\n,incerto\n"]:
            with self.subTest(e=e):
                self.esegui("asset\nA1\n", e, valido=False)

    def test_struttura(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: assessment-cyber-pmi", entry.split("---", 2)[1].splitlines())
        ui = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$assessment-cyber-pmi", ui)
        for f in SKILL.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", f.read_text()):
                if link.startswith("https://"):
                    continue
                filename, _, anchor = link.partition("#")
                target = (f.parent / filename).resolve()
                self.assertTrue(target.is_relative_to(SKILL) and target.is_file(), link)
                if anchor:
                    self.assertRegex(target.read_text().lower(), rf"(?m)^#+ {re.escape(anchor)}$")
        aree = re.findall(r"^\| ([A-Z]+) · ", (SKILL / "references/controlli.md").read_text(), re.M)
        self.assertEqual(len(aree), 16)
        self.assertEqual(len(set(aree)), 16)


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Confronta due export locali per asset e per un singolo controllo."""
import argparse
import csv
import json
import sys
from pathlib import Path


ESITI = ("applicato", "carente", "incerto")
SEPARATORI = {"virgola": ",", "punto-e-virgola": ";", "tab": "\t"}


def righe(path, richieste, separatore):
    if not path.is_file():
        raise ValueError(f"{path.name}: serve un file locale regolare")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter=separatore, strict=True)
        intestazione = [campo.strip() for campo in next(reader, [])]
        if len(set(intestazione)) != len(intestazione) or not set(richieste) <= set(intestazione):
            raise ValueError(f"{path.name}: intestazione ambigua o colonne richieste assenti")
        indici = [intestazione.index(campo) for campo in richieste]
        for riga in reader:
            if not riga:
                continue
            if len(riga) != len(intestazione):
                raise ValueError(f"{path.name}, riga {reader.line_num}: numero di colonne errato")
            valori = [riga[i].strip() for i in indici]
            if not valori[0] or not valori[0].isprintable():
                raise ValueError(f"{path.name}, riga {reader.line_num}: identificativo assente o illeggibile")
            yield reader.line_num, valori


def calcola(inventario, evidenze, separatore):
    per_asset = {}
    duplicati_inventario = 0
    for _, (asset,) in righe(inventario, ("asset",), separatore):
        if asset in per_asset:
            duplicati_inventario += 1
        else:
            per_asset[asset] = {}

    fuori_perimetro = 0
    for numero, (asset, esito) in righe(evidenze, ("asset", "esito"), separatore):
        if asset not in per_asset:
            fuori_perimetro += 1
            continue
        esito = esito.lower()
        if esito not in ESITI:
            raise ValueError(f"{evidenze.name}, riga {numero}: usare applicato, carente o incerto")
        per_asset[asset].setdefault(esito, []).append(numero)

    conteggi = dict.fromkeys((*ESITI, "discordante", "senza_evidenza"), 0)
    dettaglio = []
    for asset, fonti in sorted(per_asset.items()):
        if not fonti:
            stato = "senza_evidenza"
        elif "applicato" in fonti and "carente" in fonti:
            stato = "discordante"
        elif "incerto" in fonti:
            stato = "incerto"
        else:
            stato = next(iter(fonti))
        conteggi[stato] += 1
        dettaglio.append({"asset": asset, "stato": stato, "righe_evidenze_per_esito": fonti})
    totale = len(per_asset)
    determinati = conteggi["applicato"] + conteggi["carente"]
    return {
        "asset_attesi": totale,
        "asset_con_esito_determinato": determinati,
        "copertura_esiti_determinati_pct": round(100 * determinati / totale, 1) if totale else None,
        "conteggi": conteggi,
        "righe_inventario_duplicate": duplicati_inventario,
        "righe_evidenze_fuori_perimetro": fuori_perimetro,
        "dettaglio": dettaglio,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventario", type=Path, help="CSV degli alias attesi, colonna asset")
    parser.add_argument("evidenze", type=Path, help="CSV delle osservazioni, colonne asset ed esito")
    parser.add_argument("--separatore", choices=SEPARATORI, default="virgola")
    args = parser.parse_args()
    try:
        risultato = calcola(args.inventario, args.evidenze, SEPARATORI[args.separatore])
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Errore di lettura: {exc}\n")
    json.dump(risultato, sys.stdout, ensure_ascii=True, indent=2)
    print()


if __name__ == "__main__":
    main()

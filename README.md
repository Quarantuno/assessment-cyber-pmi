# Assessment cyber per PMI italiane

Skill in italiano per trasformare inventari, configurazioni esportate e report di sicurezza in decisioni per la direzione e interventi verificabili per il referente IT. L’analisi usa le evidenze fornite e produce risultati con fonte, data e limiti di copertura.

[Scarica la skill in formato ZIP](dist/assessment-cyber-pmi.zip) · [Leggi la skill](assessment-cyber-pmi/SKILL.md) · [Guarda un esempio di report](assessment-cyber-pmi/references/esempio-riesame.md)

## Uso in Codex

Estrai la cartella `assessment-cyber-pmi` dal pacchetto ZIP nella directory delle skill personali di Codex. Per una prima prova usa i dati fittizi inclusi.

> Usa $assessment-cyber-pmi sul caso della cooperativa incluso nella skill. Prepara tre decisioni per il direttore e indica al fornitore IT quali evidenze servono per chiudere i rilievi.

Per un assessment aziendale indica i processi e gli asset in perimetro e fornisci export datati e minimizzati. La skill tratta 16 aree di controllo e supporta il confronto con un report precedente. Il [catalogo dei controlli](assessment-cyber-pmi/references/controlli.md) e la [scheda di raccolta](assessment-cyber-pmi/assets/scheda-raccolta.md) aiutano a selezionare le evidenze pertinenti.

## Prova locale

Dalla radice del repository, con Python 3.9 o successivo, puoi eseguire il calcolo della copertura sui due CSV dimostrativi e avviare i test con la libreria standard.

```sh
python3 assessment-cyber-pmi/scripts/copertura.py assessment-cyber-pmi/assets/esempio/inventario.csv assessment-cyber-pmi/assets/esempio/mfa.csv
python3 -m unittest discover -s tests -v
```

Nell’esempio due dei cinque account hanno un esito MFA determinato e uno dei cinque ha MFA applicata. Il risultato JSON conserva i riferimenti alle righe che contribuiscono a ciascun esito. [Guida al calcolo della copertura](assessment-cyber-pmi/references/copertura.md).

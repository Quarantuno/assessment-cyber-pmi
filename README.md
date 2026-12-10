# Assessment cyber per PMI italiane

Skill in italiano per trasformare inventari, configurazioni esportate e report di sicurezza in decisioni per la direzione e interventi verificabili per il referente IT. L’analisi usa le evidenze fornite e produce risultati con fonte, data e limiti di copertura.

[Scarica il plugin 1.1.0](dist/assessment-cyber-pmi-plugin-1.1.0.zip) · [Scarica la sola skill](dist/assessment-cyber-pmi.zip) · [Guarda un esempio di report](assessment-cyber-pmi/references/esempio-riesame.md)

## Plugin per ChatGPT

Il plugin include la skill, lo script di calcolo e i dati dimostrativi. Puoi usarlo anche per confrontare un verbale di ripristino con gli obiettivi aziendali. Gli input sono gli allegati che scegli di fornire nella chat.

**Marketplace GitHub.** In un workspace che supporta l'importazione, l'amministratore può aprire **Admin Console → Plugins → Add → Import marketplace**, selezionare `Quarantuno/assessment-cyber-pmi`, indicare la radice del repository e il ramo `main`, quindi impostare il plugin come disponibile ai ruoli scelti. [Guida ufficiale all'importazione](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).

**App desktop con Codex CLI.** Registra il catalogo e installa il plugin.

```sh
codex plugin marketplace add Quarantuno/assessment-cyber-pmi --ref main
codex plugin add assessment-cyber-pmi@quarantuno-pmi
```

In una nuova chat seleziona il plugin dal menu delle menzioni e prova «Usa il caso della cooperativa e dimmi per quali account amministrativi abbiamo una prova MFA». Per un riesame dei backup puoi chiedere «Leggi il verbale allegato e confronta il tempo di ripristino e la perdita dati con gli obiettivi concordati». [Uso dei plugin in ChatGPT](https://learn.chatgpt.com/docs/plugins).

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

Per sviluppare la skill modifica la cartella `assessment-cyber-pmi/`, poi esegui `python3 tools/build_packages.py` e i test. Il comando aggiorna la copia inclusa nel plugin e gli archivi in `dist/`.

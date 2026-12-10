# Esempio di riesame per la direzione e il fornitore IT

**Cooperativa manifatturiera fittizia · 9 dicembre 2026.** Il perimetro comprende cinque account amministrativi della posta e il backup degli allegati ordini del gestionale ERP-1. Gli ordini dipendono da entrambi i servizi. Un fermo diurno superiore a quattro ore blocca le spedizioni. Gli export e il [contesto aziendale](../assets/esempio/caso.md) sono fittizi.

## Decisioni per la direzione

1. **Dare precedenza alla protezione degli amministratori della posta.** Un account su cinque ha una carenza MFA documentata. Per altri tre occorre chiarire quale policy si applichi. Incaricare il fornitore del tenant e concordare una finestra di modifica che preservi l'accesso amministrativo.
2. **Richiedere la prova di recupero degli allegati degli ordini.** Il ticket approvato documenta la decisione di intervenire. Per pianificare la continuità delle spedizioni serve conoscere l'esito di un recupero rappresentativo dell'ERP in produzione.
3. **Chiarire il requisito del cliente.** Far esaminare la clausola NIS2 al responsabile del contratto per individuare controlli, evidenze e responsabilità richiesti. Per valutare l'applicabilità diretta alla cooperativa il referente incaricato deve acquisire attività effettive, dimensioni e altri elementi pertinenti.

## Copertura osservata

| Condizione MFA | Account | Evidenza |
| --- | --- | --- |
| Applicata | A01 | Righe 2–3, osservazione duplicata |
| Carente | A02 | Riga 4 |
| Discordante | A03 | Righe 5–6 |
| Incerta | A04 | Riga 7 |
| Senza osservazioni | A05 | Presente soltanto nell'inventario |

Il controllo ha un esito determinato per **2/5 account (40%)**. La MFA è documentata come applicata per **1/5 (20%)**. Una riga esterna è esclusa. [Inventario](../assets/esempio/inventario.csv) · [Osservazioni MFA](../assets/esempio/mfa.csv).

## Registro e riesame

| ID e asset | Stato ed evidenza disponibile | Intervento e prova di chiusura |
| --- | --- | --- |
| PMI-06 · A02 | **Riscontrato, persistente.** La riga 4 del 9 dicembre conferma la carenza MFA già rilevata il 10 novembre. **P1** per l'accesso remoto privilegiato alla posta usata per gli ordini. | Il fornitore corregge la policy nella prima finestra concordata. Per chiudere serve un nuovo export della policy effettiva sullo stesso account, incluse le eccezioni. |
| PMI-08 · ERP-1 | **Aperto.** Carenza riscontrata il 10 novembre. Efficacia dell'intervento **da verificare**. Il ticket del 7 dicembre documenta l'approvazione del change. Il verbale del 30 novembre copre TEST-ERP, con copie e policy diverse. | **P1 per la verifica**, vista la dipendenza delle spedizioni dagli ordini e la precedente lacuna documentata. Il referente ERP acquisisce subito configurazione aggiornata di produzione e verbale di recupero degli allegati da una copia rappresentativa. Concordare l'eventuale finestra con chi gestisce le spedizioni. |

**Nuova azione di verifica** per A03, A04 e A05. Il fornitore deve produrre ruoli, appartenenze ai gruppi, policy effettive ed esclusioni per ciascun account, con data e perimetro. La parità di privilegi rende urgente chiarire la copertura. Questi tre account restano distinti dal conteggio delle carenze confermate.

Entrambi i rilievi storici restano aperti. Il confronto usa gli ID e i criteri di chiusura del [report precedente](../assets/esempio/report-precedente.md).

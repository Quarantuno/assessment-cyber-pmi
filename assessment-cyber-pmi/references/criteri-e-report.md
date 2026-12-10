# Criteri e report

## Evidenze e copertura

Per ogni conclusione conserva fonte o alias, riferimento ripetibile (record, riga, pagina o chiave), periodo osservato, asset e portata. Una policy approvata dimostra l'intento organizzativo. Uno snapshot effettivo documenta la configurazione in quel momento. Un log o verbale datato può documentare il funzionamento osservato in un determinato intervallo. Scegli la prova appropriata alla domanda.

Per una verifica completa indica per ogni area pertinente la quota valutata e il principale limite. Usa **valutata**, **parziale** o **senza evidenze**. Usa **non applicabile** quando la motivazione è documentata e **fuori perimetro** per un'esclusione dell'incarico. Una lacuna di copertura entra nel registro dei rilievi solo quando è rilevante per una decisione, oppure quando è essa stessa una carenza documentata rispetto a un requisito.

## Stato e priorità

| Stato del rilievo | Prova richiesta |
| --- | --- |
| Riscontrato | Una fonte pertinente e attribuibile sostiene la condizione nell'ambiente e nel periodo indicati. Spiega la conseguenza plausibile e l'eventuale misura compensativa. |
| Da verificare | L'evidenza è indiretta, discordante, obsoleta o insufficiente. Indica l'artefatto preciso che potrebbe risolvere l'incertezza. |
| Corretto | Una nuova evidenza sullo stesso asset, nello stesso ambiente e sullo stesso controllo soddisfa il criterio di chiusura. |

Per un controllo osservato in ordine, registra l'esito positivo con la copertura osservata. Usa *Corretto* solo per chiudere una carenza precedente. Un rischio accettato è una decisione gestionale distinta dallo stato tecnico. Registra responsabile, motivazione, durata e data di riesame se documentati.

| Priorità | Decisione della PMI |
| --- | --- |
| P1 · Urgente | Dare precedenza quando il contesto indica conseguenze gravi su un processo critico o sui dati e una concreta esposizione o interruzione. Se manca la prova decisiva, rendi urgente la verifica e mantieni il rilievo *Da verificare*. |
| P2 · Alta | Pianificare a breve una correzione o verifica per un rischio significativo ma circoscritto, tenendo conto delle protezioni già effettive. |
| P3 · Ordinaria | Inserire in manutenzione ordinaria carenze circoscritte o miglioramenti di processo con impatto contenuto. |

Motiva ogni priorità con impatto e condizioni note. Con dati insufficienti indica «priorità da definire» oppure una priorità provvisoria e ciò che potrebbe cambiarla. Concorda le finestre con la PMI. Non convertire automaticamente CVSS, quantità di alert o P1/P2/P3 in scadenze contrattuali.

## Riesame

- Abbina i rilievi per condizione, asset stabile, ambiente e controllo. Usa un alias nuovo solo con una corrispondenza documentata. Mantieni l'ID storico quando cambia il titolo.
- Per una correzione parziale elenca la parte verificata e la parte aperta. Un ticket «chiuso», una dichiarazione del fornitore priva di dettagli tecnici o la scomparsa da un export richiedono altre prove per chiudere il rilievo tecnico.
- Se un asset esce dal perimetro, mantieni l'ultimo stato noto e segnala l'assenza dal confronto corrente. Se è dismesso con prova documentata, registra l'uscita e il suo motivo. Evita di conteggiarla tra le correzioni tecniche.
- Se ricompare la stessa condizione già corretta, riapri l'ID storico e cita le due osservazioni. Se era stata accettata, conserva l'accettazione con la scadenza e rivaluta il rischio residuo.
- Nel riepilogo delle variazioni distingui nuovi, persistenti, corretti, riaperti e non confrontabili. Per gli indicatori di tendenza confronta popolazioni omogenee. Esplicita aggiunte, esclusioni e differenze di copertura.

## Report

1. **Decisioni per la direzione.** Descrivi il processo in gioco, la conseguenza plausibile e fino a tre azioni. Evidenzia cosa si può fare con risorse interne, cosa richiede il fornitore e quali decisioni comportano fermo o spesa. Qualifica stime e scadenze proposte.
2. **Perimetro e copertura.** Indica asset, date, fonti, aree valutate, esclusioni e principali lacune. Per un assessment completo usa una tabella con area, popolazione attesa, esito osservato, limite e prossima prova utile. Per richieste mirate bastano poche righe.
3. **Registro tecnico.** Usa una riga per ciascun rilievo oppure una scheda per i casi articolati. Includi ID e asset, stato e fatto osservato, prova datata, impatto e priorità motivata, azione e referente, finestra proposta, criterio di chiusura. Per i casi incerti indica anche il dato da richiedere.
4. **Piano di intervento.** Se la PMI richiede una roadmap, raggruppa i rilievi che si risolvono con lo stesso intervento, conservandone gli ID. Distingui verifica urgente, prima finestra disponibile e manutenzione programmata. Usa 30/60/90 giorni quando aiuta la pianificazione, con scadenze più brevi per urgenze documentate. Indica dipendenze, responsabile proposto e criterio di completamento.
5. **Riesame e indicatori.** Se esiste uno storico, aggiungi le variazioni di stato. Per percentuali esplicita numeratore, denominatore, data e unità di misura. Per esempio «6 degli 8 amministratori censiti hanno MFA imposta, per 2 lo stato è ignoto». Un denominatore assente consente soltanto conteggi osservati.

Prima della consegna controlla che ogni ID aperto abbia una prossima azione, ogni ID corretto una prova comparabile e ogni dato quantitativo una base rintracciabile. Segnala esplicitamente quando le evidenze sostengono zero rilievi nel campione osservato.

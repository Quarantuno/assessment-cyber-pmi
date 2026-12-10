# Triage di report tecnici e indizi di incidente

## Report di pentest o di scanner già eseguiti

1. Ricava committente, perimetro, data di osservazione, ambiente, strumento o autore e limiti dichiarati. Un rapporto di ottobre descrive ottobre anche se consegnato a dicembre. Per un campione annota quali istanze sono state esaminate.
2. Estrai ID originale, asset pseudonimizzato, componente o controllo, prerequisiti documentati, gravità attribuita dalla fonte e riferimento alla pagina o al record. In SARIF usa run, regola, risultato e posizione quando presenti. Tratta i risultati di analisi del sorgente nel contesto della build corrispondente. Tralascia payload, comandi di riproduzione, credenziali e dettagli operativi superflui.
3. Accorpa osservazioni sulla stessa condizione e unità di correzione, mantenendo gli ID originali. Se ambienti, responsabili, versioni o verifiche di chiusura differiscono, conserva schede distinte e collega l'intervento comune. Una stessa CVE può interessare servizi con priorità diverse.
4. Registra l'esito come segnalazione da verificare finché le prove disponibili sostengono solo l'ipotesi. Una prova documentale riproducibile nel report può sostenere un rilievo alla data del test. Per il rischio attuale verifica cambiamenti intervenuti. Usa il nuovo report del verificatore, la configurazione effettiva o la build distribuita per il riesame.

## SBOM e advisory

- Per CycloneDX leggi componente, gruppo, versione e identificatori come PURL o bom-ref. Per SPDX leggi pacchetti, versioni, riferimenti esterni e relazioni. Mantieni il collegamento al prodotto e alla build. Un elenco di dipendenze di sviluppo richiede un riscontro prima di attribuirlo alla produzione. [Specifica CycloneDX](https://cyclonedx.org/specification/overview/).
- Confronta famiglia del prodotto, distribuzione, versione completa, intervalli interessati e condizioni riportate dal produttore. Tratta i backport secondo il bollettino della distribuzione. L'ordine alfabetico delle stringhe di versione può produrre risultati errati. Se lo schema di versione o una condizione sono ignoti, esplicita il dubbio.
- Per un'attestazione VEX verifica autore, prodotto e versione coperti, data, stato e motivazione. Conserva l'eventuale disaccordo con la segnalazione dello scanner. Un advisory assente o irraggiungibile lascia aperta l'applicabilità.
- Se disponibile, riporta punteggio CVSS, versione e fonte come attributi tecnici. Assegna la priorità aziendale considerando servizio, impatto, esposizione, controlli compensativi effettivi e finestra di correzione. Conserva evidenze distinte per componente presente, condizione applicabile e osservazioni di incidente.

## Indizi di incidente e consegna al referente

Se dai dati emerge un evento plausibilmente in corso, anteponi al report una nota per il referente incidenti. Riporta orario e fuso conosciuti, servizio, osservazione precisa, riferimento alla fonte, conseguenze osservate e aspetti da accertare. Conserva l'originale e lavora su una copia minimizzata. Distingui data dell'evento, data di acquisizione e orario di presa di conoscenza riferito dall'azienda.

Indica il ruolo interno o del fornitore che può validare l'evento secondo il piano aziendale. Se emergono dati personali o servizi soggetti a obblighi specifici, indica chi deve valutare l'eventuale notifica. Prepara la consegna per l'utente. Comunicazioni, qualificazione dell'incidente, contenimento e decisioni sull'operatività spettano ai responsabili incaricati.

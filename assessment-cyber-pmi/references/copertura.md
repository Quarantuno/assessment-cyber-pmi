# Confronto locale della copertura

Per un controllo e uno stesso periodo, [copertura.py](../scripts/copertura.py) confronta la popolazione attesa con le osservazioni e scrive JSON sullo standard output. Usa Python 3 con la libreria standard. L'output è un supporto al conteggio e mantiene i riferimenti alle righe delle evidenze.

## Preparare le due viste

1. **Inventario.** Fornisci un CSV UTF-8 con la colonna `asset` e un alias stabile per ogni unità attesa. L'unità può essere un dispositivo o un account. Definisci la popolazione in perimetro e applica le esclusioni documentate prima del confronto.
2. **Evidenze.** Fornisci un CSV UTF-8 con le colonne `asset,esito`. Usa `applicato`, `carente` o `incerto` per il singolo controllo secondo il significato documentato dei campi originali. Se un dato manca interamente, lascia l'asset nell'inventario e ometti l'osservazione. Una configurazione ambigua può essere rappresentata come `incerto`.
3. Usa gli export originali quando hanno già questi campi. Per altri schemi, crea viste locali temporanee usando i soli campi utili e mantieni il rimando da ogni riga normalizzata a fonte e record originali. Verifica la corrispondenza tra alias. Il confronto preserva maiuscole e zeri iniziali e rimuove i soli spazi esterni. Scegli un solo ambiente, istante o periodo e controllo per esecuzione. Per due periodi diversi esegui il confronto separatamente.

Filtra sempre gli export multicliente per tenant prima del confronto. «A01» può esistere in due tenant e il programma abbina esclusivamente la colonna asset. Se manca un discriminante affidabile, segnala la lacuna e sospendi il conteggio su quelle righe.

## Eseguire il caso incluso

Dalla cartella della skill esegui il comando sui dati fittizi inclusi.

```sh
python3 scripts/copertura.py assets/esempio/inventario.csv assets/esempio/mfa.csv
```

Per file con punto e virgola aggiungi `--separatore punto-e-virgola`. Per TSV usa `--separatore tab`. La scelta vale per entrambi i file. Sono supportati campi tra virgolette, UTF-8 con BOM e colonne aggiuntive.

## Interpretare il risultato

L'esempio contiene cinque account amministrativi in perimetro. Il controllo è applicato ad A01 e carente per A02. A03 ha fonti discordanti, A04 ha esito incerto e A05 è privo di osservazioni. La copertura degli **esiti determinati è 2/5, pari al 40%**. La MFA risulta applicata a **1/5**. Il duplicato di A01 conta una sola volta e la riga esterna compare solo in un conteggio aggregato.

La presenza di `applicato` e `carente` sullo stesso asset produce `discordante`. Un'osservazione determinata accompagnata da una incerta resta prudenzialmente `incerto` fino al riesame. Esamina le righe per verificare popolazione, data e semantica dei campi. Il programma segnala un file malformato con un errore e produce output solo al termine di un confronto valido. Con inventario vuoto restituisce `null` per la percentuale. Se la popolazione reale è ignota, riporta solo conteggi osservati e la lacuna di copertura.

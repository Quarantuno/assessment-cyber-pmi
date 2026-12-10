# Verifica documentale del ripristino di un servizio

Usa il verbale della prova, il perimetro del backup e gli obiettivi concordati con il titolare del processo. Valuta ogni obiettivo separatamente e cita la riga o la pagina che sostiene ciascun orario.

| Indicatore | Dati necessari | Come interpretarlo |
| --- | --- | --- |
| Tempo di ripristino osservato | Inizio del fermo e prima verifica positiva di fruibilità del processo | Sottrai l'inizio del fermo dal momento in cui il processo è tornato utilizzabile. Confronta la durata con il tempo obiettivo di ripristino (RTO). Accensione del server e disponibilità del servizio possono avere orari diversi. |
| Finestra di perdita dati osservata | Istante del fermo e punto temporale dei dati effettivamente recuperati e verificati | Sottrai il punto recuperato dall'istante del fermo. Confronta il risultato con la perdita temporale massima tollerata (RPO). Cerca un punto di consistenza verificato, per esempio una transazione sentinella; l'ora di fine del job descrive l'esecuzione della copia. |

Verifica servizio, ambiente, componenti inclusi, fuso e date anche a cavallo della mezzanotte. Per durate negative, orari ambigui o una base temporale diversa da quella concordata, qualifica l'indicatore come «da verificare». Se l'obiettivo manca riporta la misura osservabile e chiedi il valore concordato. Una prova parziale sostiene solo il componente verificato. Una simulazione con dati rappresentativi documenta la prestazione della prova.

## Esempio guidato

Nel verbale fittizio di ERP-1, tutti gli orari sono del 4 novembre, fuso Europe/Rome. Il fermo simulato inizia alle 09:00. Il server riparte alle 09:45 e il referente completa il primo ordine con allegato alle 10:20. L'ultimo punto di consistenza verificato dei dati ripristinati è delle 08:35. Il titolare ha concordato RTO di 90 minuti e RPO di 15 minuti.

| Indicatore | Osservato | Obiettivo | Esito nella prova |
| --- | --- | --- | --- |
| Ripristino del processo | 80 min | 90 min | Rientra con 10 min di margine. |
| Finestra di perdita dati | 25 min | 15 min | Supera l'obiettivo di 10 min. |

Chiedi al responsabile backup di identificare l'intervallo tra i punti recuperabili e di documentare, al riesame, un recupero entro l'RPO concordato. Se il verbale riportasse solo la fine del job, l'RPO resterebbe da verificare.

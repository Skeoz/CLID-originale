# CLID — Stato dello sviluppo

Quali requisiti di `Input/Requisiti/requisiti.md` sono sviluppati, in corso
o da sviluppare. I test che li controllano sono in `test-accettazione.md`.

## Riepilogo

| Stato | Requisiti |
|-------|-----------|
| Sviluppati e accettati | tutti: RF-01…RF-41, RT-01…RT-04, RNF-01, RNF-02 |
| In corso | nessuno |
| Da sviluppare | nessuno |

## Requisiti sviluppati

| Area | Requisiti | Dove si trovano nell'applicazione |
|------|-----------|-----------------------------------|
| Accesso | RF-01 | «Accedi», menu dell'account («Esci») |
| Consultazione | RF-02…RF-09 | pagina iniziale, «Ricerca per condizioni», «Libri selezionati», dettaglio del libro |
| Esportazione | RF-10, RF-11 | «Esporta in Excel», «Esporta in PDF» nei libri selezionati |
| Libri | RF-12, RF-13, RF-14 | «+ Inserisci libro»; «Modifica» ed «Elimina» nel dettaglio del libro |
| Autori, editori, donatori, locazioni | RF-15…RF-26 | «Gestione Dati» |
| Tag | RT-01 (contributore), RT-02…RT-04 (amministratore) | «Gestione Dati» → «Tag»; «Tag» |
| Libro in evidenza | RF-27 | «Metti in evidenza» nel dettaglio del libro (amministratore) |
| Richieste | RF-28…RF-33 | «Le mie richieste»; «Richieste in attesa» |
| Import da Excel | RF-34 | «Importa da Excel» |
| Utenti e password | RF-35…RF-41 | «Contributori»; «Il mio account» |
| Non funzionali | RNF-01, RNF-02 | tutte le schermate |

## Richieste sull'interfaccia (accettate)

- Moduli piccoli centrati nella pagina (test UI-1).
- Bottone «← …» per tornare indietro in ogni schermata tranne la pagina
  iniziale (test UI-2).
- Niente suggerimenti del browser nelle caselle di testo (test UI-3).

## Scelte confermate dall'utente

Punti che `requisiti.md` non stabilisce e che sono stati decisi così:

- una richiesta i cui dati non sono più corretti non si può approvare:
  l'applicazione lo spiega e la richiesta resta in attesa, così
  l'amministratore può rifiutarla con un messaggio;
- «stesso nome» vuol dire nome identico; i nomi che differiscono solo per
  maiuscole, accenti, spazi o punteggiatura sono «simili» e danno solo
  l'avviso;
- una richiesta di modifica contiene solo i dati cambiati, che sono
  controllati di nuovo al momento dell'approvazione; una modifica che non
  cambia niente è rifiutata;
- per cambiare la propria password si scrive anche quella attuale e si
  ripete quella nuova;
- dopo 10 login sbagliati in 10 minuti l'accesso si blocca per qualche
  minuto; una data di nascita nel futuro è rifiutata;
- i contributori hanno username ed email separati e accedono con lo
  username.

## Limiti noti

- L'applicazione si apre solo dal computer su cui è avviata
  (http://127.0.0.1:5000).
- La password dimenticata dell'amministratore non è gestita, come dicono i
  requisiti.
- Nelle caselle della password il browser può proporre le password salvate:
  dipende dal gestore delle password del browser.

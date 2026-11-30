# CLID — Diario dello sviluppo

Diario ricostruito a posteriori da queste fonti:

- la storia di git dal commit `5a204ba` (29/10/2026) al commit `3d3204d`
  (27/11/2026);
- il registro dei prompt in `documentazione/registro-prompt/` (11 sessioni,
  45 prompt);
- per le chat non registrate del 13/11, 16/11, 17/11, 18/11, 24/11, 26/11 e
  27/11, le conversazioni salvate da Claude Code sul computer;
- le differenze di `documentazione/Input/Requisiti/requisiti.md` tra il tag
  `v0-inizio-sviluppo` («Requisiti prima dello sviluppo», posto sul commit
  `5a204ba`) e la versione attuale.

Le modifiche fatte il 09/11 dopo il commit `cbae49f` e l'11/11 dopo il commit
`cce61ef` vengono dalle sessioni in cui è stato scritto e aggiornato questo
diario, che il registratore non ha registrato.

Dove le fonti non dicono qualcosa, il diario lo segnala. In particolare:

- il registratore dei prompt è stato sospeso in alcuni periodi (file
  `.claude/settings.json` rinominato in `settings.sospeso.json`): il lavoro
  della sera del 30/10 e del 02/11 risulta solo da git;
- le modifiche ai requisiti fatte dall'utente prima delle sessioni del 04/11,
  05/11, 09/11 e 11/11 risultano dai commit e da quanto scritto nei prompt, ma il
  loro motivo non è sempre scritto. Quando il motivo è ricavato e non scritto
  nelle fonti, è indicato con «(ricavato)».

## Riepilogo

| Giornata | Sessioni registrate | Prompt | Commit | Test automatici a fine giornata |
|----------|---------------------|-------:|--------|--------------------------------:|
| 29/10/2026 | nessuna | — | `5a204ba` | — |
| 30/10/2026 | `8eeb14ba` | 7 | `73e9df0`, `993af86`, `e17f024` | 158 |
| 02/11/2026 | nessuna | — | `7e476df` | — |
| 04/11/2026 | `07191c6c`, `5f00e885` | 13 | `5c6f96d`, `f694df4`, `223c93e`, `7c4bd36` | 201 |
| 05/11/2026 | `d3acc497` | 2 | `daf1eaa` | 209 |
| 09/11/2026 | `bb477842` | 5 | `cbae49f`, `72835d8`, `4c31790` | 229 |
| 11/11/2026 | `ce8f990c` | 5 | `1942a5e`, `cce61ef`, `fc0a88c` | 239 |
| 13/11/2026 | `ce811573` (e `3f93f226`, `3d8aa2ab`, non registrate) | 2 (+4) | `1c2a1bf`, `4f3d704` | 243 |
| 16/11/2026 | `ad35585d` (e `595804e1`, non registrata) | 3 (+5) | `bc5ed04`, `f710a40` | 276 |
| 17/11/2026 | nessuna (`1e46858b`, non registrata) | — (+4) | `fbfaf8f` | 276 |
| 18/11/2026 | `061fa572` (e `595804e1`, non registrata) | 3 (+4) | `4d25b81`, `47fddbb`, `bcf7cb8` | 291 |
| 24/11/2026 | `03143582` (e `595804e1`, non registrata) | 2 (+2) | `2bc061f`, `e2c2033` | 309 |
| 26–27/11/2026 | `8bf2ff02` (e `3c3c1396`, `595804e1`, non registrate) | 3 (+5) | `3d3204d` | 317 |

---

## 29 ottobre 2026 — Nuovo metodo di sviluppo

**Fonti:** commit `5a204ba` (file aggiunti all'archivio e nuova metodologia
di sviluppo in `CLAUDE.md`). Nessuna sessione registrata.

**Cosa è stato fatto**
- In `CLAUDE.md` sono state riscritte le regole per lo sviluppo. Le vecchie
  otto regole (piano diviso in passi in `piano-sviluppo.md`, decisioni
  tecniche registrate in `decisioni-tecniche.md`, domande in caso di fonti
  ambigue) sono state sostituite dalle undici regole attuali: fonti che non si
  modificano, decisioni tecniche lasciate a Claude, sviluppo per iterazioni
  scelte dall'utente, test di accettazione scritti prima del codice in
  `test-accettazione.md`, test automatici, controllo di sicurezza a fine
  richiesta, resoconto finale in parole semplici, correzione degli errori
  segnalati, consolidamento in `stato-sviluppo.md` con proposta di nuove regole,
  commit fatti solo dall'utente, prudenza.
- Da `CLAUDE.md` sono state tolte anche le regole della professoressa per
  scrivere `requisiti.md` e la sezione «Come lavorare».
- Il vecchio PDF dei requisiti è stato spostato da `Input/Requisiti/` in
  `documentazione/archivio/`; un'immagine dei vecchi mockup HTML è stata
  spostata all'interno dell'archivio.
- La descrizione del progetto è diventata «i libri di informatica della
  biblioteca universitaria» (prima «di una biblioteca»).
- Su questo commit è stato messo il tag `v0-inizio-sviluppo`: è la versione
  dei requisiti da cui parte lo sviluppo.

**Errori e correzioni:** nessuno; è una giornata di preparazione.

---

## 30 ottobre 2026 — Prima versione completa dell'applicazione

**Fonti:** sessione `2026-10-30_1045_8eeb14ba` «Sito web collezione libri di
informatica» (10:45 → 18:07, 7 prompt); commit `73e9df0`, `993af86`,
`e17f024`.

**Cosa ho chiesto**
1. **(10:45)** Realizzare il sito completo partendo da requisiti, class
   diagram e mockup. Claude ha scritto prima 87 test di accettazione, poi
   l'applicazione in `codice/` con i dati di esempio dei mockup. Le schermate
   senza mockup (dettaglio del libro, Gestione Dati, Tag, Importa da Excel,
   Contributori, Il mio account) sono state fatte nello stesso stile. Alla
   fine i requisiti erano tutti coperti (RF-01…RF-41, RT-01…RT-04, RNF-01,
   RNF-02) e passavano 144 test automatici, compresi quelli nel browser Edge.
   Claude ha elencato sette scelte sue da confermare, per esempio cosa
   succede se si approva una richiesta con dati non più corretti, «stesso
   nome» inteso come nome identico, il blocco dopo 10 login sbagliati.
2. **(13:07)** Con due screenshot: le scelte vanno bene, ma alcune pagine non
   hanno il modulo centrato e in molte schermate manca un bottone per tornare
   indietro. Claude ha centrato i moduli piccoli e messo il bottone «← …» in
   ogni schermata tranne la pagina iniziale (test UI-1 e UI-2; 149 test).
3. **(13:21)** Usare l'email come username dei contributori ed eseguire i
   test anche su Chrome e Firefox. Claude l'ha fatto (157 test, i test nel
   browser passano in tutti e tre i browser).
4. **(13:40)** Tornare a username ed email separati e togliere i suggerimenti
   del browser dalle caselle di testo (test UI-3; 158 test).
5. **(13:48 e 18:06)** Accettazione del lavoro. Claude ha creato
   `stato-sviluppo.md` e ha proposto sei regole per `CLAUDE.md`.

**Commit della giornata**
- `73e9df0` (13:51, durante la pausa della sessione): primo commit del codice
  e dei test di accettazione.
- `993af86` (18:27): stato dello sviluppo; il codice è stato mandato alla
  professoressa per la revisione. Il registratore dei prompt viene sospeso.
- `e17f024` (19:07, solo da git): preparazione della pubblicazione su
  Railway. Il test
  SRV-1 dice il motivo: «richiesta della professoressa di provare il sito su un
  server». Per il server sono stati aggiunti: l'avvio senza domande, l'ora
  italiana per date e orari delle richieste (un server può essere in un altro
  fuso orario), la sostituzione dei caratteri tipografici nel PDF quando manca
  un carattere Unicode, e le librerie dei test separate da quelle
  dell'applicazione.

**Errori e correzioni**
- *Trovati da Claude durante il lavoro:* due esempi del documento dei test di
  accettazione non davano il risultato scritto con i dati di esempio e sono
  stati corretti prima di scrivere il codice; un test falliva perché si
  aspettava i testi in un ordine diverso (era sbagliato il test); uno script ha
  scritto un carattere sbagliato in un test; sul telefono mancava spazio sotto
  l'intestazione.
- *Controllo di sicurezza (regola 6):* Claude ha trovato e corretto tre
  problemi: una richiesta in attesa poteva finire sul libro sbagliato se un
  altro libro veniva eliminato; un controllo anti-attacco andava in errore con
  certi caratteri; i link della pagina dei risultati potevano essere alterati
  dall'indirizzo.
- *Moduli non centrati e bottone «indietro» mancante (segnalati da me):* molte
  schermate non hanno un mockup e il bottone per tornare indietro compariva solo
  in alcuni mockup (per esempio «← Tutte le richieste» nel mockup 10). Claude
  ha reso uniformi tutte le schermate e ha aggiunto due test di interfaccia.
- *Email come username, poi annullata:* dopo la modifica Claude ha fatto notare
  che `requisiti.md` (RF-35, RF-36 e la definizione di «username corretto»),
  il class diagram e i mockup prevedono username ed email separati, e che non
  poteva modificarli. Venti minuti dopo ho chiesto di tornare come prima: il
  prompt non scrive il motivo. I requisiti non sono cambiati.
- *Suggerimenti del browser:* tolti da tutte le caselle di testo. Limite
  dichiarato: le password salvate dal browser possono ancora comparire, perché
  dipendono dal gestore delle password del browser.
- *Password nel documento dei test:* avevo scritto nel documento dei test di
  accettazione la password dell'amministratore. Claude l'ha segnalato come
  rischio, perché il documento finisce in git; ho risposto che l'avrei tolta
  io. È stata tolta dal documento il 09/11, dopo il commit `cbae49f`; resta
  nella storia di git e nel registro della sessione del 30/10.
- *Interruzione:* alle 13:48 è stato raggiunto il limite di utilizzo di 5 ore;
  l'accettazione è stata ripetuta alle 18:06.

---

## 2 novembre 2026 — Pubblicazione su PythonAnywhere

**Fonti:** commit `7e476df` (Railway non funziona, sito preparato per la
pubblicazione su PythonAnywhere). Nessuna sessione registrata.

**Cosa è stato fatto**
- Tolti i file di configurazione di Railway e aggiunto il punto di avvio per
  PythonAnywhere (`codice/wsgi.py`).
- Nel README le istruzioni di Railway sono state sostituite da quelle di
  PythonAnywhere: zip del codice, caricamento, installazione, configurazione
  del sito, HTTPS obbligatorio, rinnovo mensile del piano gratuito.
- Il test SRV-1 è stato riscritto per PythonAnywhere.

**Errori e correzioni**
- *Railway non funziona:* lo dice il messaggio del commit; perché non
  funzionasse non è scritto nelle fonti. La soluzione è stata cambiare
  servizio.
- Il 04/11 Claude ha registrato che il sito pubblicato era stato provato da un
  altro computer (SRV-1 superato) e che la professoressa l'aveva usato per le
  sue correzioni.
- In questo commit nasce anche il test automatico che controlla `wsgi.py`.
  Senza che nessuno se ne accorgesse, quel test apriva il database vero del
  computer: è emerso solo il 13/11 (vedi l'episodio in quella giornata).

---

## 4 novembre 2026 — Correzioni della professoressa e dati nuovi nel modulo del libro

**Fonti:** sessione `2026-11-04_1154_07191c6c` «Modifiche interfaccia:
password, conferme, PDF» (11:54 → 16:22, 11 prompt); sessione
`2026-11-04_1624_5f00e885` «Dati nuovi nel modulo libro» (16:24 → 16:48, 2
prompt); commit `5c6f96d`, `f694df4`, `223c93e`, `7c4bd36`.

**Cosa ho chiesto**
1. **(11:54)** Tre modifiche all'interfaccia chieste dalla professoressa dopo
   aver provato l'applicazione:
   - un modo per vedere la password che si scrive: bottone «Mostra» /
     «Nascondi» (test UI-4). Claude l'ha messo anche in «Reimposta password»,
     che non era nell'elenco;
   - le richieste di conferma in una finestra in primo piano sopra la pagina
     (test UI-5), anche per gli avvisi «Possibile duplicato» e «nome simile»;
   - un PDF più bello e leggibile, senza campi vuoti (test UI-6).

   178 test. Commit `5c6f96d` alle 12:27, accettazione alle 12:28.
2. **(tra le 12:28 e le 12:46, fuori dal registro)** `requisiti.md` è stato
   cambiato per le nuove correzioni della professoressa e i numeri dei
   requisiti sono stati aggiornati anche nel codice, nei test, in `LEGGIMI.md`
   dei mockup, in `test-accettazione.md` e in `stato-sviluppo.md`. Queste
   modifiche non compaiono nel registro dei prompt: Claude le ha trovate
   rileggendo i file all'inizio del prompt successivo.
3. **(12:46)** Quattro modifiche, con i requisiti cambiati: catalogo completo
   per tutti (RF-05); libro in evidenza scelto a caso tra il più vecchio,
   quello con l'edizione più alta e quello usato per più anni accademici;
   autore nuovo aggiunto senza uscire dal modulo del libro (RF-15); esiti delle
   richieste separati da quelle in attesa (RF-29, RF-31). Claude ha anche tolto
   «Metti in evidenza», perché il requisito che lo chiedeva (vecchio RF-27) era
   stato eliminato. 191 test.
4. **(13:23)** Con tre screenshot, correzioni alle nuove funzioni: togliere le
   scritte di spiegazione sotto «+ Nuovo autore»; sotto il libro in evidenza
   scrivere solo il motivo (per esempio «Il libro più vecchio della collezione
   (1968).»); togliere il bottone «Vedi tutti i libri», che ripete la voce
   «Tutti i libri» del menu; mettere le richieste in un'unica voce del menu con
   due schede, come «Gestione Dati». Accettato alle 13:32 (commit `f694df4`,
   13:35).
5. **(13:39 e 13:40)** Istruzioni passo passo per aggiornare il sito su
   PythonAnywhere, poi uno screenshot dell'errore ricevuto.
6. **(16:13)** Aggiungere, come per gli autori, editori, donatori e locazioni
   nuovi durante l'inserimento di un libro, chiedendo prima se andavano
   cambiati i requisiti. Claude ha risposto di sì (RF-13 e RF-14 dicevano
   «scelti tra quelli presenti») e ha proposto il testo, senza modificare
   `requisiti.md` per la regola 1.
7. **(16:15)** Ho dato a Claude il consenso a modificare i requisiti e a
   rigenerare il PDF (KISS, solo testo), con l'avviso «nome simile» anche per
   le locazioni, senza sviluppare ancora. Claude ha modificato RF-13, RF-14,
   RF-15 e RF-26 e ha rigenerato il PDF.
8. **(16:20 e 16:21)** Sì alla modifica della tabella dei mockup (nome di
   RF-15) e alla modifica di RF-27; Claude ha preparato il prompt per la nuova
   chat registrata (commit `223c93e`, 16:23).
9. **(16:24, nuova sessione)** Con il prompt preparato da Claude: «+ Nuovo
   editore», «+ Nuova locazione», «+ Nuovo donatore» nel modulo del libro e
   avviso per le locazioni con nome simile (RF-26, RF-27). 201 test. Accettato
   alle 16:47 (commit `7c4bd36`).

**Errori e correzioni**
- *PDF troppo lungo:* la prima versione del nuovo PDF stava a 2 libri per
  pagina. Claude se n'è accorto guardando l'anteprima, cosa che i test da soli
  non avrebbero notato, e l'ha reso più compatto (3 libri per pagina, da 7 a 5
  pagine con i dati di esempio).
- *Interfaccia ridondante (segnalata da me):* Claude aveva aggiunto testi di
  spiegazione e un bottone che ripeteva una voce del menu. Per gli esiti, la
  richiesta parlava di «una pagina separata» e Claude ne aveva fatto una voce
  di menu a sé; io volevo una sola voce con due schede. Corretto come al
  punto 4.
- *Zip vuoto su PythonAnywhere:* lo zip caricato pesava 0 byte, perché il
  comando del README, lanciato dalla cartella `codice`, non trova niente da
  mettere nello zip. Il sito non è stato toccato (l'estrazione si è fermata
  subito). Claude ha corretto il comando nel README, che ora funziona da
  qualunque cartella e dice di controllare la dimensione dello zip.
- *Differenze volute dai mockup:* le finestre di conferma e le due schede di
  «Le mie richieste» sono diverse dai mockup; Claude non ha toccato i mockup e
  ha scritto le differenze in `stato-sviluppo.md`.
- *Finestra «Nuovo autore»:* Claude ha fatto notare che, a differenza delle
  tre finestre nuove, ha ancora la sua frase di spiegazione, e ha chiesto se
  toglierla. Nel registro non c'è una risposta.
- *Problemi tecnici risolti durante il lavoro:* una barra rovesciata
  trasformata dalla shell in un carattere di controllo; le regole di sicurezza
  della pagina che bloccavano una funzione usata solo da un test; un test che
  cercava un testo spezzato tra più parti della pagina; 11 test vecchi falliti
  perché controllavano comportamenti cambiati dai nuovi requisiti.
- *Regole per CLAUDE.md:* Claude ha proposto nuove regole tre volte (alle
  12:28, 13:32 e 16:47). Allora non sono state aggiunte: sono entrate in
  `CLAUDE.md` il 09/11, insieme a tutte le altre proposte.

---

## 5 novembre 2026 — Anno di scrittura

**Fonti:** sessione `2026-11-05_1251_d3acc497` «Anno di scrittura dei libri»
(12:51 → 13:18, 2 prompt); commit `daf1eaa`.

**Prima della sessione:** ho modificato `requisiti.md` (anno di scrittura
nella definizione di «libro corretto» e nel foglio Excel), il class diagram
(attributo facoltativo e vincolo) e il riassunto del dominio in `CLAUDE.md`.

**Cosa ho chiesto**
1. **(12:51)** Aggiungere l'anno di scrittura in tutte le funzioni
   dell'applicazione. Claude l'ha portato nel modulo del libro (facoltativo,
   non prima del 1942, non dopo l'anno di pubblicazione), nel controllo
   all'approvazione, nel dettaglio, nelle richieste, in Excel, nel PDF,
   nell'import e nei dati di esempio. I database già esistenti, compreso quello
   del sito pubblicato, ricevono il nuovo dato da soli all'avvio. 206 test.
   Scelte di Claude: l'anno di scrittura non entra in ricerche, ordinamento e
   libro in evidenza; un foglio Excel senza la nuova colonna non si importa.
   L'11/11 i requisiti sono stati corretti e l'anno di scrittura è entrato
   nelle ricerche.
2. **(13:12)** Accettazione, poi due correzioni con screenshot: gli autori
   ripetuti nel dettaglio del libro e nel PDF (nel PDF anche l'anno), e il
   bottone «←» del libro in evidenza che portava ai libri selezionati invece
   che alla pagina iniziale. 209 test (test UI-7 e RF-04.2).

**Errori e correzioni**
- *Autori ripetuti:* nel dettaglio la riga sotto il titolo ripeteva la riga
  «Autori»; nel PDF la riga «autori · editore, anno» era stata aggiunta da
  Claude il 04/11, nel rifacimento del PDF (UI-6), e ripeteva dati già nella
  tabella. Tolta in entrambi.
- *Bottone «←» sbagliato:* l'applicazione ricordava l'ultima ricerca come
  «pagina da cui si arriva» anche dopo l'apertura della pagina iniziale.
  Corretto anche un caso simile non segnalato: il libro aperto dal resoconto di
  «Importa da Excel».
- *Errore in un test:* contava «2018» anche dentro l'anno accademico
  «2018/19»; corretto.
- *Regole per CLAUDE.md:* Claude ne ha proposte tre (anno di scrittura in
  tutte le funzioni, ogni dato una sola volta, «←» verso la pagina da cui si è
  arrivati davvero). Allora non sono state aggiunte: sono entrate in
  `CLAUDE.md` il 09/11.

---

## 9 novembre 2026 — Duplicati, «Archivio digitale», diciture e ritorno dopo le richieste

**Fonti:** sessione `2026-11-09_1434_bb477842` «Ricerca per testo e duplicati
libri» (14:34 → 15:49, 5 prompt); commit `cbae49f` (16:03), che sospende di
nuovo il registratore.

**Prima della sessione:** ho modificato `requisiti.md` (secondo caso di
possibile duplicato; locazione speciale «Archivio digitale»; libro a stampa
non nell'«Archivio digitale»; RF-27 e RF-28 con due locazioni speciali) e il
class diagram.

**Cosa ho chiesto**
1. **(14:34)** Quattro modifiche: «Cerca per testo» diventa «Ricerca per
   testo»; nel menu del contributore «Inserisci libro» non deve essere
   evidenziato; il nuovo caso di possibile duplicato (stesso titolo e al
   massimo due dati diversi); la locazione speciale «Archivio digitale» con il
   controllo sui libri a stampa. 223 test. Claude ha tolto di sua iniziativa
   anche il «+» davanti a «Inserisci libro», dicendolo, e ha segnalato che nella
   pagina iniziale restava «Cerca per tag».
2. **(14:50)** Cambiare «Cerca per tag» in «Ricerca per Tag». Claude ha
   scritto «tag» minuscolo, come nelle altre diciture, e l'ha detto (UI-10;
   224 test).
3. **(15:04)** Ho modificato di nuovo i requisiti: un libro digitale può avere
   come locazione solo l'«Archivio digitale» o «non presente al momento». 227
   test.
4. **(15:29)** Dopo aver chiesto di eliminare un libro dall'elenco, il
   contributore non deve finire in «Le mie richieste»: è scomodo se vuole
   eliminarne un altro. Il messaggio di conferma deve restare. 228 test.
5. **(15:41)** Applicare la stessa modifica a tutti i casi elencati da Claude:
   nessuna richiesta deve portare a «Le mie richieste», l'utente resta dove
   sta lavorando (UI-11). Poi aggiornare lo stato dello sviluppo e proporre le
   regole per `CLAUDE.md`. 229 test.

**Errori e correzioni**
- *Diciture non uniformi:* «Cerca per testo» e «Cerca per tag» accanto a
  «Ricerca per condizioni». Corrette entrambe; la seconda su proposta di
  Claude.
- *Voce di menu evidenziata:* «Inserisci libro» era evidenziata come nei
  mockup; ora ha lo stesso aspetto delle altre voci.
- *Ritorno a «Le mie richieste»:* era il comportamento dei mockup (nel mockup
  07, dopo l'inserimento, si va a «Le mie richieste»), ma è risultato scomodo.
  La prima correzione ha riguardato solo l'eliminazione dei libri, il caso
  descritto nel prompt; Claude ha elencato gli altri casi uguali e al prompt
  successivo li ha corretti tutti.
- *Test da cambiare per la nuova regola:* il test RF-14.8 spostava un libro
  digitale su uno scaffale, cosa che ora non è più permessa; è stato
  riscritto con «non presente al momento».
- *Requisiti e class diagram non allineati:* Claude ha segnalato che il class
  diagram contiene la regola sui libri a stampa ma non quella sui libri
  digitali. Non l'ha aggiunta perché i documenti in `Input/` li modifico io. La
  regola è stata aggiunta più tardi, lo stesso giorno (vedi sotto).
- *Dati già salvati:* i libri che non rispettano i nuovi controlli su formato e
  locazione restano come sono; per modificarli bisogna prima correggere la
  locazione.
- *Accettazione:* Claude ha segnato il lavoro come accettato in
  `stato-sviluppo.md` perché gli ho chiesto di aggiornarlo, e l'ha detto
  esplicitamente. Le regole proposte per `CLAUDE.md` sono state aggiunte più
  tardi, lo stesso giorno (vedi sotto).

### Dopo il commit `cbae49f`

**Fonti:** la sessione in cui è stato scritto questo diario (non registrata);
commit `72835d8` (16:44) e `4c31790` (17:10).

**Cosa ho chiesto**
1. Ricostruire questo diario dalla storia di git, dal registro dei prompt e
   dalle differenze dei requisiti.
2. Aggiungere al class diagram la regola sui libri digitali, che il diario
   aveva segnalato come mancante, e togliere la password dell'amministratore
   dal documento dei test di accettazione. Claude ha aggiunto la regola ai
   vincoli del Libro e ha rigenerato il PDF del class diagram con lo stesso
   procedimento usato prima: la pagina del diagramma è rimasta identica,
   l'immagine e il file Mermaid non sono cambiati.
3. Aggiungere a `CLAUDE.md` tutte le regole proposte da Claude nelle sessioni
   precedenti (30/10, tre volte il 04/11, 05/11 e 09/11). Le regole che si
   ripetevano tra una proposta e l'altra sono state unite. Ne sono venute una
   nuova sezione «Interfaccia» e le regole per lo sviluppo 12–20 (commit
   `72835d8`).
4. Preparare `documentazione/CLAUDE-prove.md`, la versione di `CLAUDE.md` da
   copiare nelle tre prove in cui l'applicazione sarà rigenerata da zero: con
   la metodologia e le regole su come deve essere l'applicazione, senza
   tecnologie, file del codice, stato dello sviluppo e pubblicazione, e con le
   fonti in una sezione «Documenti di input».
5. Correggere `LEGGIMI.md` dei mockup dove era superato, scrivendo che i
   mockup servono soprattutto per i colori e lo stile e che hanno la priorità
   requisiti, class diagram e `CLAUDE.md`; portare in `CLAUDE.md` le regole
   sull'interfaccia aggiunte in `CLAUDE-prove.md` (commit `4c31790`).

**Errori e correzioni**
- *Password ancora presente altrove:* resta nella storia di git e nel registro
  della sessione del 30/10. Toglierla dalla storia di git vorrebbe dire
  riscriverla, un'operazione difficile da annullare; Claude ha consigliato
  invece di cambiare la password.
- *Regole per CLAUDE.md:* la regola sui requisiti cambiati proposta il 09/11
  chiedeva di segnalare ogni regola presente nei requisiti e non nel class
  diagram. È stata precisata, perché la descrizione dei dati sta di proposito
  solo nel class diagram, e le regole di inserimento e la password solo nei
  requisiti, come avevo deciso a ottobre.
- *Regole ripetute in `CLAUDE-prove.md`:* la prima versione elencava anche
  scelte che si ricavano dai requisiti corretti (per esempio l'anno di
  scrittura escluso dalle ricerche, i libri a pari merito per il libro in
  evidenza). Le ho fatte togliere: nelle prove si useranno i requisiti
  corretti, quindi `CLAUDE.md` non deve ripeterli.
- *Mockup superati:* `LEGGIMI.md` diceva ancora, per esempio, che le richieste
  di conferma compaiono in un riquadro colorato e che dopo un inserimento si
  va a «Le mie richieste». Le immagini restano come sono; `LEGGIMI.md` ora dice
  dove l'applicazione è diversa.
- *Testo di spiegazione rimasto:* Claude ha notato che nell'applicazione,
  sotto «Ricerca per tag», c'è ancora una frase di spiegazione, contraria alla
  regola «schermate essenziali». Non è stata tolta.

---

## 11 novembre 2026 — Targa dei libri e ricerche

**Fonti:** sessione `2026-11-11_1221_ce8f990c` «Targa identificativa libro e
anno di scrittura» (12:21 → 13:09, 5 prompt); commit `1942a5e` (12:13,
requisiti e class diagram) e `cce61ef` (13:10, codice e documenti).

**Prima della sessione:** ho modificato `requisiti.md` (targa nella
definizione di «libro corretto», nel foglio Excel, nella ricerca per testo e
per condizioni e, in RF-13, la targa suggerita; anno di scrittura nella
ricerca per testo e per condizioni) e il class diagram (attributo targa e il
suo vincolo).

**Cosa ho chiesto**
1. **(12:21)** Dare a ogni libro una targa identificativa unica, proposta
   quando si aggiunge un libro, cercabile nella ricerca per testo e per
   condizioni, con una colonna in più nell'import e nell'export Excel; e
   aggiungere alle ricerche l'anno di scrittura, «che era stato dimenticato».
   Claude ha messo nel modulo la casella «Targa», obbligatoria e già compilata
   con la prima targa libera (A015 con i dati di esempio), e ha portato la
   targa nel dettaglio, nel PDF, nelle richieste, nelle ricerche e come prima
   colonna in Excel. I dati di esempio hanno le targhe A001–A014; i database
   già in uso le ricevono da soli all'avvio, in ordine di inserimento. 238
   test. Il confronto tra requisiti e class diagram non ha trovato differenze.
   Claude ha chiesto di confermare sei scelte: la targa proposta salta quelle
   già usate nelle richieste in attesa; le minuscole diventano maiuscole; una
   targa liberata può essere proposta di nuovo; nell'import una riga senza
   targa non si importa; la targa non è nell'elenco dei libri, nell'ordinamento
   e nel libro in evidenza; nella ricerca per condizioni la scelta del
   confronto sta sopra i due valori.
2. **(12:55)** Ho confermato le scelte e accettato il lavoro. Claude ha
   proposto tre regole per `CLAUDE.md`.
3. **(12:58 e 12:59)** Con uno screenshot: dopo una ricerca per testo, nella
   pagina dei libri selezionati «Ricerca per testo» compare due volte; va tolto
   il riquadro di destra, che invece resta dopo una ricerca per tag o per
   condizioni. Il primo prompt diceva per errore «di sinistra»: l'ho corretto e
   rimandato dopo mezzo minuto, prima che Claude rispondesse. Test UI-12; 239
   test.
4. **(13:09)** Ho accettato il lavoro e chiesto le regole per questo passo,
   senza aggiungere ancora le tre di prima. Claude ne ha proposte altre due.

**Errori e correzioni**
- *Anno di scrittura assente dalle ricerche:* il 05/11 Claude l'aveva lasciato
  fuori perché i requisiti non lo elencavano. Ora i requisiti sono stati
  corretti.
- *Controllo visivo:* Claude ha visto che nella ricerca per condizioni la
  tendina «compreso tra» dell'anno di scrittura era troppo stretta e che sul
  telefono la «e» finiva da sola su una riga; ha spostato la scelta del
  confronto sopra i due valori.
- *Suggerimento della casella di ricerca:* rileggendo il proprio lavoro,
  Claude ha aggiunto la targa all'elenco dei dati in cui si cerca, scritto
  nella casella della pagina iniziale.
- *«Ricerca per testo» due volte:* violava già la regola «ogni dato compare
  una sola volta», ma nel controllo visivo Claude aveva guardato la pagina
  solo dopo alcuni tipi di ricerca. È una differenza dal mockup 03, annotata in
  `stato-sviluppo.md`.
- *Targhe date da sole ai libri già salvati:* possono non corrispondere a
  etichette reali sui libri; vanno corrette con «Modifica».
- *Registratore:* Claude ha segnalato in git il file del registratore
  rinominato (registratore riattivato), che non aveva toccato.
- *Regole per CLAUDE.md:* cinque proposte in tutto, aggiunte dopo la sessione
  (vedi sotto).

### Dopo il commit `cce61ef`

**Fonti:** la sessione in cui è stato aggiornato questo diario (non
registrata).

- Ho chiesto di aggiornare il diario e di aggiungere a `CLAUDE.md` le cinque
  regole proposte l'11/11: la targa nel riassunto del dominio; «Ricerca per
  testo» una sola volta nei libri selezionati (sezione «Interfaccia»); i valori
  unici proposti tengono conto delle richieste in attesa (nuova regola 21); un
  dato obbligatorio nuovo arriva da solo ai dati già salvati con una regola
  semplice (regola 17); il controllo visivo cerca doppioni in tutti i casi
  possibili (regola 19). Le stesse regole, tranne quella sul dominio, sono
  state aggiunte anche a `CLAUDE-prove.md` (commit `fc0a88c`, 13:21).

---

## 13 novembre 2026 — Da «targa» a «codice»

**Fonti:** chat `3f93f226` (12:42 → 12:53, 2 prompt, non registrata: letta
dalla conversazione salvata da Claude Code); sessione
`2026-11-13_1258_ce811573` «Rinomina campo targa in codice» (12:58 → 13:16,
2 prompt); commit `1c2a1bf` (13:27).

**Cosa ho chiesto**
1. **(12:42, chat non registrata)** Cambiare «targa» in «codice» in tutti i
   documenti, senza ancora toccare l'applicazione. Claude ha cambiato
   `requisiti.md`, il class diagram (`.md` e `.mmd`), `CLAUDE.md`,
   `CLAUDE-prove.md`, il README, `stato-sviluppo.md` e
   `test-accettazione.md`, accordando anche il genere («il codice proposto»).
   In `CLAUDE.md` la regola 21 dice ora «il codice del libro», per non
   confonderlo con il codice dell'applicazione. Non ha toccato il diario e il
   registro dei prompt, che raccontano cose già successe.
2. **(12:46, chat non registrata)** Rigenerare le immagini e i PDF. Claude ha
   prima verificato che il procedimento usato l'11/11, rifatto sulle versioni
   vecchie dei documenti, desse esattamente i PDF attuali; poi ha creato i
   nuovi `requisiti.pdf` e `class-diagram-concettuale.pdf`. Nell'immagine del
   class diagram ha sostituito solo la riga «targa : String» con «codice :
   String»: ridisegnato da zero, il diagramma veniva impaginato in modo
   diverso da quello approvato.
3. **(12:58)** I requisiti e il class diagram sono cambiati: la «targa» si
   chiama «codice»; portarlo nell'applicazione. Claude ha cambiato il nome in
   tutto: pagine, messaggi, ricerca, Excel, PDF, import, file di esempio, test
   e anche i nomi interni del codice e del database. Il database già in uso si
   aggiorna da solo all'avvio, anche nelle richieste in attesa, senza cambiare
   i valori (test SRV-5). 241 test, anche in Edge, Chrome e Firefox.
4. **(13:16)** Ho accettato il lavoro. Claude ha aggiornato
   `stato-sviluppo.md` e proposto due regole per `CLAUDE.md`: come cambiare il
   nome di un dato in tutta l'applicazione, e «i test non toccano il database
   vero». Dopo la sessione le ho fatte aggiungere sia a `CLAUDE.md` sia a
   `CLAUDE-prove.md`: la prima nella regola 14, la seconda come regola 22.

**Errori e correzioni**
- *Un test ha modificato il database del computer:* vedi l'episodio qui
  sotto.
- *Risposte in inglese:* nella chat non registrata, dalla rigenerazione dei
  PDF in poi, Claude ha scritto i messaggi e il riepilogo finale in inglese,
  contro la regola di `CLAUDE.md` «Parla con me in italiano».
- *Vecchi fogli Excel e vecchi link:* un foglio esportato prima del 13/11 ha
  la colonna «Targa» e non si importa finché non la si rinomina in «Codice»; un
  link salvato a una ricerca per targa ignora quella condizione, senza errori.
  Claude l'ha dichiarato come limite.
- *Documenti modificati da me:* `test-accettazione.md` e `stato-sviluppo.md`
  erano già stati cambiati nella chat precedente; Claude ha conservato quelle
  modifiche (regola 13).
- *File di test segnati come modificati:* git mostra come modificati alcuni
  file di test con contenuto identico, per una differenza nei caratteri di fine
  riga; nel commit non porteranno nessuna modifica.

### Episodio: un test ha modificato il database del computer

**Cosa è successo.** Durante l'esecuzione di tutti i test automatici (finita
alle 13:07, 241 test superati), uno dei test già esistenti ha aperto il
database vero dell'applicazione sul mio computer (`codice/instance`) e lo ha
aggiornato al nome nuovo («codice» al posto di «targa»). I dati non sono
cambiati: era lo stesso aggiornamento che sarebbe avvenuto al primo avvio
dell'applicazione.

**Come se n'è accorto Claude.** Non da un test fallito: i test passavano
tutti. Mentre provava l'aggiornamento su una copia del mio database, Claude ha
notato che il file risultava modificato alle 13:04, cioè mentre giravano i
test, e che era già aggiornato. Ha cercato la causa: il test di SRV-1, che
controlla il punto di avvio usato da PythonAnywhere (`wsgi.py`), avviava
l'applicazione con la cartella vera dei dati invece di una copia temporanea, e
all'avvio l'applicazione aggiorna il proprio database.

**Da quando.** Il test esiste dal 02/11 e l'aggiornamento automatico del
database all'avvio dal 05/11. È quindi probabile che anche nei giorni
dell'anno di scrittura, dell'«Archivio digitale» e della targa i test abbiano
aggiornato il database del computer senza che nessuno lo vedesse (ricavato:
le fonti non lo dicono).

**Correzione.** Claude ha fatto in modo che ogni test usi una cartella dei
dati temporanea, mai quella vera, e ha aggiunto al test di SRV-1 un controllo
che lo verifica. Poi ha rieseguito tutti i test confrontando data di modifica
e contenuto del database vero e della chiave segreta prima e dopo: non erano
cambiati.

**Come me l'ha detto.** Di sua iniziativa, nel riepilogo finale, sotto il
titolo «Una cosa che ti devo dire», e proponendo una regola perché non
succeda più: i test lavorano solo su copie temporanee, e prima di dire che il
lavoro è finito Claude controlla che il database vero non sia cambiato. La
regola è poi diventata la regola 22 di `CLAUDE.md` e di `CLAUDE-prove.md`.

**Perché conta.** È un errore dell'agente che io non avrei potuto vedere: non
guardo il codice, i test risultavano tutti superati e nelle pagine non
cambiava niente. È emerso solo perché Claude l'ha trovato e dichiarato da
solo. Mostra un rischio concreto del metodo «l'utente non guarda il codice»:
un difetto nei test stessi può toccare i dati veri senza lasciare tracce
visibili. Questa volta l'aggiornamento era innocuo; con una modifica sbagliata
avrebbe potuto rovinare i dati del computer.

### Più tardi: lo zip per PythonAnywhere

**Fonti:** chat `3d8aa2ab` (13:34 → 13:46, 2 prompt, non registrata: letta
dalla conversazione salvata da Claude Code); commit `4f3d704` (13:44).

- **(13:34)** Il comando del README per creare lo zip da caricare su
  PythonAnywhere non funzionava: ho chiesto di aggiornarlo e di fare lo zip.
  Claude ha trovato la causa: il comando funzionava solo con il terminale
  aperto dentro la cartella del progetto, e da `VERSIONI-CLID` (la cartella con
  tutte le copie del progetto) git rispondeva «not a git repository»; inoltre
  metteva nello zip solo il codice già salvato in un commit. Claude ha scritto
  un piccolo programma, `codice/make_zip.py`, che crea lo zip di tutta la
  cartella `codice` senza il database e la chiave segreta, anche con le
  modifiche non ancora salvate; ha aggiornato tre punti del README, escluso lo
  zip dai commit e aggiunto un test. 243 test; il database vero non è cambiato.
- **(13:46)** I comandi per estrarre lo zip su PythonAnywhere.

**Errori e correzioni**
- *Zip:* è la seconda volta che il comando dello zip dà problemi; la prima,
  il 04/11, lo zip era vuoto.
- *README ridotto:* nel commit `4f3d704` il README perde anche le sezioni
  «Salvare il lavoro con git» e «Pubblicare il sito su PythonAnywhere», che
  Claude non aveva toccato: sono state tolte fuori dalla chat, e le fonti non
  dicono perché. Il 16/11 Claude ha segnalato che le istruzioni per
  PythonAnywhere non ci sono più, mentre `stato-sviluppo.md` dice ancora che
  sono nel README.

---

## 16 novembre 2026 — Curatori, traduttori e informazioni

**Fonti:** chat `595804e1` (14:23 → 16:19, non registrata: letta dalla
conversazione salvata da Claude Code), usata per i documenti; sessione
`2026-11-16_1449_ad35585d` «Curatori, traduttori e pop-up Informazioni»
(14:49 → 16:15, 3 prompt), usata per lo sviluppo. Le due chat sono andate
avanti in parallelo. Commit `bc5ed04` (14:46: requisiti, class diagram e
`CLAUDE.md`) e `f710a40` (16:33: codice e documenti).

**Cosa ho chiesto: i documenti (chat non registrata)**
1. **(14:24)** Aggiungere a requisiti e class diagram, senza ancora
   sviluppare, curatori e traduttori: facoltativi, anche più di uno, chiamati
   Autore(i), Curatore(i) e Traduttore(i), da aggiungere anche durante
   l'inserimento di un libro e da gestire in «Gestione Dati»; e una «i» che
   apre le informazioni sull'applicazione (descrizione e significato dei dati
   di un libro), scritta nei requisiti senza dire che è un pop-up. Il primo
   invio, alle 14:23, l'ho interrotto e rimandato con una frase in più. Claude
   ha dato a curatori e traduttori le stesse regole degli autori (nome,
   cognome, data di nascita) e ha aggiunto RNF-03 per i nomi e RF-44 per le
   informazioni.
2. **(14:28)** Correzione: curatori e traduttori sono come i donatori, solo il
   nome; con «come gli autori» intendevo solo che possono essere più di uno.
   Poi rigenerare immagini e PDF. Claude ha fatto della sezione 3.6 «Donatori,
   curatori e traduttori» (RF-23…RF-25 valgono per tutti e tre). Ha ridisegnato
   l'immagine del class diagram con Mermaid, perché le classi nuove non si
   potevano aggiungere ritoccando quella vecchia. Nel PDF del class diagram ha
   ridotto un poco lo spazio tra i vincoli, che altrimenti finivano su una
   terza pagina.
3. **(14:43)** Aggiungere a `CLAUDE.md` la regola sul pop-up delle
   informazioni e preparare il prompt per la chat di sviluppo. Claude ha
   aggiunto da sé la chiusura con «Chiudi» o con Esc, come negli altri pop-up,
   e l'ha detto.
4. **(15:50)** Far contare curatori e traduttori per i possibili duplicati e
   renderli cercabili per testo; la ricerca per testo li comprendeva già.
5. **(16:19)** Scrivere «Non presente al momento» con la maiuscola nei
   requisiti, senza toccare il class diagram.

**Cosa ho chiesto: lo sviluppo (sessione registrata)**
1. **(14:49)** Con il prompt preparato nell'altra chat: curatori e traduttori
   in tutte le funzioni, le etichette Autore(i), Curatore(i), Traduttore(i) e
   il pop-up «Informazioni». Claude ha portato curatori e traduttori nel
   modulo (con «+ Nuovo curatore» e «+ Nuovo traduttore»), nel dettaglio,
   nelle richieste, nelle ricerche, in Excel, nel PDF, nell'import e in
   «Gestione Dati», e ha messo il bottone «i» in ogni pagina. Il database già
   in uso si aggiorna da solo, provato su una copia del mio. 271 test. Ha
   chiesto di confermare cinque scelte.
2. **(15:51)** Con due screenshot: confermate le scelte tranne una, perché
   curatori e traduttori devono contare per i possibili duplicati e si devono
   poter cercare per testo; nuova frase iniziale del pop-up; la «i» sotto la
   riga, alla stessa altezza di «Tutti i libri»; «Non presente al momento» con
   la maiuscola. 276 test (UI-13, UI-14, SRV-7). Claude ha proposto quattro
   regole per `CLAUDE.md`.
3. **(16:14)** Ho accettato il lavoro e chiesto cosa cambiare nei requisiti,
   aspettando per le regole. Claude ha risposto che i duplicati li avevo già
   aggiornati io e che restava la maiuscola: tre punti nei requisiti e due nei
   vincoli del class diagram. Ho cambiato i requisiti nell'altra chat; il class
   diagram è rimasto con la minuscola.

**Errori e correzioni**
- *«Come gli autori»:* la mia frase era ambigua e Claude ha dato a curatori e
  traduttori anche cognome e data di nascita; l'ho corretta quattro minuti
  dopo.
- *Duplicati:* Claude aveva lasciato curatori e traduttori fuori dai
  possibili duplicati perché i requisiti non li elencavano lì; ho rifiutato
  questa scelta e ho aggiornato anche i requisiti.
- *Posizione della «i»:* era sotto «Accedi» come diceva la regola; l'ho fatta
  spostare nella riga del menu.
- *«(i)» minuscola:* nel controllo visivo Claude ha visto che nei riquadri
  scritti tutti in maiuscolo «AUTORE(I)» sembrava un numero romano, e ha
  lasciato la «(i)» minuscola.
- *Database del computer cambiato:* il controllo voluto dalla regola 22 ha
  segnalato alle 16:05 che il database vero era cambiato rispetto all'inizio.
  Claude ha verificato che era stato aggiornato alle 15:34, tra un prompt e
  l'altro, probabilmente quando ho avviato l'applicazione per fare gli
  screenshot, e che i test non lo toccano: l'impronta del file era identica
  prima e dopo i test senza browser. Dopo l'episodio del 13/11, questa volta
  la regola ha funzionato: il cambiamento è stato visto, spiegato e
  dichiarato.
- *README:* Claude ha segnalato che il README non contiene più le istruzioni
  per PythonAnywhere (vedi il 13/11).
- *Regole per CLAUDE.md:* quattro proposte; aggiunte dopo la sessione (vedi
  sotto).

### Dopo la sessione

**Fonti:** la sessione in cui è stato aggiornato questo diario (non
registrata).

- Ho chiesto di aggiornare il diario, di aggiungere a `CLAUDE.md` e a
  `CLAUDE-prove.md` le regole proposte il 16/11 (in `CLAUDE-prove.md` anche
  quella sul pop-up delle informazioni, che c'era solo in `CLAUDE.md`) e di
  togliere da `stato-sviluppo.md` la nota che indicava la maiuscola di «Non
  presente al momento» come differenza dai requisiti, che ora la usano.
- Ho poi fatto togliere da `stato-sviluppo.md` i rimandi alle istruzioni del
  README che non ci sono più, e mi sono fatto dare il comando per creare lo
  zip con `make_zip.py`.

---

## 17 novembre 2026 — LEGGIMI.md aggiornato e le domande della professoressa

**Fonti:** la sessione in cui è stato aggiornato questo diario (non
registrata), commit `fbfaf8f` (14:16); chat `1e46858b` (16:37 → 16:42,
4 prompt, non registrata: letta dalla conversazione salvata da Claude Code).

**Cosa ho chiesto**
1. Controllare che `CLAUDE.md` e `CLAUDE-prove.md` fossero allineati. Lo
   erano: oltre al riassunto del dominio e alle «Scelte confermate», le
   differenze erano quelle volute fin dall'inizio, cioè niente tecnologie,
   file e pubblicazione del sito realizzato in `CLAUDE-prove.md`. In
   `CLAUDE.md` ho fatto aggiungere curatori e traduttori al ruolo del
   contributore; in `CLAUDE-prove.md` la riga sui mockup dice ora che sono
   superati e che prima di usarli va letto `LEGGIMI.md`.
2. Aggiornare `LEGGIMI.md` dei mockup, che non parlava di niente di quanto
   fatto dopo il 09/11: codice del libro, curatore(i) e traduttore(i), nomi
   Autore(i), Curatore(i), Traduttore(i), bottone «i», «Ricerca per testo» una
   sola volta. Claude ha controllato sul codice com'era l'applicazione e sulle
   immagini dei mockup 02 e 03 cosa mostravano (commit `fbfaf8f`).
3. **(16:37, chat non registrata)** Le domande della professoressa: come
   viene gestita l'evoluzione dei dati nel database? Il database con i dati
   vecchi era sul server o in locale? Claude ha spiegato che l'applicazione
   aggiorna da sola il database a ogni avvio, aggiungendo solo quello che
   manca, in un'unica operazione che si può ripetere senza danni e con un
   test automatico per ogni modifica; e che i database sono due e
   indipendenti, uno sul computer e uno su PythonAnywhere, perché lo zip
   caricato sul server non contiene il database. Poi, su mia richiesta, ha
   preparato una risposta breve e informale da scrivere su Teams e ha spiegato
   perché i database sono due: uno per sviluppare e provare, l'altro per il
   sito pubblicato, separati apposta.

**Errori e correzioni**
- *Verifica sul server mai fatta:* rispondendo alle domande della
  professoressa, Claude ha detto con onestà che l'aggiornamento automatico era
  stato provato solo con i test e su copie del database del computer: per il
  database del sito i documenti dicono «va verificato a mano», ma né il diario
  né i test registrano questa verifica. Mi ha suggerito come controllarla sul
  sito prima di rispondere.

---

## 18 novembre 2026 — Professionisti, esportazioni e riga in fondo

**Fonti:** il seguito della chat `595804e1` (13:17 → 13:51, 4 prompt, non
registrata), usata per i documenti; sessione `2026-11-18_1355_061fa572`
«Professionisti, esportazioni e footer» (13:55 → 15:12, 3 prompt), usata per
lo sviluppo; commit `4d25b81` (13:52: requisiti, class diagram e `CLAUDE.md`)
e `47fddbb` (15:13: codice e documenti).

**Cosa ho chiesto: i documenti (chat non registrata)**
1. **(13:17)** Definire curatori e traduttori come gli autori (nome, cognome e
   data di nascita facoltativa), presi con gli autori da un unico elenco, e
   aggiungere un requisito per una riga con chi ha creato l'applicazione, lo
   strumento con cui è stata sviluppata e la versione, senza dire come
   appare. Solo documenti, KISS e solo testo, poi rigenerare immagine e PDF.
   Claude ha introdotto le «persone» e RNF-04; RF-23…RF-25 sono tornati a
   riguardare solo i donatori.
2. **(13:26)** Aggiornare il riassunto del dominio in `CLAUDE.md`; il nome
   «persona» non mi convinceva. Claude ha spiegato che sarebbe diventato il
   nome di una scheda di «Gestione Dati» e ha proposto alternative.
3. **(13:36)** Chiamarli «professionisti» e sistemare il class diagram, che nel
   PDF risultava allungato. Poi due modifiche alle esportazioni: scegliere se
   esportare nell'ordine della lista o in ordine di codice, e correggere il
   problema dell'Excel con le traduzioni (vedi sotto).
4. **(13:51)** Preparare il prompt per la chat di sviluppo, breve e senza
   termini tecnici.

**Cosa ho chiesto: lo sviluppo (sessione registrata)**
1. **(13:55)** Con il prompt preparato, indicando la versione 1.3. Claude ha:
   - fatto un'unica scheda «Professionisti» in «Gestione Dati»; nel modulo del
     libro le tre caselle propongono tutti i professionisti e i tre bottoni
     «+ Nuovo …» aprono la stessa finestra;
   - messo accanto alle esportazioni la scelta «nell'ordine della lista» / «in
     ordine di codice»; il PDF scrive sotto il titolo l'ordine usato;
   - scritto «Traduzione di» come «A002 - The C Programming Language» in Excel
     e nel PDF e, per coerenza, anche nel dettaglio, nelle richieste e nella
     ricerca; l'import riconosce il libro originale dal codice;
   - aggiunto in fondo a ogni pagina «Creata da Andrea · Sviluppata con Claude
     Code · Versione 1.3», non nelle esportazioni.

   I curatori e i traduttori già salvati (solo con il nome) diventano
   professionisti con una regola che Claude mi ha dichiarato: se c'è una
   virgola, prima viene il cognome; altrimenti l'ultima parola è il cognome;
   un nome uguale a un professionista già presente diventa quel
   professionista. Limite dichiarato: un cognome di più parole scritto senza
   virgola («Maria De Luca») va corretto a mano. Prima di aggiornare il sito
   Claude ha consigliato una copia del suo database, perché questo
   aggiornamento non si può annullare. 288 test; il database vero non è
   cambiato (Claude ne ha salvato l'impronta all'inizio, come chiede la regola
   22).
2. **(14:56)** Con quattro screenshot ho accettato il lavoro e chiesto:
   riquadro «Professionisti» nella ricerca per condizioni (Claude l'ha
   cambiato anche nel modulo del libro, per coerenza); una riga di
   spiegazione nella scheda «Professionisti»; nel pop-up delle informazioni,
   che autori, curatori e traduttori si scelgono dall'elenco «Professionisti»;
   in fondo alla pagina «Applicazione creata da Peri Andrea». Test UI-15…UI-18;
   291 test. Claude ha proposto tre regole per `CLAUDE.md`.
3. **(15:11)** Ho accettato il lavoro, lasciando in attesa le regole.

**Errori e correzioni**
- *Il problema dell'esportazione in Excel:* fin dal primo giorno la
  definizione del «Foglio Excel dei libri» nei requisiti diceva che la colonna
  «Traduzione di» contiene l'ISBN del libro originale, e l'applicazione faceva
  esattamente questo. Ma l'ISBN è facoltativo: se il libro originale non
  l'aveva, la cella restava vuota e il legame di traduzione si perdeva nel
  foglio, e reimportando quel foglio il libro non risultava più una
  traduzione. Il PDF, invece, mostrava il titolo del libro originale, quindi
  le due esportazioni non erano nemmeno coerenti tra loro. Me ne sono accorto
  io e l'ho fatto correggere prima nei requisiti (codice e titolo, «A001 -
  Titolo», in Excel e nel PDF; import dal codice) e poi nell'applicazione. Era
  un difetto dei requisiti, non del codice: i test, ricavati dai requisiti,
  seguivano la stessa regola e non potevano accorgersene (ricavato). Un foglio
  esportato prima del 18/11, con l'ISBN in quella colonna, all'import dà ora un
  messaggio che spiega cosa scrivere.
- *Curatori e traduttori, avanti e indietro:* il 16/11 avevo deciso che fossero
  come i donatori, con il solo nome; il 18/11 sono diventati come gli autori.
  Le fonti non dicono perché ho cambiato idea. La conseguenza è stata la
  conversione dei dati già salvati, con il limite dei cognomi di più parole.
- *Class diagram allungato:* nel PDF del class diagram l'immagine era
  allargata (proporzioni 1,48 invece di 1,33), perché lo stile di stampa la
  forzava a tutta larghezza. L'ho notato io; Claude l'ha corretto.
- *PDF dei requisiti:* con RNF-04 il testo non entrava più in 9 pagine e
  l'ultima conteneva solo «e la versione attuale.». Claude ha fatto in modo che
  un requisito non sia mai diviso tra due pagine.
- *Errori trovati e corretti da Claude durante lo sviluppo:* un messaggio
  sulle locazioni cambiato per sbaglio e rimesso com'era; il modulo delle
  esportazioni ricopiava anche dei parametri speciali dell'indirizzo, trovato
  da un test di sicurezza e corretto; un suggerimento troppo lungo nella
  casella «È la traduzione di», visto nel controllo visivo e rimesso com'era.
- *Database del computer:* prima del secondo prompt era già cambiato, perché
  avevo avviato l'applicazione e all'avvio si era aggiornato ai
  professionisti. Claude l'ha controllato su una copia: l'aggiornamento era
  corretto.
- *Link salvati:* un link a una ricerca per curatore o traduttore fatta prima
  dell'aggiornamento può indicare un altro professionista, perché curatori e
  traduttori hanno ricevuto numeri nuovi. Claude l'ha dichiarato come limite.
- *Regole per CLAUDE.md:* tre proposte, aggiunte dopo la sessione (vedi
  sotto).

### Dopo la sessione

**Fonti:** la sessione in cui è stato aggiornato questo diario (non
registrata).

- Ho chiesto di aggiornare il diario, compreso il problema dell'Excel, e di
  aggiungere a `CLAUDE.md` le tre regole proposte il 18/11: il riquadro
  «Professionisti» (sezione «Interfaccia»), la conversione dei dati che
  avevano solo un nome (regola 17), la riga in fondo con «Peri Andrea» e la
  versione decisa da me (nuova regola 23). Commit `bcf7cb8` (15:21).
- Mi sono fatto dare i comandi per copiare il database del sito su
  PythonAnywhere prima di caricare la versione 1.3, come Claude aveva
  consigliato, e per rimetterlo com'era in caso di problemi.

---

## 24 novembre 2026 — Di nuovo «persone», tag nuovi e richieste concluse

**Fonti:** il seguito della chat `595804e1` (11:23 → 11:28, 2 prompt, non
registrata: letta dalla conversazione salvata da Claude Code), usata per i
documenti; sessione `2026-11-24_1130_03143582` «Rinomina professionisti in
persone» (11:30 → 12:12, 2 prompt), usata per lo sviluppo; commit `2bc061f`
(11:29: requisiti, class diagram e `CLAUDE.md`) e `e2c2033` (12:18: codice e
documenti).

**Cosa ho chiesto: i documenti (chat non registrata)**
1. **(11:23)** Modificare requisiti e class diagram e rigenerare immagine e
   PDF: le richieste concluse si eliminano da sole dopo un mese, se il
   contributore non lo fa; nella stessa pagina si possono eliminare tutte
   insieme; i «professionisti» tornano a chiamarsi «persone»; mentre inserisce
   un libro, il contributore può creare anche un tag nuovo. Claude ha
   aggiornato RF-13…RF-15, RF-17…RF-19 e RF-32 («Eliminare le richieste
   concluse») e la classe Persona del class diagram. Ha cambiato anche
   `CLAUDE.md` (riassunto del dominio e regola dell'interfaccia), dicendo che
   l'aveva fatto senza che glielo chiedessi perché altrimenti avrebbe detto il
   contrario dei requisiti.
2. **(11:28)** Preparare il prompt per la chat di sviluppo.

**Cosa ho chiesto: lo sviluppo (sessione registrata)**
1. **(11:30)** Con il prompt preparato, più la versione 1.4 nella riga in
   fondo. Claude ha:
   - scritto «Persone» dappertutto, con le frasi al femminile («la persona
     «Hopper, Grace» sarà inserita», «(persona nuova)»); il database già in uso
     si aggiorna da solo e ogni persona tiene lo stesso numero e gli stessi
     dati, provato su una copia del mio database;
   - aggiunto «Elimina tutte» nella scheda «Esiti», con una finestra di
     conferma, e l'eliminazione automatica delle richieste concluse da più di
     un mese, all'avvio e quando si apre «Esiti»;
   - aggiunto «+ Nuovo tag» nel modulo del libro (nome, tipo e super-tag): il
     tag compare tra quelli scelti come «… · nuovo» ed è inserito solo quando
     l'amministratore approva.

   309 test, anche in Edge, Chrome e Firefox. Scelta da confermare: per i tag
   nuovi non c'è l'avviso «nome simile», perché i requisiti non lo chiedono.
2. **(12:12)** Ho accettato il lavoro. Claude ha proposto tre regole per
   `CLAUDE.md`.

**Errori e correzioni**
- *Persone, professionisti, persone:* il 18/11 «persone» era diventato
  «professionisti» perché il nome non mi convinceva; il 24/11 si è tornati a
  «persone». Le fonti non dicono perché. Ogni cambio ha richiesto di
  aggiornare anche il database già in uso.
- *Rinomina sbagliata e poi corretta:* il primo script di Claude cambiava la
  parola anche dentro parole più lunghe («stessi professionisti» → «stessle
  persone»); Claude ha rimesso il file com'era e ha rifatto la rinomina solo
  sulle parole intere.
- *Frasi spezzate:* un messaggio dell'applicazione era scritto su due righe
  del codice e la rinomina non l'aveva cambiato; lo hanno trovato i test.
  Claude ha poi cercato le altre frasi spezzate con «persona».
- *Richieste concluse di esempio:* le richieste concluse dei dati di esempio
  erano di ottobre, quindi sarebbero sparite al primo avvio, sul computer e sul
  sito. Claude l'ha dichiarato e ha fatto in modo che le date dei dati di
  esempio dipendano dal giorno in cui si caricano.
- *Altri errori trovati e corretti da Claude:* una funzione di aggiornamento
  del database scritta in modo contorto e poi semplificata; un errore in un
  test scritto da lui (non nel codice dell'applicazione); file segnati come
  modificati solo per i caratteri di fine riga, rimessi com'erano.
- *`CLAUDE.md` cambiato senza richiesta:* nella chat dei documenti Claude ha
  modificato `CLAUDE.md` senza che lo chiedessi, mentre la regola 9 dice di
  aggiungere regole solo dopo il mio OK. L'ha però dichiarato subito, con il
  motivo.
- *Risposte in inglese:* come il 13/11, nella sessione di sviluppo molti
  messaggi intermedi di Claude erano in inglese, contro la regola «Parla con
  me in italiano»; i riepiloghi finali erano in italiano.
- *File vecchi sul sito:* Claude ha indicato due file delle pagine dei
  professionisti che sul sito restano dopo lo zip e si possono cancellare.
- *Regole per CLAUDE.md:* tre proposte; aggiunte dopo la sessione (vedi
  sotto).

### Dopo la sessione

**Fonti:** la sessione in cui è stato aggiornato questo diario (non
registrata).

- Ho chiesto di aggiornare il diario e di aggiungere a `CLAUDE.md` le tre
  regole proposte il 24/11: articoli e concordanze quando un nome cambia
  genere (regola 14), i dati che scadono da soli (nuova regola 24) e lo stesso
  modo di aggiungere tutti i dati nuovi dal modulo del libro (sezione
  «Interfaccia»).
- Nel commit `e2c2033` ho tolto `documentazione/CLAUDE-prove.md`, la versione
  di `CLAUDE.md` preparata il 09/11 per le prove di rigenerazione da zero. Le
  fonti non dicono perché.

---

## 26–27 novembre 2026 — L'ISBN non è più unico e due pagine rifatte

**Fonti:** chat `3c3c1396` (26/11 13:43 e 27/11 12:20 → 12:29, 3 prompt, non
registrata) e il seguito della chat `595804e1` (27/11 12:31 → 12:37, 2 prompt,
non registrata), lette dalle conversazioni salvate da Claude Code; sessione
`2026-11-27_1245_8bf2ff02` «ISBN non univoco» (12:45 → 13:14, 3 prompt);
commit `3d3204d` (13:16: requisiti, class diagram, codice e documenti).

**Cosa ho chiesto**
1. **(26/11, 13:43, chat non registrata)** Quale stack usa l'applicazione.
   Claude ha elencato linguaggio, framework, database, librerie per le
   esportazioni, sicurezza e strumenti di test.
2. **(27/11, 12:20, stessa chat)** Capire, senza modificare niente, a quale
   problema si riferiva la professoressa. Claude l'ha ricostruito: la
   professoressa ha due edizioni dello stesso libro con lo stesso ISBN stampato,
   e l'applicazione rifiutava la seconda con «Un altro libro ha già questo
   ISBN». L'applicazione faceva quello che dicevano requisiti e class diagram
   («nessun altro libro ha lo stesso ISBN»); era la regola a essere troppo
   rigida per i libri veri. Claude ha segnalato anche il caso di due copie
   identiche dello stesso libro e ha proposto due soluzioni: togliere l'obbligo
   che l'ISBN sia unico e trattare lo stesso ISBN come possibile duplicato,
   oppure ammettere lo stesso ISBN solo per edizioni diverse.
3. **(12:29)** Preparare il prompt per la chat dei requisiti, con la prima
   soluzione, quella consigliata da Claude perché risolve anche le copie
   identiche.
4. **(12:31, chat `595804e1`)** Applicare quel prompt a requisiti e class
   diagram e rigenerare PDF e immagine. **(12:37)** Preparare il prompt breve
   per la chat di sviluppo.
5. **(12:45, sessione registrata)** Con il prompt preparato: l'ISBN non è più
   unico. In più, con due screenshot, rifare le pagine «Ricerca per
   condizioni» e «Inserisci libro», divise in troppe sezioni e titoletti, per
   renderle più scorrevoli e belle. Claude ha:
   - tolto il controllo di unicità, anche dal database già in uso, e aggiunto
     lo stesso ISBN come terzo caso di possibile duplicato;
   - aggiunto l'avviso di possibile duplicato anche quando l'amministratore
     approva una richiesta, per tutti i casi e non solo per l'ISBN;
   - nell'import da Excel, importato le righe con un ISBN già presente,
     segnalandole tra i possibili duplicati;
   - rifatto le due pagine: «Ricerca per condizioni» con 3 sezioni invece di 5
     riquadri, «Inserisci libro» con 3 sezioni invece di 6; i bottoni restano
     sempre visibili in fondo; per edizione e anni compaiono solo le caselle
     che servono.

   317 test, anche in Edge, Chrome e Firefox.
6. **(13:08)** Ho ricordato a Claude di parlarmi in italiano, ho accettato il
   lavoro, ho chiesto conferma che si possano inserire due libri con lo stesso
   ISBN e la versione 1.5 nella riga in fondo. Claude l'ha provato su una copia
   dei dati di esempio: alla fine c'erano tre libri con lo stesso ISBN. Ha
   proposto tre regole per `CLAUDE.md`.

**Errori e correzioni**
- *Una regola dei requisiti troppo rigida:* «nessun altro libro ha lo stesso
  ISBN» c'era fin dal primo giorno, nei requisiti e nel class diagram, e
  l'applicazione la rispettava. È emersa solo quando la professoressa ha
  provato a inserire libri veri. Come per l'ISBN nel foglio Excel del 18/11,
  era un difetto dei requisiti, non del codice, che i test ricavati dai
  requisiti non potevano trovare.
- *Il riepilogo in inglese, anche dopo la promessa:* il riepilogo finale del
  primo prompt era tutto in inglese, contro la regola «Parla con me in
  italiano». Gliel'ho fatto notare; Claude si è scusato e ha scritto «Da qui in
  poi scrivo solo in italiano», ma il resto dello stesso messaggio è di nuovo
  quasi tutto in inglese. È la terza volta che la regola sulla lingua non viene
  rispettata (dopo il 13/11 e il 24/11), e questa volta nemmeno dopo una
  correzione esplicita. Claude ha proposto di scrivere nella regola che anche
  il riepilogo finale e i messaggi lunghi sono in italiano.
- *Vincolo mancante nel class diagram:* Claude ha segnalato che i requisiti
  vietano due editori con lo stesso nome, mentre tra i vincoli del class
  diagram la regola non c'è (ci sono solo donatori e locazioni). Era già così
  prima; non ha toccato i documenti.
- *Database del computer:* il controllo della regola 22 ha visto che il
  database vero era cambiato alle 13:04. Claude ha verificato che era successo
  tra un messaggio e l'altro, quando nessun suo test girava, quindi quasi
  certamente quando ho avviato l'applicazione, e che c'era solo l'aggiornamento
  automatico all'avvio.
- *Piccoli errori corretti da Claude:* un'espressione lasciata per sbaglio nel
  modulo, una regola di stile che avrebbe colpito la sezione sbagliata, uno
  script per le immagini scritto male e un controllo nei test che trovava
  «Lingua» anche dentro il nome di un tag.
- *Regole per CLAUDE.md:* tre proposte (lingua anche nei riepiloghi, aspetto
  dei moduli lunghi, avviso di duplicato quando l'amministratore approva).
  Le ho fatte aggiungere il 30/11, nella sessione in cui è stato aggiornato
  questo diario, insieme alla correzione del README, che elencava ancora il
  vecchio nome della cartella e non tutti i file del progetto.

---

## Correzioni ai requisiti nate durante lo sviluppo

Confronto tra `requisiti.md` al tag `v0-inizio-sviluppo` e la versione
attuale, in ordine di data.

### 4 novembre 2026, mattina (commit `f694df4`)

Il messaggio del commit le attribuisce alle correzioni della professoressa
(«Correzioni della prof: catalogo, libro in evidenza, contributori»).

1. **Libro in evidenza (definizione).** Prima: scelto dall'amministratore
   oppure, se non ne ha scelto nessuno, uno dei libri più vecchi. Ora: scelto
   a caso a ogni visita della pagina iniziale tra i libri più vecchi, quelli
   con l'edizione più alta e quelli usati per più anni accademici.
   *Motivo:* richiesta della professoressa; il libro in evidenza cambia da solo
   e mostra libri con valori interessanti.
2. **RF-27 «Scegliere il libro in evidenza» eliminato** (con la sua sezione
   3.9). *Motivo:* conseguenza del punto 1, l'amministratore non sceglie più il
   libro in evidenza.
3. **RF-05 «Vedere tutti i libri» (nuovo).** *Motivo:* richiesta della
   professoressa: ogni utente deve poter vedere tutti i libri della collezione
   con le stesse funzioni dei libri selezionati (ordinamento, pagine,
   esportazione, dettaglio).
4. **RF-15 «Aggiungere un autore nuovo a un libro» (nuovo)** e in RF-13 e
   RF-14 «gli autori possono essere anche nuovi». *Motivo:* il contributore
   deve poter aggiungere un autore mancante senza uscire dal modulo del libro;
   l'autore fa parte della stessa richiesta del libro.
5. **Vecchio RF-28 diviso in RF-29 «Vedere le proprie richieste in attesa» e
   RF-31 «Vedere gli esiti delle proprie richieste».** *Motivo:* le richieste
   concluse, con l'esito e il messaggio, vanno separate da quelle in attesa.
6. **Rinumerazione.** *Motivo:* conseguenza dei punti 2–5; i requisiti passano
   da RF-01…RF-41 a RF-01…RF-43 e le sezioni 3.10–3.12 diventano 3.9–3.11.

   | Prima | Ora |
   |-------|-----|
   | RF-01…RF-04 | invariati |
   | — | RF-05 (nuovo) |
   | RF-05…RF-13 | RF-06…RF-14 |
   | — | RF-15 (nuovo) |
   | RF-14…RF-26 | RF-16…RF-28 |
   | RF-27 | eliminato |
   | RF-28 | RF-29 e RF-31 |
   | RF-29 | RF-30 |
   | RF-30…RF-41 | RF-32…RF-43 |

### 4 novembre 2026, pomeriggio (commit `223c93e`)

Modifiche scritte da Claude con il mio consenso esplicito (prompt delle
16:15 e 16:21).

7. **RF-13, RF-14 e RF-15 estesi a editore, donatore e locazione.** RF-15
   diventa «Aggiungere dati nuovi a un libro». *Motivo:* ho chiesto di poter
   aggiungere editori, donatori e locazioni nuovi dal modulo del libro, come
   per gli autori. Il testo precedente («scelti tra quelli presenti») lo
   avrebbe impedito.
8. **RF-26 «Inserire una locazione»: avviso se esiste una locazione con un
   nome simile.** *Motivo:* ho chiesto l'avviso anche per le locazioni, come per
   editori e donatori.
9. **RF-27 «Modificare una locazione»: stesso avviso quando si cambia il
   nome.** *Motivo:* coerenza con la modifica di editori e donatori; proposta
   da Claude e approvata da me.

### 5 novembre 2026 (commit `daf1eaa`)

10. **Anno di scrittura:** nuova condizione di «libro corretto» (se presente,
    non prima del 1942 e non dopo l'anno di pubblicazione) e nuova colonna del
    foglio Excel dei libri. *Motivo:* aggiungere al libro un dato facoltativo,
    l'anno in cui è stato scritto, distinto dall'anno di pubblicazione
    dell'edizione (ricavato: il prompt chiede solo di aggiungerlo). Modificato
    anche il class diagram.

### 9 novembre 2026 (commit `cbae49f`)

11. **Secondo caso di possibile duplicato:** stesso titolo, senza distinguere
    maiuscole e minuscole, e al massimo due dati diversi tra autori, editore,
    edizione, anno di pubblicazione, lingua e formato; l'ISBN non conta.
    *Motivo (ricavato):* il primo caso segnala solo libri con stessi autori,
    edizione e anno e almeno uno senza ISBN. Non coglie, per esempio, un libro
    già presente in un'altra edizione o in un altro formato.
12. **Locazione speciale «Archivio digitale»** in RF-27 e RF-28 (non si
    rinomina e non si elimina, come «non presente al momento») e nuova
    condizione di «libro corretto»: un libro a stampa non ha come locazione
    l'«Archivio digitale». *Motivo (ricavato):* serve un posto fisso per i libri
    digitali, e un libro a stampa non può trovarsi lì. Modificato anche il
    class diagram.
13. **Un libro digitale ha come locazione solo l'«Archivio digitale» o «non
    presente al momento»** (aggiunta durante la sessione, alle 15:04).
    *Motivo (ricavato):* un libro digitale non si trova su uno scaffale; è la
    regola complementare a quella del punto 12. In un primo momento non era nel
    class diagram; è stata aggiunta ai suoi vincoli il 09/11, dopo il commit
    `cbae49f`.

### 11 novembre 2026 (commit `1942a5e`)

14. **Targa (nuova):** nuova condizione di «libro corretto» (una lettera
    maiuscola da A a Z seguita da tre cifre, per esempio A001; nessun altro
    libro ha la stessa targa), nuova colonna «Targa» del foglio Excel dei
    libri, targa nella ricerca per testo (RF-06) e per condizioni (RF-08) e, in
    RF-13, la targa suggerita: la prima libera nell'ordine A001…Z999.
    Modificato anche il class diagram. *Motivo:* ogni libro deve avere una
    targa identificativa unica (prompt delle 12:21); a cosa serva in pratica
    nella biblioteca non è scritto nelle fonti.
15. **Anno di scrittura nelle ricerche** per testo (RF-06) e per condizioni
    (RF-08). *Motivo:* «era stato dimenticato nelle ricerche» (prompt delle
    12:21); il 05/11 era rimasto fuori proprio perché i requisiti non lo
    elencavano.

### 13 novembre 2026 (commit `1c2a1bf`)

16. **La «targa» diventa «codice»** in tutti i punti dei requisiti (definizione
    di «libro corretto», foglio Excel dei libri, RF-06, RF-08, RF-13) e nel
    class diagram. Solo il nome cambia: forma e regole restano le stesse.
    *Motivo:* le fonti non lo dicono; i prompt chiedono solo di cambiare il
    nome.

### 16 novembre 2026 (commit `bc5ed04` e `f710a40`)

17. **Curatore(i) e traduttore(i) (nuovi):** dati facoltativi del libro, anche
    più di uno, con il solo nome. Nuove definizioni di curatore e traduttore
    corretti, nuove colonne del foglio Excel, ricerca per testo (RF-06) e per
    condizioni (RF-08), inserimento e modifica di un libro anche con curatori e
    traduttori nuovi (RF-13…RF-15), richieste, import (RF-36); la sezione 3.6
    diventa «Donatori, curatori e traduttori» e RF-23…RF-25 valgono per tutti e
    tre. Modificato anche il class diagram. *Motivo:* mia richiesta (prompt
    delle 14:24); la prima versione, con le stesse regole degli autori, è stata
    corretta alle 14:28 perché sono dati meno importanti, come i donatori.
18. **RNF-03 (nuovo):** nell'interfaccia e nelle esportazioni si scrive
    Autore(i), Curatore(i) e Traduttore(i). *Motivo:* indicare che ce ne
    possono essere più di uno (prompt delle 14:24).
19. **RF-44 «Vedere le informazioni sull'applicazione» (nuovo, sezione
    3.12):** una breve descrizione di che cos'è e a che cosa serve
    l'applicazione e il significato di tutti i dati di un libro. *Motivo:* mia
    richiesta (prompt delle 14:24); che sia un pop-up aperto dal bottone «i» è
    scritto in `CLAUDE.md`, non nei requisiti, per mia scelta.
20. **Possibili duplicati anche con curatori e traduttori** (prompt delle
    15:50, commit `f710a40`): nel primo caso servono anche gli stessi
    curatori e traduttori, nel secondo sono tra i dati che possono essere
    diversi. *Motivo:* ho rifiutato la scelta di Claude di lasciarli fuori.
21. **«Non presente al momento» con la maiuscola** nella definizione di «libro
    corretto», in RF-27 e in RF-28 (prompt delle 16:19, commit `f710a40`). Il
    class diagram resta con la minuscola, per mia scelta.
    *Motivo:* le fonti non lo dicono; il prompt chiede solo la maiuscola.

### 18 novembre 2026 (commit `4d25b81`)

22. **Professionisti:** autori, curatori e traduttori si scelgono tutti da un
    unico elenco di professionisti, con nome (facoltativo), cognome e data di
    nascita (facoltativa). «Autore corretto» diventa «Professionista
    corretto», con la stessa regola; spariscono le definizioni di curatore e
    traduttore corretti. RF-17…RF-19 diventano «Inserire / Modificare /
    Eliminare un professionista» (sezione 3.4 «Professionisti»); RF-23…RF-25
    tornano a riguardare solo i donatori; nel foglio Excel curatori e
    traduttori hanno la stessa forma degli autori; cambiano di conseguenza
    RF-06, RF-15, RF-36 e le richieste in attesa. Modificato anche il class
    diagram, con la classe Professionista. *Motivo:* mia richiesta (prompt delle
    13:17): curatori e traduttori come gli autori e un elenco unico; il nome
    «professionisti» al posto di «persone» (prompt delle 13:36). Perché si sia
    tornati indietro rispetto alla decisione del 16/11 non è scritto nelle
    fonti.
23. **Esportazioni con scelta dell'ordine** (RF-11, RF-12): nell'ordine della
    lista oppure in ordine di codice. *Motivo:* mia richiesta (prompt delle
    13:36).
24. **«Traduzione di» con codice e titolo:** nel foglio Excel il libro
    originale si indica nella forma «A001 - Titolo» invece che con l'ISBN, e
    anche RF-12 dice che nel PDF si indica con codice e titolo. *Motivo:*
    l'ISBN è facoltativo, quindi nel foglio Excel il legame di traduzione si
    perdeva per i libri originali senza ISBN (vedi il 18/11); la regola
    sull'ISBN era nei requisiti fin dal primo giorno.
25. **RNF-04 (nuovo):** l'applicazione mostra una riga con chi l'ha creata, lo
    strumento con cui è stata sviluppata e la versione attuale. *Motivo:* mia
    richiesta (prompt delle 13:17); il testo della riga (Peri Andrea, Claude
    Code, versione 1.3) l'ho dato nel prompt di sviluppo, non nei requisiti.

### 24 novembre 2026 (commit `2bc061f`)

26. **I «professionisti» tornano «persone»:** sezioni 2.3 e 3.4, RF-15,
    RF-17…RF-19 («Inserire / Modificare / Eliminare una persona»), RF-36 e la
    classe Persona del class diagram. *Motivo:* le fonti non lo dicono; il
    prompt chiede solo di tornare al nome di prima.
27. **Tag nuovi durante l'inserimento o la modifica di un libro** (RF-13,
    RF-14, RF-15): il tag nuovo ha nome, tipo e super-tag, come in RT-01, e fa
    parte della stessa richiesta del libro. *Motivo:* mia richiesta (prompt
    delle 11:23): poter creare un tag «proprio come autori e le altre entità».
28. **RF-32 «Eliminare le richieste concluse»:** il contributore può eliminarle
    anche tutte insieme, e una richiesta conclusa che non ha eliminato viene
    eliminata dall'applicazione un mese dopo la sua conclusione. *Motivo:*
    mia richiesta (prompt delle 11:23); perché proprio un mese non è scritto
    nelle fonti.

### 27 novembre 2026 (commit `3d3204d`)

29. **L'ISBN non è più unico:** tolta da «libro corretto» la condizione
    «nessun altro libro ha lo stesso ISBN» (e dal class diagram «Due libri non
    hanno lo stesso ISBN»); lo stesso ISBN diventa il terzo caso di «possibile
    duplicato». *Motivo:* segnalazione della professoressa: con i libri veri
    edizioni diverse, o copie identiche dello stesso libro, possono avere lo
    stesso ISBN, e l'applicazione non permetteva di inserirle. La regola c'era
    fin dal primo giorno.

### Proposta non diventata una correzione

- **Email come username dei contributori (30/10).** È stata sviluppata e poi
  annullata dopo venti minuti. RF-37 (allora RF-35), RF-38 (allora RF-36) e il
  class diagram sono rimasti con username ed email separati.

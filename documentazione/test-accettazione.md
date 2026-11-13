# CLID — Test di accettazione

Test ricavati da `Input/Requisiti/requisiti.md`, dal class diagram e dai
mockup. Per ogni test: il requisito, la situazione di partenza, le azioni da
fare, il risultato atteso, il test automatico che lo controlla (se c'è) e
l'esito.

Esiti possibili: **superato** (il test automatico passa), **non superato**
(il test automatico fallisce o l'utente ha trovato un errore provando a mano).
Tutti i test sono anche automatici: si possono comunque ripetere a mano nel
browser, seguendo le azioni descritte.

## Come eseguire i test

**Test automatici** — nel terminale di VS Code (menu Terminale → Nuovo
terminale):

```powershell
cd codice
python -m pytest
```

Alla fine deve comparire una riga verde con «passed» e nessun «failed».
I test che riguardano il comportamento delle pagine nel browser
(`test_browser.py`) girano in Microsoft Edge, Google Chrome e Firefox, senza
aprire nessuna finestra. Edge e Chrome sono quelli installati sul computer;
Firefox si prepara una volta sola con `python -m playwright install firefox`.
Se un browser manca, i suoi test sono saltati («skipped») e non contano come
superati.
Per eseguire un solo test si usa il suo nome, per esempio
`python -m pytest -k rf13_1`.

**Test a mano** — si caricano i dati di esempio e si avvia l'applicazione:

```powershell
cd codice
python initialize.py
python start.py
```

`initialize.py` chiede la password dell'amministratore (username `admin`) e
se caricare i dati di esempio: rispondere `s`. Poi si apre
http://127.0.0.1:5000 nel browser. Ogni test parte dai dati di esempio
appena caricati: se un test precedente li ha cambiati, si ripete
`python initialize.py`.

## Dati di esempio

**Utenti** — `admin` (amministratore, password scelta all'inizializzazione);
contributori `giulia.bianchi`, `luca.neri`, `sara.gialli` e `marco.verdi`
(disattivato), tutti con password `Prova.2026` e con email del tipo
`giulia.bianchi@example.it`.

**Libri** (14: 12 a stampa, 2 digitali):

| Codice | Titolo | Autori | Ed. | Anno | Editore | Locazione | Tag |
|-------|--------|--------|-----|------|---------|-----------|-----|
| A001 | The Art of Computer Programming. Volume 1: Fundamental Algorithms | Knuth (nato il 10/01/1938) | 1 | 1968 | Addison-Wesley | Sala lettura, scaffale A3 | Algoritmi e strutture dati, Università |
| A002 | The C Programming Language | Kernighan, Ritchie | 2 | 1988 | Prentice Hall | Sala lettura, scaffale A2 | C, Unix e Linux, Laurea triennale |
| A003 | Il linguaggio C (traduzione di The C Programming Language) | Kernighan, Ritchie | 2 | 2004 | Pearson | Sala lettura, scaffale B2 | C, Istituto tecnico, Laurea triennale |
| A004 | Introduction to Algorithms | Cormen, Leiserson, Rivest, Stein | 3 | 2009 | MIT Press | Sala lettura, scaffale A3 | Algoritmi e strutture dati, Laurea triennale, Laurea magistrale |
| A005 | JavaScript: The Good Parts (digitale) | Crockford | 1 | 2008 | O'Reilly Media | Archivio digitale | JavaScript, Università |
| A006 | Structure and Interpretation of Computer Programs | Abelson, Sussman | 2 | 1996 | MIT Press | Sala lettura, scaffale A3 | Linguaggi di programmazione, Laurea triennale |
| A007 | The UNIX Programming Environment | Kernighan, Pike | 1 | 1984 | Prentice Hall | Sala lettura, scaffale A2 | Unix e Linux, Laurea triennale |
| A008 | Think Python (digitale) | Downey | 2 | 2015 | O'Reilly Media | Archivio digitale | Python, Laurea triennale |
| A009 | Python Crash Course (senza ISBN) | Matthes | 3 | 2023 | No Starch Press | Sala lettura, scaffale A2 | Python, Scuola secondaria di secondo grado |
| A010 | Basi di dati | Atzeni, Ceri, Paraboschi, Torlone | 5 | 2018 | McGraw Hill | Sala lettura, scaffale B3 | SQL, Laurea triennale |
| A011 | Modern Operating Systems | Tanenbaum | 4 | 2014 | Pearson | Sala lettura, scaffale B3 | Sistemi operativi, Laurea triennale |
| A012 | Computer Organization and Design | Patterson, Hennessy | 5 | 2013 | Morgan Kaufmann | non presente al momento | Architettura degli elaboratori, Laurea triennale |
| A013 | Java. Fondamenti di programmazione | Deitel P., Deitel H. | 3 | 2011 | Apogeo | Sala lettura, scaffale B2 | Java, Istituto tecnico |
| A014 | Reti di calcolatori | Tanenbaum, Wetherall | 5 | 2011 | Pearson | Sala lettura, scaffale B3 | Reti, Laurea triennale |

**Codici** — i 14 libri hanno i codici da A001 a A014, nell'ordine della
tabella: il primo codice che nessun libro ha è A015.

**Anno di scrittura** — ce l'hanno solo «Il linguaggio C» (1988) e «Reti di
calcolatori» (2010); gli altri libri non ce l'hanno.

**Locazioni speciali** — «non presente al momento» e «Archivio digitale» ci
sono dall'installazione e non si possono rinominare né eliminare.

**Senza libri**: gli autori «Bianchi, Anna» e due omonimi «Rossi, Mario»
(nati il 12/03/1960 e il 05/07/1975); gli editori «Green Tea Press» e
«Jackson Libri»; il donatore «Mario Rossi»; le locazioni «Sala riunioni,
armadio 2» e «Deposito, armadio 1».

**Tag** — 15 argomenti: Architettura degli elaboratori; Basi di dati → SQL;
Programmazione → Algoritmi e strutture dati, Linguaggi di programmazione
(→ C, Java, Python), Programmazione web (→ JavaScript); Reti →
Programmazione web, Sicurezza informatica; Sistemi operativi → Unix e Linux.
8 tipi di istruzione: Scuola primaria; Scuola secondaria di primo grado;
Scuola secondaria di secondo grado → Istituto tecnico, Liceo scientifico;
Università → Laurea magistrale, Laurea triennale.

**Richieste in attesa** (dalla più vecchia): giulia.bianchi «Modifica di un
libro: Il linguaggio C» (locazione da scaffale B2 a B3, un periodo in più);
luca.neri «Aggiunta di un tag: Rust»; sara.gialli «Aggiunta di un editore:
Zanichelli»; giulia.bianchi «Eliminazione di una locazione: Sala riunioni,
armadio 2».
**Richieste concluse** di giulia.bianchi: «Aggiunta di un editore: Apogeo»
(approvata), «Modifica di un editore: McGraw Hill» (rifiutata, con
messaggio), «Eliminazione di un donatore: Mario Rossi» (rifiutata, senza
messaggio).

## Accesso

### RF-01 Login

#### RF-01.1 · Login di un contributore
- **Situazione di partenza:** nessun accesso effettuato.
- **Azioni:** «Accedi»; username `giulia.bianchi`, password `Prova.2026`; «Accedi».
- **Risultato atteso:** la pagina iniziale con il messaggio «Accesso effettuato come giulia.bianchi (contributore).»; nell'intestazione Tutti i libri, Ricerca per condizioni, Inserisci libro, Gestione Dati, Le mie richieste e il menu «giulia.bianchi · contributore».
- **Automatico:** `test_access.py::test_rf01_1_login_contributore` · **Esito:** superato

#### RF-01.2 · Login dell'amministratore
- **Situazione di partenza:** nessun accesso effettuato.
- **Azioni:** «Accedi»; username `admin` e la sua password; «Accedi».
- **Risultato atteso:** il messaggio «Accesso effettuato come admin (amministratore).»; nell'intestazione Tutti i libri, Ricerca per condizioni, Tag, Richieste in attesa, Importa da Excel, Contributori.
- **Automatico:** `test_access.py::test_rf01_2_login_amministratore` · **Esito:** superato

#### RF-01.3 · Password sbagliata
- **Situazione di partenza:** nessun accesso effettuato.
- **Azioni:** «Accedi»; username `giulia.bianchi`, password `sbagliata`; «Accedi».
- **Risultato atteso:** il messaggio «Username o password sbagliati.»; si resta visitatori.
- **Automatico:** `test_access.py::test_rf01_3_password_sbagliata` · **Esito:** superato

#### RF-01.4 · Contributore disattivato
- **Situazione di partenza:** marco.verdi è disattivato.
- **Azioni:** login con `marco.verdi` e `Prova.2026`; poi con `marco.verdi` e una password sbagliata.
- **Risultato atteso:** con la password giusta «Il tuo account è disattivato. Contatta l'amministratore.»; con quella sbagliata «Username o password sbagliati.». In nessuno dei due casi si entra.
- **Automatico:** `test_access.py::test_rf01_4_contributore_disattivato` · **Esito:** superato

#### RF-01.5 · Uscita
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** menu «giulia.bianchi · contributore ▾» → «Esci».
- **Risultato atteso:** la pagina iniziale del visitatore con «Accedi» e il messaggio «Sei uscito dall'applicazione.».
- **Automatico:** `test_access.py::test_rf01_5_uscita` · **Esito:** superato

## Consultazione ed esportazione

### RF-02 Pagina iniziale

#### RF-02.1 · Dati della collezione e libro in evidenza
- **Situazione di partenza:** dati di esempio.
- **Azioni:** aprire la pagina iniziale senza accedere; ricaricarla più volte (tasto F5).
- **Risultato atteso:** 14 libri in totale, 12 a stampa, 2 digitali, 15 argomenti, 8 tipi di istruzione. Il libro in evidenza, con autori, edizione, anno, editore, lingua, formato, locazione, tag e «Vedi il dettaglio», è ogni volta uno di questi quattro, scelto a caso, con sotto «Libro in evidenza» solo il motivo, per esempio «Il libro più vecchio della collezione (1968).» (senza altre frasi prima): «The Art of Computer Programming. Volume 1: Fundamental Algorithms» (il più vecchio, 1968); «Basi di dati», «Computer Organization and Design» e «Reti di calcolatori» (l'edizione più alta, la 5ª); «Basi di dati» anche perché è il più usato (8 anni accademici, dal 2018/19 al 2025/26). Ricaricando la pagina il libro cambia (non sempre: è a caso). Gli altri libri non compaiono mai.
- **Automatico:** `test_catalog.py::test_rf02_1_pagina_iniziale` e `test_catalog.py::test_rf02_1_libro_in_evidenza_a_caso` · **Esito:** superato

#### RF-02.2 · Il libro in evidenza segue i dati del catalogo
- **Situazione di partenza:** dati di esempio; giulia.bianchi chiede di inserire un libro del 1950 con edizione 7; l'amministratore approva la richiesta.
- **Azioni:** ricaricare più volte la pagina iniziale.
- **Risultato atteso:** il libro in evidenza è il nuovo libro (ora il più vecchio e con l'edizione più alta) oppure «Basi di dati» (il più usato); «The Art of Computer Programming» e gli altri libri con la 5ª edizione non compaiono più.
- **Automatico:** `test_catalog.py::test_rf02_2_libro_in_evidenza_aggiornato` · **Esito:** superato

### RF-03 Vedere i libri selezionati

#### RF-03.1 · Elenco diviso in pagine
- **Situazione di partenza:** dati di esempio.
- **Azioni:** nella pagina iniziale «Cerca» con la casella di testo vuota; in «Libri per pagina» scegliere 5; «Successiva ›».
- **Risultato atteso:** «Libri selezionati» con «14 libri»; la tabella mostra titolo, autori, anno, editore e tag; con 5 libri per pagina ci sono 3 pagine; la seconda mostra «Libri 6–10 di 14».
- **Automatico:** `test_catalog.py::test_rf03_1_pagine` · **Esito:** superato

#### RF-03.2 · Nessun libro trovato
- **Situazione di partenza:** dati di esempio.
- **Azioni:** ricerca per testo `zzzz`.
- **Risultato atteso:** «0 libri» e il messaggio «Nessun libro soddisfa la ricerca.»; niente tabella, ordinamento ed esportazione.
- **Automatico:** `test_catalog.py::test_rf03_2_nessun_libro` · **Esito:** superato

### RF-04 Vedere il dettaglio di un libro

#### RF-04.1 · Dettaglio di un libro selezionato
- **Situazione di partenza:** dati di esempio.
- **Azioni:** ricerca per testo `linguaggio`; clic sul titolo «Il linguaggio C».
- **Risultato atteso:** tutti i dati: autori Brian W. Kernighan e Dennis M. Ritchie, codice A003, edizione 2, anno di pubblicazione 2004, anno di scrittura 1988, ISBN 978-88-7192-200-3, lingua italiano, formato stampa, editore Pearson, locazione Sala lettura, scaffale B2, traduzione di «The C Programming Language», tag C, Istituto tecnico, Laurea triennale, anni accademici di utilizzo 2019/20–2022/23, 2024/25; in alto il bottone «← Libri selezionati». Nel dettaglio di un libro senza anno di scrittura (per esempio «Modern Operating Systems») accanto ad «Anno di scrittura» c'è «—».
- **Automatico:** `test_catalog.py::test_rf04_1_dettaglio` · **Esito:** superato

#### RF-04.2 · Dettaglio del libro in evidenza
- **Situazione di partenza:** dati di esempio; prima è stata fatta una ricerca (per esempio per testo `python`) e poi si è tornati alla pagina iniziale; nella pagina iniziale il libro in evidenza è «The Art of Computer Programming. Volume 1: Fundamental Algorithms» (se è un altro, ricaricare la pagina finché compare).
- **Azioni:** «Vedi il dettaglio»; poi il bottone «←» in alto.
- **Risultato atteso:** il dettaglio di quel libro, con l'autore «Donald E. Knuth (10/01/1938)», il donatore «Biblioteca del DIBRIS» e le note. Nel dettaglio non c'è più il bottone «Metti in evidenza» (il libro in evidenza non lo sceglie più l'amministratore). In alto il bottone è «← Pagina iniziale» e riporta alla pagina iniziale, non ai libri selezionati della ricerca fatta prima.
- **Automatico:** `test_catalog.py::test_rf04_2_dettaglio_in_evidenza` e `test_catalog.py::test_libro_in_evidenza_non_si_sceglie` · **Esito:** superato (corretto dopo la segnalazione dell'utente: dopo una ricerca il bottone riportava ai libri selezionati invece che alla pagina iniziale)

### RF-05 Vedere tutti i libri

#### RF-05.1 · Elenco di tutti i libri
- **Situazione di partenza:** dati di esempio, nessun accesso effettuato.
- **Azioni:** «Tutti i libri» nel menu in alto; poi, nella stessa pagina, ordinare per anno, scegliere 5 libri per pagina, «Successiva ›», «Esporta in Excel», «Esporta in PDF» e clic su un titolo.
- **Risultato atteso:** «Libri selezionati» con «14 libri» e il riquadro «Tutti i libri» («La ricerca non ha condizioni: sono selezionati tutti i libri del catalogo.»); l'ordinamento, la divisione in pagine, l'esportazione (con tutti i 14 libri) e il dettaglio (con «← Libri selezionati») funzionano come per una ricerca. La voce «Tutti i libri» c'è anche per i contributori e per l'amministratore; nella pagina iniziale non c'è un altro bottone per vedere tutti i libri.
- **Automatico:** `test_catalog.py::test_rf05_1_tutti_i_libri` · **Esito:** superato

#### RF-05.2 · Tutti i libri dopo una ricerca
- **Situazione di partenza:** ricerca per testo `python` (2 libri).
- **Azioni:** «Tutti i libri» nel menu.
- **Risultato atteso:** di nuovo tutti i 14 libri: la ricerca precedente non conta più.
- **Automatico:** `test_catalog.py::test_rf05_2_dopo_una_ricerca` · **Esito:** superato

### RF-06 Ricerca per testo

#### RF-06.1 · Testo nel cognome di un autore
- **Situazione di partenza:** dati di esempio.
- **Azioni:** nella pagina iniziale scrivere `KERNIGHAN` e «Cerca».
- **Risultato atteso:** 3 libri, in ordine di titolo: Il linguaggio C, The C Programming Language, The UNIX Programming Environment (maiuscole e minuscole non contano). Il riepilogo mostra «Ricerca per testo» con «KERNIGHAN».
- **Automatico:** `test_catalog.py::test_rf06_1_testo_autore` · **Esito:** superato

#### RF-06.2 · Testo negli altri dati
- **Situazione di partenza:** dati di esempio.
- **Azioni:** cercare, uno alla volta: `the c programming language`, `prentice`, `scaffale b2`, `978-0-262`, `1984`, `dibris`, `prestito`.
- **Risultato atteso:** `the c programming language` trova «The C Programming Language» e «Il linguaggio C» (che ne è la traduzione); `prentice` i 2 libri di Prentice Hall; `scaffale b2` i 2 libri di quello scaffale; `978-0-262` i 2 libri di MIT Press (ISBN); `1984` «The UNIX Programming Environment»; `dibris` i 2 libri donati dalla Biblioteca del DIBRIS; `prestito` «Computer Organization and Design» (note).
- **Automatico:** `test_catalog.py::test_rf06_2_testo_altri_dati` · **Esito:** superato

#### RF-06.3 · Nuova ricerca dalla pagina dei libri selezionati
- **Situazione di partenza:** la pagina dei libri selezionati dopo una ricerca per tag o per condizioni, oppure «Tutti i libri» (dopo una ricerca per testo il riquadro a destra non c'è: UI-12).
- **Azioni:** nel riquadro «Ricerca per testo» a destra scrivere `python` e «Cerca».
- **Risultato atteso:** i libri selezionati diventano Python Crash Course e Think Python.
- **Automatico:** `test_catalog.py::test_rf06_3_nuova_ricerca` · **Esito:** superato

#### RF-06.4 · Testo nel codice e nell'anno di scrittura
- **Situazione di partenza:** dati di esempio.
- **Azioni:** cercare, uno alla volta: `a003`, `A01`, `1988`, `2010`.
- **Risultato atteso:** `a003` trova «Il linguaggio C» (codice A003: maiuscole e minuscole non contano); `A01` i 5 libri con i codici da A010 a A014 (Basi di dati, Computer Organization and Design, Java. Fondamenti di programmazione, Modern Operating Systems, Reti di calcolatori); `1988` «The C Programming Language» (anno di pubblicazione 1988) e «Il linguaggio C» (anno di scrittura 1988); `2010` «Reti di calcolatori» (anno di scrittura 2010). Nella pagina iniziale la casella della ricerca suggerisce «Cerca nel codice, nel titolo, negli autori, nell'editore, nell'ISBN, nelle note...».
- **Automatico:** `test_catalog.py::test_rf06_4_codice_e_anno_di_scrittura` · **Esito:** superato

### RF-07 Ricerca per tag

#### RF-07.1 · Tag richiesti e vietati
- **Situazione di partenza:** dati di esempio.
- **Azioni:** nella pagina iniziale + accanto a «Programmazione» e a «Università», − accanto a «Java» (dentro Programmazione → Linguaggi di programmazione); «Cerca».
- **Risultato atteso:** la riga «Selezione» mostra «+Programmazione +Università −Java» prima della ricerca; poi 7 libri: Il linguaggio C, Introduction to Algorithms, JavaScript: The Good Parts, Structure and Interpretation of Computer Programs, The Art of Computer Programming…, The C Programming Language, Think Python. Il riepilogo mostra la stessa selezione.
- **Automatico:** `test_catalog.py::test_rf07_1_tag_richiesti_vietati` · **Esito:** superato

#### RF-07.2 · Nessun libro
- **Situazione di partenza:** dati di esempio.
- **Azioni:** + accanto a «Basi di dati» e a «Scuola primaria»; «Cerca».
- **Risultato atteso:** «0 libri» e «Nessun libro soddisfa la ricerca. Prova a togliere qualche tag richiesto o vietato.».
- **Automatico:** `test_catalog.py::test_rf07_2_nessun_libro` · **Esito:** superato

#### RF-07.3 · Uso dei pulsanti + e − (browser)
- **Situazione di partenza:** pagina iniziale.
- **Azioni:** aprire «Programmazione» e «Reti» con il triangolino; + accanto a «Programmazione web» sotto Programmazione; poi − accanto allo stesso tag; poi di nuovo − per toglierlo.
- **Risultato atteso:** il tag compare sotto Programmazione e sotto Reti («anche sotto …»); la scelta fatta in un punto si vede anche nell'altro; + e − dello stesso tag si escludono; la riga «Selezione» si aggiorna a ogni clic.
- **Automatico:** `test_browser.py::test_rf07_3_pulsanti_piu_meno` (in Edge, Chrome e Firefox) · **Esito:** superato

### RF-08 Ricerca per condizioni

#### RF-08.1 · Autore, intervallo di anni e lingua
- **Situazione di partenza:** dati di esempio.
- **Azioni:** «Ricerca per condizioni»; in «Gli autori comprendono» scrivere `kern` e scegliere «Kernighan, Brian W.»; anno di pubblicazione «compreso tra» 1980 e 2010; lingua inglese; «Cerca».
- **Risultato atteso:** 2 libri: The C Programming Language e The UNIX Programming Environment. Il riepilogo elenca le tre condizioni e ha «Modifica la ricerca».
- **Automatico:** `test_catalog.py::test_rf08_1_condizioni` · **Esito:** superato

#### RF-08.2 · Altre condizioni
- **Situazione di partenza:** dati di esempio.
- **Azioni:** ricerche separate: edizione «maggiore di» 2; anni accademici di utilizzo che comprendono 2020/21; formato digitale; editore Pearson con titolo che contiene `reti`; «È la traduzione di» «The C Programming Language».
- **Risultato atteso:** edizione > 2: 7 libri; 2020/21: Basi di dati, Il linguaggio C, Introduction to Algorithms; digitale: JavaScript: The Good Parts e Think Python; Pearson + `reti`: Reti di calcolatori; traduzione: Il linguaggio C.
- **Automatico:** `test_catalog.py::test_rf08_2_altre_condizioni` · **Esito:** superato

#### RF-08.3 · Modifica della ricerca
- **Situazione di partenza:** i risultati del test RF-08.1.
- **Azioni:** «Modifica la ricerca».
- **Risultato atteso:** il modulo della ricerca per condizioni con le condizioni di prima già scritte.
- **Automatico:** `test_catalog.py::test_rf08_3_modifica_ricerca` · **Esito:** superato

#### RF-08.4 · Condizione incompleta
- **Situazione di partenza:** dati di esempio.
- **Azioni:** anno di pubblicazione «compreso tra» con solo il primo valore 1980; «Cerca».
- **Risultato atteso:** il modulo resta aperto con un messaggio accanto all'anno che chiede entrambi i valori.
- **Automatico:** `test_catalog.py::test_rf08_4_condizione_incompleta` · **Esito:** superato

#### RF-08.5 · Codice e anno di scrittura
- **Situazione di partenza:** dati di esempio.
- **Azioni:** «Ricerca per condizioni»; ricerche separate: «Il codice contiene» `a01`; anno di scrittura «minore di» 2000; anno di scrittura «compreso tra» 1980 e 2020; anno di scrittura «maggiore di» 1942; infine «Il codice contiene» `a01` insieme all'anno di scrittura «compreso tra» 1980 e 2020. Poi «Modifica la ricerca».
- **Risultato atteso:** il codice che contiene `a01`: i 5 libri con i codici da A010 a A014; anno di scrittura minore di 2000: «Il linguaggio C»; compreso tra 1980 e 2020: «Il linguaggio C» e «Reti di calcolatori»; maggiore di 1942: gli stessi 2 libri, perché i libri senza anno di scrittura non soddisfano nessuna condizione sull'anno di scrittura; codice e anno insieme: «Reti di calcolatori». Il riepilogo mostra «Il codice contiene «a01»» e «L'anno di scrittura è compreso tra 1980 e 2020»; «Modifica la ricerca» riapre il modulo con le due condizioni già scritte. Un intervallo con un solo valore dà lo stesso errore di RF-08.4 accanto all'anno di scrittura.
- **Automatico:** `test_catalog.py::test_rf08_5_codice_e_anno_di_scrittura` · **Esito:** superato

### RF-09 Tornare alla pagina iniziale

#### RF-09.1 · Ritorno dopo una ricerca
- **Situazione di partenza:** la pagina dei libri selezionati.
- **Azioni:** «← Pagina iniziale» (oppure il nome CLID in alto a sinistra).
- **Risultato atteso:** la pagina iniziale.
- **Automatico:** `test_catalog.py::test_rf09_1_pagina_iniziale` · **Esito:** superato

### RF-10 Ordinare

#### RF-10.1 · Ordinamento per anno, autori ed editore
- **Situazione di partenza:** ricerca per testo `kernighan` (3 libri).
- **Azioni:** clic sull'intestazione «Anno»; di nuovo clic su «Anno»; clic su «Autori»; clic su «Editore».
- **Risultato atteso:** Anno crescente: 1984, 1988, 2004; Anno decrescente: 2004, 1988, 1984. Per autori si ordina per cognome del primo autore; per editore Pearson prima di Prentice Hall. All'inizio i libri sono in ordine di titolo.
- **Automatico:** `test_catalog.py::test_rf10_1_ordinamento` · **Esito:** superato

### RF-11 Esportare in Excel

#### RF-11.1 · Foglio Excel dei libri selezionati
- **Situazione di partenza:** ricerca per testo `kernighan` ordinata per anno crescente.
- **Azioni:** «Esporta in Excel» e aprire il file.
- **Risultato atteso:** prima riga con le colonne Codice, Titolo, Autori, Edizione, Anno di pubblicazione, Anno di scrittura, Formato, Lingua, ISBN, Editore, Locazione, Argomenti, Tipi di istruzione, Traduzione di, Anni accademici di utilizzo, Donatore, Note; poi i 3 libri nell'ordine 1984, 1988, 2004, con i codici A007, A002, A003. Per «Il linguaggio C»: Codice A003, Autori «Kernighan, Brian W.; Ritchie, Dennis M.», Anno di scrittura 1988, Traduzione di «978-0-13-110362-7», Anni accademici «2019/20-2022/23; 2024/25». Per gli altri due libri la casella «Anno di scrittura» è vuota. Tutti i libri selezionati, non solo quelli della pagina.
- **Automatico:** `test_export.py::test_rf11_1_excel` · **Esito:** superato

#### RF-11.2 · Data di nascita degli autori
- **Situazione di partenza:** ricerca per testo `knuth`.
- **Azioni:** «Esporta in Excel».
- **Risultato atteso:** nella colonna Autori «Knuth, Donald E. (10/01/1938)».
- **Automatico:** `test_export.py::test_rf11_2_data_nascita` · **Esito:** superato

### RF-12 Esportare in PDF

#### RF-12.1 · PDF dei libri selezionati
- **Situazione di partenza:** ricerca per testo `kernighan` ordinata per anno crescente.
- **Azioni:** «Esporta in PDF» e aprire il file.
- **Risultato atteso:** un PDF con i 3 libri nell'ordine 1984, 1988, 2004, ognuno con tutti i suoi dati che non sono vuoti (autori, codice, edizione, anno di pubblicazione, anno di scrittura, editore, ISBN, lingua, formato, locazione, donatore, traduzione di, argomenti, tipi di istruzione, anni accademici, note). Ogni libro ha il suo codice (per «Il linguaggio C» «Codice A003»). «Il linguaggio C» ha la riga «Anno di scrittura 1988»; gli altri due libri non hanno l'anno di scrittura e quindi non hanno quella riga. Come il PDF deve apparire: UI-6.
- **Automatico:** `test_export.py::test_rf12_1_pdf` e `test_export.py::test_rf12_1_donatore_e_note` (donatore, note e data di nascita degli autori, per i libri che li hanno) · **Esito:** superato

## Libri

### RF-13 Inserire un libro

#### RF-13.1 · Libro non corretto
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro»; titolo `Python Crash Course`, autore «Matthes, Eric», edizione 3, anno 2033, ISBN `978-1-7185-0270-4`, lingua inglese, formato stampa, editore No Starch Press, locazione Sala lettura, scaffale A2; tag «Liceo scientifico» e «Laurea triennale» (nessun argomento); un periodo dal 2025/26 al 2024/25; «Inserisci».
- **Risultato atteso:** in alto «Il libro non è corretto: correggi i dati segnalati.»; accanto ai dati: l'anno non può essere successivo all'anno in corso; l'ISBN non è valido perché la cifra di controllo non è corretta; serve almeno un tag tra gli argomenti; nel periodo il primo anno accademico non può essere successivo all'ultimo. I dati scritti restano nel modulo; nessuna richiesta registrata.
- **Automatico:** `test_books.py::test_rf13_1_libro_non_corretto` · **Esito:** superato

#### RF-13.2 · Possibile duplicato, conferma e richiesta registrata
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** come RF-13.1 ma con anno 2023, ISBN `978-1-7185-0270-3`, tag Python, Liceo scientifico e Laurea triennale, periodo dal 2024/25 al 2025/26; «Inserisci»; «Prosegui»; «Chiedi l'inserimento».
- **Risultato atteso:** prima, in una finestra in primo piano sopra il modulo (UI-5), il messaggio «Possibile duplicato: nel catalogo c'è già «Python Crash Course» di Eric Matthes (No Starch Press, edizione 3, 2023, inglese, a stampa, senza ISBN). Vuoi proseguire con l'inserimento?» con «Torna al modulo» e «Prosegui»; poi, nella stessa finestra, la richiesta di conferma «Vuoi chiedere di inserire il libro «Python Crash Course» (2023)?…» con «Annulla» e «Chiedi l'inserimento»; infine si resta nella pagina «Inserimento di un libro», con il modulo vuoto per inserire un altro libro e in alto «Richiesta registrata: il libro «Python Crash Course» sarà inserito quando l'amministratore approverà la richiesta.» (non si va a «Le mie richieste», UI-11); in «Le mie richieste» la nuova richiesta è l'ultima tra quelle in attesa. Il libro non è ancora nel catalogo.
- **Automatico:** `test_books.py::test_rf13_2_duplicato_conferma_richiesta` e, nel browser, `test_browser.py::test_rf13_2_inserimento_dal_browser` (in Edge, Chrome e Firefox) · **Esito:** superato

#### RF-13.3 · Annulla e Torna al modulo
- **Situazione di partenza:** la segnalazione del possibile duplicato di RF-13.2.
- **Azioni:** «Torna al modulo»; «Inserisci»; «Prosegui»; nella richiesta di conferma «Annulla».
- **Risultato atteso:** ogni volta si torna al modulo con tutti i dati scritti; nessuna richiesta registrata.
- **Automatico:** `test_books.py::test_rf13_3_annulla` · **Esito:** superato

#### RF-13.4 · ISBN già presente, anno troppo vecchio, edizione zero
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** un libro con ISBN `978-0-262-03384-8`, edizione 0, anno 1941; «Inserisci».
- **Risultato atteso:** errori: un altro libro («Introduction to Algorithms») ha già questo ISBN; l'edizione deve essere almeno 1; l'anno non può essere precedente al 1942.
- **Automatico:** `test_books.py::test_rf13_4_isbn_anno_edizione` · **Esito:** superato

#### RF-13.5 · Periodi di utilizzo non corretti
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** un libro del 2023 con i periodi dal 2020/21 al 2021/22 e dal 2023/24 al 2025/26 e dal 2024/25 al 2024/25; «Inserisci».
- **Risultato atteso:** errori: il primo anno accademico di ogni periodo deve finire nell'anno di pubblicazione o dopo (2020/21 finisce nel 2021); i periodi non possono sovrapporsi. Il modulo propone solo anni accademici fino a quello in corso.
- **Automatico:** `test_books.py::test_rf13_5_periodi` · **Esito:** superato

#### RF-13.6 · Libro corretto senza duplicati
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** titolo `Algoritmi e programmazione`, autore «Bianchi, Anna», edizione 1, anno 2020, lingua italiano, formato digitale, editore Apogeo, locazione Archivio digitale, donatore Mario Rossi, tag «Algoritmi e strutture dati» e «Istituto tecnico»; «Inserisci»; «Chiedi l'inserimento».
- **Risultato atteso:** nessuna segnalazione di duplicato; la richiesta di conferma; poi il modulo vuoto con il messaggio «Richiesta registrata: …».
- **Automatico:** `test_books.py::test_rf13_6_libro_corretto` · **Esito:** superato

#### RF-13.7 · Scelte nel modulo (browser)
- **Situazione di partenza:** il modulo «Inserimento di un libro».
- **Azioni:** scrivere `ker` negli autori e scegliere «Kernighan, Brian W.», poi «Ritchie, Dennis M.»; scambiarli con ↑ ↓ e toglierne uno con ×; scegliere «Python» sull'albero degli argomenti; «+ Aggiungi un periodo» e poi ×; scrivere `the c` in «Traduzione di» e scegliere il libro.
- **Risultato atteso:** gli autori compaiono numerati nell'ordine scelto; «Tag scelti» si aggiorna a ogni casella; i periodi si aggiungono e si tolgono; il libro scelto compare nel campo.
- **Automatico:** `test_browser.py::test_rf13_7_scelte_nel_modulo` (in Edge, Chrome e Firefox) · **Esito:** superato

#### RF-13.8 · Anno di scrittura
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro» con i dati di RF-13.6 (anno di pubblicazione 2020). Nella casella «Anno di scrittura», accanto all'anno di pubblicazione, scrivere uno alla volta `1941`, `2021` e `duemila`, ogni volta con «Inserisci». Poi scrivere `2019`, «Inserisci» e «Chiedi l'inserimento». Infine accesso come admin: «Approva» sulla richiesta e conferma.
- **Risultato atteso:** la casella «Anno di scrittura» non ha l'asterisco: è facoltativa (in RF-13.6 è vuota e il libro è corretto). Con `1941` l'errore «L'anno di scrittura non può essere precedente al 1942.»; con `2021` «L'anno di scrittura non può essere successivo all'anno di pubblicazione (2020).»; con `duemila` «Scrivi l'anno di scrittura con un numero intero, oppure lascia vuota la casella.». In questi casi il modulo resta aperto con i dati scritti e nessuna richiesta è registrata. Con `2019` la richiesta è registrata e in «Le mie richieste» mostra «Anno di scrittura 2019»; un anno di scrittura uguale all'anno di pubblicazione va bene. Dopo l'approvazione il dettaglio di «Algoritmi e programmazione» mostra «Anno di scrittura 2019».
- **Automatico:** `test_books.py::test_rf13_8_anno_di_scrittura` · **Esito:** superato

#### RF-13.9 · Possibile duplicato con al massimo due dati diversi
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro»; titolo `the c programming language` (tutto minuscolo), autori «Ritchie, Dennis M.» e poi «Kernighan, Brian W.» (in ordine inverso rispetto al libro del catalogo), edizione 1, anno 1978, ISBN `978-0-13-110163-0`, lingua inglese, formato stampa, editore Prentice Hall, locazione Sala lettura, scaffale A2, tag «C»; «Inserisci». Poi «Torna al modulo», cambiare la lingua in italiano e «Inserisci».
- **Risultato atteso:** la prima volta, in una finestra in primo piano, «Possibile duplicato: nel catalogo c'è già «The C Programming Language» di Brian W. Kernighan, Dennis M. Ritchie (Prentice Hall, edizione 2, 1988, inglese, a stampa, con ISBN 978-0-13-110362-7), diverso solo per l'edizione e l'anno di pubblicazione. Vuoi proseguire con l'inserimento?» con «Torna al modulo» e «Prosegui»: i due libri hanno lo stesso titolo (maiuscole e minuscole non contano), gli stessi autori (l'ordine non conta) e solo due dati diversi, anche se tutti e due hanno l'ISBN. La seconda volta i dati diversi sono tre (edizione, anno di pubblicazione e lingua): nessuna segnalazione, subito la richiesta di conferma. Un titolo che è diverso anche per la punteggiatura (per esempio `The C Programming Language!`) non dà la segnalazione, perché edizione e anno sono diversi.
- **Automatico:** `test_books.py::test_rf13_9_duplicato_con_due_dati_diversi` · **Esito:** superato

#### RF-13.10 · Libro a stampa nell'«Archivio digitale»
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro» con i dati di RF-13.6 (locazione Archivio digitale) ma con formato stampa; «Inserisci». Poi scegliere il formato digitale e «Inserisci».
- **Risultato atteso:** la prima volta in alto «Il libro non è corretto: correggi i dati segnalati.» e accanto alla locazione «Un libro a stampa non può avere come locazione «Archivio digitale».»; i dati scritti restano nel modulo e nessuna richiesta è registrata. Con il formato digitale il libro è corretto: la richiesta di conferma.
- **Automatico:** `test_books.py::test_rf13_10_libro_a_stampa_in_archivio_digitale` · **Esito:** superato

#### RF-13.11 · Libro digitale fuori dall'«Archivio digitale»
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro» con i dati di RF-13.6 (formato digitale) ma con locazione «Sala lettura, scaffale A2»; «Inserisci». Poi con «+ Nuova locazione»: nome `Server del dipartimento`, «Aggiungi la locazione»; «Inserisci». Poi locazione «non presente al momento»; «Inserisci». Infine locazione «Archivio digitale»; «Inserisci».
- **Risultato atteso:** le prime due volte in alto «Il libro non è corretto: correggi i dati segnalati.» e accanto alla locazione «Un libro digitale può avere come locazione solo «Archivio digitale» o «non presente al momento».»; i dati scritti restano nel modulo e nessuna richiesta è registrata. Con «non presente al momento» e con «Archivio digitale» il libro è corretto: la richiesta di conferma.
- **Automatico:** `test_books.py::test_rf13_11_libro_digitale_fuori_dall_archivio` · **Esito:** superato

#### RF-13.12 · Codice proposto
- **Situazione di partenza:** accesso come giulia.bianchi; dati di esempio (codici da A001 a A014).
- **Azioni:** «Inserisci libro» e guardare la prima casella del modulo. Inserire il libro di RF-13.6 lasciando il codice proposto: «Inserisci» e «Chiedi l'inserimento»; guardare di nuovo la casella nel modulo vuoto. Poi chiedere di eliminare «JavaScript: The Good Parts» (codice A005); accesso come admin e approvare l'eliminazione; accesso come giulia.bianchi e «Inserisci libro».
- **Risultato atteso:** la prima casella del modulo è «Codice», obbligatoria (con l'asterisco), e contiene già A015, il primo codice che nessun libro ha; si può cambiare. La richiesta registrata ha il codice A015 (in «Le mie richieste» «Codice A015»). Nel modulo vuoto il codice proposto è A016, perché A015 è già nella richiesta in attesa. Dopo l'eliminazione di «JavaScript: The Good Parts» il codice proposto è A005, che non ha più nessun libro. L'ordine dei codici è A001, A002, …, A999, B001, …, Z999: quando i codici da A001 a A999 sono tutti usati, la proposta è B001.
- **Automatico:** `test_books.py::test_rf13_12_codice_proposto` e `test_books.py::test_rf13_12_ordine_dei_codici` · **Esito:** superato

#### RF-13.13 · Codice non corretto o già usato
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro» con i dati di RF-13.6, scrivendo come codice, uno alla volta: niente (casella vuota), `A15`, `AB12`, `Ä015`, `A001`; ogni volta «Inserisci». Poi `b001`, «Inserisci» e «Chiedi l'inserimento».
- **Risultato atteso:** in alto «Il libro non è corretto: correggi i dati segnalati.» e accanto al codice: con la casella vuota «Scrivi il codice.»; con `A15`, `AB12` e `Ä015` «Il codice deve essere una lettera maiuscola da A a Z seguita da tre cifre (per esempio A001).»; con `A001` «Un altro libro ha già questo codice: «The Art of Computer Programming. Volume 1: Fundamental Algorithms».». Ogni volta i dati scritti restano nel modulo e nessuna richiesta è registrata. Con `b001` la richiesta è registrata con il codice B001: la lettera scritta minuscola diventa maiuscola.
- **Automatico:** `test_books.py::test_rf13_13_codice_non_corretto` · **Esito:** superato

#### RF-13.14 · Stesso codice in due richieste
- **Situazione di partenza:** giulia.bianchi ha chiesto di inserire «Algoritmi e programmazione» (RF-13.6) con il codice proposto A015; luca.neri ha chiesto di inserire «Esercizi di programmazione» scrivendo anche lui il codice A015 al posto di quello proposto (A016).
- **Azioni:** accesso come admin; approvare la richiesta di giulia.bianchi; poi approvare quella di luca.neri.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: Un altro libro ha già questo codice: «Algoritmi e programmazione». Puoi rifiutarla con un messaggio per il contributore.» e resta in attesa.
- **Automatico:** `test_books.py::test_rf13_14_stesso_codice_in_due_richieste` · **Esito:** superato

### RF-14 Modificare un libro

#### RF-14.1 · Modifica registrata come richiesta
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «Modern Operating Systems» → «Modifica»; locazione «Sala lettura, scaffale A3», note `Copia con dedica`; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** la richiesta di conferma «Vuoi chiedere di modificare il libro «Modern Operating Systems» (2014)?…»; poi si torna al dettaglio del libro, da cui si era aperta la modifica, con «Richiesta registrata: il libro «Modern Operating Systems» sarà modificato quando l'amministratore approverà la richiesta.»; in «Le mie richieste» la richiesta mostra la tabella Dato / Prima / Dopo con solo Locazione e Note. Il libro nel catalogo non cambia finché la richiesta non è approvata.
- **Automatico:** `test_books.py::test_rf14_1_modifica` · **Esito:** superato

#### RF-14.2 · Traduzione circolare
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** modificare «The C Programming Language» con «Traduzione di» = «Il linguaggio C»; «Salva le modifiche».
- **Risultato atteso:** errore: il libro scelto è già, direttamente o attraverso altre traduzioni, una traduzione di questo libro. Nessuna richiesta.
- **Automatico:** `test_books.py::test_rf14_2_traduzione_circolare` · **Esito:** superato

#### RF-14.3 · Il libro modificato diventa un possibile duplicato
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** modificare «JavaScript: The Good Parts» con titolo `Python Crash Course`, autore solo «Matthes, Eric», edizione 3, anno 2023, ISBN vuoto; «Salva le modifiche».
- **Risultato atteso:** la segnalazione del possibile duplicato con «Prosegui»; con «Prosegui» la richiesta di conferma.
- **Automatico:** `test_books.py::test_rf14_3_duplicato` · **Esito:** superato

#### RF-14.4 · Nessun dato cambiato
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Modifica» su un libro e subito «Salva le modifiche».
- **Risultato atteso:** il messaggio «Non hai cambiato nessun dato del libro.»; nessuna richiesta.
- **Automatico:** `test_books.py::test_rf14_4_nessun_cambiamento` · **Esito:** superato

#### RF-14.5 · Anno di scrittura nella modifica
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «Modern Operating Systems» → «Modifica»; Anno di scrittura `2013`; «Salva le modifiche»; «Chiedi la modifica». Poi dettaglio di «Il linguaggio C» → «Modifica»: il modulo mostra l'anno di scrittura 1988; anno di pubblicazione `1985`; «Salva le modifiche». Poi, nello stesso modulo, rimettere l'anno di pubblicazione `2004` e svuotare la casella Anno di scrittura; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** la prima richiesta mostra solo la riga Anno di scrittura: prima «—», dopo «2013». Con l'anno di pubblicazione 1985 l'errore «L'anno di scrittura non può essere successivo all'anno di pubblicazione (1985).» e nessuna richiesta. La terza richiesta mostra solo la riga Anno di scrittura: prima «1988», dopo «—».
- **Automatico:** `test_books.py::test_rf14_5_anno_di_scrittura` · **Esito:** superato

#### RF-14.6 · Anno di scrittura non più corretto all'approvazione
- **Situazione di partenza:** giulia.bianchi ha chiesto di cambiare l'anno di scrittura di «Modern Operating Systems» (anno di pubblicazione 2014) in `2013`; luca.neri ha chiesto di cambiare l'anno di pubblicazione dello stesso libro in `2012`; accesso come admin.
- **Azioni:** approvare la richiesta di luca.neri; poi quella di giulia.bianchi.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: L'anno di scrittura non può essere successivo all'anno di pubblicazione (2012).…» e resta in attesa; il libro non ha l'anno di scrittura.
- **Automatico:** `test_books.py::test_rf14_6_anno_di_scrittura_non_piu_corretto` · **Esito:** superato

#### RF-14.7 · Libro dell'«Archivio digitale» che diventa a stampa
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «Think Python» (digitale, nell'Archivio digitale) → «Modifica»; formato stampa; «Salva le modifiche». Poi, nello stesso modulo, locazione «Sala lettura, scaffale A2»; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** la prima volta l'errore accanto alla locazione «Un libro a stampa non può avere come locazione «Archivio digitale».» e nessuna richiesta. La seconda volta la richiesta è registrata e mostra solo le righe Formato (prima «digitale», dopo «stampa») e Locazione (prima «Archivio digitale», dopo «Sala lettura, scaffale A2»).
- **Automatico:** `test_books.py::test_rf14_7_libro_a_stampa_in_archivio_digitale` · **Esito:** superato

#### RF-14.8 · Libro a stampa nell'«Archivio digitale» all'approvazione
- **Situazione di partenza:** «JavaScript: The Good Parts» (digitale) è stato spostato in «non presente al momento» con una richiesta approvata; poi luca.neri ha chiesto di cambiarne il formato in stampa e giulia.bianchi di riportarlo nell'«Archivio digitale» (ognuna delle due richieste, da sola, va bene); accesso come admin.
- **Azioni:** approvare la richiesta di luca.neri; poi quella di giulia.bianchi.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: Un libro a stampa non può avere come locazione «Archivio digitale».…» e resta in attesa; il libro resta in «non presente al momento».
- **Automatico:** `test_books.py::test_rf14_8_archivio_digitale_all_approvazione` · **Esito:** superato

#### RF-14.9 · Libro a stampa che diventa digitale
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «The UNIX Programming Environment» (a stampa, Sala lettura, scaffale A2) → «Modifica»; formato digitale; «Salva le modifiche». Poi, nello stesso modulo, locazione «Archivio digitale»; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** la prima volta l'errore accanto alla locazione «Un libro digitale può avere come locazione solo «Archivio digitale» o «non presente al momento».» e nessuna richiesta. La seconda volta la richiesta è registrata e mostra solo le righe Formato (prima «stampa», dopo «digitale») e Locazione (prima «Sala lettura, scaffale A2», dopo «Archivio digitale»).
- **Automatico:** `test_books.py::test_rf14_9_libro_digitale_fuori_dall_archivio` · **Esito:** superato

#### RF-14.10 · Libro digitale fuori dall'«Archivio digitale» all'approvazione
- **Situazione di partenza:** «Computer Organization and Design» è a stampa e «non presente al momento»; luca.neri ha chiesto di cambiarne il formato in digitale e giulia.bianchi di spostarlo in «Sala lettura, scaffale B2» (ognuna delle due richieste, da sola, va bene); accesso come admin.
- **Azioni:** approvare la richiesta di luca.neri; poi quella di giulia.bianchi.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: Un libro digitale può avere come locazione solo «Archivio digitale» o «non presente al momento».…» e resta in attesa; il libro è digitale e resta in «non presente al momento».
- **Automatico:** `test_books.py::test_rf14_10_libro_digitale_all_approvazione` · **Esito:** superato

#### RF-14.11 · Modifica del codice
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «Modern Operating Systems» → «Modifica»; codice `A001`, «Salva le modifiche»; poi codice `B001`, «Salva le modifiche» e «Chiedi la modifica». Accesso come admin: approvare la richiesta. Infine accesso come giulia.bianchi e «Inserisci libro».
- **Risultato atteso:** nel modulo della modifica il codice è quello del libro, A011 (non un codice proposto). Con `A001` l'errore «Un altro libro ha già questo codice: «The Art of Computer Programming. Volume 1: Fundamental Algorithms».» e nessuna richiesta. Con `B001` la richiesta, che in «Le mie richieste» mostra la tabella Dato / Prima / Dopo con solo Codice, A011 → B001. Dopo l'approvazione il dettaglio del libro mostra «Codice B001»; il codice A011 è di nuovo libero e «Inserisci libro» propone A011.
- **Automatico:** `test_books.py::test_rf14_11_modifica_del_codice` · **Esito:** superato

### RF-15 Aggiungere dati nuovi a un libro

#### RF-15.1 · Libro con un autore nuovo, dalla richiesta all'approvazione
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro»; titolo `Clean Code`, edizione 1, anno 2008, ISBN `978-0-13-235088-4`, lingua inglese, formato stampa, editore Prentice Hall, locazione Sala lettura, scaffale A2, tag «Programmazione» e «Laurea triennale». Negli autori «+ Nuovo autore»: cognome `Martin`, nome `Robert C.`, data di nascita 05/12/1952; «Aggiungi l'autore». Poi «Inserisci» e «Chiedi l'inserimento». Infine accesso come admin: «Approva» sulla richiesta e conferma.
- **Risultato atteso:** sotto gli autori c'è solo «+ Nuovo autore», senza testi di spiegazione; si apre una finestra «Nuovo autore» sopra il modulo; dopo «Aggiungi l'autore» la finestra si chiude e negli autori compare «Martin, Robert C. (05/12/1952) · nuovo», mentre tutti gli altri dati scritti restano nel modulo. La richiesta è registrata e in «Le mie richieste» mostra negli autori «Robert C. Martin (autore nuovo)»; finché la richiesta è in attesa l'autore non c'è in «Gestione Dati» → «Autori». Dopo l'approvazione il libro «Clean Code» è nel catalogo con l'autore Robert C. Martin, che ora c'è anche tra gli autori.
- **Automatico:** `test_books.py::test_rf15_1_autore_nuovo` e, nel browser, `test_browser.py::test_rf15_1_finestra_nuovo_autore` (in Edge, Chrome e Firefox) · **Esito:** superato

#### RF-15.2 · Autore nuovo non corretto
- **Situazione di partenza:** il modulo «Inserimento di un libro» con alcuni dati già scritti.
- **Azioni:** «+ Nuovo autore» e «Aggiungi l'autore» con il cognome vuoto; poi cognome `Rossi`, nome `Mario`, senza data di nascita; poi cognome `Futuro` con data di nascita 01/01/2030.
- **Risultato atteso:** la finestra resta aperta con l'errore accanto al dato: «Scrivi il cognome.»; «Esiste già un autore con lo stesso nome e cognome: due autori omonimi devono avere entrambi la data di nascita, e date diverse.»; «La data di nascita non può essere nel futuro.». L'autore non viene aggiunto e i dati del libro restano.
- **Automatico:** `test_books.py::test_rf15_2_autore_nuovo_non_corretto` e, nel browser, `test_browser.py::test_rf15_1_finestra_nuovo_autore` · **Esito:** superato

#### RF-15.3 · Autore simile
- **Situazione di partenza:** il modulo «Inserimento di un libro».
- **Azioni:** «+ Nuovo autore»: cognome `knuth`, nome `donald e`; «Aggiungi l'autore»; poi «Prosegui».
- **Risultato atteso:** nella finestra «Esiste già un autore simile: «Knuth, Donald E. (10/01/1938)». Vuoi proseguire?» con «Prosegui»; con «Prosegui» l'autore è aggiunto al libro come autore nuovo.
- **Automatico:** `test_books.py::test_rf15_3_autore_simile` e, nel browser, `test_browser.py::test_rf15_1_finestra_nuovo_autore` · **Esito:** superato

#### RF-15.4 · Autore nuovo nella modifica di un libro
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «Think Python» → «Modifica»; «+ Nuovo autore»: cognome `Elkner`, nome `Jeffrey`; «Aggiungi l'autore»; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** la richiesta di modifica mostra solo la riga Autori: prima «Allen B. Downey», dopo «Allen B. Downey, Jeffrey Elkner (autore nuovo)». Dopo l'approvazione «Think Python» ha i due autori e Jeffrey Elkner è tra gli autori.
- **Automatico:** `test_books.py::test_rf15_4_autore_nuovo_nella_modifica` · **Esito:** superato

#### RF-15.5 · Autore nuovo non più corretto all'approvazione
- **Situazione di partenza:** giulia.bianchi ha chiesto di inserire l'autore «Hopper, Grace» da «Gestione Dati»; luca.neri ha chiesto di inserire un libro con l'autore nuovo «Hopper, Grace», tutti e due senza data di nascita; accesso come admin.
- **Azioni:** approvare la richiesta di giulia.bianchi; poi quella di luca.neri.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: …Esiste già un autore con lo stesso nome e cognome…» e resta in attesa; il libro non è inserito.
- **Automatico:** `test_books.py::test_rf15_5_autore_non_piu_corretto` · **Esito:** superato

#### RF-15.6 · Editore, locazione e donatore nuovi, dalla richiesta all'approvazione
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Inserisci libro»; titolo `Programmare in Python`, autore «Bianchi, Anna», edizione 1, anno 2024, lingua italiano, formato stampa, tag «Python». Sotto l'editore «+ Nuovo editore»: nome `Hoepli`, «Aggiungi l'editore»; sotto la locazione «+ Nuova locazione»: nome `Sala lettura, scaffale C1`, «Aggiungi la locazione»; sotto il donatore «+ Nuovo donatore»: nome `Associazione Amici della Biblioteca`, «Aggiungi il donatore». Poi «Inserisci» e «Chiedi l'inserimento». Infine accesso come admin: «Approva» sulla richiesta e conferma.
- **Risultato atteso:** sotto editore, locazione e donatore c'è solo il bottone, senza testi di spiegazione; ogni bottone apre sopra il modulo una finestra («Nuovo editore», «Nuova locazione», «Nuovo donatore») con il solo nome; dopo «Aggiungi…» la finestra si chiude e il dato nuovo è scelto nel suo campo: «Hoepli · nuovo», «Sala lettura, scaffale C1 · nuova», «Associazione Amici della Biblioteca · nuovo»; tutti gli altri dati scritti restano nel modulo. La richiesta è registrata e in «Le mie richieste» mostra «Hoepli (editore nuovo)», «Sala lettura, scaffale C1 (locazione nuova)» e «Associazione Amici della Biblioteca (donatore nuovo)»; finché la richiesta è in attesa i tre dati non ci sono in «Gestione Dati». Dopo l'approvazione il libro «Programmare in Python» è nel catalogo con questi editore, locazione e donatore, che ora ci sono anche in «Gestione Dati».
- **Automatico:** `test_books.py::test_rf15_6_editore_locazione_donatore_nuovi` e, nel browser, `test_browser.py::test_rf15_6_finestre_editore_locazione_donatore` (in Edge, Chrome e Firefox) · **Esito:** superato

#### RF-15.7 · Editore, locazione o donatore nuovi non corretti
- **Situazione di partenza:** il modulo «Inserimento di un libro» con alcuni dati già scritti.
- **Azioni:** «+ Nuovo editore» e «Aggiungi l'editore» con il nome vuoto; poi con il nome `Pearson`. «+ Nuova locazione» con il nome `Archivio digitale`. «+ Nuovo donatore» con il nome `Mario Rossi`.
- **Risultato atteso:** la finestra resta aperta con l'errore accanto al nome: «Scrivi il nome.»; «Esiste già un editore con questo nome.»; «Esiste già una locazione con questo nome.»; «Esiste già un donatore con questo nome.». Il dato non viene aggiunto e i dati del libro restano. Anche quando si invia il libro i dati nuovi sono controllati di nuovo.
- **Automatico:** `test_books.py::test_rf15_7_dati_nuovi_non_corretti` e, nel browser, `test_browser.py::test_rf15_6_finestre_editore_locazione_donatore` · **Esito:** superato

#### RF-15.8 · Editore, locazione o donatore con un nome simile
- **Situazione di partenza:** il modulo «Inserimento di un libro».
- **Azioni:** «+ Nuovo editore»: nome `oreilly media`; «Aggiungi l'editore»; poi «Prosegui». Allo stesso modo «+ Nuova locazione» con `archivio digitale` e «+ Nuovo donatore» con `biblioteca del dibris`.
- **Risultato atteso:** nella finestra «Esiste già un editore con un nome simile: «O'Reilly Media». Vuoi proseguire?» e il bottone diventa «Prosegui»; con «Prosegui» l'editore nuovo è scelto per il libro. Lo stesso per la locazione («Esiste già una locazione con un nome simile: «Archivio digitale».») e per il donatore («Esiste già un donatore con un nome simile: «Biblioteca del DIBRIS».»). Se dopo la segnalazione si cambia il nome, la segnalazione sparisce e il nome è controllato di nuovo.
- **Automatico:** `test_books.py::test_rf15_8_nomi_simili` e, nel browser, `test_browser.py::test_rf15_6_finestre_editore_locazione_donatore` · **Esito:** superato

#### RF-15.9 · Dati nuovi nella modifica di un libro
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «Modern Operating Systems» → «Modifica»; «+ Nuovo editore»: `Pearson Italia`; «+ Nuova locazione»: `Sala lettura, scaffale C1`; «Salva le modifiche»; «Chiedi la modifica». Poi accesso come admin: «Approva».
- **Risultato atteso:** la richiesta di modifica mostra solo le righe Editore (prima «Pearson», dopo «Pearson Italia (editore nuovo)») e Locazione (prima «Sala lettura, scaffale B3», dopo «Sala lettura, scaffale C1 (locazione nuova)»). Dopo l'approvazione «Modern Operating Systems» ha il nuovo editore e la nuova locazione; «Pearson» resta tra gli editori.
- **Automatico:** `test_books.py::test_rf15_9_dati_nuovi_nella_modifica` · **Esito:** superato

#### RF-15.10 · Dato nuovo non più corretto all'approvazione
- **Situazione di partenza:** sara.gialli ha chiesto di inserire l'editore «Zanichelli» (richiesta dei dati di esempio); giulia.bianchi ha chiesto di inserire un libro con l'editore nuovo `Zanichelli`; accesso come admin.
- **Azioni:** approvare la richiesta di sara.gialli; poi quella di giulia.bianchi.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: L'editore nuovo «Zanichelli» non è corretto: Esiste già un editore con questo nome.» e resta in attesa; il libro non è inserito e c'è un solo editore «Zanichelli».
- **Automatico:** `test_books.py::test_rf15_10_dato_nuovo_non_piu_corretto` · **Esito:** superato

### RF-16 Eliminare un libro

#### RF-16.1 · Eliminazione registrata come richiesta
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Tutti i libri», ordinati per anno; dettaglio di «The UNIX Programming Environment» → «Elimina»; «Chiedi l'eliminazione». Poi, dallo stesso elenco, dettaglio di «Think Python» → «Elimina»; «Chiedi l'eliminazione». Infine «Le mie richieste».
- **Risultato atteso:** ogni volta la richiesta di conferma; dopo la conferma si torna all'elenco dei libri da cui si era partiti (la stessa ricerca, lo stesso ordine), non a «Le mie richieste», con in alto «Richiesta registrata: il libro «The UNIX Programming Environment» sarà eliminato quando l'amministratore approverà la richiesta.» (e poi lo stesso per «Think Python»). I libri restano nell'elenco finché l'amministratore non approva. In «Le mie richieste» ci sono le due richieste di eliminazione.
- **Automatico:** `test_books.py::test_rf16_1_eliminazione` · **Esito:** superato

#### RF-16.4 · Eliminazione del libro in evidenza
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nella pagina iniziale «Vedi il dettaglio» del libro in evidenza → «Elimina»; «Chiedi l'eliminazione».
- **Risultato atteso:** si torna alla pagina iniziale, dove porta anche il bottone «← Pagina iniziale» del dettaglio, con il messaggio «Richiesta registrata: …».
- **Automatico:** `test_books.py::test_rf16_4_eliminazione_dalla_pagina_iniziale` · **Esito:** superato

#### RF-16.2 · Libro che ha una traduzione
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** dettaglio di «The C Programming Language» → «Elimina».
- **Risultato atteso:** «Il libro «The C Programming Language» non può essere eliminato: «Il linguaggio C» è una sua traduzione.»; nessuna richiesta.
- **Automatico:** `test_books.py::test_rf16_2_libro_con_traduzione` · **Esito:** superato

#### RF-16.3 · Solo i contributori
- **Situazione di partenza:** nessun accesso, poi accesso come admin.
- **Azioni:** aprire il dettaglio di un libro.
- **Risultato atteso:** il visitatore e l'amministratore non vedono «Modifica» ed «Elimina»; aprendo direttamente l'indirizzo della modifica il visitatore deve fare il login e l'amministratore riceve «Non hai il permesso di vedere questa pagina.».
- **Automatico:** `test_books.py::test_rf16_3_solo_contributori` · **Esito:** superato

## Autori, editori, donatori e locazioni

Si raggiungono da «Gestione Dati» (contributore), con le schede Autori,
Editori, Donatori, Locazioni e Tag. Dopo ogni richiesta (inserimento, modifica
o eliminazione) si resta nell'elenco della stessa scheda, con il messaggio
«Richiesta registrata: …» in alto; la richiesta si vede in «Le mie richieste»
(UI-11).

### RF-17 Inserire un autore

#### RF-17.1 · Autore corretto
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Gestione Dati» → «Autori» → «+ Aggiungi un autore»; cognome `Hopper`, nome `Grace`, data di nascita 09/12/1906; «Aggiungi»; «Chiedi l'inserimento».
- **Risultato atteso:** la richiesta di conferma; poi l'elenco degli autori con «Richiesta registrata: l'autore «Hopper, Grace» sarà inserito quando l'amministratore approverà la richiesta.».
- **Automatico:** `test_data.py::test_rf17_1_autore_corretto` · **Esito:** superato

#### RF-17.2 · Autore simile
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nuovo autore con cognome `knuth`, nome `donald e`; «Aggiungi»; «Prosegui».
- **Risultato atteso:** «Esiste già un autore simile: «Knuth, Donald E. (10/01/1938)». Vuoi proseguire?» (la data di nascita aiuta a distinguere gli omonimi); con «Prosegui» la richiesta di conferma.
- **Automatico:** `test_data.py::test_rf17_2_autore_simile` · **Esito:** superato

#### RF-17.3 · Omonimo senza data di nascita
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nuovo autore con cognome `Rossi`, nome `Mario`, senza data di nascita; poi con data 12/03/1960; poi con data 01/01/1990.
- **Risultato atteso:** nei primi due casi l'errore: due autori con lo stesso nome e cognome devono avere entrambi la data di nascita, e date diverse; nel terzo caso la segnalazione di autori simili e poi la conferma.
- **Automatico:** `test_data.py::test_rf17_3_omonimi` · **Esito:** superato

#### RF-17.4 · Cognome mancante
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nuovo autore con solo il nome `Grace`; «Aggiungi».
- **Risultato atteso:** l'errore «Scrivi il cognome.».
- **Automatico:** `test_data.py::test_rf17_4_cognome_mancante` · **Esito:** superato

### RF-18 Modificare un autore

#### RF-18.1 · Modifica corretta
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Autori» → «Modifica» accanto a «Downey, Allen B.»; data di nascita 01/01/1967; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** «Richiesta registrata: l'autore «Downey, Allen B.» sarà modificato quando l'amministratore approverà la richiesta.».
- **Automatico:** `test_data.py::test_rf18_1_modifica_autore` · **Esito:** superato

#### RF-18.2 · Modifica che crea un omonimo non corretto o un autore simile
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** modificare «Bianchi, Anna» in cognome `Rossi`, nome `Mario`, senza data; poi in cognome `pike`, nome `rob`, senza data.
- **Risultato atteso:** nel primo caso l'errore sugli omonimi; nel secondo «Esiste già un autore simile: «Pike, Rob».» con «Prosegui» (i nomi sono simili ma non uguali: le maiuscole sono diverse).
- **Automatico:** `test_data.py::test_rf18_2_modifica_non_corretta` · **Esito:** superato

### RF-19 Eliminare un autore

#### RF-19.1 · Autore senza libri
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Elimina» accanto a «Bianchi, Anna»; «Chiedi l'eliminazione».
- **Risultato atteso:** «Richiesta registrata: l'autore «Bianchi, Anna» sarà eliminato quando l'amministratore approverà la richiesta.».
- **Automatico:** `test_data.py::test_rf19_1_elimina_autore` · **Esito:** superato

#### RF-19.2 · Autore di un libro
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Elimina» accanto a «Knuth, Donald E.».
- **Risultato atteso:** «L'autore «Knuth, Donald E.» non può essere eliminato: è autore di 1 libro.»; nessuna richiesta.
- **Automatico:** `test_data.py::test_rf19_2_autore_con_libri` · **Esito:** superato

### RF-20 Inserire un editore

#### RF-20.1 · Editore corretto
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Editori» → «+ Aggiungi un editore»; nome `Hoepli`; «Aggiungi»; «Chiedi l'inserimento».
- **Risultato atteso:** «Richiesta registrata: l'editore «Hoepli» sarà inserito quando l'amministratore approverà la richiesta.».
- **Automatico:** `test_data.py::test_rf20_1_editore_corretto` · **Esito:** superato

#### RF-20.2 · Nome già presente o simile
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nuovo editore `Pearson`; poi nuovo editore `oreilly media`.
- **Risultato atteso:** per `Pearson` l'errore «Esiste già un editore con questo nome.»; per `oreilly media` «Esiste già un editore con un nome simile: «O'Reilly Media».» con «Prosegui».
- **Automatico:** `test_data.py::test_rf20_2_editore_esistente_simile` · **Esito:** superato

### RF-21 Modificare un editore

#### RF-21.1 · Modifica corretta e nome già presente
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Modifica» accanto a «Green Tea Press», nome `Green Tea Press Inc.`, «Salva le modifiche», «Chiedi la modifica»; poi «Modifica» accanto a «Jackson Libri», nome `Pearson`.
- **Risultato atteso:** la prima richiesta è registrata; la seconda è rifiutata con «Esiste già un editore con questo nome.».
- **Automatico:** `test_data.py::test_rf21_1_modifica_editore` · **Esito:** superato

### RF-22 Eliminare un editore

#### RF-22.1 · Editore senza libri e editore con libri
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Elimina» accanto a «Jackson Libri» e «Chiedi l'eliminazione»; poi «Elimina» accanto a «Pearson».
- **Risultato atteso:** la prima richiesta è registrata; per Pearson «L'editore «Pearson» non può essere eliminato: è editore di 3 libri.».
- **Automatico:** `test_data.py::test_rf22_1_elimina_editore` · **Esito:** superato

### RF-23 Inserire un donatore

#### RF-23.1 · Donatore corretto, già presente, simile
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Donatori» → «+ Aggiungi un donatore»: `Associazione Amici della Biblioteca` («Aggiungi», «Chiedi l'inserimento»); poi `Mario Rossi`; poi `biblioteca del dibris`.
- **Risultato atteso:** la prima richiesta registrata («il donatore «Associazione Amici della Biblioteca» sarà inserito…»); `Mario Rossi`: «Esiste già un donatore con questo nome.»; `biblioteca del dibris`: «Esiste già un donatore con un nome simile: «Biblioteca del DIBRIS».».
- **Automatico:** `test_data.py::test_rf23_1_donatore` · **Esito:** superato

### RF-24 Modificare un donatore

#### RF-24.1 · Modifica corretta
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Modifica» accanto a «Prof. Giovanni Verdi», nome `Prof. Giovanni Verdi (Università di Genova)`; «Salva le modifiche»; «Chiedi la modifica».
- **Risultato atteso:** «Richiesta registrata: il donatore «Prof. Giovanni Verdi» sarà modificato quando l'amministratore approverà la richiesta.».
- **Automatico:** `test_data.py::test_rf24_1_modifica_donatore` · **Esito:** superato

### RF-25 Eliminare un donatore

#### RF-25.1 · Donatore senza libri e donatore con libri
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Elimina» accanto a «Mario Rossi» e «Chiedi l'eliminazione»; poi «Elimina» accanto a «Biblioteca del DIBRIS».
- **Risultato atteso:** la prima richiesta è registrata; la seconda: «Il donatore «Biblioteca del DIBRIS» non può essere eliminato: ha donato 2 libri.».
- **Automatico:** `test_data.py::test_rf25_1_elimina_donatore` · **Esito:** superato

### RF-26 Inserire una locazione

#### RF-26.1 · Locazione corretta e già presente
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Locazioni» → «+ Aggiungi una locazione»: `Sala lettura, scaffale C1` («Aggiungi», «Chiedi l'inserimento»); poi `Archivio digitale`.
- **Risultato atteso:** «Richiesta registrata: la locazione «Sala lettura, scaffale C1» sarà inserita quando l'amministratore approverà la richiesta.»; per `Archivio digitale` «Esiste già una locazione con questo nome.».
- **Automatico:** `test_data.py::test_rf26_1_locazione` · **Esito:** superato

#### RF-26.2 · Locazione con un nome simile
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Locazioni» → «+ Aggiungi una locazione»: `archivio digitale`; «Aggiungi»; «Prosegui».
- **Risultato atteso:** in una finestra in primo piano «Esiste già una locazione con un nome simile: «Archivio digitale». Vuoi proseguire?» con «Torna al modulo» e «Prosegui»; con «Prosegui» la richiesta di conferma «Vuoi chiedere di inserire la locazione «archivio digitale»?…».
- **Automatico:** `test_data.py::test_rf26_2_locazione_simile` · **Esito:** superato

### RF-27 Modificare una locazione

#### RF-27.1 · Modifica corretta e locazioni speciali
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Modifica» accanto a «Deposito, armadio 1», nome `Deposito, armadio 3`, «Salva le modifiche», «Chiedi la modifica»; poi aprire la modifica di «non presente al momento» e quella di «Archivio digitale».
- **Risultato atteso:** la prima richiesta è registrata; per le due locazioni speciali non c'è «Modifica» e, aprendo l'indirizzo, «La locazione «non presente al momento» non si può modificare.» e «La locazione «Archivio digitale» non si può modificare.».
- **Automatico:** `test_data.py::test_rf27_1_modifica_locazione` · **Esito:** superato

#### RF-27.2 · Modifica con un nome simile
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Modifica» accanto a «Deposito, armadio 1», nome `sala riunioni armadio 2`; «Salva le modifiche»; «Prosegui». Poi di nuovo «Modifica» accanto a «Deposito, armadio 1», nome `deposito armadio 1`; «Salva le modifiche».
- **Risultato atteso:** «Esiste già una locazione con un nome simile: «Sala riunioni, armadio 2». Vuoi proseguire?» con «Prosegui»; con «Prosegui» la richiesta di conferma. Nel secondo caso nessuna segnalazione (il nome simile è quello della stessa locazione), subito la richiesta di conferma.
- **Automatico:** `test_data.py::test_rf27_2_modifica_locazione_simile` · **Esito:** superato

### RF-28 Eliminare una locazione

#### RF-28.1 · Locazione vuota, con libri, speciale
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Elimina» accanto a «Deposito, armadio 1» e «Chiedi l'eliminazione»; poi «Elimina» accanto a «Sala lettura, scaffale A2»; poi l'eliminazione di «non presente al momento» e quella di «Archivio digitale».
- **Risultato atteso:** la prima richiesta è registrata; «La locazione «Sala lettura, scaffale A2» non può essere eliminata: vi si trovano 3 libri.»; «La locazione «non presente al momento» non si può eliminare.»; «La locazione «Archivio digitale» non si può eliminare.». Nell'elenco delle locazioni le due locazioni speciali non hanno «Modifica» né «Elimina».
- **Automatico:** `test_data.py::test_rf28_1_elimina_locazione` · **Esito:** superato

## Tag

### RT-01 Aggiungere un tag

#### RT-01.1 · Tag corretto
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Gestione Dati» → «Tag» → «+ Aggiungi un tag»; nome `Go`, tipo argomento, super-tag «Linguaggi di programmazione»; «Aggiungi»; «Chiedi l'aggiunta».
- **Risultato atteso:** «Richiesta registrata: il tag «Go» sarà aggiunto quando l'amministratore approverà la richiesta.».
- **Automatico:** `test_tags.py::test_rt01_1_tag_corretto` · **Esito:** superato

#### RT-01.2 · Nome già presente e super-tag di altro tipo
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nuovo tag `Python` di tipo argomento; poi nuovo tag `Robotica` di tipo argomento con super-tag «Università».
- **Risultato atteso:** «Esiste già un tag con questo nome.»; per Robotica l'errore: ogni super-tag deve essere dello stesso tipo del tag.
- **Automatico:** `test_tags.py::test_rt01_2_tag_non_corretto` · **Esito:** superato

### RT-02 Rinominare un tag

#### RT-02.1 · Rinomina corretta e nome già presente
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Tag» → «Unix e Linux» → nome `Unix e GNU/Linux`, «Rinomina», «Rinomina» nella richiesta di conferma; poi «Java» → nome `Python`, «Rinomina».
- **Risultato atteso:** «Tag rinominato: «Unix e Linux» ora si chiama «Unix e GNU/Linux».» e il nuovo nome compare sui libri; per Java «Esiste già un tag con questo nome.».
- **Automatico:** `test_tags.py::test_rt02_1_rinomina` · **Esito:** superato

### RT-03 Cambiare i super-tag di un tag

#### RT-03.1 · Aggiungere e togliere un super-tag
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Tag» → «Sicurezza informatica» → nei super-tag scegliere anche «Sistemi operativi»; «Salva i super-tag»; conferma. Poi togliere «Reti» e confermare.
- **Risultato atteso:** «Super-tag cambiati: «Sicurezza informatica» ora è sotto Reti, Sistemi operativi.»; negli alberi il tag compare sotto entrambi; dopo la seconda modifica solo sotto Sistemi operativi.
- **Automatico:** `test_tags.py::test_rt03_1_cambia_super_tag` · **Esito:** superato

#### RT-03.2 · Ciclo e tipo diverso
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Programmazione» con super-tag «JavaScript»; poi «SQL» con super-tag «Università».
- **Risultato atteso:** il primo è rifiutato perché un tag non può essere discendente di sé stesso; il secondo perché ogni tag deve essere dello stesso tipo dei suoi super-tag.
- **Automatico:** `test_tags.py::test_rt03_2_ciclo_e_tipo` · **Esito:** superato

### RT-04 Eliminare un tag

#### RT-04.1 · Tag eliminabile e non eliminabile
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Sicurezza informatica» → «Elimina il tag» → conferma; poi «Python» → «Elimina il tag»; poi «Programmazione» → «Elimina il tag».
- **Risultato atteso:** «Tag eliminato: «Sicurezza informatica».»; «Il tag «Python» non può essere eliminato: è assegnato a 2 libri.»; «Il tag «Programmazione» non può essere eliminato: ha dei sotto-tag.».
- **Automatico:** `test_tags.py::test_rt04_1_elimina_tag` · **Esito:** superato

#### RT-04.2 · Solo l'amministratore
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** aprire l'indirizzo `/tag` dell'amministratore.
- **Risultato atteso:** «Non hai il permesso di vedere questa pagina.».
- **Automatico:** `test_tags.py::test_rt04_2_solo_amministratore` · **Esito:** superato

## Richieste

### RF-29 Vedere le proprie richieste in attesa

#### RF-29.1 · Le mie richieste
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Le mie richieste» nel menu in alto.
- **Risultato atteso:** la pagina «Le mie richieste» con due schede, come «Gestione Dati»: «In attesa» e «Esiti». Si apre sulla scheda «In attesa», con «Richieste in attesa» e «2 in attesa»; dalla più vecchia, «Modifica di un libro: Il linguaggio C» (tabella Dato / Prima / Dopo con Locazione e Anni accademici di utilizzo) e «Eliminazione di una locazione: Sala riunioni, armadio 2», ognuna con «Ritira». Non ci sono le richieste concluse (Apogeo, McGraw Hill, Mario Rossi), che sono nella scheda «Esiti», né richieste di altri contributori. Nel menu c'è una sola voce per le richieste.
- **Automatico:** `test_requests.py::test_rf29_1_mie_richieste` · **Esito:** superato

### RF-30 Ritirare una richiesta

#### RF-30.1 · Ritiro
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Ritira» sulla richiesta «Eliminazione di una locazione: Sala riunioni, armadio 2»; «Ritira» nella richiesta di conferma.
- **Risultato atteso:** «Richiesta ritirata.»; la richiesta non c'è più, né per lei né per l'amministratore.
- **Automatico:** `test_requests.py::test_rf30_1_ritira` · **Esito:** superato

### RF-31 Vedere gli esiti delle proprie richieste

#### RF-31.1 · Esiti delle richieste
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Le mie richieste» nel menu in alto; scheda «Esiti».
- **Risultato atteso:** la scheda «Esiti» è evidenziata e mostra «Esiti delle richieste» con «3 concluse» e la legenda degli esiti; dalla più recente: «Aggiunta di un editore: Apogeo» «Approvata il 23/10/2026»; «Modifica di un editore: McGraw Hill» «Rifiutata il 22/10/2026» con il messaggio dell'amministratore; «Eliminazione di un donatore: Mario Rossi» «Rifiutata», senza messaggio; ognuna con «Elimina». Non ci sono le richieste in attesa né richieste di altri contributori. In alto il bottone «← Pagina iniziale»; con la scheda «In attesa» si torna alle richieste in attesa.
- **Automatico:** `test_requests.py::test_rf31_1_esiti` · **Esito:** superato

### RF-32 Eliminare una richiesta conclusa

#### RF-32.1 · Eliminazione
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** «Le mie richieste» → scheda «Esiti»; «Elimina» sulla richiesta conclusa «Apogeo»; «Elimina» nella richiesta di conferma.
- **Risultato atteso:** si resta nella scheda «Esiti» con «Richiesta eliminata.»; restano 2 richieste concluse.
- **Automatico:** `test_requests.py::test_rf32_1_elimina_conclusa` · **Esito:** superato

### RF-33 Vedere le richieste in attesa

#### RF-33.1 · Elenco e filtro per contributore
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Richieste in attesa»; «Contributore: Tutti ▾» → «giulia.bianchi»; «← Tutte le richieste».
- **Risultato atteso:** «4 richieste», dalla più vecchia, ognuna con tipo, contributore, data e dati (per la modifica Prima e Dopo), «Approva» e «Rifiuta»; con il filtro «Richieste di giulia.bianchi» con 2 richieste; poi di nuovo tutte.
- **Automatico:** `test_requests.py::test_rf33_1_richieste_in_attesa` · **Esito:** superato

### RF-34 Approvare una richiesta

#### RF-34.1 · Approvazione di un'aggiunta e di una modifica
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Approva» su «Aggiunta di un editore: Zanichelli» e «Approva» nella richiesta di conferma; poi lo stesso su «Modifica di un libro: Il linguaggio C».
- **Risultato atteso:** «Richiesta approvata: l'editore «Zanichelli» è stato inserito. sara.gialli vedrà l'esito in «Le mie richieste».»; Zanichelli è tra gli editori; «Il linguaggio C» è ora in «Sala lettura, scaffale B3» con il periodo 2024/25–2025/26; le richieste non sono più in attesa e i contributori le vedono «Approvata» nella scheda «Esiti» di «Le mie richieste».
- **Automatico:** `test_requests.py::test_rf34_1_approva` · **Esito:** superato

#### RF-34.2 · Approvazione di un inserimento di libro
- **Situazione di partenza:** giulia.bianchi ha registrato la richiesta di RF-13.2; accesso come admin.
- **Azioni:** «Approva» su «Aggiunta di un libro: Python Crash Course»; conferma.
- **Risultato atteso:** «Richiesta approvata: il libro «Python Crash Course» è stato inserito nel catalogo. giulia.bianchi vedrà l'esito in «Le mie richieste».»; nel catalogo ci sono 15 libri.
- **Automatico:** `test_requests.py::test_rf34_2_approva_libro` · **Esito:** superato

#### RF-34.3 · Dati non più corretti
- **Situazione di partenza:** giulia.bianchi e luca.neri hanno chiesto entrambi di inserire l'editore `Hoepli`; accesso come admin.
- **Azioni:** approvare la prima richiesta; poi approvare la seconda.
- **Risultato atteso:** la prima è approvata; la seconda no: «La richiesta non può essere approvata perché i dati non sono più corretti: Esiste già un editore con questo nome. Puoi rifiutarla con un messaggio per il contributore.» e resta in attesa.
- **Automatico:** `test_requests.py::test_rf34_3_dati_non_piu_corretti` · **Esito:** superato

### RF-35 Rifiutare una richiesta

#### RF-35.1 · Rifiuto con messaggio
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Rifiuta» su «Aggiunta di un tag: Rust»; messaggio `Nessun libro del catalogo parla ancora di Rust.`; «Rifiuta». Poi accesso come luca.neri → «Le mie richieste» → «Esiti».
- **Risultato atteso:** «Richiesta rifiutata: luca.neri vedrà l'esito in «Le mie richieste».»; il tag Rust non esiste; luca.neri vede la richiesta «Rifiutata» con il messaggio dell'amministratore.
- **Automatico:** `test_requests.py::test_rf35_1_rifiuta` · **Esito:** superato

## Import da Excel

### RF-36 Importare libri da Excel

#### RF-36.1 · Importazione con resoconto
- **Situazione di partenza:** accesso come admin; il file di esempio `codice/esempi/libri-da-importare.xlsx` (8 righe di libri, con la colonna «Codice» per prima e la colonna «Anno di scrittura» dopo «Anno di pubblicazione»; i codici vanno da B001 a B007, tranne l'ultima riga che ha A001).
- **Azioni:** «Importa da Excel»; scegliere il file; «Carica il file»; «Importa» nella richiesta di conferma.
- **Risultato atteso:** la pagina «Importa da Excel» elenca le colonne del foglio, a partire da «Codice» e compresa «Anno di scrittura». Il resoconto: importati 3 libri («Programmare in Python», «Python Crash Course», «Basi di dati: esercizi»); non importate 5 righe con il motivo (riga 3: anno successivo all'anno in corso; riga 5: il libro indicato in «Traduzione di» non è nel catalogo; riga 6: il tag «Università» della colonna Argomenti è un tipo di istruzione; riga 8: l'anno di scrittura (2017) è successivo all'anno di pubblicazione (2015); riga 9: «Un altro libro ha già questo codice: «The Art of Computer Programming. Volume 1: Fundamental Algorithms».»); possibile duplicato: «Python Crash Course». Sono stati aggiunti l'autore «Verdi, Lucia», l'editore «Hoepli», la locazione «Sala lettura, scaffale C1», il donatore «Associazione Amici della Biblioteca» e l'argomento «Didattica dell'informatica»; niente della riga 3 (per esempio l'autore «Rossi, Paolo»). «Programmare in Python» ha il codice B001 e l'anno di scrittura 2020; gli altri libri importati non hanno l'anno di scrittura. Nessuna richiesta in attesa nuova.
- **Automatico:** `test_import.py::test_rf36_1_importazione` · **Esito:** superato

#### RF-36.2 · File sbagliato
- **Situazione di partenza:** accesso come admin.
- **Azioni:** caricare un file che non è un foglio Excel dei libri (per esempio un'immagine, un foglio con altre colonne o un foglio con le colonne di prima, senza «Anno di scrittura» o senza «Codice», o con la colonna «Targa» al posto di «Codice», come i fogli esportati dalla versione precedente).
- **Risultato atteso:** un messaggio di errore che spiega il problema (per il foglio con altre colonne, senza «Anno di scrittura» o «Codice» o con «Targa»: «Il file non è un foglio Excel dei libri: la prima riga deve contenere, in quest'ordine, le colonne Codice, Titolo, …», con l'elenco delle colonne); nessun libro importato.
- **Automatico:** `test_import.py::test_rf36_2_file_sbagliato` · **Esito:** superato

#### RF-36.3 · Esportare e reimportare
- **Situazione di partenza:** accesso come admin.
- **Azioni:** esportare in Excel la ricerca `kernighan`; importare il file ottenuto.
- **Risultato atteso:** nessuna riga importata: ognuna è rifiutata perché un altro libro ha già lo stesso codice e lo stesso ISBN.
- **Automatico:** `test_import.py::test_rf36_3_reimportazione` · **Esito:** superato

#### RF-36.4 · Formato e locazione, possibile duplicato con due dati diversi
- **Situazione di partenza:** accesso come admin; un foglio Excel dei libri con tre righe (codici C001, C002 e C003): «Manuale di laboratorio» (Bianchi, Anna; edizione 1, 2020, italiano, Apogeo, argomento Programmazione) a stampa con locazione «Archivio digitale»; «the c programming language» (Kernighan, Brian W.; Ritchie, Dennis M.; edizione 1, 1978, inglese, a stampa, ISBN 978-0-13-110163-0, Prentice Hall, Sala lettura, scaffale A2, argomento C); «Dispense di reti» (Bianchi, Anna; edizione 1, 2021, italiano, Apogeo, argomento Reti) digitale con locazione nuova «Server del dipartimento».
- **Azioni:** «Importa da Excel»; caricare il foglio; «Importa».
- **Risultato atteso:** «Importazione conclusa: 1 libro importato, 2 righe non importate.»; riga 2 non importata con il motivo «Un libro a stampa non può avere come locazione «Archivio digitale».»; riga 4 non importata con il motivo «Un libro digitale può avere come locazione solo «Archivio digitale» o «non presente al momento».», e la locazione «Server del dipartimento» non è stata aggiunta; la riga 3 è importata ed è elencata tra i possibili duplicati: «possibile duplicato di «The C Programming Language»».
- **Automatico:** `test_import.py::test_rf36_4_archivio_digitale_e_duplicato` · **Esito:** superato

#### RF-36.5 · Codice nel foglio Excel
- **Situazione di partenza:** accesso come admin; un foglio Excel dei libri con quattro libri corretti in tutto tranne, forse, il codice: «Manuale di laboratorio» senza codice; «Dispense di reti» con codice `C1`; «Esercizi di C» con codice `c001`; «Esercizi di Java» con codice `C001`.
- **Azioni:** «Importa da Excel»; caricare il foglio; «Importa».
- **Risultato atteso:** «Importazione conclusa: 1 libro importato, 3 righe non importate.»; riga 2 non importata con il motivo «Scrivi il codice.»; riga 3 con il motivo «Il codice deve essere una lettera maiuscola da A a Z seguita da tre cifre (per esempio A001).»; riga 4 importata, con il codice C001 (la lettera minuscola diventa maiuscola); riga 5 non importata con il motivo «Un altro libro ha già questo codice: «Esercizi di C».». Le righe si importano nell'ordine del foglio: due righe con lo stesso codice non entrano entrambe.
- **Automatico:** `test_import.py::test_rf36_5_codice` · **Esito:** superato

## Utenti e password

Si raggiungono da «Contributori» (amministratore) e da «Il mio account» nel
menu dell'account.

### RF-37 Creare un contributore

#### RF-37.1 · Contributore corretto
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Contributori» → «+ Nuovo contributore»; username `paolo.blu`, email `paolo.blu@example.it`, password `Libri.2026`; «Crea»; «Crea il contributore». Poi uscire e fare il login come paolo.blu.
- **Risultato atteso:** «Contributore creato: paolo.blu.»; paolo.blu è nell'elenco ed entra come contributore.
- **Automatico:** `test_users.py::test_rf37_1_crea_contributore` · **Esito:** superato

#### RF-37.2 · Dati non corretti
- **Situazione di partenza:** accesso come admin.
- **Azioni:** username `ab`, email `paolo@localhost`, password `password`; poi username `Giulia.Bianchi`; poi username `paolo blu!`.
- **Risultato atteso:** errori: lo username deve avere da 3 a 50 caratteri; l'email deve avere la forma nome@dominio con almeno un punto nel dominio; la password deve avere almeno 8 caratteri con maiuscola, minuscola, numero e carattere speciale; «Esiste già un utente con questo username.» (maiuscole e minuscole non contano); lo username può contenere solo lettere senza accenti, numeri, punto, trattino e trattino basso.
- **Automatico:** `test_users.py::test_rf37_2_dati_non_corretti` · **Esito:** superato

### RF-38 Cambiare l'email di un contributore

#### RF-38.1 · Email corretta e non corretta
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Contributori» → «Cambia email» per luca.neri: `luca.neri@unige.it` e conferma; poi `luca.neri@unige`.
- **Risultato atteso:** «Email di luca.neri cambiata.» e la nuova email nell'elenco; la seconda è rifiutata con l'errore sull'email. luca.neri continua ad accedere con il suo username.
- **Automatico:** `test_users.py::test_rf38_1_cambia_email` · **Esito:** superato

### RF-39 Disattivare un contributore

#### RF-39.1 · Disattivazione
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Disattiva» per luca.neri; conferma. Poi uscire e fare il login come luca.neri.
- **Risultato atteso:** «Contributore disattivato: luca.neri.»; nell'elenco «disattivato»; il login dà «Il tuo account è disattivato. Contatta l'amministratore.». Se luca.neri aveva già fatto il login, alla pagina successiva non è più dentro.
- **Automatico:** `test_users.py::test_rf39_1_disattiva` · **Esito:** superato

### RF-40 Riattivare un contributore

#### RF-40.1 · Riattivazione
- **Situazione di partenza:** accesso come admin; marco.verdi è disattivato.
- **Azioni:** «Riattiva» per marco.verdi; conferma. Poi login come marco.verdi.
- **Risultato atteso:** «Contributore riattivato: marco.verdi.»; il login riesce.
- **Automatico:** `test_users.py::test_rf40_1_riattiva` · **Esito:** superato

### RF-41 Eliminare un contributore

#### RF-41.1 · Eliminazione con le sue richieste
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Elimina» per sara.gialli; conferma.
- **Risultato atteso:** «Contributore eliminato: sara.gialli.»; non è più nell'elenco; la sua richiesta «Aggiunta di un editore: Zanichelli» non è più tra le richieste in attesa; il suo login non funziona più.
- **Automatico:** `test_users.py::test_rf41_1_elimina` · **Esito:** superato

### RF-42 Cambiare la propria password

#### RF-42.1 · Password nuova ben formata
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** menu dell'account → «Il mio account»; password attuale `Prova.2026`, nuova `Nuova.Password1` (due volte); «Cambia la password»; conferma. Uscire e rientrare con la nuova password.
- **Risultato atteso:** «Password cambiata.»; il login con la nuova password riesce, con la vecchia no.
- **Automatico:** `test_access.py::test_rf42_1_cambia_password` · **Esito:** superato

#### RF-42.2 · Password non accettate
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** nuova password uguale all'attuale `Prova.2026`; poi `semplice`; poi una password attuale sbagliata.
- **Risultato atteso:** «La nuova password deve essere diversa da quella attuale.»; l'errore sulla password non ben formata; «La password attuale non è corretta.». La password non cambia.
- **Automatico:** `test_access.py::test_rf42_2_password_non_accettate` · **Esito:** superato

### RF-43 Reimpostare la password di un contributore

#### RF-43.1 · Reimpostazione anche di un disattivato
- **Situazione di partenza:** accesso come admin.
- **Azioni:** «Reimposta password» per marco.verdi (disattivato): `Ciao.Marco1`; conferma. Poi `corta`.
- **Risultato atteso:** «Password di marco.verdi reimpostata.»; con `corta` l'errore sulla password non ben formata. Dopo la riattivazione marco.verdi entra con `Ciao.Marco1`.
- **Automatico:** `test_users.py::test_rf43_1_reimposta_password` · **Esito:** superato

## Requisiti non funzionali

### RNF-01 Interfaccia in italiano

#### RNF-01.1 · Tutte le schermate in italiano
- **Situazione di partenza:** dati di esempio.
- **Azioni:** aprire le schermate del visitatore, del contributore e dell'amministratore, compresi i messaggi di errore e le pagine «pagina non trovata».
- **Risultato atteso:** tutti i testi sono in italiano.
- **Automatico:** `test_security.py::test_rnf01_1_italiano` (controlla la lingua delle pagine e i messaggi di errore) · **Esito:** superato

### RNF-02 Messaggio di conferma

#### RNF-02.1 · Ogni operazione riuscita mostra un messaggio
- **Situazione di partenza:** dati di esempio.
- **Azioni:** le operazioni dei test precedenti.
- **Risultato atteso:** dopo ogni operazione andata a buon fine compare un riquadro verde con il messaggio di conferma.
- **Automatico:** controllato in tutti i test che fanno un'operazione · **Esito:** superato

## Interfaccia (correzioni chieste dopo la prima prova)

#### UI-1 · Finestre di inserimento centrate
- **Riferimento:** richiesta dell'utente dopo la prova dell'applicazione.
- **Situazione di partenza:** dati di esempio.
- **Azioni:** aprire «Accedi»; poi, come giulia.bianchi, «Il mio account»; poi, come admin, «Il mio account» e in «Contributori» «+ Nuovo contributore», «Cambia email» e «Reimposta password».
- **Risultato atteso:** in tutte queste pagine il modulo è al centro della pagina, con il titolo allineato sopra. I moduli più grandi (per esempio l'inserimento di un libro, un nuovo editore) occupano tutta la larghezza della pagina.
- **Automatico:** `test_browser.py::test_ui_1_finestre_centrate` (in Edge, Chrome e Firefox) · **Esito:** superato

#### UI-2 · Bottone per tornare indietro
- **Riferimento:** richiesta dell'utente dopo la prova dell'applicazione.
- **Situazione di partenza:** dati di esempio.
- **Azioni:** aprire le schermate del visitatore, del contributore e dell'amministratore.
- **Risultato atteso:** in cima a ogni schermata, tranne la pagina iniziale, c'è un bottone «← …» che porta alla pagina da cui si arriva: per esempio «← Pagina iniziale» da «Accedi», «Tutti i libri», «Le mie richieste» (tutte e due le schede), «Gestione Dati» o «Contributori»; «← Dettaglio del libro» dalla modifica di un libro; «← Editori» da «Nuovo editore»; «← Contributori» da «Nuovo contributore»; «← Tutti i tag» dalla pagina di un tag; «← Libri selezionati» dal dettaglio di un libro trovato con una ricerca; «← Pagina iniziale» dal dettaglio del libro in evidenza e da quello di un libro aperto dal resoconto di «Importa da Excel», anche se prima era stata fatta una ricerca.
- **Automatico:** `test_interface.py` (tutti i test `test_ui_2_…`) e `test_catalog.py::test_rf04_2_dettaglio_in_evidenza` · **Esito:** superato (corretto il ritorno dal dettaglio del libro in evidenza, segnalato dall'utente)

#### UI-3 · Niente suggerimenti del browser nelle caselle di testo
- **Riferimento:** richiesta dell'utente dopo la prova dell'applicazione.
- **Situazione di partenza:** dati di esempio; nel browser sono già stati scritti dei testi in qualche casella (per esempio una ricerca).
- **Azioni:** cliccare nelle caselle di testo: ricerca per testo, ricerca per condizioni, accesso, moduli di inserimento e modifica, moduli dell'amministratore.
- **Risultato atteso:** sotto le caselle non compare l'elenco dei testi scritti in passato che il browser (Chrome, Edge, Firefox) propone da solo. Restano solo gli elenchi dell'applicazione, per esempio gli autori quando si scrive il cognome. Nelle caselle della password il browser può ancora proporre le password che ha salvato: lo decide il gestore delle password del browser.
- **Automatico:** `test_interface.py::test_ui_3_niente_suggerimenti_del_browser` · **Esito:** superato

## Interfaccia (modifiche chieste dalla professoressa)

#### UI-4 · Vedere la password che si sta scrivendo
- **Riferimento:** richiesta della professoressa dopo la prova dell'applicazione.
- **Situazione di partenza:** dati di esempio.
- **Azioni:** in «Accedi» scrivere una password e premere «Mostra» accanto alla casella; poi premere «Nascondi»; fare il login. Come giulia.bianchi, in «Il mio account», provare «Mostra» in tutte e tre le caselle. Come admin, in «Contributori», provarlo in «+ Nuovo contributore» e in «Reimposta password».
- **Risultato atteso:** accanto a ogni casella della password c'è il bottone «Mostra»: premuto, la password scritta si legge e il bottone diventa «Nascondi»; premuto di nuovo, la password torna nascosta (puntini). Ogni bottone mostra solo la sua casella. Il login e gli altri moduli funzionano anche se la password è mostrata.
- **Automatico:** `test_interface.py::test_ui_4_bottone_mostra_password` e, nel browser, `test_browser.py::test_ui_4_mostra_password` (in Edge, Chrome e Firefox) · **Esito:** superato

#### UI-5 · Richieste di conferma in una finestra in primo piano
- **Riferimento:** richiesta della professoressa dopo la prova dell'applicazione.
- **Situazione di partenza:** dati di esempio.
- **Azioni:** come giulia.bianchi: inserire il libro di RF-13.2 (segnalazione del possibile duplicato, poi richiesta di conferma); «Elimina» nel dettaglio di un libro; «Ritira» in «Le mie richieste»; «Elimina» nella scheda «Esiti» di «Le mie richieste»; «+ Nuovo autore», «+ Nuovo editore», «+ Nuova locazione» e «+ Nuovo donatore» nel modulo di un libro; eliminare un editore senza libri in «Gestione Dati»; cambiare la password in «Il mio account». Come admin: «Approva» e «Rifiuta» in «Richieste in attesa»; «Disattiva» in «Contributori»; rinominare un tag; «Importa da Excel». In una delle finestre premere il tasto Esc.
- **Risultato atteso:** ogni segnalazione che chiede se proseguire e ogni richiesta di conferma compare in una finestra al centro dello schermo, sopra la pagina da cui si arriva: la pagina resta visibile ma più scura e non si può usare finché non si risponde. La finestra ha un titolo (per esempio «Conferma», «Attenzione», «Eliminazione di un libro»), la domanda e i bottoni «Annulla» (o «Torna al modulo») e quello dell'operazione; nel rifiuto di una richiesta c'è anche il messaggio facoltativo per il contributore. «Annulla» e il tasto Esc chiudono la finestra senza fare l'operazione e i dati scritti nel modulo restano. I messaggi di conferma (verdi) e di errore (rossi) restano in alto nella pagina.
- **Automatico:** `test_interface.py::test_ui_5_conferme_in_finestra` e, nel browser, `test_browser.py::test_ui_5_finestra_in_primo_piano` (in Edge, Chrome e Firefox) · **Esito:** superato

#### UI-6 · PDF più bello e leggibile, senza campi vuoti
- **Riferimento:** richiesta della professoressa dopo la prova dell'applicazione.
- **Situazione di partenza:** dati di esempio; ricerca per testo `kernighan` ordinata per anno crescente.
- **Azioni:** «Esporta in PDF» e aprire il file.
- **Risultato atteso:** in cima alla prima pagina il titolo «Libri selezionati», la ricerca fatta, il numero dei libri e la data. Ogni libro inizia con il numero e il titolo in evidenza; sotto, senza altre righe in mezzo (UI-7), una tabella a righe alternate con i dati del libro, dove i dati brevi (codice, edizione, anno di pubblicazione, anno di scrittura, ISBN, lingua, formato, editore, locazione, donatore) stanno due per riga. I dati vuoti non compaiono: «Il linguaggio C» non ha donatore né note, quindi nel suo riquadro non ci sono le righe «Donatore» e «Note», e in tutto il PDF non c'è nessun trattino «—» al posto di un dato. Un libro non è mai diviso tra due pagine. In ogni pagina c'è in alto il nome dell'applicazione e in fondo «Pagina N di M».
- **Automatico:** `test_export.py` (i test `test_ui_6_…`) · **Esito:** superato

## Interfaccia (correzioni chieste dopo la prova dell'anno di scrittura)

#### UI-7 · Autori non ripetuti sotto il titolo
- **Riferimento:** richiesta dell'utente: gli autori (e nel PDF l'editore e l'anno) comparivano due volte.
- **Situazione di partenza:** dati di esempio.
- **Azioni:** aprire il dettaglio di «Basi di dati»; poi cercare `basi di dati`, «Esporta in PDF» e aprire il file.
- **Risultato atteso:** nel dettaglio, sotto il titolo non c'è più la riga con gli autori: gli autori compaiono una sola volta, nella riga «Autori» (Paolo Atzeni, Stefano Ceri, Stefano Paraboschi, Riccardo Torlone). Nel PDF, sotto «1. Basi di dati» non c'è più la riga «Paolo Atzeni, … · McGraw Hill, 2018»: subito dopo il titolo c'è la tabella, dove autori, editore e anno di pubblicazione compaiono una sola volta. La riga con gli autori resta solo nel riquadro del libro in evidenza della pagina iniziale, dove gli autori non sono ripetuti.
- **Automatico:** `test_interface.py::test_ui_7_autori_non_ripetuti_nel_dettaglio` e `test_export.py::test_ui_7_autori_non_ripetuti_nel_pdf` · **Esito:** superato

## Interfaccia (ultime modifiche)

#### UI-8 · «Ricerca per testo» nei libri selezionati
- **Riferimento:** richiesta dell'utente: «Cerca per testo» diventa «Ricerca per testo», come «Ricerca per condizioni».
- **Situazione di partenza:** dati di esempio.
- **Azioni:** «Tutti i libri»; poi, nel riquadro a destra, cercare `python`.
- **Risultato atteso:** il riquadro a destra con la casella per cercare un testo si chiama «Ricerca per testo» (dopo la ricerca `python` resta solo il riepilogo «Ricerca per testo «python»», UI-12); la scritta «Cerca per testo» non c'è più in nessuna pagina. Il bottone per avviare la ricerca resta «Cerca».
- **Automatico:** `test_interface.py::test_ui_8_ricerca_per_testo` · **Esito:** superato

#### UI-9 · «Inserisci libro» come le altre voci del menu
- **Riferimento:** richiesta dell'utente: nel menu del contributore «Inserisci libro» non è evidenziato e ha lo stesso aspetto delle altre voci.
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** guardare il menu nella pagina iniziale; poi «Inserisci libro».
- **Risultato atteso:** nella pagina iniziale «Inserisci libro» è scritto in bianco sul blu del menu, senza il riquadro bianco e senza il «+», come «Tutti i libri», «Gestione Dati» e le altre voci. Nella pagina «Inserimento di un libro» la voce è evidenziata come lo sono le altre voci quando si è nella loro pagina.
- **Automatico:** `test_interface.py::test_ui_9_inserisci_libro_come_le_altre_voci` e, nel browser, `test_browser.py::test_ui_9_menu_inserisci_libro` (in Edge, Chrome e Firefox) · **Esito:** superato

#### UI-10 · «Ricerca per tag» nella pagina iniziale
- **Riferimento:** richiesta dell'utente: «Cerca per tag» diventa «Ricerca per tag», come le altre ricerche.
- **Situazione di partenza:** dati di esempio.
- **Azioni:** aprire la pagina iniziale.
- **Risultato atteso:** il riquadro con gli alberi dei tag si chiama «Ricerca per tag»; la scritta «Cerca per tag» non c'è più. Il bottone per avviare la ricerca resta «Cerca».
- **Automatico:** `test_interface.py::test_ui_10_ricerca_per_tag` · **Esito:** superato

#### UI-11 · Dopo una richiesta si resta dove si è
- **Riferimento:** richiesta dell'utente: dopo una richiesta il contributore non deve essere portato a «Le mie richieste», ma restare dove sta lavorando, con il messaggio che la richiesta è stata registrata.
- **Situazione di partenza:** accesso come giulia.bianchi.
- **Azioni:** fare e confermare una richiesta di ogni tipo: inserire un libro; modificare un libro dal suo dettaglio; eliminare un libro dal suo dettaglio; in «Gestione Dati» inserire, modificare ed eliminare un autore, un editore, un donatore e una locazione, e aggiungere un tag. Infine «Le mie richieste».
- **Risultato atteso:** dopo ogni conferma compare in alto il messaggio verde «Richiesta registrata: …» e si resta: nel modulo «Inserimento di un libro», vuoto, per inserirne un altro; nel dettaglio del libro modificato; nell'elenco dei libri da cui si era aperto il libro eliminato (o nella pagina iniziale, RF-16.4); in «Gestione Dati», nell'elenco della scheda in cui si stava lavorando (Autori, Editori, Donatori, Locazioni o Tag). In nessun caso si va a «Le mie richieste», dove però ci sono tutte le richieste fatte.
- **Automatico:** `test_interface.py::test_ui_11_dopo_una_richiesta_si_resta_dove_si_e`, i test di RF-13…RF-28 e RT-01 e, nel browser, `test_browser.py::test_rf13_2_inserimento_dal_browser` (in Edge, Chrome e Firefox) · **Esito:** superato

#### UI-12 · La ricerca per testo compare una sola volta
- **Riferimento:** richiesta dell'utente: dopo una ricerca per testo, nella pagina dei libri selezionati «Ricerca per testo» compariva due volte (il riepilogo a sinistra e il riquadro per cercare a destra).
- **Situazione di partenza:** dati di esempio.
- **Azioni:** nella pagina iniziale cercare il testo `p`; poi cercare `python` insieme al tag richiesto «Università»; poi fare una ricerca solo per tag (+ «Reti»), una ricerca per condizioni (lingua italiano) e «Tutti i libri».
- **Risultato atteso:** dopo le ricerche con un testo «Ricerca per testo» compare una sola volta: c'è il riepilogo a sinistra, che occupa tutta la larghezza, con il testo cercato e «Modifica la ricerca» (e, se ci sono, i tag scelti), e non c'è il riquadro di destra con la casella e il bottone «Cerca». Dopo la ricerca per tag, la ricerca per condizioni e «Tutti i libri» il riquadro «Ricerca per testo» a destra c'è ancora.
- **Automatico:** `test_interface.py::test_ui_12_ricerca_per_testo_una_sola_volta` · **Esito:** superato

## Pubblicazione su un server

#### SRV-1 · Sito raggiungibile da internet
- **Riferimento:** richiesta della professoressa di provare il sito su un server.
- **Situazione di partenza:** applicazione pubblicata su PythonAnywhere con i dati di esempio.
- **Azioni:** aprire l'indirizzo pubblico del sito da un altro computer; fare il login come admin con la password scelta all'inizializzazione sul server e come giulia.bianchi; inserire una richiesta e approvarla; ricaricare il sito dal pannello «Web» di PythonAnywhere e riaprirlo.
- **Risultato atteso:** il sito funziona come sul computer; date e ore delle richieste sono quelle italiane; dopo il riavvio i dati ci sono ancora.
- **Automatico:** in parte, `test_server.py` (avvio dal server, dati salvati nella cartella scelta, orario italiano, indirizzo dei visitatori dietro il server) · **Esito:** superato (verificato a mano sul sito pubblicato)

#### SRV-2 · Il database esistente si aggiorna da solo
- **Riferimento:** aggiunta dell'anno di scrittura; il sito pubblicato ha già un database con libri, utenti e richieste.
- **Situazione di partenza:** un database creato prima dell'aggiunta dell'anno di scrittura (per esempio quello del sito pubblicato o quello sul computer), con una richiesta in attesa di inserimento di un libro fatta prima dell'aggiornamento.
- **Azioni:** caricare il nuovo codice (istruzioni nel README) e riavviare l'applicazione, senza eseguire `initialize.py`; aprire un libro, la richiesta in attesa e la modifica di un libro.
- **Risultato atteso:** libri, utenti e richieste ci sono ancora; i libri non hanno l'anno di scrittura («—» nel dettaglio) e lo si può aggiungere con «Modifica»; la richiesta fatta prima dell'aggiornamento mostra «Anno di scrittura —» e si può approvare.
- **Automatico:** `test_server.py::test_srv_2_aggiornamento_del_database` · **Esito:** superato (il test automatico; sul sito pubblicato va verificato a mano dopo averlo aggiornato)

#### SRV-3 · Le locazioni speciali nel database esistente
- **Riferimento:** nuova locazione speciale «Archivio digitale»; il sito pubblicato ha già un database.
- **Situazione di partenza:** un database creato prima di questa modifica, dove «Archivio digitale» è una locazione normale (come nei dati di esempio di prima) oppure non c'è.
- **Azioni:** caricare il nuovo codice (istruzioni nel README) e riavviare l'applicazione, senza eseguire `initialize.py`; come giulia.bianchi aprire «Gestione Dati» → «Locazioni».
- **Risultato atteso:** «Archivio digitale» c'è ed è una locazione speciale, come «non presente al momento»: non ha «Modifica» né «Elimina». I libri che vi si trovavano sono ancora lì e gli altri dati non cambiano.
- **Automatico:** `test_server.py::test_srv_3_locazioni_speciali_nel_database_esistente` · **Esito:** superato (il test automatico; sul sito pubblicato va verificato a mano dopo averlo aggiornato)

#### SRV-4 · I codici nel database esistente
- **Riferimento:** aggiunta del codice dei libri; il sito pubblicato ha già un database con libri, utenti e richieste.
- **Situazione di partenza:** un database creato prima dell'aggiunta del codice dei libri (per esempio quello del sito pubblicato o quello sul computer), con una richiesta in attesa di inserimento di un libro fatta prima dell'aggiornamento.
- **Azioni:** caricare il nuovo codice (istruzioni nel README) e riavviare l'applicazione, senza eseguire `initialize.py`; aprire il dettaglio di alcuni libri, la richiesta in attesa e «Inserisci libro»; come admin approvare la richiesta.
- **Risultato atteso:** libri, utenti e richieste ci sono ancora e gli altri dati dei libri non cambiano. Ogni libro ha ricevuto un codice, nell'ordine in cui i libri sono stati inseriti nel catalogo: A001 il primo, A002 il secondo e così via (con i dati di esempio gli stessi codici della tabella dei dati di esempio); riavviando di nuovo i codici non cambiano. Il codice di un libro si può cambiare con «Modifica». La richiesta fatta prima dell'aggiornamento mostra «Codice —»; quando l'amministratore la approva, il libro riceve il primo codice libero. «Inserisci libro» propone il primo codice che nessun libro ha.
- **Automatico:** `test_server.py::test_srv_4_codici_nel_database_esistente` · **Esito:** superato (il test automatico; sul sito pubblicato va verificato a mano dopo averlo aggiornato)

#### SRV-5 · Dalla targa al codice nel database esistente
- **Riferimento:** nei requisiti e nel class diagram la «targa» del libro ora si chiama «codice»; il sito pubblicato ha già un database in cui i libri hanno la targa.
- **Situazione di partenza:** un database creato dalla versione con la targa (per esempio quello del sito pubblicato o quello sul computer), con due richieste in attesa fatte prima dell'aggiornamento: giulia.bianchi ha chiesto di inserire «Algoritmi e programmazione» (RF-13.6) con la targa A015 e di cambiare la targa di «Modern Operating Systems» da A011 a B001.
- **Azioni:** caricare il nuovo codice (istruzioni nel README) e riavviare l'applicazione, senza eseguire `initialize.py`; aprire il dettaglio di «Il linguaggio C»; come giulia.bianchi aprire «Inserisci libro» e «Le mie richieste»; come admin approvare le due richieste.
- **Risultato atteso:** libri, utenti e richieste ci sono ancora e nessun dato cambia: ogni libro ha come codice la targa che aveva (il dettaglio di «Il linguaggio C» mostra «Codice A003»); riavviando di nuovo non cambia niente. Le richieste in attesa mostrano come codice la targa scritta: «Codice A015» nell'inserimento e la tabella Dato / Prima / Dopo con Codice, A011 → B001, nella modifica. «Inserisci libro» ha la casella «Codice» e propone A016, perché A015 è già nella richiesta in attesa. Dopo l'approvazione «Algoritmi e programmazione» ha il codice A015 e «Modern Operating Systems» il codice B001. Due libri non possono avere lo stesso codice. In nessuna pagina compare più la parola «targa».
- **Automatico:** `test_server.py::test_srv_5_dalla_targa_al_codice` e `test_server.py::test_srv_5_nessuna_targa_nei_testi` · **Esito:** superato (il test automatico, e una prova su una copia del database del computer; sul sito pubblicato va verificato a mano dopo averlo aggiornato)

## Controlli di sicurezza (automatici)

Non sono requisiti, ma l'applicazione li garantisce; li controlla
`test_security.py`:

- un visitatore non può usare le pagine dei contributori e
  dell'amministratore; un contributore non può usare quelle
  dell'amministratore, e viceversa;
- un contributore non può ritirare né eliminare le richieste di un altro;
- ogni modulo che cambia i dati è protetto contro l'invio da altri siti
  (token anti-CSRF);
- le password sono salvate solo in forma cifrata (hash);
- i testi scritti dagli utenti non possono inserire codice nelle pagine;
- i testi che iniziano con «=» non diventano formule nel foglio Excel;
- dopo troppi tentativi di login sbagliati l'accesso si blocca per qualche
  minuto.

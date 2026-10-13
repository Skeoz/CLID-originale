# Requisiti

Stato: **versione 16** — nuovo requisito RNF-05 (linguaggio neutro rispetto
al genere nei testi dell'interfaccia); i messaggi sulle operazioni sugli utenti
nominano l'utente (13 ottobre 2026).
Versione 15: nuovo requisito RNF-04 (messaggio di conferma per ogni operazione
riuscita); il file Excel contiene anche i dati di inserimento e ultima
modifica, il PDF no (RF-09, RF-10) (13 ottobre 2026).
Versione 14: dopo la revisione dei mockup, ritorno alla pagina richiesta dopo
il login (RF-01), reimpostazione della password anche per gli utenti
disattivati (RF-20), decisioni sui mockup nel registro (13 ottobre 2026).
Versione 13: in CD-09, al login lo username scritto viene trasformato in
minuscolo (13 ottobre 2026).
Versione 12: aggiunto il controllo CD-09 sulle regole dello username
(13 ottobre 2026).
Versione 11: aggiunto il controllo CD-08: cambiando la propria password, la
nuova deve essere diversa da quella attuale (13 ottobre 2026).
Versione 10: decisioni sull'interfaccia prese con l'elenco delle schermate
(`mockup/LEGGIMI.md`), paginazione del catalogo, contenuto dell'esportazione
(RF-09, RF-10) e altre scelte nel registro delle decisioni (12 ottobre 2026).
Fonti: appunti del primo colloquio (ottobre 2026), risposte della professoressa
su Teams (9 ottobre 2026), decisioni prese da me (vedi sezione 8).

## 1. Obiettivo
Una web application per catalogare i libri di informatica posseduti da una
biblioteca, in modo da poterli consultare, cercare, tenere aggiornati ed esportare.

## 2. Utenti e ruoli

Il catalogo si consulta **liberamente, senza login**. Chi usa l'applicazione
senza aver fatto il login è un **visitatore**: non ha un account e non è
registrato nell'applicazione.

Il login serve solo a chi deve modificare il catalogo o gestire l'applicazione.
Gli utenti registrati hanno uno di due ruoli: **modificatore** o
**amministratore**.

| Chi | Login | Cosa può fare |
|-----|:-----:|---------------|
| Visitatore | no | Consultare, cercare, filtrare, ordinare ed esportare il catalogo; vedere il dettaglio dei libri |
| Modificatore | sì | Tutto ciò che fa il visitatore, più aggiungere, modificare ed eliminare libri, aggiungere nuovi tag, cambiare la propria password |
| Amministratore | sì | Tutto ciò che fa il modificatore, più gestire gli utenti e i ruoli, reimpostare le password degli altri utenti, rinominare, spostare ed eliminare i tag, gestire gli elenchi di autori, editori e donatori |

Nel documento, "utente" indica sempre un utente registrato (modificatore o
amministratore); "visitatore" chi consulta senza login.

## 3. Dati di un libro

La biblioteca possiede **una sola copia** di ogni libro: un libro nel catalogo
corrisponde a un oggetto fisico.

| Campo | Obbligatorio | Note |
|-------|:------------:|------|
| Titolo | sì | |
| Autori | sì | Uno o più |
| Anno di pubblicazione | sì | Vedi CD-02 e CD-03 |
| Categorie | sì | Una o più — tag della gerarchia delle categorie (sezione 4) |
| ISBN | no | 10 o 13 cifre; i libri anteriori al 1970 circa non ce l'hanno. Vedi CD-06 |
| Editore | no | |
| Livelli di istruzione | no | Zero, uno o più — tag della gerarchia dei livelli (sezione 4) |
| Lingua | no | Una tra: italiano, inglese, francese, tedesco, spagnolo, altro |
| Donatore | no | Solo il nome, per eventuali ringraziamenti. Vuoto se il libro non è stato donato |
| Note | no | Testo libero |

Oltre a questi campi, l'applicazione registra in automatico per ogni libro la
data di inserimento, la data dell'ultima modifica e gli utenti che le hanno
fatte (RF-14).

## 4. Tag: categorie e livelli di istruzione

Categorie e livelli di istruzione sono **due gerarchie di tag** separate: ogni
tag può avere dei sotto-tag. All'inizio ci sono pochissimi tag; poi gli utenti
possono estendere le gerarchie.

**Categorie iniziali** *(proposta)*: Programmazione, Basi di dati, Reti,
Sistemi operativi, Architettura degli elaboratori.

**Livelli iniziali:** Scuola primaria, Scuola secondaria di primo grado,
Scuola secondaria di secondo grado, Università.
Esempi di estensioni possibili: sotto "Scuola secondaria di secondo grado" →
Liceo, Istituto tecnico, Istituto professionale; nuovi livelli come ITS Academy
o IeFP. La scuola dell'infanzia non è prevista.

| ID | Requisito |
|----|-----------|
| RT-01 | Modificatori e amministratori possono aggiungere un nuovo tag, come tag principale o come sotto-tag di uno esistente. |
| RT-02 | Solo gli amministratori possono rinominare, spostare o eliminare un tag. |
| RT-03 | Un tag assegnato ad almeno un libro non può essere eliminato *(proposta)*: prima va tolto dai libri. |
| RT-04 | Filtrando per un tag si vedono anche i libri dei suoi sotto-tag *(proposta)*: es. filtrando "Programmazione" compaiono anche i libri di "Programmazione → Python". |
| RT-05 | Gli amministratori possono spostare un tag sotto un altro tag dello stesso tipo, oppure renderlo tag principale *(proposta)*; il tag si sposta con tutti i suoi sotto-tag. Lo spostamento è rifiutato se crea un ciclo, cioè se il nuovo padre è il tag stesso o uno dei suoi sotto-tag. |
| RT-06 | Un tag che ha dei sotto-tag non può essere eliminato: prima vanno spostati o eliminati i sotto-tag. |

## 5. Requisiti funzionali

| ID | Requisito |
|----|-----------|
| RF-01 | Il catalogo si consulta senza login (RF-02…RF-05, RF-09, RF-10). Modificatori e amministratori accedono con le loro credenziali; ciò che possono fare dipende dal ruolo. Al login si arriva da un link "Accedi" nell'intestazione del catalogo; dopo il logout si torna al catalogo come visitatore *(proposta)*. Se si arriva al login dalla pagina di accesso negato (una pagina riservata aperta senza login), dopo il login si torna alla pagina che si voleva aprire. |
| RF-02 | Tutti, anche i visitatori senza login, possono vedere l'elenco dei libri e il dettaglio di ogni libro. L'elenco mostra le colonne titolo, autori, anno, editore, categorie, livelli di istruzione e donatore, ed è diviso in pagine da 25 libri; ISBN, lingua e note si vedono nel dettaglio. |
| RF-03 | Tutti, anche i visitatori senza login, possono ordinare l'elenco per qualsiasi colonna. |
| RF-04 | Tutti, anche i visitatori senza login, possono cercare per testo in titolo, autori e ISBN. |
| RF-05 | Tutti, anche i visitatori senza login, possono filtrare l'elenco per categoria, livello di istruzione, donatore e anno (o intervallo di anni). |
| RF-06 | Modificatori e amministratori possono aggiungere un libro. |
| RF-07 | Modificatori e amministratori possono modificare un libro esistente. |
| RF-08 | Modificatori e amministratori possono eliminare un libro, dopo una richiesta di conferma. |
| RF-09 | Tutti, anche i visitatori senza login, possono esportare in Excel i libri dell'elenco, rispettando ricerca, filtri e ordinamento attivi. L'esportazione comprende **tutti i libri trovati**, non solo quelli della pagina aperta, e **tutti i campi del libro** (sezione 3), compresi quelli che nell'elenco non sono colonne (ISBN, lingua, note). In fondo il file ha anche le colonne "Inserito da", "Inserito il", "Ultima modifica di" e "Ultima modifica il" (RF-14). |
| RF-10 | Tutti, anche i visitatori senza login, possono esportare in PDF i libri dell'elenco, con le stesse regole di RF-09: ricerca, filtri e ordinamento attivi, tutti i libri trovati, tutti i campi del libro (sezione 3). A differenza del file Excel, il PDF **non** contiene i dati di inserimento e ultima modifica, per restare leggibile su un foglio A4. |
| RF-11 | Gli amministratori possono creare utenti e assegnare loro un ruolo. |
| RF-12 | Gli amministratori possono gestire gli elenchi di autori, editori e donatori: rinominare una voce e unire due voci doppie (es. "Prentice Hall" e "Prentice-Hall"). *Bassa priorità.* |
| RF-13 | Gli amministratori possono disattivare un utente (e riattivarlo): un utente disattivato non può più fare il login, ma resta registrato. Può comunque consultare il catalogo come visitatore. Se viene disattivato mentre è collegato, alla richiesta successiva la sua sessione viene chiusa e un messaggio lo avvisa che l'account è stato disattivato *(proposta)*. |
| RF-14 | Per ogni libro l'applicazione registra data e ora di inserimento, data e ora dell'ultima modifica e gli utenti che hanno fatto le due operazioni. La pagina di dettaglio del libro le mostra in fondo: chi ha inserito il libro e quando, chi lo ha modificato per ultimo e quando. |
| RF-15 | Deve esserci sempre almeno un amministratore attivo: l'ultimo amministratore attivo non può essere eliminato, disattivato né cambiato di ruolo. |
| RF-16 | Quando un autore, un editore o un donatore resta senza libri (perché un libro è stato eliminato o modificato), viene eliminato automaticamente. |
| RF-17 | Gli amministratori possono eliminare un utente solo se non risulta come autore dell'inserimento o dell'ultima modifica di nessun libro presente nel catalogo (RF-14). Gli altri utenti si possono solo disattivare (RF-13). Valgono sempre RF-15 e RF-18. Nota: non c'è uno storico delle modifiche, quindi conta solo chi ha fatto l'*ultima* modifica di un libro (vedi `modello-dati.md`, §1.8). |
| RF-18 | Un amministratore non può eliminare, disattivare né cambiare il ruolo del proprio account: deve farlo un altro amministratore. |
| RF-19 | Ogni utente, modificatore o amministratore, può cambiare la propria password. |
| RF-20 | Gli amministratori possono reimpostare la password di un altro utente (per esempio se l'ha dimenticata). Dopo la reimpostazione l'utente non è obbligato a cambiarla. La password si può reimpostare anche a un utente disattivato. |

## 6. Controlli sui dati

| ID | Controllo |
|----|-----------|
| CD-01 | I campi numerici devono contenere numeri interi non negativi. |
| CD-02 | L'anno di pubblicazione non può essere nel futuro. |
| CD-03 | L'anno di pubblicazione non può essere precedente al **1940** (prima dei primi computer elettronici). |
| CD-04 | Un libro non può essere inserito due volte. Se ha lo **stesso ISBN** di un libro già presente è un duplicato certo: il salvataggio viene **bloccato**. Se ha **stesso titolo, stessi autori e stesso anno** di un libro già presente, e almeno uno dei due libri non ha l'ISBN, è un possibile duplicato: l'applicazione mostra un **avviso** e l'utente decide se salvare comunque. I titoli si confrontano ignorando maiuscole e minuscole, accenti e punteggiatura; l'ordine degli autori non conta. |
| CD-05 | I campi obbligatori (sezione 3) non possono essere vuoti. |
| CD-06 | Se inserito, l'ISBN deve essere valido: 10 o 13 caratteri (trattini e spazi ammessi; nell'ISBN-10 l'ultimo carattere può essere una X) e cifra di controllo corretta. L'ISBN viene salvato sempre nella forma ISBN-13. |
| CD-07 | Ogni nuova password (creazione dell'utente, cambio della propria password, reimpostazione da parte dell'amministratore) deve avere almeno 8 caratteri e contenere almeno una lettera maiuscola, una lettera minuscola, un numero e un carattere speciale. |
| CD-08 | Quando un utente cambia la propria password (RF-19), la nuova password deve essere diversa da quella attuale. |
| CD-09 | Lo username di un utente deve avere da 3 a 50 caratteri e contenere solo lettere senza accenti, numeri, punto, trattino e trattino basso (niente spazi né lettere accentate). Viene salvato sempre in minuscolo. Anche al login lo username scritto viene trasformato in minuscolo, quindi maiuscole e minuscole non contano ("Giulia" accede all'account "giulia"). |

## 7. Requisiti non funzionali

| ID | Requisito |
|----|-----------|
| RNF-01 | L'interfaccia è in italiano. |
| RNF-02 | Tutto il processo di sviluppo è documentato (prompt, tempi, token, risultati). |
| RNF-03 | I permessi sono controllati dal server a ogni richiesta. Ogni operazione riservata (aggiungere, modificare ed eliminare libri; creare, rinominare, spostare ed eliminare tag; gestire gli elenchi di autori, editori e donatori; gestire gli utenti; cambiare o reimpostare una password) viene rifiutata se chi la chiede non ha fatto il login o non ha il ruolo necessario, anche quando la richiesta non arriva dall'interfaccia. Nascondere i pulsanti nell'interfaccia non basta. |
| RNF-04 | Ogni operazione che va a buon fine mostra all'utente un messaggio di conferma: login e logout; aggiunta, modifica ed eliminazione dei libri; operazioni sui tag, sugli utenti e sugli elenchi; cambio e reimpostazione della password. Per ricerca, filtri, ordinamento ed esportazione fa da conferma il risultato stesso (l'elenco aggiornato o il file scaricato). |
| RNF-05 | I testi dell'interfaccia usano un linguaggio neutro rispetto al genere: ci si rivolge a chi usa l'applicazione senza forme al maschile o al femminile (es. "Disconnessione effettuata" invece di "Sei uscito") e, quando si parla di persone in generale, si usano forme come "chi ha il ruolo di amministratore" invece di "un amministratore". L'accordo con i nomi "utente" e "account" è ammesso (es. "Utente «sara» disattivato."). |

## 8. Registro delle decisioni

| Data | Decisione | Chi |
|------|-----------|-----|
| 08/10/2026 | Autori: nome e cognome in due campi separati | Andrea |
| 08/10/2026 | Editore e donatore: elenchi separati (entità), non testo libero nel libro | Andrea |
| 08/10/2026 | Categorie e livelli: un'unica entità Tag, con un campo "tipo" (categoria / livello) e un riferimento al tag padre per la gerarchia | Andrea |
| 08/10/2026 | Lingua: elenco fisso (italiano, inglese, francese, tedesco, spagnolo, altro) | Andrea |
| 09/10/2026 | Aggiungere l'ISBN tra i dati del libro | Professoressa |
| 09/10/2026 | Più autori per libro; più categorie e più livelli per libro | Professoressa |
| 09/10/2026 | Una sola copia per libro | Professoressa |
| 09/10/2026 | Del donatore si salva solo il nome | Professoressa |
| 09/10/2026 | Categorie e livelli: pochi tag iniziali, gerarchia estendibile dagli utenti | Professoressa |
| 09/10/2026 | Livelli: solo scolastici di base, senza scuola dell'infanzia | Andrea |
| 09/10/2026 | Anno minimo di pubblicazione: 1940 | Andrea |
| 09/10/2026 | Duplicati: ISBN, oppure titolo + autori + anno se l'ISBN manca | Andrea |
| 09/10/2026 | Eliminazione dei libri: modificatori e amministratori, con conferma | Andrea |
| 09/10/2026 | Tag: i modificatori li aggiungono, solo gli amministratori li rinominano o eliminano | Andrea |
| 09/10/2026 | Login obbligatorio anche per consultare | Andrea |
| 09/10/2026 | Aggiunte ricerca per testo e filtri | Andrea |
| 09/10/2026 | Obbligatori: titolo, autori, anno, almeno una categoria | Andrea |
| 09/10/2026 | Campi aggiuntivi: lingua e note | Andrea |
| 09/10/2026 | Duplicati (modifica della decisione precedente): stesso ISBN → salvataggio bloccato; stesso titolo + autori + anno, con almeno uno dei due libri senza ISBN → avviso e l'utente decide. Titoli confrontati ignorando maiuscole, accenti e punteggiatura; l'ordine degli autori non conta | Andrea |
| 09/10/2026 | ISBN: ammessa la X finale nell'ISBN-10; salvato sempre come ISBN-13 | Andrea |
| 09/10/2026 | Autori: gli enti (es. Microsoft) si scrivono nel campo cognome; stesso nome e cognome = stessa persona (lo stesso vale per editori e donatori) | Andrea |
| 09/10/2026 | Elenchi di autori, editori e donatori: gestione (rinomina, unione delle voci doppie) solo per l'amministratore, a bassa priorità; le voci senza libri si tengono | Andrea |
| 09/10/2026 | Tag: l'amministratore può spostare un tag sotto un altro padre, senza creare cicli | Andrea |
| 09/10/2026 | Tag: un tag con sotto-tag non può essere eliminato | Andrea |
| 09/10/2026 | Tag: a un libro si possono assegnare insieme un tag e un suo sotto-tag | Andrea |
| 09/10/2026 | Nessun campo numerico aggiuntivo (es. edizione, numero di pagine) | Andrea |
| 09/10/2026 | Utenti: campo "attivo" per disattivarli senza eliminarli | Andrea |
| 09/10/2026 | Libri: registrare data di inserimento, data di ultima modifica e gli utenti che le hanno fatte | Andrea |
| 09/10/2026 | Nomi di tabelle e campi del database in inglese | Andrea |
| 09/10/2026 | Elenchi (modifica della decisione precedente): un autore, editore o donatore rimasto senza libri viene eliminato automaticamente | Andrea |
| 09/10/2026 | Utenti: l'ultimo amministratore attivo non può essere eliminato, disattivato né cambiato di ruolo | Andrea |
| 09/10/2026 | Dettaglio del libro: in fondo si mostrano chi l'ha inserito e quando, chi l'ha modificato per ultimo e quando | Andrea |
| 09/10/2026 | Utenti: l'amministratore può eliminare un utente solo se non compare in nessun libro (né come chi l'ha inserito né come ultimo a modificarlo); gli altri si possono solo disattivare | Andrea |
| 09/10/2026 | Nessuno storico delle modifiche dei libri: si conserva solo l'ultima. Di conseguenza un utente si può eliminare se non risulta come autore dell'inserimento o dell'ultima modifica di nessun libro presente nel catalogo | Andrea |
| 09/10/2026 | Utenti: un amministratore non può eliminare, disattivare né cambiare il ruolo del proprio account; deve farlo un altro amministratore | Andrea |
| 09/10/2026 | Password: ogni utente può cambiare la propria; l'amministratore può reimpostare quella di un altro utente | Andrea |
| 09/10/2026 | Password: almeno 8 caratteri, con almeno una maiuscola, una minuscola, un numero e un carattere speciale | Andrea |
| 09/10/2026 | Password: dopo una reimpostazione l'utente non è obbligato a cambiarla | Andrea |
| 12/10/2026 | Consultazione libera (modifica della decisione "Login obbligatorio anche per consultare"): chi non ha fatto il login (visitatore) può consultare, cercare, filtrare, ordinare ed esportare il catalogo e vedere il dettaglio dei libri; il login serve solo a modificatori e amministratori | Andrea |
| 12/10/2026 | Ruoli: eliminato il ruolo visualizzatore; i ruoli degli utenti sono solo modificatore e amministratore | Andrea |
| 12/10/2026 | Dati visibili ai visitatori: per ora tutti (chi ha inserito e modificato il libro, donatore, note), anche nell'esportazione; i dati di inserimento e ultima modifica sono nel file Excel ma non nel PDF (precisazione del 13/10/2026); da rivedere se diventa un problema (sezione 9) | Andrea |
| 12/10/2026 | Utente disattivato mentre è collegato: la sessione viene chiusa e torna visitatore | Andrea |
| 12/10/2026 | Sicurezza: i permessi si controllano sul server a ogni richiesta (RNF-03) | Andrea |
| 12/10/2026 | Catalogo: colonne titolo, autori, anno, editore, categorie, livelli, donatore; ISBN, lingua e note solo nel dettaglio (RF-02) | Andrea |
| 12/10/2026 | Catalogo diviso in pagine da 25 libri (RF-02) | Andrea |
| 12/10/2026 | Esportazione Excel e PDF: tutti i campi del libro (anche ISBN, lingua, note) e tutti i libri trovati, non solo la pagina aperta, rispettando ricerca, filtri e ordinamento (RF-09, RF-10) | Andrea |
| 12/10/2026 | Tag: il modificatore può aggiungerli sia dal modulo del libro sia dalla schermata di gestione dei tag (RT-01) | Andrea |
| 12/10/2026 | "Modifica" ed "Elimina" di un libro solo nella pagina di dettaglio, non nelle righe del catalogo | Andrea |
| 12/10/2026 | Ogni nuova password (cambio, creazione utente, reimpostazione) si scrive due volte per conferma | Andrea |
| 12/10/2026 | Dopo il salvataggio di un libro si va al suo dettaglio, con il messaggio "Libro salvato." | Andrea |
| 12/10/2026 | Chi apre una pagina che non può vedere riceve una pagina di errore con i link "Accedi" o "Torna al catalogo" (RNF-03) | Andrea |
| 12/10/2026 | Richiesta di conferma anche per eliminare un tag, eliminare o disattivare un utente, unire due voci degli elenchi; non per il cambio di ruolo | Andrea |
| 13/10/2026 | Cambio della propria password: la nuova deve essere diversa da quella attuale (CD-08) | Andrea |
| 13/10/2026 | Username: da 3 a 50 caratteri; solo lettere senza accenti, numeri, punto, trattino e trattino basso; salvato sempre in minuscolo (CD-09) | Andrea |
| 13/10/2026 | Login: lo username scritto viene trasformato in minuscolo, maiuscole e minuscole non contano (CD-09) | Andrea |
| 13/10/2026 | La regola "niente JavaScript" vale solo per i mockup: nell'applicazione JavaScript si può usare, e i requisiti non riportano limiti che derivano da quella regola | Andrea |
| 13/10/2026 | Dettaglio del libro: autori con il nome per esteso; ISBN nella forma ISBN-13 salvata, senza trattini; campi facoltativi vuoti mostrati come "—"; "Ultima modifica di …" compare solo se il libro è stato modificato dopo l'inserimento (RF-14) | Andrea |
| 13/10/2026 | Modulo del libro: suggerimenti sulle voci già presenti per il cognome degli autori, l'editore e il donatore; con un solo autore "Rimuovi" è disattivato; nota "Solo cifre, dal 1940 al 2026" sotto l'anno e nota sui sotto-tag sotto le categorie; messaggi "Ogni autore deve avere il cognome." e, sotto il campo ISBN, "ISBN già presente nel catalogo." (CD-04, CD-05) | Andrea |
| 13/10/2026 | Moduli con errori: riepilogo in cima e messaggio sotto ogni campo sbagliato; i dati scritti restano, tranne le password, che vanno riscritte | Andrea |
| 13/10/2026 | Cambio della propria password: dopo il cambio l'utente resta collegato; "Annulla" torna al catalogo (RF-19) | Andrea |
| 13/10/2026 | Tag: in ogni sezione (categorie, livelli) un modulo "Aggiungi" senza il campo Tipo; accanto a ogni tag il numero dei libri a cui è assegnato direttamente; nel menu "Sposta" mancano il tag stesso e i suoi sotto-tag; "Elimina" sempre attivo, con il messaggio di rifiuto per i tag con libri o sotto-tag; "Rinomina" con "Salva" e "Annulla" (RT-01…RT-06) | Andrea |
| 13/10/2026 | Tag: un solo testo per il nome già usato, nel modulo del libro e nella gestione dei tag: "Esiste già un tag «Python» sotto «Programmazione»." (per i tag principali: "… tra i tag principali.") | Andrea |
| 13/10/2026 | Utenti: nel modulo del nuovo utente nessun ruolo è preselezionato; se un utente non si può eliminare, il messaggio offre "Disattiva" (con conferma) e "Annulla" (RF-11, RF-17) | Andrea |
| 13/10/2026 | Utenti: la password si può reimpostare anche a un utente disattivato (RF-20) | Andrea |
| 13/10/2026 | Elenchi: autori divisi in pagine da 25; l'unione si fa in due passi (scelta della voce da tenere, poi conferma); il campo "Voce da tenere" ha i suggerimenti mentre si scrive; se una rinomina usa un nome già esistente si propone l'unione, con una seconda conferma perché l'unione non si può annullare (RF-12) | Andrea |
| 13/10/2026 | Login: se si arriva dalla pagina di accesso negato, dopo il login si torna alla pagina che si voleva aprire (RF-01) | Andrea |
| 13/10/2026 | Pagine di errore: oltre ad "Accesso negato" e "Libro non trovato", una pagina "Pagina non trovata" per gli indirizzi sbagliati (D-07) | Andrea |
| 13/10/2026 | PDF esportato: in cima titolo, data e ora dell'esportazione, ricerca e filtri applicati; tabella con tutti i campi del libro; numero di pagina in fondo. Il file Excel ha le stesse colonne nello stesso ordine, più in fondo "Inserito da", "Inserito il", "Ultima modifica di" e "Ultima modifica il"; il PDF non le ha, per restare leggibile su A4. Colonne elencate in mockup/LEGGIMI.md (RF-09, RF-10) | Andrea |
| 13/10/2026 | Ogni operazione che va a buon fine mostra un messaggio di conferma (RNF-04); nei mockup ogni operazione ha la sua variante con il messaggio, compresi login e logout | Andrea |
| 13/10/2026 | Testi dell'interfaccia con linguaggio neutro rispetto al genere (RNF-05); dopo il logout: "Disconnessione effettuata: ora stai consultando il catalogo come visitatore." | Andrea |
| 13/10/2026 | I messaggi sulle operazioni sugli utenti nominano l'utente (es. "Utente «sara» disattivato.", "Ruolo di «giulia» cambiato in amministratore.") | Andrea |

Le voci segnate *(proposta)* nel documento sono scelte ragionevoli non ancora
confermate: si possono cambiare senza problemi.

## 9. Punti da rivedere

Scelte accettate per ora, ma da riconsiderare se creano problemi. Nascono dalla
consultazione libera senza login (12/10/2026): dati che prima vedevano solo gli
utenti registrati ora sono visibili a chiunque.

| # | Punto | Dove incide |
|---|-------|-------------|
| PR-01 | In fondo al dettaglio del libro e nel file Excel esportato chiunque vede lo username di chi ha inserito il libro e di chi l'ha modificato per ultimo. Si potrebbe mostrarli solo agli utenti collegati. | RF-14, RF-02, RF-09 |
| PR-02 | Il nome del donatore, spesso un privato, è consultabile, filtrabile ed esportabile da chiunque. Si potrebbe chiedere il consenso al donatore o nasconderlo ai visitatori. | Sezione 3, RF-05, RF-09, RF-10 |
| PR-03 | Le note sono testo libero e potrebbero contenere informazioni interne (es. "copia rovinata, in deposito"), ma sono visibili a tutti. | Sezione 3, RF-02 |
| PR-04 | Chiunque può esportare l'intero catalogo in Excel e PDF, con tutti i campi del libro (comprese le note) e, nel file Excel, chi ha inserito e modificato ogni libro. Si potrebbero escludere alcuni campi per i visitatori. | RF-09, RF-10 |

Il peso di questi punti dipende anche da dove sarà pubblicata l'applicazione
(su Internet o solo sulla rete della biblioteca), che non è ancora deciso.

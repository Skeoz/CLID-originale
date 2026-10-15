# Requisiti

**Versione 17** (15 ottobre 2026) — riscrittura nella forma, contenuto
invariato; il registro delle decisioni è passato in [`decisioni.md`](decisioni.md).
Le versioni precedenti sono descritte in fondo (Storico delle versioni).

**Fonti:** appunti del primo colloquio (ottobre 2026), risposte della
professoressa su Teams (9 ottobre 2026), decisioni prese da me
(registro in [`decisioni.md`](decisioni.md)).

**Convenzioni**

- "Utente" indica sempre un utente registrato (modificatore o amministratore);
  "visitatore" chi consulta senza login.
- *(proposta)*: scelta ragionevole non ancora confermata, che si può cambiare
  senza problemi.

## 1. Obiettivo

Una web application per catalogare i libri di informatica posseduti da una
biblioteca, in modo da poterli consultare, cercare, tenere aggiornati ed esportare.

## 2. Utenti e ruoli

Il catalogo si consulta **liberamente, senza login**. Chi lo usa senza login è
un **visitatore**: non ha un account e non è registrato nell'applicazione.
Il login serve solo a chi modifica il catalogo o gestisce l'applicazione: gli
utenti registrati hanno il ruolo di **modificatore** o di **amministratore**.

| Chi | Login | Cosa può fare |
|-----|:-----:|---------------|
| Visitatore | no | Consultare, cercare, filtrare, ordinare ed esportare il catalogo; vedere il dettaglio dei libri |
| Modificatore | sì | Come il visitatore, più: aggiungere, modificare ed eliminare libri; aggiungere nuovi tag; cambiare la propria password |
| Amministratore | sì | Come il modificatore, più: gestire utenti e ruoli; reimpostare le password degli altri utenti; rinominare, spostare ed eliminare i tag; gestire gli elenchi di autori, editori e donatori |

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

In più l'applicazione registra in automatico la data di inserimento, la data
dell'ultima modifica e gli utenti che le hanno fatte (RF-14).

## 4. Tag: categorie e livelli di istruzione

Categorie e livelli di istruzione sono **due gerarchie di tag** separate: ogni
tag può avere dei sotto-tag. All'inizio i tag sono pochissimi; poi gli utenti
possono estendere le gerarchie.

- **Categorie iniziali** *(proposta)*: Programmazione, Basi di dati, Reti,
  Sistemi operativi, Architettura degli elaboratori.
- **Livelli iniziali:** Scuola primaria, Scuola secondaria di primo grado,
  Scuola secondaria di secondo grado, Università. La scuola dell'infanzia non
  è prevista. Esempi di estensioni: sotto "Scuola secondaria di secondo grado"
  → Liceo, Istituto tecnico, Istituto professionale; nuovi livelli come ITS
  Academy o IeFP.

| ID | Requisito |
|----|-----------|
| RT-01 | Modificatori e amministratori possono aggiungere un nuovo tag, come tag principale o come sotto-tag di uno esistente. |
| RT-02 | Solo gli amministratori possono rinominare, spostare o eliminare un tag. |
| RT-03 | Un tag assegnato ad almeno un libro non può essere eliminato *(proposta)*: prima va tolto dai libri. |
| RT-04 | Filtrando per un tag si vedono anche i libri dei suoi sotto-tag *(proposta)*: es. filtrando "Programmazione" compaiono anche i libri di "Programmazione → Python". |
| RT-05 | Gli amministratori possono spostare un tag sotto un altro tag dello stesso tipo, oppure renderlo tag principale *(proposta)*; il tag si sposta con tutti i suoi sotto-tag. Lo spostamento è rifiutato se crea un ciclo, cioè se il nuovo padre è il tag stesso o uno dei suoi sotto-tag. |
| RT-06 | Un tag che ha dei sotto-tag non può essere eliminato: prima vanno spostati o eliminati i sotto-tag. |

## 5. Requisiti funzionali

I requisiti sono raggruppati per argomento; i codici restano quelli di sempre.

### 5.1 Accesso

| ID | Requisito |
|----|-----------|
| RF-01 | Il catalogo si consulta senza login (RF-02…RF-05, RF-09, RF-10). Modificatori e amministratori accedono con le loro credenziali; ciò che possono fare dipende dal ruolo. Al login si arriva da un link "Accedi" nell'intestazione del catalogo; dopo il logout si torna al catalogo come visitatore *(proposta)*. Se si arriva al login dalla pagina di accesso negato (una pagina riservata aperta senza login), dopo il login si torna alla pagina che si voleva aprire. |

### 5.2 Consultazione ed esportazione — per tutti, anche i visitatori senza login

| ID | Requisito |
|----|-----------|
| RF-02 | Vedere l'elenco dei libri e il dettaglio di ogni libro. L'elenco ha le colonne titolo, autori, anno, editore, categorie, livelli di istruzione e donatore, ed è diviso in pagine da 25 libri; ISBN, lingua e note si vedono nel dettaglio. |
| RF-03 | Ordinare l'elenco per qualsiasi colonna. |
| RF-04 | Cercare per testo in titolo, autori e ISBN. |
| RF-05 | Filtrare l'elenco per categoria, livello di istruzione, donatore e anno (o intervallo di anni). |
| RF-09 | Esportare in **Excel** i libri dell'elenco: con ricerca, filtri e ordinamento attivi; **tutti i libri trovati**, non solo quelli della pagina aperta; **tutti i campi del libro** (sezione 3), anche quelli che nell'elenco non sono colonne (ISBN, lingua, note). In fondo il file ha anche le colonne "Inserito da", "Inserito il", "Ultima modifica di" e "Ultima modifica il" (RF-14). |
| RF-10 | Esportare in **PDF** i libri dell'elenco, con le stesse regole di RF-09 (ricerca, filtri e ordinamento attivi, tutti i libri trovati, tutti i campi del libro). A differenza del file Excel, il PDF **non** contiene i dati di inserimento e ultima modifica, per restare leggibile su un foglio A4. |

### 5.3 Libri — modificatori e amministratori

| ID | Requisito |
|----|-----------|
| RF-06 | Aggiungere un libro. |
| RF-07 | Modificare un libro esistente. |
| RF-08 | Eliminare un libro, dopo una richiesta di conferma. |
| RF-14 | Per ogni libro l'applicazione registra data e ora di inserimento, data e ora dell'ultima modifica e gli utenti che hanno fatto le due operazioni. Il dettaglio del libro le mostra in fondo: chi ha inserito il libro e quando, chi lo ha modificato per ultimo e quando. |

### 5.4 Elenchi di autori, editori e donatori

| ID | Requisito |
|----|-----------|
| RF-12 | Gli amministratori possono gestire gli elenchi di autori, editori e donatori: rinominare una voce e unire due voci doppie (es. "Prentice Hall" e "Prentice-Hall"). *Bassa priorità.* |
| RF-16 | Un autore, un editore o un donatore che resta senza libri (perché un libro è stato eliminato o modificato) viene eliminato automaticamente. |

### 5.5 Utenti e password

| ID | Requisito |
|----|-----------|
| RF-11 | Gli amministratori possono creare utenti e assegnare loro un ruolo. |
| RF-13 | Gli amministratori possono disattivare un utente (e riattivarlo). Un utente disattivato non può più fare il login, ma resta registrato e può consultare il catalogo come visitatore. Se viene disattivato mentre è collegato, alla richiesta successiva la sua sessione viene chiusa e un messaggio lo avvisa che l'account è stato disattivato *(proposta)*. |
| RF-15 | Deve esserci sempre almeno un amministratore attivo: l'ultimo amministratore attivo non può essere eliminato, disattivato né cambiato di ruolo. |
| RF-17 | Gli amministratori possono eliminare un utente solo se non risulta come autore dell'inserimento o dell'ultima modifica di nessun libro presente nel catalogo (RF-14); gli altri utenti si possono solo disattivare (RF-13). Valgono sempre RF-15 e RF-18. Non c'è uno storico delle modifiche, quindi conta solo chi ha fatto l'*ultima* modifica di un libro (vedi `decisioni.md`, 09/10/2026). |
| RF-18 | Un amministratore non può eliminare, disattivare né cambiare il ruolo del proprio account: deve farlo un altro amministratore. |
| RF-19 | Ogni utente, modificatore o amministratore, può cambiare la propria password. |
| RF-20 | Gli amministratori possono reimpostare la password di un altro utente (per esempio se l'ha dimenticata), anche se l'utente è disattivato. Dopo la reimpostazione l'utente non è obbligato a cambiarla. |

## 6. Controlli sui dati

### 6.1 Libri

| ID | Controllo |
|----|-----------|
| CD-01 | I campi numerici devono contenere numeri interi non negativi. |
| CD-02 | L'anno di pubblicazione non può essere nel futuro. |
| CD-03 | L'anno di pubblicazione non può essere precedente al **1940** (prima dei primi computer elettronici). |
| CD-04 | Un libro non può essere inserito due volte. **Stesso ISBN** di un libro già presente → duplicato certo: il salvataggio viene **bloccato**. **Stesso titolo, stessi autori e stesso anno** di un libro già presente, con almeno uno dei due libri senza ISBN → possibile duplicato: l'applicazione mostra un **avviso** e l'utente decide se salvare comunque. I titoli si confrontano ignorando maiuscole e minuscole, accenti e punteggiatura; l'ordine degli autori non conta. |
| CD-05 | I campi obbligatori (sezione 3) non possono essere vuoti. |
| CD-06 | Se inserito, l'ISBN deve essere valido: 10 o 13 caratteri (trattini e spazi ammessi; nell'ISBN-10 l'ultimo carattere può essere una X) e cifra di controllo corretta. L'ISBN viene salvato sempre nella forma ISBN-13. |

### 6.2 Utenti

| ID | Controllo |
|----|-----------|
| CD-07 | Ogni nuova password (creazione dell'utente, cambio della propria password, reimpostazione da parte dell'amministratore) deve avere almeno 8 caratteri e contenere almeno una lettera maiuscola, una minuscola, un numero e un carattere speciale. |
| CD-08 | Quando un utente cambia la propria password (RF-19), la nuova deve essere diversa da quella attuale. |
| CD-09 | Lo username deve avere da 3 a 50 caratteri e contenere solo lettere senza accenti, numeri, punto, trattino e trattino basso (niente spazi né lettere accentate). Viene salvato sempre in minuscolo; anche al login lo username scritto viene trasformato in minuscolo, quindi maiuscole e minuscole non contano ("Giulia" accede all'account "giulia"). |

## 7. Requisiti non funzionali

| ID | Requisito |
|----|-----------|
| RNF-01 | L'interfaccia è in italiano. |
| RNF-02 | Tutto il processo di sviluppo è documentato (prompt, tempi, token, risultati). |
| RNF-03 | I permessi sono controllati dal server a ogni richiesta: ogni operazione riservata viene rifiutata se chi la chiede non ha fatto il login o non ha il ruolo necessario, anche quando la richiesta non arriva dall'interfaccia. Nascondere i pulsanti nell'interfaccia non basta. Operazioni riservate: aggiungere, modificare ed eliminare libri; creare, rinominare, spostare ed eliminare tag; gestire gli elenchi di autori, editori e donatori; gestire gli utenti; cambiare o reimpostare una password. |
| RNF-04 | Ogni operazione che va a buon fine mostra all'utente un messaggio di conferma: login e logout; aggiunta, modifica ed eliminazione dei libri; operazioni sui tag, sugli utenti e sugli elenchi; cambio e reimpostazione della password. Per ricerca, filtri, ordinamento ed esportazione fa da conferma il risultato stesso (l'elenco aggiornato o il file scaricato). |
| RNF-05 | I testi dell'interfaccia usano un linguaggio neutro rispetto al genere: ci si rivolge a chi usa l'applicazione senza forme al maschile o al femminile (es. "Disconnessione effettuata" invece di "Sei uscito") e, quando si parla di persone in generale, si usano forme come "chi ha il ruolo di amministratore" invece di "un amministratore". L'accordo con i nomi "utente" e "account" è ammesso (es. "Utente «sara» disattivato."). |

## 8. Decisioni

Il registro delle decisioni, in ordine di data, è in
[`decisioni.md`](decisioni.md). Le nuove decisioni si scrivono lì.

## 9. Punti da rivedere

Scelte accettate per ora, ma da riconsiderare se creano problemi. Nascono dalla
consultazione libera senza login (12/10/2026): dati che prima vedevano solo gli
utenti registrati ora sono visibili a chiunque. Il loro peso dipende anche da
dove sarà pubblicata l'applicazione (su Internet o solo sulla rete della
biblioteca), che non è ancora deciso.

| # | Punto | Dove incide |
|---|-------|-------------|
| PR-01 | In fondo al dettaglio del libro e nel file Excel esportato chiunque vede lo username di chi ha inserito il libro e di chi l'ha modificato per ultimo. Si potrebbe mostrarli solo agli utenti collegati. | RF-14, RF-02, RF-09 |
| PR-02 | Il nome del donatore, spesso un privato, è consultabile, filtrabile ed esportabile da chiunque. Si potrebbe chiedere il consenso al donatore o nasconderlo ai visitatori. | Sezione 3, RF-05, RF-09, RF-10 |
| PR-03 | Le note sono testo libero e potrebbero contenere informazioni interne (es. "copia rovinata, in deposito"), ma sono visibili a tutti. | Sezione 3, RF-02 |
| PR-04 | Chiunque può esportare l'intero catalogo in Excel e PDF, con tutti i campi del libro (comprese le note) e, nel file Excel, chi ha inserito e modificato ogni libro. Si potrebbero escludere alcuni campi per i visitatori. | RF-09, RF-10 |

---

## Storico delle versioni

| Versione | Data | Cosa è cambiato |
|----------|------|-----------------|
| 17 | 15/10/2026 | Riscrittura nella forma, contenuto invariato: requisiti funzionali e controlli raggruppati per argomento; registro delle decisioni spostato in `decisioni.md` |
| 16 | 13/10/2026 | Nuovo RNF-05 (linguaggio neutro rispetto al genere nei testi dell'interfaccia); i messaggi sulle operazioni sugli utenti nominano l'utente |
| 15 | 13/10/2026 | Nuovo RNF-04 (messaggio di conferma per ogni operazione riuscita); il file Excel contiene anche i dati di inserimento e ultima modifica, il PDF no (RF-09, RF-10) |
| 14 | 13/10/2026 | Dopo la revisione dei mockup: ritorno alla pagina richiesta dopo il login (RF-01), reimpostazione della password anche per gli utenti disattivati (RF-20), decisioni sui mockup nel registro |
| 13 | 13/10/2026 | CD-09: al login lo username scritto viene trasformato in minuscolo |
| 12 | 13/10/2026 | Nuovo CD-09 sulle regole dello username |
| 11 | 13/10/2026 | Nuovo CD-08: cambiando la propria password, la nuova deve essere diversa da quella attuale |
| 10 | 12/10/2026 | Decisioni sull'interfaccia prese con l'elenco delle schermate (`mockup/LEGGIMI.md`), paginazione del catalogo, contenuto dell'esportazione (RF-09, RF-10) e altre scelte nel registro delle decisioni |

# Modello logico dei dati

Stato: **versione 11** (13 ottobre 2026), aggiunto il controllo CD-09 sulle
regole dello username (lunghezza, caratteri ammessi, salvato in minuscolo).
Basata su `requisiti.md` versione 12. Nessuna entità né campo nuovo.
Versione 10 (13 ottobre 2026): aggiunto il controllo CD-08, nel cambio della
propria password la nuova deve essere diversa da quella attuale.
Versione 9 (12 ottobre 2026): nuova gestione dei ruoli, eliminato il ruolo
visualizzatore; i ruoli sono solo modificatore e amministratore.

Questo è il modello **logico**: descrive entità, campi, relazioni e vincoli in
modo valido per un qualsiasi database relazionale. Il database concreto e i tipi
di dato esatti si sceglieranno dopo.

Scelte di partenza:

1. L'autore ha **nome e cognome** in due campi separati. Gli enti (es. Microsoft)
   si scrivono nel campo cognome.
2. **Editore** e **donatore** sono entità separate (elenchi riutilizzabili), non testo libero nel libro.
3. **Categorie e livelli di istruzione** sono un'unica entità **Tag**, con un campo `tipo`
   (categoria / livello) e un riferimento al tag padre per la gerarchia.
4. La **lingua** è un elenco fisso: italiano, inglese, francese, tedesco, spagnolo, altro.

Convenzioni usate nel documento:

- Il documento è in italiano, ma **i nomi di tabelle e campi sono in inglese**,
  come il codice. Ogni entità e ogni campo riporta accanto il nome inglese
  (es. Libro → `books`, Titolo → `title`).
- Nomi delle tabelle: in inglese, al plurale, in minuscolo con il trattino basso
  (`books`, `book_authors`). Il plurale evita anche `user`, che è una parola
  riservata in diversi database.
- Ogni entità ha un campo `id`: un intero generato automaticamente dal database,
  che identifica la riga e non ha significato per l'utente.
- "riferimento → X" indica una chiave esterna verso l'entità X.
- Anche i valori dei campi a elenco sono salvati in inglese (es. `category`,
  `admin`); l'interfaccia li mostra in italiano.
- Le lunghezze massime dei testi sono indicative.

---

## 1. Entità

### 1.1 Libro (`books`)

Un libro del catalogo. La biblioteca ha una sola copia di ogni libro, quindi una
riga di Libro corrisponde a un oggetto fisico.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Titolo | `title` | testo (max 300) | sì | Titolo del libro, come scritto in copertina |
| Anno di pubblicazione | `publication_year` | intero | sì | Tra 1940 e l'anno corrente (CD-02, CD-03) |
| ISBN | `isbn` | testo (13 caratteri) | no | ISBN **normalizzato**: sempre nella forma ISBN-13, solo cifre, senza trattini né spazi (vedi §3, CD-06). Unico nel catalogo |
| Lingua | `language` | valore da elenco | no | Vedi la tabella delle lingue qui sotto |
| Note | `notes` | testo lungo | no | Testo libero |
| Editore | `publisher_id` | riferimento → Editore | no | Editore del libro; vuoto se non noto |
| Donatore | `donor_id` | riferimento → Donatore | no | Chi ha donato il libro; vuoto se il libro non è stato donato |
| Data di inserimento | `created_at` | data e ora | sì | Quando il libro è stato aggiunto al catalogo. Impostata dall'applicazione, non modificabile |
| Inserito da | `created_by` | riferimento → Utente | sì | L'utente che ha aggiunto il libro. Impostato dall'applicazione, non modificabile |
| Data di ultima modifica | `updated_at` | data e ora | sì | Quando il libro è stato modificato l'ultima volta. All'inserimento è uguale alla data di inserimento |
| Modificato da | `updated_by` | riferimento → Utente | sì | L'utente che ha fatto l'ultima modifica. All'inserimento è uguale a chi ha inserito il libro |

Autori, categorie e livelli di istruzione non sono campi del libro: sono
collegati tramite le tabelle LibroAutore e LibroTag (vedi §2).

**Data e autore delle modifiche** (RF-14). Contano come modifica tutti i
salvataggi fatti dalla schermata di modifica del libro (RF-07), compresi i
cambi di autori, categorie e livelli. Le operazioni dell'amministratore sugli
elenchi (rinominare o unire autori, editori, donatori, §1.9) e sui tag non
cambiano `updated_at` e `updated_by` dei libri coinvolti.

In fondo alla pagina di dettaglio del libro (RF-02) l'applicazione mostra chi
ha inserito il libro e quando, e chi lo ha modificato per ultimo e quando
(es. "Inserito da giulia il 12/10/2026 alle 10:15 — Ultima modifica di andrea
il 14/10/2026 alle 16:40"). L'utente è indicato con il suo `username`.
Per ora queste informazioni sono visibili anche ai visitatori senza login: è
uno dei punti da rivedere (`requisiti.md`, sezione 9, PR-01).

**Valori ammessi per la lingua** — i codici sono quelli dello standard ISO 639-1:

| Valore salvato | Mostrato come |
|----------------|---------------|
| `it` | italiano |
| `en` | inglese |
| `fr` | francese |
| `de` | tedesco |
| `es` | spagnolo |
| `other` | altro |

### 1.2 Autore (`authors`)

Elenco degli autori, condiviso fra tutti i libri: lo stesso autore viene
registrato una sola volta e collegato a tutti i suoi libri.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `first_name` | testo (max 100) | no | Nome di battesimo, eventualmente con iniziali (es. "Brian W."). Vuoto per gli autori noti con un solo nome e per gli enti |
| Cognome | `last_name` | testo (max 100) | sì | Cognome dell'autore, oppure nome unico o nome dell'ente (es. "Microsoft") |

La coppia nome + cognome è unica, senza distinguere maiuscole e minuscole:
non possono esistere due righe "Dennis M. Ritchie" e "dennis m. ritchie".
Due autori con lo stesso nome e cognome sono considerati la stessa persona.
La regola vale anche per gli autori senza nome: non possono esistere due righe
con nome vuoto e cognome "Microsoft". Come si garantisce, visto che
`first_name` può essere vuoto (NULL), è spiegato in §3, "Autori: stesso nome e
cognome".

Un autore esiste solo se è collegato ad almeno un libro: quando resta senza
libri viene eliminato automaticamente (§1.9). Lo stesso vale per editori e donatori.

### 1.3 LibroAutore (`book_authors`) — tabella di collegamento

Collega un libro ai suoi autori (relazione molti-a-molti).

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Libro | `book_id` | riferimento → Libro | sì | Il libro |
| Autore | `author_id` | riferimento → Autore | sì | Uno dei suoi autori |
| Posizione | `position` | intero (≥ 1) | sì | Ordine dell'autore nel libro: 1 = primo autore, 2 = secondo… Serve a mostrare gli autori nell'ordine della copertina |

- Chiave primaria: (`book_id`, `author_id`) — lo stesso autore non compare due volte nello stesso libro.
- Unico: (`book_id`, `position`) — due autori dello stesso libro non hanno la stessa posizione.
  È un normale vincolo UNIQUE su due colonne: entrambe sono obbligatorie, quindi
  non c'è il problema dei valori vuoti (NULL) descritto in §3.

### 1.4 Editore (`publishers`)

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `name` | testo (max 200) | sì | Nome dell'editore (es. "Prentice Hall"). Unico, senza distinguere maiuscole e minuscole |

### 1.5 Donatore (`donors`)

Di un donatore si salva solo il nome (decisione della professoressa).

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `name` | testo (max 200) | sì | Nome del donatore, così come va scritto nei ringraziamenti. Unico, senza distinguere maiuscole e minuscole |

### 1.6 Tag (`tags`)

Un'unica entità per le due gerarchie: categorie informatiche e livelli di
istruzione. Il campo `type` dice a quale gerarchia appartiene il tag; il campo
`parent_id` lo collega al tag di livello superiore.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `name` | testo (max 100) | sì | Nome del tag (es. "Programmazione", "Liceo") |
| Tipo | `type` | valore da elenco | sì | `category` (categoria) oppure `level` (livello di istruzione) |
| Padre | `parent_id` | riferimento → Tag | no | Tag padre; vuoto se è un tag principale (radice della gerarchia) |

Regole sulla gerarchia:

- Un sotto-tag ha **lo stesso tipo** del padre: sotto una categoria si possono
  mettere solo categorie, sotto un livello solo livelli.
- Due tag con lo **stesso padre e lo stesso tipo** non possono avere lo stesso
  nome (senza distinguere maiuscole e minuscole). Lo stesso nome è invece
  ammesso sotto padri diversi. La regola vale anche per i **tag principali**,
  che non hanno padre (`parent_id` vuoto): non possono esistere due categorie
  principali chiamate "Reti". Possono invece esistere una categoria principale
  e un livello principale con lo stesso nome, perché il tipo è diverso.
- Come il database garantisce queste due regole, anche quando `parent_id` è
  vuoto (NULL), è spiegato in §3, "Tag: nome unico tra i fratelli e stesso
  tipo del padre".
- L'amministratore può **spostare** un tag sotto un altro padre dello stesso
  tipo, oppure renderlo tag principale (RT-05). Lo spostamento porta con sé
  tutti i sotto-tag. Non è permesso creare un **ciclo**: il nuovo padre non può
  essere il tag stesso né uno dei suoi discendenti (vedi §3).
- A un libro si possono assegnare insieme un tag e un suo sotto-tag (es.
  "Programmazione" e "Programmazione → Linguaggio C").

Tag iniziali (sezione 4 di `requisiti.md`):

| Tipo | Tag principali |
|------|----------------|
| `category` | Programmazione, Basi di dati, Reti, Sistemi operativi, Architettura degli elaboratori |
| `level` | Scuola primaria, Scuola secondaria di primo grado, Scuola secondaria di secondo grado, Università |

### 1.7 LibroTag (`book_tags`) — tabella di collegamento

Collega un libro ai suoi tag, sia categorie sia livelli (relazione molti-a-molti).
Non serve un campo per distinguere categorie e livelli: lo dice il `type` del tag.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Libro | `book_id` | riferimento → Libro | sì | Il libro |
| Tag | `tag_id` | riferimento → Tag | sì | Una categoria o un livello assegnato al libro |

- Chiave primaria: (`book_id`, `tag_id`) — lo stesso tag non è assegnato due volte allo stesso libro.

### 1.8 Utente (`users`)

Le persone che accedono all'applicazione con il login: modificatori e
amministratori (RF-01, RF-11, RF-13, RF-15, RF-17, RF-18, RF-19, RF-20).
I visitatori consultano il catalogo senza login: non hanno un account e non
sono registrati nel database.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Username | `username` | testo (da 3 a 50 caratteri) | sì | Nome con cui l'utente accede. Solo lettere senza accenti, numeri, punto, trattino e trattino basso; salvato sempre in minuscolo, quindi unico senza distinguere maiuscole e minuscole (CD-09) |
| Password | `password_hash` | testo | sì | Impronta (hash) della password. La password **non** viene mai salvata in chiaro |
| Ruolo | `role` | valore da elenco | sì | `editor` (modificatore) oppure `admin` (amministratore) |
| Attivo | `is_active` | sì/no (booleano) | sì | Se è "no", l'utente non può più accedere ma resta registrato. Alla creazione vale "sì" |

Ogni utente ha un solo ruolo. Poiché i ruoli sono due e fissi, il ruolo è un
valore da elenco e non un'entità separata.

Un utente disattivato resta nel database, così i libri che ha inserito o
modificato continuano a mostrare chi lo ha fatto (`created_by`, `updated_by`).

**Eliminazione di un utente** (RF-17). Un utente si può eliminare solo se
non risulta come autore dell'inserimento (`created_by`) o dell'ultima modifica
(`updated_by`) di nessun libro presente nel catalogo. Tutti gli altri utenti si
possono solo disattivare (RF-13).

> **Limite noto — nessuno storico delle modifiche.** Di ogni libro si conserva
> solo l'**ultima** modifica, non l'elenco di tutte le modifiche. Quindi la
> regola guarda solo ai riferimenti presenti *oggi* nel catalogo:
>
> - un utente che ha modificato un libro, poi modificato di nuovo da un altro
>   utente, non risulta più in quel libro;
> - un utente che ha inserito o modificato libri poi eliminati non risulta più
>   in quei libri.
>
> In entrambi i casi l'utente si può eliminare, anche se in passato ha lavorato
> sul catalogo. Per tenere traccia di ogni modifica servirebbe uno storico
> completo (una tabella in più); è stato deciso di non farlo (registro delle
> decisioni, 09/10/2026).

**Ultimo amministratore** (RF-15). Deve esistere sempre almeno un utente con
ruolo `admin` e `is_active` = "sì". Per questo l'ultimo amministratore attivo
non può essere eliminato, disattivato né cambiato di ruolo (vedi §3).

**Azioni sul proprio account** (RF-18). Un amministratore non può eliminare,
disattivare né cambiare il ruolo del proprio account: deve farlo un altro
amministratore. Questo evita, per esempio, che un amministratore si tolga per
errore i permessi mentre sta lavorando.

**Password** (RF-19, RF-20). Non servono campi nuovi: entrambe le operazioni
sostituiscono il valore di `password_hash` con l'hash della nuova password.

- **Cambio della propria password** (RF-19): qualsiasi utente collegato, di
  qualsiasi ruolo, sceglie una nuova password per il proprio account.
- **Reimpostazione da parte dell'amministratore** (RF-20): l'amministratore
  assegna una nuova password a un **altro** utente, per esempio se l'ha
  dimenticata. Per il proprio account l'amministratore usa il cambio della
  propria password (RF-19), come tutti. Dopo una reimpostazione l'utente
  **non** è obbligato a cambiare la password al primo accesso, quindi non serve
  un campo per segnalarlo.

In tutti i casi (creazione dell'utente, cambio, reimpostazione) la nuova
password deve rispettare le regole di CD-07 (vedi §3). Nel cambio della
propria password (RF-19) deve anche essere diversa da quella attuale (CD-08).

### 1.9 Elenchi di autori, editori e donatori (RF-12, RF-16)

Non è un'entità, ma il modo in cui si gestiscono le voci di Autore, Editore e
Donatore.

**Eliminazione automatica delle voci senza libri** (RF-16). Una voce che resta
senza libri collegati viene eliminata automaticamente. Può succedere quando:

- si **elimina un libro** (RF-08): i suoi autori, il suo editore e il suo
  donatore possono restare senza altri libri;
- si **modifica un libro** (RF-07) togliendo un autore o cambiando editore o
  donatore: la voce tolta può restare senza libri.

Lo fa l'**applicazione**, nella stessa transazione del salvataggio o
dell'eliminazione del libro: prima di salvare si ricorda le voci collegate al
libro (autori, editore, donatore); dopo il salvataggio, per ognuna che non è
più collegata al libro, controlla se ha ancora altri libri e, se non ne ha, la
elimina. Se il salvataggio fallisce, la transazione viene annullata e non si
elimina nulla.

Il database non fa questa pulizia da solo: servirebbero dei trigger, che si
scrivono in modo diverso in ogni database. Le chiavi esterne restano comunque
"senza cascata", quindi il database impedisce di eliminare per errore una voce
ancora collegata a un libro.

Conseguenza: nella schermata di gestione degli elenchi ogni voce ha almeno un
libro, e chi inserisce un libro vede nei suggerimenti solo voci in uso.

**Schermata di gestione** (RF-12). Riservata all'amministratore, a bassa
priorità.

- **Rinominare** una voce: si cambia il nome nella sua riga; tutti i libri
  collegati mostrano subito il nome nuovo. Se il nome nuovo coincide con quello
  di un'altra voce già esistente, l'applicazione propone di **unire** le due voci.
- **Unire** due voci doppie (es. "Prentice Hall" e "Prentice-Hall"):
  l'amministratore sceglie la voce da tenere e quella da eliminare; in un'unica
  transazione:
  - **editori e donatori**: nei libri, `publisher_id` (o `donor_id`) della voce
    da eliminare viene sostituito con quello della voce da tenere; poi la voce
    doppia viene eliminata;
  - **autori**: in `book_authors`, `author_id` della voce da eliminare viene
    sostituito con quello della voce da tenere. Se un libro aveva già **entrambi**
    gli autori, la riga doppia viene eliminata e le posizioni degli autori
    restanti vengono rinumerate (1, 2, 3…). Poi la voce doppia viene eliminata.

---

## 2. Relazioni

| Relazione | Cardinalità | Come si realizza |
|-----------|-------------|------------------|
| Libro — Autore | **molti-a-molti**: un libro ha uno o più autori; un autore ha scritto uno o più libri del catalogo (senza libri viene eliminato, RF-16) | Tabella di collegamento **`book_authors`** (con l'ordine degli autori) |
| Libro — Tag | **molti-a-molti**: un libro ha una o più categorie e zero o più livelli; un tag può essere assegnato a zero o più libri | Tabella di collegamento **`book_tags`** |
| Editore — Libro | **uno-a-molti**: un editore ha uno o più libri nel catalogo (senza libri viene eliminato, RF-16); un libro ha al massimo un editore | Campo `publisher_id` in `books` (facoltativo) |
| Donatore — Libro | **uno-a-molti**: un donatore ha donato uno o più libri del catalogo (senza libri viene eliminato, RF-16); un libro ha al massimo un donatore | Campo `donor_id` in `books` (facoltativo) |
| Tag — Tag (padre/figli) | **uno-a-molti** sulla stessa entità: un tag ha zero o più sotto-tag; un sotto-tag ha esattamente un padre | Campo `parent_id` in `tags` (facoltativo) |
| Utente — Libro (inserimento) | **uno-a-molti**: un utente può inserire più libri; ogni libro è stato inserito da un utente | Campo `created_by` in `books` |
| Utente — Libro (ultima modifica) | **uno-a-molti**: un utente può essere l'ultimo ad aver modificato più libri; ogni libro ha un ultimo modificatore | Campo `updated_by` in `books` |

### Cosa succede quando si elimina qualcosa

| Si elimina… | Effetto |
|-------------|---------|
| un **libro** (RF-08) | Vengono eliminate in automatico anche le sue righe in `book_authors` e `book_tags` (eliminazione a cascata). Autori, editore e donatore che restano senza libri vengono eliminati dall'applicazione (RF-16). I tag restano |
| un **tag** | Bloccato se è assegnato ad almeno un libro (RT-03) o se ha dei sotto-tag (RT-06) |
| un **autore**, un **editore** o un **donatore** | Non c'è un'eliminazione diretta: una voce sparisce quando resta senza libri (RF-16) o quando viene unita a un'altra (§1.9) |
| un **utente** (RF-17) | Permesso solo se l'utente non risulta in `created_by` o `updated_by` di nessun libro presente nel catalogo: lo garantisce il database con le chiavi esterne senza cascata. Altrimenti l'utente si può solo disattivare (RF-13). In ogni caso l'ultimo amministratore attivo non si può eliminare (RF-15) e nessun amministratore può eliminare il proprio account (RF-18) |

---

## 3. Vincoli

Ogni controllo può essere garantito in due punti:

- **dal database**, con vincoli dichiarati nello schema (NOT NULL, UNIQUE, CHECK,
  chiavi esterne). Valgono sempre, qualunque sia il programma che scrive i dati,
  ma possono controllare solo una riga alla volta o relazioni semplici fra tabelle;
- **dall'applicazione**, prima di salvare. Può fare controlli complessi e
  mostrare all'utente un messaggio chiaro in italiano.

Regola generale: l'applicazione controlla **sempre** tutto (per dare messaggi
comprensibili); il database ripete i controlli che sa esprimere, come ultima
rete di sicurezza. Tutti i controlli sui libri valgono sia quando si
**aggiunge** un libro (RF-06) sia quando lo si **modifica** (RF-07).

### Riepilogo

| Controllo | Database | Applicazione |
|-----------|----------|--------------|
| CD-01 Numeri interi non negativi | CHECK su ogni campo numerico | Rifiuta testo, decimali e numeri negativi nel modulo |
| CD-02 Anno non nel futuro | — (non esprimibile in modo portabile) | Controlla `publication_year ≤ anno corrente` |
| CD-03 Anno non prima del 1940 | CHECK `publication_year ≥ 1940` | Stesso controllo, con messaggio |
| CD-04 Duplicati | UNIQUE su `isbn` → **blocco** | Stesso ISBN → blocco; titolo + autori + anno → **avviso** |
| CD-05 Campi obbligatori | NOT NULL + CHECK "non vuoto" | Almeno un autore e almeno una categoria |
| CD-06 ISBN valido | CHECK sulla lunghezza (13) | Formato, cifra di controllo, normalizzazione |
| CD-07 Password robusta | — (il database vede solo l'hash) | Lunghezza minima 8; maiuscola, minuscola, numero, carattere speciale |
| CD-08 Nuova password diversa dall'attuale | — (il database vede solo l'hash) | Nel cambio della propria password, rifiuta una nuova password uguale a quella attuale |
| CD-09 Username valido | CHECK sulla lunghezza (3–50) e CHECK `username = LOWER(username)` | Caratteri ammessi e lunghezza, con messaggio; trasforma lo username in minuscolo prima di salvarlo e al login |
| RT-03 Tag in uso non eliminabile | Chiave esterna senza cascata | Avviso con il numero di libri che lo usano |
| RT-05 Spostamento senza cicli | Stesso tipo del padre (chiave esterna composta) | Controllo dei cicli |
| RT-06 Tag con sotto-tag non eliminabile | Chiave esterna `parent_id` senza cascata | Avviso con il numero di sotto-tag |
| RF-13 Utente disattivato | — | Rifiuta il login se `is_active` è "no"; chiude la sessione se l'utente è già collegato |
| RF-15 Ultimo amministratore | — (coinvolge più righe) | Rifiuta eliminazione, disattivazione e cambio di ruolo dell'ultimo amministratore attivo |
| RF-16 Voci senza libri | Chiavi esterne senza cascata (protezione) | Elimina le voci rimaste senza libri |
| RF-17 Eliminazione di un utente | Chiavi esterne `created_by`, `updated_by` senza cascata | Controlla prima i riferimenti; propone la disattivazione |
| RF-18 Nessuna azione sul proprio account | — (il database non sa chi è collegato) | Rifiuta eliminazione, disattivazione e cambio di ruolo del proprio account |
| RF-19, RF-20 Password | `password_hash` obbligatorio | Salva solo l'hash; chiede la password attuale per il cambio; reimpostazione solo da un amministratore su un altro account |

### CD-01 — Numeri interi non negativi

Nel modello i campi numerici sono `publication_year` (Libro) e `position`
(LibroAutore, gestito dall'applicazione).

- **Database**: i campi sono di tipo intero (quindi niente decimali) e hanno un
  CHECK: `publication_year ≥ 1940` (che implica anche "non negativo", vedi
  CD-03) e `position ≥ 1`.
- **Applicazione**: nel modulo l'anno accetta solo cifre; testo, decimali e
  segno meno vengono rifiutati con un messaggio.
- L'**ISBN non è un numero**, ma un codice: si salva come testo, altrimenti si
  perderebbero gli zeri iniziali.

### CD-02 — Anno non nel futuro

- **Database**: un CHECK che confronta l'anno con la data di oggi non è
  ammesso dallo standard SQL (il risultato cambierebbe nel tempo) e molti
  database lo rifiutano. Quindi **non** si mette nel database.
- **Applicazione**: al salvataggio controlla che `publication_year ≤ anno corrente`.

### CD-03 — Anno non precedente al 1940

- **Database**: CHECK `publication_year ≥ 1940`.
- **Applicazione**: stesso controllo, con un messaggio chiaro
  (es. "L'anno di pubblicazione non può essere precedente al 1940").

### CD-04 — Duplicati

Il controllo ha due livelli di gravità.

**a) Stesso ISBN → duplicato certo, salvataggio bloccato.**

- **Database**: vincolo UNIQUE sul campo `isbn`. Il vincolo ignora i libri
  senza ISBN (i valori vuoti non vengono confrontati fra loro).
- **Applicazione**: prima di salvare cerca un libro con lo stesso ISBN; se c'è,
  blocca il salvataggio e mostra quale libro è già presente.
- Perché il controllo funzioni davvero, l'ISBN va **normalizzato** prima di
  salvarlo (vedi CD-06): così "0-13-110362-8", "0131103628" e
  "978-0-13-110362-7" diventano tutti `9780131103627` e risultano uguali.

**b) Stesso titolo, stessi autori, stesso anno → possibile duplicato, avviso.**

Si applica quando **almeno uno dei due libri** confrontati non ha l'ISBN. Se
entrambi hanno un ISBN, e gli ISBN sono diversi, non c'è avviso (per esempio
due edizioni diverse uscite nello stesso anno).

In questo caso il salvataggio **non** viene bloccato: l'applicazione mostra un
avviso con il libro simile già presente e l'utente sceglie se **salvare
comunque** o annullare. Per questo il controllo è solo dell'**applicazione**:
un vincolo del database potrebbe solo bloccare, non chiedere conferma (e in
ogni caso non saprebbe confrontare dati di più tabelle ignorando accenti e
punteggiatura).

Come funziona il controllo:

1. **Normalizza il titolo**, in quest'ordine:
   - lo trasforma in minuscolo;
   - toglie gli accenti (à → a, è → e, ü → u…);
   - sostituisce ogni segno di punteggiatura (`. , : ; ! ? ' " - ( )` ecc.) con uno spazio;
   - riduce gli spazi multipli a uno solo e toglie quelli all'inizio e alla fine.

   Esempio: "Basi di Dati: Modelli e Linguaggi" e "basi di dati - modelli e
   linguaggi." diventano entrambi `basi di dati modelli e linguaggi`.
2. **Cerca i candidati**: chiede al database i libri con lo stesso anno di
   pubblicazione (escluso il libro stesso, se lo si sta modificando), ne
   normalizza i titoli e tiene quelli con lo stesso titolo normalizzato. La
   normalizzazione si fa nell'applicazione perché togliere accenti e
   punteggiatura non si scrive allo stesso modo in tutti i database; i libri
   di uno stesso anno sono comunque pochi.
3. **Scarta i candidati** in cui entrambi i libri hanno l'ISBN.
4. **Confronta gli autori**: per ogni candidato rimasto, confronta l'**insieme**
   degli id degli autori con quello del libro da salvare. L'ordine degli autori
   non conta. Se gli insiemi sono uguali, è un possibile duplicato.
5. Se c'è almeno un possibile duplicato, mostra l'avviso; altrimenti salva.

Il punto 4 funziona perché gli autori sono un'entità con nome + cognome unici
senza distinguere maiuscole e minuscole (§1.2): chi scrive "kernighan" viene
collegato all'autore già esistente "Kernighan", quindi confrontare gli id
equivale a confrontare i nomi.

Effetto collaterale noto: ignorando la punteggiatura, titoli come
"Programmare in C" e "Programmare in C++" diventano uguali. Se hanno anche gli
stessi autori e lo stesso anno compare un avviso in più, ma l'utente può salvare
comunque, quindi non è un problema.

### CD-05 — Campi obbligatori non vuoti

- **Database**:
  - NOT NULL su tutti i campi obbligatori (`title`, `publication_year`,
    `last_name` dell'autore, `name` di editore, donatore e tag, `created_by`, ecc.);
  - CHECK "non vuoto" sui testi obbligatori (il testo, tolti gli spazi, non è
    vuoto), per impedire titoli fatti solo di spazi.
- **Applicazione**:
  - stessi controlli, con messaggio accanto al campo;
  - **almeno un autore**: almeno una riga in `book_authors` per il libro;
  - **almeno una categoria**: almeno una riga in `book_tags` con un tag di tipo `category`.

  Questi ultimi due controlli coinvolgono più tabelle e non si possono esprimere
  con un vincolo standard: il libro e i suoi collegamenti vanno salvati in
  un'unica transazione, dopo il controllo.

### CD-06 — ISBN valido

Tutto il controllo è fatto dall'**applicazione**, che poi salva l'ISBN in forma
normalizzata:

1. toglie trattini e spazi;
2. verifica che restino 10 caratteri (9 cifre + una cifra o una `X` finale,
   maiuscola o minuscola) oppure 13 cifre;
3. verifica la cifra di controllo (con l'algoritmo dell'ISBN-10 o dell'ISBN-13);
4. se è un ISBN-10, lo converte in ISBN-13 (prefisso `978` e nuova cifra di
   controllo; la `X` sparisce perché l'ISBN-13 ha solo cifre);
5. salva le 13 cifre.

- **Database**: CHECK che, se presente, l'ISBN sia lungo esattamente 13
  caratteri. Il controllo "solo cifre" e la cifra di controllo non si possono
  scrivere in modo portabile fra i diversi database, quindi restano
  all'applicazione.
- **Visualizzazione**: l'applicazione mostra l'ISBN-13 salvato; non conserva la
  forma originale scritta dall'utente.

### CD-07 — Password robusta

Una password deve avere:

- almeno **8 caratteri**;
- almeno una **lettera maiuscola**;
- almeno una **lettera minuscola**;
- almeno un **numero** (0–9);
- almeno un **carattere speciale**, cioè un carattere che non è né una lettera
  né un numero (es. `! ? @ # $ % & * - _ .`).

Esempio: `Biblioteca2026!` è valida; `biblioteca2026` no (manca la maiuscola
e il carattere speciale).

- **Database**: **non** può fare questo controllo, perché riceve solo l'hash
  della password, mai la password in chiaro.
- **Applicazione**: controlla la password prima di calcolarne l'hash, in tutti
  i casi in cui se ne sceglie una nuova: creazione di un utente (RF-11), cambio
  della propria password (RF-19), reimpostazione da parte dell'amministratore
  (RF-20). Se manca qualcosa, il messaggio dice esattamente quale regola non è
  rispettata (es. "La password deve contenere almeno un carattere speciale").
- Le regole valgono solo per le **nuove** password: non si possono verificare
  su quelle già salvate, di cui si conosce solo l'hash.

### CD-08 — Nuova password diversa da quella attuale

Vale solo quando un utente cambia la **propria** password (RF-19), non quando
un amministratore crea un utente (RF-11) o reimposta la password di un altro
utente (RF-20).

- **Database**: **non** può fare questo controllo, perché conosce solo l'hash
  della password attuale.
- **Applicazione**: dopo aver verificato la password attuale, controlla la
  nuova password con la stessa funzione usata al login, confrontandola con
  l'hash salvato. Se corrisponde, rifiuta il cambio con il messaggio "La nuova
  password deve essere diversa da quella attuale." Non si può invece calcolare
  l'hash della nuova password e confrontarlo con quello salvato: gli algoritmi
  per le password aggiungono un valore casuale (il *salt*), quindi la stessa
  password dà ogni volta un hash diverso.

### CD-09 — Username valido

Uno username deve:

- avere da **3 a 50 caratteri**;
- contenere solo **lettere senza accenti** (a–z), **numeri** (0–9), **punto**
  (`.`), **trattino** (`-`) e **trattino basso** (`_`): niente spazi né
  lettere accentate.

Lo username viene salvato **sempre in minuscolo**. Esempi: `giulia`,
`mario.rossi`, `m_bianchi` sono validi; `Giulia` viene salvato come `giulia`;
`gi` (troppo corto), `mario rossi` (spazio) e `niccolò` (lettera accentata) no.

- **Database**:
  - CHECK sulla lunghezza: almeno 3 e al massimo 50 caratteri (la funzione
    per la lunghezza ha nomi diversi nei vari database, ma il controllo si
    scrive in tutti);
  - CHECK `username = LOWER(username)`: garantisce che nel database ci siano
    solo username in minuscolo.

  Il controllo dei caratteri ammessi richiederebbe un'espressione regolare,
  che non si scrive allo stesso modo in tutti i database: resta
  all'applicazione.
- **Applicazione**:
  - toglie gli spazi all'inizio e alla fine e trasforma lo username in
    minuscolo;
  - controlla lunghezza e caratteri ammessi, con un messaggio per ogni regola
    non rispettata: "Lo username deve avere da 3 a 50 caratteri.", "Lo username
    può contenere solo lettere senza accenti, numeri, punto, trattino e
    trattino basso.";
  - controlla che lo username non sia già usato ("Lo username «giulia» è già
    usato.");
  - **al login** trasforma in minuscolo lo username scritto prima di cercarlo,
    così "Giulia" e "giulia" accedono allo stesso account.

### RT-03 e RT-06 — Tag non eliminabili

- **Database**: la chiave esterna `book_tags.tag_id → tags.id` è dichiarata
  **senza** eliminazione a cascata: il database rifiuta l'eliminazione di un
  tag che ha ancora righe in `book_tags` (RT-03). Allo stesso modo
  `tags.parent_id → tags.id` impedisce di eliminare un tag che ha sotto-tag (RT-06).
- **Applicazione**: prima di eliminare conta i libri che usano il tag e i suoi
  sotto-tag; se ce ne sono, mostra un messaggio (es. "Il tag è assegnato a 12
  libri: toglilo prima dai libri" oppure "Il tag ha 3 sotto-tag: spostali o
  eliminali prima").
- Solo gli amministratori possono eliminare tag (RT-02): questo è un controllo
  sui permessi, fatto dall'applicazione.

### RT-05 — Spostamento di un tag senza cicli

- **Stesso tipo del padre** — **database**: la chiave esterna composta
  (`parent_id`, `type`) impedisce che un tag finisca sotto un padre di tipo
  diverso, sia alla creazione sia allo spostamento (vedi "Tag: nome unico tra
  i fratelli e stesso tipo del padre").
- **Niente cicli** — **applicazione**: un vincolo del database non può
  percorrere la gerarchia, quindi prima di spostare il tag T sotto il nuovo
  padre P l'applicazione risale da P verso la radice seguendo `parent_id`. Se
  lungo la strada incontra T (o se P è T stesso), lo spostamento crea un ciclo
  e viene rifiutato (es. "Non puoi spostare 'Programmazione' sotto un suo
  sotto-tag").
- **Nome unico tra i fratelli**: anche nella nuova posizione non deve esserci
  un tag con lo stesso nome (vedi "Tag: nome unico tra i fratelli e stesso
  tipo del padre").
- Solo gli amministratori possono spostare tag: controllo sui permessi, fatto
  dall'applicazione.

### RF-13 — Utente disattivato

- **Applicazione**: al login, se `is_active` è "no" l'accesso viene rifiutato
  anche con la password giusta. Se l'utente viene disattivato mentre è
  collegato, alla richiesta successiva l'applicazione chiude la sua sessione e
  mostra un messaggio (es. "Il tuo account è stato disattivato"). Da quel
  momento è un visitatore: può ancora consultare il catalogo, ma non
  modificarlo.
- **Database**: `is_active` è obbligatorio, con valore iniziale "sì".

### RF-15 — Ultimo amministratore attivo

- **Database**: un vincolo non può contare le righe di una tabella, quindi
  non si può esprimere "almeno un amministratore attivo".
- **Applicazione**: prima di eliminare un utente, disattivarlo o cambiargli il
  ruolo, se l'utente è un amministratore attivo conta gli **altri**
  amministratori attivi. Se sono zero, l'operazione viene rifiutata (es. "Non
  puoi disattivare l'ultimo account amministratore attivo").
- Controllo e modifica vanno fatti in un'unica transazione.
- **Rapporto con RF-18.** Poiché un amministratore non può agire sul proprio
  account (RF-18), chi fa l'operazione è sempre un *altro* amministratore
  attivo, che resta: in condizioni normali RF-15 è quindi già rispettato.
  Il controllo serve comunque per un caso limite: due amministratori che si
  disattivano a vicenda nello stesso istante. Senza il controllo nella
  transazione, entrambe le operazioni riuscirebbero e il sistema resterebbe
  senza amministratori.

### RF-18 — Nessuna azione sul proprio account

- **Database**: il database non sa chi sta facendo l'operazione, quindi non
  può esprimere questo vincolo.
- **Applicazione**: se l'utente su cui si vuole agire è l'utente collegato,
  l'applicazione rifiuta eliminazione, disattivazione e cambio di ruolo (es.
  "Non puoi disattivare il tuo account: chiedilo a un'altra persona con il ruolo di amministratore").
  Nell'interfaccia i relativi comandi non vengono mostrati sul proprio account.
- Resta permesso il cambio della propria password (RF-19).

### RF-19 e RF-20 — Cambio e reimpostazione della password

- **Database**: `password_hash` è obbligatorio; il database salva solo
  l'hash e non sa nulla della password originale.
- **Applicazione**:
  - controlla che la nuova password rispetti CD-07;
  - calcola l'hash della nuova password e lo salva al posto del precedente;
    la password in chiaro non viene mai salvata né scritta nei log;
  - **RF-19**: prima di accettare la nuova password chiede anche quella
    attuale, così chi trova una sessione lasciata aperta non può cambiarla;
    controlla poi che la nuova sia diversa da quella attuale (CD-08);
  - **RF-20**: solo gli amministratori possono reimpostare la password, e solo
    su un account diverso dal proprio. Non serve conoscere la password
    precedente dell'utente, e l'utente non è obbligato a cambiarla al
    primo accesso.

### RF-17 — Eliminazione di un utente

- **Database**: le chiavi esterne `books.created_by → users.id` e
  `books.updated_by → users.id` sono dichiarate **senza** eliminazione a
  cascata: il database rifiuta l'eliminazione di un utente che risulta come
  autore dell'inserimento o dell'ultima modifica di almeno un libro presente
  nel catalogo. Questo vincolo garantisce da solo la regola.
- **Applicazione**: prima di eliminare conta i libri in cui l'utente risulta
  come `created_by` o `updated_by`. Se ce ne sono, rifiuta l'eliminazione e
  propone di disattivare l'utente (es. "L'utente risulta in 5 libri: non può
  essere eliminato, ma puoi disattivarlo"). Applica anche i controlli
  sull'ultimo amministratore attivo (RF-15) e sul proprio account (RF-18).
- Il limite dovuto all'assenza di uno storico delle modifiche è descritto in §1.8.
- Solo gli amministratori possono eliminare utenti: controllo sui permessi,
  fatto dall'applicazione.

### RF-16 — Voci senza libri eliminate automaticamente

- **Applicazione**: dopo aver eliminato o modificato un libro, elimina gli
  autori, l'editore e il donatore che non hanno più libri (dettagli in §1.9).
- **Database**: le chiavi esterne `book_authors.author_id`,
  `books.publisher_id` e `books.donor_id` sono senza cascata: se l'applicazione
  sbagliasse e provasse a eliminare una voce ancora usata, il database lo
  impedirebbe.

### Unicità e valori vuoti (NULL): il problema

Un vincolo UNIQUE su più colonne, secondo lo standard SQL, **non confronta i
valori vuoti** (NULL): due righe con NULL nella stessa colonna non sono
considerate uguali. Per esempio, un UNIQUE su (`first_name`, `last_name`)
accetterebbe due righe (NULL, "Microsoft"), e un UNIQUE su (`parent_id`,
`name`) accetterebbe due tag principali (NULL, "Reti").

In più, i nostri confronti devono ignorare maiuscole e minuscole, mentre un
UNIQUE normale distingue "Reti" da "reti".

La soluzione usata qui sotto è un **indice unico su espressioni**: invece di
indicizzare le colonne così come sono, si indicizzano dei valori calcolati:

- `COALESCE(x, valore)` sostituisce il NULL con un valore fisso, così i NULL
  diventano confrontabili;
- `LOWER(x)` trasforma il testo in minuscolo, così il confronto ignora
  maiuscole e minuscole.

Gli indici su espressioni sono supportati da PostgreSQL, SQLite, Oracle e
MySQL (dalla versione 8.0.13); in SQL Server si ottiene lo stesso effetto con
una colonna calcolata indicizzata. La forma esatta si deciderà con la scelta
del database. In ogni caso l'**applicazione** fa sempre lo stesso controllo
prima di salvare, per mostrare un messaggio chiaro; l'indice del database è la
rete di sicurezza.

Prima di salvare un nome, l'applicazione lo **pulisce**: toglie gli spazi
all'inizio e alla fine e riduce gli spazi multipli a uno solo. Un nome che
dopo la pulizia è vuoto viene salvato come NULL (se il campo è facoltativo) o
rifiutato (se è obbligatorio, CD-05). Così " Brian  W. " e "Brian W." non
diventano due autori diversi.

### Tag: nome unico tra i fratelli e stesso tipo del padre

**1. Nome unico tra i tag con lo stesso padre e lo stesso tipo.**

- **Database**: un indice unico sulle espressioni
  (`COALESCE(parent_id, 0)`, `type`, `LOWER(name)`).
  - Per i **sotto-tag** confronta padre, tipo e nome.
  - Per i **tag principali** (`parent_id` vuoto) `COALESCE` sostituisce il NULL
    con `0`: tutti i tag principali hanno quindi lo stesso "padre fittizio" 0
    e il loro nome deve essere unico all'interno dello stesso tipo. Il valore
    `0` non può confondersi con un padre vero, perché gli `id` generati dal
    database partono da 1.
  - Grazie a `type` nell'indice, una categoria principale e un livello
    principale possono avere lo stesso nome. Per i sotto-tag `type` non
    cambia nulla, perché i fratelli hanno tutti il tipo del padre.
- **Alternativa**, se il database scelto non supporta gli indici su
  espressioni ma supporta gli indici **parziali** (PostgreSQL, SQLite, SQL
  Server): due indici unici, uno su (`parent_id`, `LOWER(name)`) per i
  sotto-tag e uno su (`type`, `LOWER(name)`) limitato alle righe con
  `parent_id` vuoto, per i tag principali.
- **Applicazione**: alla creazione (RT-01), alla rinomina (RT-02) e allo
  spostamento (RT-05) cerca un tag con lo stesso padre (o, per i tag
  principali, nessun padre), lo stesso tipo e lo stesso nome senza distinguere
  maiuscole e minuscole. Se c'è, rifiuta l'operazione (es. "Esiste già una
  categoria 'Reti' a questo livello").

**2. Un sotto-tag ha lo stesso tipo del padre.**

- **Database**: con due vincoli standard, senza espressioni:
  - un vincolo UNIQUE su (`id`, `type`) in `tags`. È ovvio, perché `id` è già
    unico, ma serve: una chiave esterna può puntare solo a colonne dichiarate
    uniche;
  - una **chiave esterna composta** (`parent_id`, `type`) → `tags`(`id`,
    `type`). Il database accetta il sotto-tag solo se esiste un tag con quell'`id`
    **e** con lo stesso `type`. Quindi una categoria non può avere come padre
    un livello e viceversa.
  - Per i **tag principali** `parent_id` è NULL: per lo standard SQL una chiave
    esterna con almeno una colonna NULL non viene controllata, quindi i tag
    principali sono accettati senza problemi.
- **Applicazione**: nella schermata di creazione e di spostamento propone come
  possibili padri solo i tag dello stesso tipo, così l'errore del database
  non si presenta mai nell'uso normale.
- Il `type` di un tag non si può cambiare dopo la creazione (non è previsto
  dai requisiti): così non può diventare diverso da quello dei sotto-tag.

### Autori: stesso nome e cognome

Due autori con lo stesso nome e lo stesso cognome sono la stessa persona,
quindi la coppia (`first_name`, `last_name`) deve essere unica, senza
distinguere maiuscole e minuscole, **anche quando `first_name` è vuoto**.

- **Database**: un indice unico sulle espressioni
  (`LOWER(COALESCE(first_name, ''))`, `LOWER(last_name)`).
  `COALESCE` sostituisce il nome vuoto (NULL) con un testo vuoto, così due
  righe (NULL, "Microsoft") hanno la stessa chiave e la seconda viene
  rifiutata. Grazie alla pulizia dei nomi (vedi sopra) un `first_name` fatto
  solo di spazi diventa NULL, quindi non esistono due modi diversi di scrivere
  "nessun nome".
- **Applicazione**: quando chi inserisce un libro scrive un autore, cerca un
  autore esistente con lo stesso nome e cognome (stesso confronto: senza
  maiuscole/minuscole, nome vuoto uguale a nome vuoto). Se lo trova, collega il
  libro all'autore esistente invece di crearne uno nuovo. Lo stesso controllo
  vale quando l'amministratore rinomina un autore (RF-12): se il nuovo nome
  esiste già, propone di unire le due voci.
- La regola confronta nome e cognome **esattamente** (a parte maiuscole e
  spazi): "B. W. Kernighan" e "Brian W. Kernighan" restano due autori diversi.
  Le voci doppie di questo tipo si sistemano con l'unione delle voci (RF-12, §1.9).

### Altri vincoli del modello

| Vincolo | Dove |
|---------|------|
| `language` è uno dei 6 valori ammessi | Database: CHECK con l'elenco dei valori |
| `type` del tag è `category` o `level` | Database: CHECK |
| `role` dell'utente è `editor` o `admin` | Database: CHECK |
| `created_at`, `created_by` non cambiano dopo l'inserimento | Applicazione: non li modifica mai negli aggiornamenti |
| `updated_at`, `updated_by` aggiornati a ogni modifica | Applicazione: li imposta a ogni salvataggio dalla schermata di modifica |
| Posizione unica degli autori in un libro: (`book_id`, `position`) | Database: UNIQUE su (`book_id`, `position`) in `book_authors`. Applicazione: assegna le posizioni 1, 2, 3… nell'ordine scelto nel modulo |
| Nome unico tra i tag fratelli; sotto-tag dello stesso tipo del padre | Vedi "Tag: nome unico tra i fratelli e stesso tipo del padre" |
| Autori: stesso nome e cognome = stessa persona | Vedi "Autori: stesso nome e cognome" |
| Nomi unici di editori e donatori | Applicazione (confronto senza maiuscole/minuscole, dopo la pulizia degli spazi). Database: indice unico su `LOWER(name)`; qui non ci sono valori NULL, perché i campi sono obbligatori |
| Username unico | Applicazione: controllo dopo la trasformazione in minuscolo (CD-09). Database: un normale UNIQUE su `username` basta, perché lo username è sempre salvato in minuscolo |

### Nota sul filtro per tag (RT-04)

Filtrare per un tag deve mostrare anche i libri dei suoi sotto-tag. Il modello
lo permette senza campi aggiuntivi: partendo dal tag scelto si raccolgono tutti
i suoi discendenti seguendo `parent_id` (con una query ricorsiva, prevista dallo
standard SQL, oppure caricando l'albero dei tag nell'applicazione, visto che i
tag sono pochi) e si cercano in `book_tags` i libri collegati a uno qualsiasi di essi.
Poiché i discendenti si calcolano ogni volta, lo spostamento di un tag (RT-05)
non richiede di aggiornare nient'altro.

---

## 4. Diagramma ER

Il diagramma è scritto in Mermaid. Per vederlo su <https://mermaid.live> copia
solo le righe **tra** ```` ```mermaid ```` e ```` ``` ````, a partire da
`erDiagram`

```mermaid
erDiagram
    books {
        int id PK
        string title "obbligatorio"
        int publication_year "obbligatorio, 1940..anno corrente"
        string isbn UK "ISBN-13 normalizzato, facoltativo"
        string language "facoltativo: it, en, fr, de, es, other"
        string notes "facoltativo"
        int publisher_id FK "facoltativo"
        int donor_id FK "facoltativo"
        datetime created_at "obbligatorio"
        int created_by FK "obbligatorio"
        datetime updated_at "obbligatorio"
        int updated_by FK "obbligatorio"
    }
    authors {
        int id PK
        string first_name "facoltativo; unico con last_name, NULL = nome vuoto"
        string last_name "obbligatorio; unico con first_name"
    }
    book_authors {
        int book_id PK, FK
        int author_id PK, FK
        int position "1 = primo autore; unico con book_id"
    }
    publishers {
        int id PK
        string name UK
    }
    donors {
        int id PK
        string name UK
    }
    tags {
        int id PK "unico anche con type: (id, type)"
        string name "unico tra i fratelli: stesso parent_id e type"
        string type FK "category o level; uguale al type del padre"
        int parent_id FK "vuoto per i tag principali; FK composta (parent_id, type)"
    }
    book_tags {
        int book_id PK, FK
        int tag_id PK, FK
    }
    users {
        int id PK
        string username UK
        string password_hash
        string role "editor, admin"
        boolean is_active
    }

    books ||--|{ book_authors : "scritto da"
    authors ||--|{ book_authors : "ha scritto"
    books ||--|{ book_tags : "classificato con"
    tags ||--o{ book_tags : "assegnato a"
    publishers |o--|{ books : "pubblica"
    donors |o--|{ books : "ha donato"
    tags |o--o{ tags : "padre di"
    users ||--o{ books : "ha inserito"
    users ||--o{ books : "ha modificato per ultimo"
```
![Diagramma ER](diagramma-er.png)

Nota sul diagramma: Mermaid sa segnare solo chiavi primarie (PK), chiavi
esterne (FK) e campi unici (UK) **singoli**. I vincoli su più colonne — la
coppia unica (`book_id`, `position`), la coppia unica (`first_name`,
`last_name`), il nome unico tra i tag fratelli e la chiave esterna composta
(`parent_id`, `type`) — sono quindi scritti nei commenti dei campi. La
spiegazione completa è in §3.

---

## 5. Esempio: un libro reale

Il libro: *The C Programming Language*, seconda edizione, di Brian W. Kernighan
e Dennis M. Ritchie, Prentice Hall, 1988, ISBN 0-13-110362-8, in inglese.
Lo classifichiamo in due categorie — il sotto-tag "Linguaggio C" (sotto
"Programmazione") e "Sistemi operativi" — e nel livello "Università".
Il donatore "Mario Rossi" e gli utenti "andrea" e "giulia" sono nomi di fantasia.

**`users`** (estratto; `password_hash` omesso)

| id | username | role | is_active |
|---:|----------|------|-----------|
| 1 | andrea | admin | sì |
| 2 | giulia | editor | sì |

**`tags`** (estratto: i tag iniziali più un sotto-tag creato da un modificatore)

| id | name | type | parent_id |
|---:|------|------|----------:|
| 1 | Programmazione | category | — |
| 4 | Sistemi operativi | category | — |
| 9 | Università | level | — |
| 10 | Linguaggio C | category | 1 |

**`publishers`**

| id | name |
|---:|------|
| 1 | Prentice Hall |

**`donors`**

| id | name |
|---:|------|
| 1 | Mario Rossi |

**`authors`**

| id | first_name | last_name |
|---:|------------|-----------|
| 1 | Brian W. | Kernighan |
| 2 | Dennis M. | Ritchie |

**`books`**

| id | title | publication_year | isbn | language | notes | publisher_id | donor_id |
|---:|-------|-----------------:|------|----------|-------|-------------:|---------:|
| 1 | The C Programming Language | 1988 | 9780131103627 | en | Seconda edizione (ANSI C) | 1 | 1 |

| id | created_at | created_by | updated_at | updated_by |
|---:|------------|-----------:|------------|-----------:|
| 1 | 2026-10-12 10:15 | 2 | 2026-10-14 16:40 | 1 |

(I campi del libro sono divisi in due tabelle solo per leggibilità: nel
database sono un'unica riga.) Il libro è stato inserito da "giulia" e poi
modificato da "andrea". L'utente ha scritto l'ISBN-10 `0-13-110362-8`:
l'applicazione ne ha verificato la cifra di controllo e lo ha salvato
convertito in ISBN-13 (`9780131103627`).

**`book_authors`**

| book_id | author_id | position |
|--------:|----------:|---------:|
| 1 | 1 | 1 |
| 1 | 2 | 2 |

**`book_tags`**

| book_id | tag_id | |
|--------:|-------:|---|
| 1 | 10 | categoria "Linguaggio C" |
| 1 | 4 | categoria "Sistemi operativi" |
| 1 | 9 | livello "Università" |

Con questi dati:

- **filtrando per "Programmazione"** il libro compare, perché "Linguaggio C" è un
  suo sotto-tag (RT-04);
- **inserendo di nuovo il libro con ISBN `978-0-13-110362-7`** il salvataggio è
  **bloccato**: normalizzato diventa `9780131103627`, già presente (CD-04, parte a);
- **inserendo di nuovo il libro senza ISBN**, come "the C programming
  language.", autori Ritchie e Kernighan (in ordine diverso), anno 1988,
  compare un **avviso**: stesso titolo normalizzato
  (`the c programming language`), stesso anno e stesso insieme di autori
  {1, 2}. L'utente può annullare o salvare comunque (CD-04, parte b);
- **inserendo la prima edizione** (stesso titolo e autori, anno 1978) non c'è
  nessun avviso: l'anno è diverso;
- **eliminando il tag "Linguaggio C"** l'operazione è bloccata finché il tag è
  assegnato al libro (RT-03);
- **spostando "Programmazione" sotto "Linguaggio C"** l'operazione è rifiutata:
  "Linguaggio C" è un sotto-tag di "Programmazione", quindi si creerebbe un
  ciclo (RT-05);
- **disattivando l'utente "giulia"** l'account non può più accedere, ma il
  libro continua a mostrare che è stato inserito da "giulia" (RF-13);
- **eliminando l'utente "giulia"** l'operazione è rifiutata, perché risulta
  in `created_by` del libro; l'applicazione propone di disattivarlo (RF-17);
- **se "andrea" prova a disattivare, eliminare o cambiare di ruolo il proprio
  account**, l'operazione è rifiutata perché è il suo account (RF-18). Anche
  se lo facesse un altro amministratore, finché "andrea" è l'unico
  amministratore attivo l'operazione sarebbe rifiutata (RF-15); l'eliminazione
  sarebbe comunque rifiutata perché "andrea" risulta in `updated_by` del libro (RF-17);
- **eliminando il libro**, se nel catalogo non ci sono altri libri di Kernighan,
  di Ritchie, di Prentice Hall o donati da Mario Rossi, queste quattro voci
  vengono eliminate automaticamente; i tag restano (RF-16).

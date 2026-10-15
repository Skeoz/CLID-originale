# Modello logico dei dati

> **Documento in archivio** (15 ottobre 2026). La professoressa ha chiesto di
> non occuparci di database: questo modello tecnico dei dati **non è più un
> documento di riferimento**. Resta qui come traccia del lavoro fatto; i
> mockup lo citano ancora come "MD §…". Il riferimento per il dominio è
> [`requisiti.md`](../requisiti.md).

**Versione 12** (15 ottobre 2026) — riscrittura nella forma, contenuto
invariato. Basata su `requisiti.md` versione 12. Le versioni precedenti sono
descritte in fondo (Storico delle versioni).

Questo è il modello **logico**: entità, campi, relazioni e vincoli validi per
un qualsiasi database relazionale. Il database concreto e i tipi di dato esatti
si sceglieranno dopo. Le scelte di partenza (8 ottobre 2026: autori con nome e
cognome separati, editore e donatore come entità, un'unica entità Tag per
categorie e livelli, lingua da elenco fisso) sono nel registro
[`decisioni.md`](../decisioni.md) e descritte nelle sezioni qui sotto.

**Convenzioni**

- Il documento è in italiano, ma **i nomi di tabelle e campi sono in inglese**,
  come il codice; accanto a ogni entità e campo c'è il nome inglese
  (es. Libro → `books`, Titolo → `title`). Anche i valori dei campi a elenco
  sono salvati in inglese (es. `category`, `admin`); l'interfaccia li mostra in
  italiano.
- Tabelle: in inglese, al plurale, minuscolo con il trattino basso (`books`,
  `book_authors`). Il plurale evita anche `user`, parola riservata in diversi
  database.
- Ogni entità ha un campo `id`: intero generato automaticamente dal database,
  che identifica la riga e non ha significato per l'utente.
- "riferimento → X" indica una chiave esterna verso l'entità X.
- Le lunghezze massime dei testi sono indicative.

---

## 1. Entità

### 1.1 Libro (`books`)

Un libro del catalogo. La biblioteca ha una sola copia di ogni libro: una riga
di Libro corrisponde a un oggetto fisico.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Titolo | `title` | testo (max 300) | sì | Come scritto in copertina |
| Anno di pubblicazione | `publication_year` | intero | sì | Tra 1940 e l'anno corrente (CD-02, CD-03) |
| ISBN | `isbn` | testo (13 caratteri) | no | **Normalizzato**: sempre ISBN-13, solo cifre, senza trattini né spazi (§3, CD-06). Unico nel catalogo |
| Lingua | `language` | valore da elenco | no | Vedi la tabella delle lingue qui sotto |
| Note | `notes` | testo lungo | no | Testo libero |
| Editore | `publisher_id` | riferimento → Editore | no | Vuoto se non noto |
| Donatore | `donor_id` | riferimento → Donatore | no | Vuoto se il libro non è stato donato |
| Data di inserimento | `created_at` | data e ora | sì | Impostata dall'applicazione, non modificabile |
| Inserito da | `created_by` | riferimento → Utente | sì | Chi ha aggiunto il libro. Impostato dall'applicazione, non modificabile |
| Data di ultima modifica | `updated_at` | data e ora | sì | All'inserimento è uguale alla data di inserimento |
| Modificato da | `updated_by` | riferimento → Utente | sì | Chi ha fatto l'ultima modifica. All'inserimento è chi ha inserito il libro |

Autori, categorie e livelli non sono campi del libro: sono collegati tramite
LibroAutore e LibroTag (§1.3, §1.7).

**Data e autore delle modifiche** (RF-14). Conta come modifica ogni
salvataggio dalla schermata di modifica del libro (RF-07), compresi i cambi di
autori, categorie e livelli. Le operazioni dell'amministratore sugli elenchi
(rinominare o unire autori, editori, donatori, §1.9) e sui tag **non** cambiano
`updated_at` e `updated_by` dei libri coinvolti.

In fondo al dettaglio del libro (RF-02) si mostrano chi l'ha inserito e
quando, chi l'ha modificato per ultimo e quando, con lo `username` (es.
"Inserito da giulia il 12/10/2026 alle 10:15 — Ultima modifica di andrea il
14/10/2026 alle 16:40"). Per ora lo vedono anche i visitatori: è un punto da
rivedere (`requisiti.md`, sezione 9, PR-01).

**Lingua** — codici dello standard ISO 639-1:

| Valore salvato | `it` | `en` | `fr` | `de` | `es` | `other` |
|----------------|------|------|------|------|------|---------|
| Mostrato come | italiano | inglese | francese | tedesco | spagnolo | altro |

### 1.2 Autore (`authors`)

Elenco degli autori condiviso fra tutti i libri: ogni autore è registrato una
sola volta e collegato a tutti i suoi libri.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `first_name` | testo (max 100) | no | Nome di battesimo, anche con iniziali (es. "Brian W."). Vuoto per gli autori noti con un solo nome e per gli enti |
| Cognome | `last_name` | testo (max 100) | sì | Cognome, oppure nome unico o nome dell'ente (es. "Microsoft") |

- La coppia nome + cognome è **unica** senza distinguere maiuscole e minuscole
  ("Dennis M. Ritchie" e "dennis m. ritchie" non possono coesistere): stesso
  nome e cognome = stessa persona. Vale anche per gli autori senza nome (non
  possono esistere due righe con nome vuoto e cognome "Microsoft"); come si
  garantisce con `first_name` vuoto (NULL) è spiegato in §3, "Autori: stesso
  nome e cognome".
- Un autore esiste solo se è collegato ad almeno un libro: quando resta senza
  libri viene eliminato automaticamente (§1.9). Lo stesso vale per editori e
  donatori.

### 1.3 LibroAutore (`book_authors`) — tabella di collegamento

Collega un libro ai suoi autori (molti-a-molti).

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Libro | `book_id` | riferimento → Libro | sì | Il libro |
| Autore | `author_id` | riferimento → Autore | sì | Uno dei suoi autori |
| Posizione | `position` | intero (≥ 1) | sì | 1 = primo autore, 2 = secondo…: gli autori si mostrano nell'ordine della copertina |

- Chiave primaria (`book_id`, `author_id`): lo stesso autore non compare due
  volte nello stesso libro.
- Unico (`book_id`, `position`): due autori dello stesso libro non hanno la
  stessa posizione. È un normale UNIQUE su due colonne obbligatorie, quindi
  senza il problema dei NULL descritto in §3.

### 1.4 Editore (`publishers`)

Elenco riutilizzabile, non testo libero nel libro.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `name` | testo (max 200) | sì | Es. "Prentice Hall". Unico, senza distinguere maiuscole e minuscole |

### 1.5 Donatore (`donors`)

Elenco riutilizzabile, non testo libero nel libro. Del donatore si salva solo
il nome (decisione della professoressa).

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `name` | testo (max 200) | sì | Come va scritto nei ringraziamenti. Unico, senza distinguere maiuscole e minuscole |

### 1.6 Tag (`tags`)

Un'unica entità per le due gerarchie, categorie informatiche e livelli di
istruzione: `type` dice a quale gerarchia appartiene il tag, `parent_id` lo
collega al tag di livello superiore.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Nome | `name` | testo (max 100) | sì | Es. "Programmazione", "Liceo" |
| Tipo | `type` | valore da elenco | sì | `category` (categoria) oppure `level` (livello di istruzione) |
| Padre | `parent_id` | riferimento → Tag | no | Vuoto per un tag principale (radice della gerarchia) |

Regole sulla gerarchia (come le garantisce il database, anche con `parent_id`
vuoto, è spiegato in §3, "Tag: nome unico tra i fratelli e stesso tipo del
padre"):

- Un sotto-tag ha **lo stesso tipo** del padre: sotto una categoria solo
  categorie, sotto un livello solo livelli.
- Due tag con **stesso padre e stesso tipo** non possono avere lo stesso nome
  (senza distinguere maiuscole e minuscole); sotto padri diversi sì. Vale anche
  per i **tag principali** (`parent_id` vuoto): non possono esistere due
  categorie principali "Reti", ma possono esistere una categoria principale e
  un livello principale con lo stesso nome, perché il tipo è diverso.
- L'amministratore può **spostare** un tag sotto un altro padre dello stesso
  tipo, oppure renderlo tag principale (RT-05); il tag porta con sé tutti i
  sotto-tag. Non si può creare un **ciclo**: il nuovo padre non può essere il
  tag stesso né uno dei suoi discendenti (§3).
- A un libro si possono assegnare insieme un tag e un suo sotto-tag (es.
  "Programmazione" e "Programmazione → Linguaggio C").

Tag iniziali (sezione 4 di `requisiti.md`):

| Tipo | Tag principali |
|------|----------------|
| `category` | Programmazione, Basi di dati, Reti, Sistemi operativi, Architettura degli elaboratori |
| `level` | Scuola primaria, Scuola secondaria di primo grado, Scuola secondaria di secondo grado, Università |

### 1.7 LibroTag (`book_tags`) — tabella di collegamento

Collega un libro ai suoi tag, categorie e livelli (molti-a-molti). Non serve
un campo per distinguerli: lo dice il `type` del tag.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Libro | `book_id` | riferimento → Libro | sì | Il libro |
| Tag | `tag_id` | riferimento → Tag | sì | Una categoria o un livello assegnato al libro |

- Chiave primaria (`book_id`, `tag_id`): lo stesso tag non è assegnato due
  volte allo stesso libro.

### 1.8 Utente (`users`)

Chi accede con il login: modificatori e amministratori (RF-01, RF-11, RF-13,
RF-15, RF-17, RF-18, RF-19, RF-20). I visitatori non hanno un account e non
sono registrati nel database.

| Campo | Nome inglese | Tipo | Obbligatorio | Descrizione |
|-------|--------------|------|:------------:|-------------|
| Id | `id` | intero | sì | Identificativo generato automaticamente |
| Username | `username` | testo (da 3 a 50 caratteri) | sì | Nome per l'accesso. Solo lettere senza accenti, numeri, punto, trattino e trattino basso; salvato sempre in minuscolo, quindi unico senza distinguere maiuscole e minuscole (CD-09) |
| Password | `password_hash` | testo | sì | Impronta (hash) della password, che **non** viene mai salvata in chiaro |
| Ruolo | `role` | valore da elenco | sì | `editor` (modificatore) oppure `admin` (amministratore) |
| Attivo | `is_active` | sì/no (booleano) | sì | Se "no", l'utente non può accedere ma resta registrato. Alla creazione vale "sì" |

- Ogni utente ha un solo ruolo. I ruoli sono due e fissi, quindi il ruolo è un
  valore da elenco e non un'entità separata.
- Un utente disattivato resta nel database, così i libri che ha inserito o
  modificato continuano a mostrare chi lo ha fatto (`created_by`, `updated_by`).
- **Eliminazione** (RF-17): solo se l'utente non risulta in `created_by` o
  `updated_by` di nessun libro presente nel catalogo; gli altri si possono solo
  disattivare (RF-13).
- **Ultimo amministratore** (RF-15): deve esistere sempre almeno un utente con
  `role` = `admin` e `is_active` = "sì"; l'ultimo amministratore attivo non può
  essere eliminato, disattivato né cambiato di ruolo (§3).
- **Azioni sul proprio account** (RF-18): un amministratore non può eliminare,
  disattivare né cambiare il ruolo del proprio account; deve farlo un altro
  amministratore. Così nessuno si toglie per errore i permessi mentre lavora.
- **Password** (RF-19, RF-20): non servono campi nuovi, entrambe le operazioni
  sostituiscono `password_hash` con l'hash della nuova password.
  - *Cambio della propria password* (RF-19): qualsiasi utente collegato
    sceglie una nuova password per il proprio account. Deve essere diversa da
    quella attuale (CD-08).
  - *Reimpostazione* (RF-20): l'amministratore assegna una nuova password a un
    **altro** utente, per esempio se l'ha dimenticata; per il proprio account
    usa il cambio (RF-19), come tutti. Dopo la reimpostazione l'utente **non**
    è obbligato a cambiarla al primo accesso, quindi non serve un campo per
    segnalarlo.
  - In tutti i casi (creazione, cambio, reimpostazione) la nuova password
    rispetta CD-07 (§3).

> **Limite noto — nessuno storico delle modifiche.** Di ogni libro si conserva
> solo l'**ultima** modifica. La regola di eliminazione guarda quindi solo ai
> riferimenti presenti *oggi* nel catalogo: un utente che ha modificato un
> libro poi modificato da un altro, o che ha lavorato su libri poi eliminati,
> non risulta più in quei libri e si può eliminare, anche se in passato ha
> lavorato sul catalogo. Uno storico completo richiederebbe una tabella in più;
> si è deciso di non farlo (registro delle decisioni, 09/10/2026).

### 1.9 Elenchi di autori, editori e donatori (RF-12, RF-16)

Non è un'entità, ma il modo in cui si gestiscono le voci di Autore, Editore e
Donatore.

**Eliminazione automatica delle voci senza libri** (RF-16). Una voce che resta
senza libri viene eliminata automaticamente. Succede quando si **elimina un
libro** (RF-08), i cui autori, editore e donatore possono restare senza altri
libri, oppure quando si **modifica un libro** (RF-07) togliendo un autore o
cambiando editore o donatore.

- Lo fa l'**applicazione**, nella stessa transazione del salvataggio o
  dell'eliminazione: prima di salvare si ricorda le voci collegate al libro;
  dopo, per ognuna non più collegata al libro controlla se ha altri libri e,
  se non ne ha, la elimina. Se il salvataggio fallisce la transazione viene
  annullata e non si elimina nulla.
- Il database non lo fa da solo (servirebbero trigger, diversi in ogni
  database). Le chiavi esterne restano "senza cascata", quindi il database
  impedisce di eliminare per errore una voce ancora collegata a un libro.
- Conseguenza: nella gestione degli elenchi ogni voce ha almeno un libro, e chi
  inserisce un libro vede nei suggerimenti solo voci in uso.

**Schermata di gestione** (RF-12). Riservata all'amministratore, a bassa
priorità.

- **Rinominare** una voce: si cambia il nome nella sua riga e tutti i libri
  collegati mostrano subito il nome nuovo. Se il nome nuovo coincide con quello
  di un'altra voce esistente, l'applicazione propone di **unire** le due voci.
- **Unire** due voci doppie (es. "Prentice Hall" e "Prentice-Hall"):
  l'amministratore sceglie la voce da tenere e quella da eliminare. In un'unica
  transazione:
  - **editori e donatori**: nei libri `publisher_id` (o `donor_id`) della voce
    da eliminare diventa quello della voce da tenere; poi la voce doppia viene
    eliminata;
  - **autori**: in `book_authors` `author_id` della voce da eliminare diventa
    quello della voce da tenere. Se un libro aveva già **entrambi** gli autori,
    la riga doppia viene eliminata e le posizioni degli autori restanti vengono
    rinumerate (1, 2, 3…). Poi la voce doppia viene eliminata.

---

## 2. Relazioni

| Relazione | Cardinalità | Come si realizza |
|-----------|-------------|------------------|
| Libro — Autore | **molti-a-molti**: un libro ha uno o più autori; un autore ha scritto uno o più libri del catalogo (senza libri viene eliminato, RF-16) | Tabella **`book_authors`** (con l'ordine degli autori) |
| Libro — Tag | **molti-a-molti**: un libro ha una o più categorie e zero o più livelli; un tag è assegnato a zero o più libri | Tabella **`book_tags`** |
| Editore — Libro | **uno-a-molti**: un editore ha uno o più libri (senza libri viene eliminato, RF-16); un libro ha al massimo un editore | `publisher_id` in `books` (facoltativo) |
| Donatore — Libro | **uno-a-molti**: un donatore ha donato uno o più libri (senza libri viene eliminato, RF-16); un libro ha al massimo un donatore | `donor_id` in `books` (facoltativo) |
| Tag — Tag (padre/figli) | **uno-a-molti** sulla stessa entità: un tag ha zero o più sotto-tag; un sotto-tag ha esattamente un padre | `parent_id` in `tags` (facoltativo) |
| Utente — Libro (inserimento) | **uno-a-molti**: un utente può inserire più libri; ogni libro è stato inserito da un utente | `created_by` in `books` |
| Utente — Libro (ultima modifica) | **uno-a-molti**: un utente può essere l'ultimo ad aver modificato più libri; ogni libro ha un ultimo modificatore | `updated_by` in `books` |

### Cosa succede quando si elimina qualcosa

| Si elimina… | Effetto |
|-------------|---------|
| un **libro** (RF-08) | Le sue righe in `book_authors` e `book_tags` si eliminano in automatico (cascata). Autori, editore e donatore rimasti senza libri vengono eliminati dall'applicazione (RF-16). I tag restano |
| un **tag** | Bloccato se è assegnato ad almeno un libro (RT-03) o se ha sotto-tag (RT-06) |
| un **autore**, un **editore** o un **donatore** | Nessuna eliminazione diretta: la voce sparisce quando resta senza libri (RF-16) o quando viene unita a un'altra (§1.9) |
| un **utente** (RF-17) | Permesso solo se l'utente non risulta in `created_by` o `updated_by` di nessun libro del catalogo: lo garantisce il database con le chiavi esterne senza cascata. Altrimenti si può solo disattivare (RF-13). In ogni caso l'ultimo amministratore attivo non si può eliminare (RF-15) e nessun amministratore può eliminare il proprio account (RF-18) |

---

## 3. Vincoli

Ogni controllo può essere garantito in due punti:

- **dal database**, con vincoli dello schema (NOT NULL, UNIQUE, CHECK, chiavi
  esterne): valgono sempre, qualunque programma scriva i dati, ma controllano
  solo una riga alla volta o relazioni semplici fra tabelle;
- **dall'applicazione**, prima di salvare: può fare controlli complessi e
  mostrare un messaggio chiaro in italiano.

Regola generale: l'applicazione controlla **sempre** tutto, per dare messaggi
comprensibili; il database ripete i controlli che sa esprimere, come ultima
rete di sicurezza. I controlli sui libri valgono sia quando si **aggiunge**
(RF-06) sia quando si **modifica** (RF-07) un libro. I controlli sui
**permessi** (es. solo gli amministratori eliminano e spostano i tag, eliminano
gli utenti e reimpostano le password) li fa sempre l'applicazione.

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

Nelle sottosezioni che seguono, i dettagli che il riepilogo non dice.

### CD-01 — Numeri interi non negativi

I campi numerici sono `publication_year` (Libro) e `position` (LibroAutore,
gestito dall'applicazione).

- **Database**: campi interi (niente decimali) con CHECK
  `publication_year ≥ 1940` (che implica "non negativo", CD-03) e `position ≥ 1`.
- **Applicazione**: nel modulo l'anno accetta solo cifre; testo, decimali e
  segno meno sono rifiutati con un messaggio.
- L'**ISBN non è un numero** ma un codice: si salva come testo, altrimenti si
  perderebbero gli zeri iniziali.

### CD-02 e CD-03 — Anno tra il 1940 e l'anno corrente

- **CD-02, anno non nel futuro**: un CHECK che confronta l'anno con la data di
  oggi non è ammesso dallo standard SQL (il risultato cambierebbe nel tempo) e
  molti database lo rifiutano, quindi **non** si mette nel database. Lo
  controlla l'applicazione al salvataggio: `publication_year ≤ anno corrente`.
- **CD-03, anno non prima del 1940**: CHECK `publication_year ≥ 1940` nel
  database; stesso controllo nell'applicazione, con un messaggio chiaro (es.
  "L'anno di pubblicazione non può essere precedente al 1940").

### CD-04 — Duplicati

**a) Stesso ISBN → duplicato certo, salvataggio bloccato.**

- **Database**: UNIQUE su `isbn`, che ignora i libri senza ISBN (i valori vuoti
  non si confrontano fra loro).
- **Applicazione**: prima di salvare cerca un libro con lo stesso ISBN; se c'è,
  blocca il salvataggio e mostra quale libro è già presente.
- Funziona perché l'ISBN viene **normalizzato** prima di salvarlo (CD-06):
  "0-13-110362-8", "0131103628" e "978-0-13-110362-7" diventano tutti
  `9780131103627`.

**b) Stesso titolo, stessi autori, stesso anno → possibile duplicato, avviso.**

Si applica quando **almeno uno dei due libri** non ha l'ISBN; se entrambi
hanno ISBN diversi non c'è avviso (es. due edizioni dello stesso anno). Il
salvataggio **non** viene bloccato: l'applicazione mostra il libro simile e
l'utente sceglie se **salvare comunque** o annullare. Per questo il controllo è
solo dell'**applicazione**: un vincolo del database potrebbe solo bloccare, e
comunque non saprebbe confrontare dati di più tabelle ignorando accenti e
punteggiatura.

1. **Normalizza il titolo**: minuscolo; toglie gli accenti (à → a, è → e,
   ü → u…); sostituisce ogni segno di punteggiatura (`. , : ; ! ? ' " - ( )`
   ecc.) con uno spazio; riduce gli spazi multipli a uno e toglie quelli
   iniziali e finali. Es. "Basi di Dati: Modelli e Linguaggi" e "basi di dati
   - modelli e linguaggi." diventano `basi di dati modelli e linguaggi`.
2. **Cerca i candidati**: i libri con lo stesso anno (escluso il libro stesso,
   se lo si modifica), di cui normalizza i titoli tenendo quelli uguali. La
   normalizzazione si fa nell'applicazione perché togliere accenti e
   punteggiatura non si scrive allo stesso modo in tutti i database; i libri di
   uno stesso anno sono comunque pochi.
3. **Scarta** i candidati in cui entrambi i libri hanno l'ISBN.
4. **Confronta gli autori**: l'**insieme** degli id degli autori del candidato
   e del libro da salvare, senza contare l'ordine. Insiemi uguali = possibile
   duplicato. Funziona perché gli autori hanno nome + cognome unici senza
   distinguere maiuscole e minuscole (§1.2): chi scrive "kernighan" viene
   collegato all'autore esistente "Kernighan", quindi confrontare gli id
   equivale a confrontare i nomi.
5. Se c'è almeno un possibile duplicato mostra l'avviso, altrimenti salva.

Effetto collaterale noto: ignorando la punteggiatura, "Programmare in C" e
"Programmare in C++" diventano uguali; con stessi autori e anno compare un
avviso in più, ma l'utente può salvare comunque, quindi non è un problema.

### CD-05 — Campi obbligatori non vuoti

- **Database**: NOT NULL su tutti i campi obbligatori (`title`,
  `publication_year`, `last_name` dell'autore, `name` di editore, donatore e
  tag, `created_by`, ecc.) e CHECK "non vuoto" sui testi obbligatori (tolti gli
  spazi, il testo non è vuoto), per impedire titoli fatti solo di spazi.
- **Applicazione**: stessi controlli, con messaggio accanto al campo; in più
  **almeno un autore** (almeno una riga in `book_authors`) e **almeno una
  categoria** (almeno una riga in `book_tags` con un tag di tipo `category`).
  Questi due coinvolgono più tabelle e non si esprimono con un vincolo
  standard: il libro e i suoi collegamenti si salvano in un'unica transazione,
  dopo il controllo.

### CD-06 — ISBN valido

Tutto il controllo è dell'**applicazione**, che poi salva l'ISBN normalizzato:

1. toglie trattini e spazi;
2. verifica che restino 10 caratteri (9 cifre + una cifra o una `X` finale,
   maiuscola o minuscola) oppure 13 cifre;
3. verifica la cifra di controllo (algoritmo dell'ISBN-10 o dell'ISBN-13);
4. se è un ISBN-10 lo converte in ISBN-13 (prefisso `978` e nuova cifra di
   controllo; la `X` sparisce perché l'ISBN-13 ha solo cifre);
5. salva le 13 cifre.

- **Database**: CHECK che, se presente, l'ISBN sia lungo esattamente 13
  caratteri. "Solo cifre" e cifra di controllo non si scrivono in modo
  portabile, quindi restano all'applicazione.
- **Visualizzazione**: si mostra l'ISBN-13 salvato; la forma originale scritta
  dall'utente non si conserva.

### CD-07 — Password robusta

Una password deve avere almeno **8 caratteri**, una **lettera maiuscola**, una
**lettera minuscola**, un **numero** (0–9) e un **carattere speciale**, cioè né
lettera né numero (es. `! ? @ # $ % & * - _ .`). Esempio: `Biblioteca2026!` è
valida; `biblioteca2026` no (mancano la maiuscola e il carattere speciale).

- **Database**: **non** può controllarla, perché riceve solo l'hash.
- **Applicazione**: la controlla prima di calcolarne l'hash, ogni volta che se
  ne sceglie una nuova: creazione di un utente (RF-11), cambio della propria
  password (RF-19), reimpostazione (RF-20). Il messaggio dice quale regola non
  è rispettata (es. "La password deve contenere almeno un carattere speciale").
- Le regole valgono solo per le **nuove** password: quelle già salvate sono
  note solo come hash.

### CD-08 — Nuova password diversa da quella attuale

Vale solo nel cambio della **propria** password (RF-19), non nella creazione
di un utente (RF-11) né nella reimpostazione (RF-20).

- **Database**: **non** può controllarlo, conosce solo l'hash attuale.
- **Applicazione**: dopo aver verificato la password attuale, controlla la
  nuova con la stessa funzione del login, confrontandola con l'hash salvato; se
  corrisponde, rifiuta con "La nuova password deve essere diversa da quella
  attuale." Non si può invece confrontare l'hash della nuova password con
  quello salvato: gli algoritmi per le password aggiungono un valore casuale
  (il *salt*), quindi la stessa password dà ogni volta un hash diverso.

### CD-09 — Username valido

Da **3 a 50 caratteri**, solo **lettere senza accenti** (a–z), **numeri**
(0–9), **punto** (`.`), **trattino** (`-`) e **trattino basso** (`_`): niente
spazi né lettere accentate. Salvato **sempre in minuscolo**. Esempi: `giulia`,
`mario.rossi`, `m_bianchi` validi; `Giulia` viene salvato come `giulia`; `gi`
(troppo corto), `mario rossi` (spazio) e `niccolò` (lettera accentata) no.

- **Database**: CHECK sulla lunghezza (3–50; la funzione per la lunghezza ha
  nomi diversi nei vari database, ma il controllo si scrive in tutti) e CHECK
  `username = LOWER(username)`, che garantisce solo username in minuscolo. I
  caratteri ammessi richiederebbero un'espressione regolare, diversa nei vari
  database: restano all'applicazione.
- **Applicazione**:
  - toglie gli spazi iniziali e finali e trasforma lo username in minuscolo;
  - controlla lunghezza e caratteri, con un messaggio per ogni regola: "Lo
    username deve avere da 3 a 50 caratteri.", "Lo username può contenere solo
    lettere senza accenti, numeri, punto, trattino e trattino basso.";
  - controlla che non sia già usato ("Lo username «giulia» è già usato.");
  - **al login** trasforma in minuscolo lo username scritto prima di cercarlo,
    così "Giulia" e "giulia" accedono allo stesso account.

### RT-03 e RT-06 — Tag non eliminabili

- **Database**: `book_tags.tag_id → tags.id` è **senza** cascata, quindi non si
  può eliminare un tag con righe in `book_tags` (RT-03); allo stesso modo
  `tags.parent_id → tags.id` impedisce di eliminare un tag con sotto-tag (RT-06).
- **Applicazione**: prima conta i libri e i sotto-tag del tag; se ce ne sono,
  mostra un messaggio (es. "Il tag è assegnato a 12 libri: toglilo prima dai
  libri", "Il tag ha 3 sotto-tag: spostali o eliminali prima").

### RT-05 — Spostamento di un tag senza cicli

- **Stesso tipo del padre** — database: la chiave esterna composta
  (`parent_id`, `type`) impedisce che un tag finisca sotto un padre di tipo
  diverso, alla creazione e allo spostamento (vedi "Tag: nome unico tra i
  fratelli e stesso tipo del padre").
- **Niente cicli** — applicazione: un vincolo non può percorrere la gerarchia,
  quindi prima di spostare il tag T sotto il nuovo padre P l'applicazione
  risale da P verso la radice seguendo `parent_id`; se incontra T (o se P è T),
  lo spostamento crea un ciclo e viene rifiutato (es. "Non puoi spostare
  'Programmazione' sotto un suo sotto-tag").
- **Nome unico tra i fratelli**: anche nella nuova posizione non deve esserci
  un tag con lo stesso nome (stessa sezione citata sopra).

### RF-13 — Utente disattivato

- **Applicazione**: al login, se `is_active` è "no" l'accesso è rifiutato anche
  con la password giusta. Se l'utente viene disattivato mentre è collegato,
  alla richiesta successiva la sessione viene chiusa con un messaggio (es. "Il
  tuo account è stato disattivato"); da quel momento è un visitatore: consulta
  il catalogo ma non lo modifica.
- **Database**: `is_active` obbligatorio, con valore iniziale "sì".

### RF-15 — Ultimo amministratore attivo

- **Database**: un vincolo non può contare le righe di una tabella, quindi
  "almeno un amministratore attivo" non si esprime.
- **Applicazione**: prima di eliminare, disattivare o cambiare il ruolo di un
  amministratore attivo, conta gli **altri** amministratori attivi; se sono
  zero, rifiuta (es. "Non puoi disattivare l'ultimo account amministratore
  attivo"). Controllo e modifica avvengono in un'unica transazione.
- **Rapporto con RF-18**: chi fa l'operazione è sempre un *altro*
  amministratore attivo, che resta, quindi normalmente RF-15 è già rispettato.
  Il controllo serve per un caso limite: due amministratori che si disattivano
  a vicenda nello stesso istante. Senza il controllo nella transazione
  riuscirebbero entrambe le operazioni e il sistema resterebbe senza
  amministratori.

### RF-16 — Voci senza libri eliminate automaticamente

- **Applicazione**: dopo aver eliminato o modificato un libro, elimina autori,
  editore e donatore rimasti senza libri (dettagli in §1.9).
- **Database**: `book_authors.author_id`, `books.publisher_id` e
  `books.donor_id` sono senza cascata: se l'applicazione provasse per errore a
  eliminare una voce ancora usata, il database lo impedirebbe.

### RF-17 — Eliminazione di un utente

- **Database**: `books.created_by → users.id` e `books.updated_by → users.id`
  sono **senza** cascata: il database rifiuta l'eliminazione di un utente che
  risulta in almeno un libro del catalogo. Questo vincolo basta da solo a
  garantire la regola.
- **Applicazione**: prima conta i libri in cui l'utente è `created_by` o
  `updated_by`; se ce ne sono, rifiuta e propone la disattivazione (es.
  "L'utente risulta in 5 libri: non può essere eliminato, ma puoi
  disattivarlo"). Applica anche RF-15 e RF-18.
- Il limite dovuto all'assenza di uno storico delle modifiche è in §1.8.

### RF-18 — Nessuna azione sul proprio account

- **Database**: non sa chi sta facendo l'operazione, quindi non può esprimere
  il vincolo.
- **Applicazione**: se l'utente su cui si agisce è quello collegato, rifiuta
  eliminazione, disattivazione e cambio di ruolo (es. "Non puoi disattivare il
  tuo account: chiedilo a un'altra persona con il ruolo di amministratore").
  Nell'interfaccia questi comandi non compaiono sul proprio account.
- Resta permesso il cambio della propria password (RF-19).

### RF-19 e RF-20 — Cambio e reimpostazione della password

- **Database**: `password_hash` obbligatorio; salva solo l'hash e non sa nulla
  della password originale.
- **Applicazione**:
  - controlla che la nuova password rispetti CD-07;
  - ne calcola l'hash e lo salva al posto del precedente; la password in
    chiaro non viene mai salvata né scritta nei log;
  - **RF-19**: chiede anche la password attuale, così chi trova una sessione
    lasciata aperta non può cambiarla; poi controlla CD-08;
  - **RF-20**: solo un amministratore, e solo su un account diverso dal
    proprio; non serve la password precedente e l'utente non è obbligato a
    cambiarla al primo accesso.

### Unicità e valori vuoti (NULL): il problema

Per lo standard SQL, un UNIQUE su più colonne **non confronta i valori vuoti**
(NULL): due righe con NULL nella stessa colonna non sono uguali. Un UNIQUE su
(`first_name`, `last_name`) accetterebbe quindi due righe (NULL, "Microsoft"),
e uno su (`parent_id`, `name`) due tag principali (NULL, "Reti"). In più i
nostri confronti ignorano maiuscole e minuscole, mentre un UNIQUE normale
distingue "Reti" da "reti".

Soluzione: un **indice unico su espressioni**, cioè su valori calcolati:

- `COALESCE(x, valore)` sostituisce il NULL con un valore fisso, così i NULL
  diventano confrontabili;
- `LOWER(x)` trasforma il testo in minuscolo.

Gli indici su espressioni esistono in PostgreSQL, SQLite, Oracle e MySQL (dalla
8.0.13); in SQL Server si usa una colonna calcolata indicizzata. La forma
esatta si deciderà con il database. L'**applicazione** fa comunque lo stesso
controllo prima di salvare, per un messaggio chiaro; l'indice è la rete di
sicurezza.

Prima di salvare un nome l'applicazione lo **pulisce**: toglie gli spazi
iniziali e finali e riduce quelli multipli a uno. Un nome vuoto dopo la pulizia
diventa NULL (campo facoltativo) o viene rifiutato (campo obbligatorio, CD-05).
Così " Brian  W. " e "Brian W." non diventano due autori diversi.

### Tag: nome unico tra i fratelli e stesso tipo del padre

**1. Nome unico tra i tag con lo stesso padre e lo stesso tipo.**

- **Database**: indice unico su (`COALESCE(parent_id, 0)`, `type`, `LOWER(name)`).
  - Per i **sotto-tag** confronta padre, tipo e nome.
  - Per i **tag principali** (`parent_id` vuoto) `COALESCE` mette `0`: tutti
    hanno lo stesso "padre fittizio" 0, quindi il nome è unico all'interno
    dello stesso tipo. `0` non si confonde con un padre vero, perché gli `id`
    partono da 1.
  - Con `type` nell'indice, una categoria principale e un livello principale
    possono avere lo stesso nome; per i sotto-tag `type` non cambia nulla,
    perché i fratelli hanno tutti il tipo del padre.
- **Alternativa** per i database con indici **parziali** ma senza indici su
  espressioni (PostgreSQL, SQLite, SQL Server): un indice unico su
  (`parent_id`, `LOWER(name)`) per i sotto-tag e uno su (`type`, `LOWER(name)`)
  limitato alle righe con `parent_id` vuoto, per i tag principali.
- **Applicazione**: alla creazione (RT-01), alla rinomina (RT-02) e allo
  spostamento (RT-05) cerca un tag con lo stesso padre (o nessun padre), lo
  stesso tipo e lo stesso nome senza distinguere maiuscole e minuscole; se
  c'è, rifiuta (es. "Esiste già una categoria 'Reti' a questo livello").

**2. Un sotto-tag ha lo stesso tipo del padre.**

- **Database**, con due vincoli standard:
  - UNIQUE su (`id`, `type`) in `tags`: ovvio, perché `id` è già unico, ma
    necessario, perché una chiave esterna può puntare solo a colonne uniche;
  - **chiave esterna composta** (`parent_id`, `type`) → `tags`(`id`, `type`):
    il sotto-tag è accettato solo se esiste un tag con quell'`id` **e** lo
    stesso `type`, quindi una categoria non può avere come padre un livello e
    viceversa;
  - per i **tag principali** `parent_id` è NULL e, per lo standard SQL, una
    chiave esterna con una colonna NULL non viene controllata: sono accettati.
- **Applicazione**: nella creazione e nello spostamento propone come padri
  solo tag dello stesso tipo, così l'errore del database non si presenta
  nell'uso normale.
- Il `type` di un tag non si cambia dopo la creazione (i requisiti non lo
  prevedono), così non può diventare diverso da quello dei sotto-tag.

### Autori: stesso nome e cognome

Stesso nome e stesso cognome = stessa persona: la coppia (`first_name`,
`last_name`) è unica senza distinguere maiuscole e minuscole, **anche con
`first_name` vuoto**.

- **Database**: indice unico su (`LOWER(COALESCE(first_name, ''))`,
  `LOWER(last_name)`). `COALESCE` trasforma il nome vuoto (NULL) in testo
  vuoto, quindi due righe (NULL, "Microsoft") hanno la stessa chiave e la
  seconda è rifiutata. Grazie alla pulizia dei nomi un `first_name` di soli
  spazi diventa NULL: esiste un solo modo di scrivere "nessun nome".
- **Applicazione**: quando si scrive un autore nel libro, cerca un autore con
  lo stesso nome e cognome (senza maiuscole/minuscole, nome vuoto uguale a nome
  vuoto); se c'è, collega il libro a quello invece di crearne uno nuovo. Lo
  stesso controllo vale quando l'amministratore rinomina un autore (RF-12): se
  il nuovo nome esiste già, propone di unire le due voci.
- Il confronto è **esatto** (a parte maiuscole e spazi): "B. W. Kernighan" e
  "Brian W. Kernighan" restano due autori diversi; si sistemano con l'unione
  delle voci (RF-12, §1.9).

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
| Nomi unici di editori e donatori | Applicazione: confronto senza maiuscole/minuscole, dopo la pulizia degli spazi. Database: indice unico su `LOWER(name)`; niente NULL, perché i campi sono obbligatori |
| Username unico | Applicazione: controllo dopo la trasformazione in minuscolo (CD-09). Database: basta un normale UNIQUE su `username`, sempre salvato in minuscolo |

### Nota sul filtro per tag (RT-04)

Filtrare per un tag mostra anche i libri dei suoi sotto-tag, senza campi
aggiuntivi: dal tag scelto si raccolgono tutti i discendenti seguendo
`parent_id` (con una query ricorsiva, prevista dallo standard SQL, oppure
caricando l'albero dei tag nell'applicazione, visto che i tag sono pochi) e si
cercano in `book_tags` i libri collegati a uno qualsiasi di essi. I discendenti
si calcolano ogni volta, quindi lo spostamento di un tag (RT-05) non richiede
di aggiornare nient'altro.

---

## 4. Diagramma ER

Il diagramma è scritto in Mermaid. Per vederlo su <https://mermaid.live> copia
solo le righe **tra** ```` ```mermaid ```` e ```` ``` ````, a partire da
`erDiagram`.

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

Mermaid sa segnare solo chiavi primarie (PK), chiavi esterne (FK) e campi
unici (UK) **singoli**. I vincoli su più colonne — le coppie uniche
(`book_id`, `position`) e (`first_name`, `last_name`), il nome unico tra i tag
fratelli e la chiave esterna composta (`parent_id`, `type`) — sono quindi nei
commenti dei campi; la spiegazione completa è in §3.

---

## 5. Esempio: un libro reale

*The C Programming Language*, seconda edizione, di Brian W. Kernighan e Dennis
M. Ritchie, Prentice Hall, 1988, ISBN 0-13-110362-8, in inglese. Categorie: il
sotto-tag "Linguaggio C" (sotto "Programmazione") e "Sistemi operativi";
livello: "Università". Il donatore "Mario Rossi" e gli utenti "andrea" e
"giulia" sono nomi di fantasia.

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

**`publishers`**, **`donors`**, **`authors`**

| tabella | id | valori |
|---------|---:|--------|
| `publishers` | 1 | name = Prentice Hall |
| `donors` | 1 | name = Mario Rossi |
| `authors` | 1 | first_name = Brian W., last_name = Kernighan |
| `authors` | 2 | first_name = Dennis M., last_name = Ritchie |

**`books`** (una sola riga, divisa in due tabelle solo per leggibilità)

| id | title | publication_year | isbn | language | notes | publisher_id | donor_id |
|---:|-------|-----------------:|------|----------|-------|-------------:|---------:|
| 1 | The C Programming Language | 1988 | 9780131103627 | en | Seconda edizione (ANSI C) | 1 | 1 |

| id | created_at | created_by | updated_at | updated_by |
|---:|------------|-----------:|------------|-----------:|
| 1 | 2026-10-12 10:15 | 2 | 2026-10-14 16:40 | 1 |

Il libro è stato inserito da "giulia" e poi modificato da "andrea". L'utente ha
scritto l'ISBN-10 `0-13-110362-8`: l'applicazione ne ha verificato la cifra di
controllo e lo ha salvato come ISBN-13 (`9780131103627`).

**`book_authors`** e **`book_tags`**

| book_id | author_id | position |
|--------:|----------:|---------:|
| 1 | 1 | 1 |
| 1 | 2 | 2 |

| book_id | tag_id | |
|--------:|-------:|---|
| 1 | 10 | categoria "Linguaggio C" |
| 1 | 4 | categoria "Sistemi operativi" |
| 1 | 9 | livello "Università" |

Con questi dati:

- **filtrando per "Programmazione"** il libro compare, perché "Linguaggio C" è
  un suo sotto-tag (RT-04);
- **inserendo di nuovo il libro con ISBN `978-0-13-110362-7`** il salvataggio è
  **bloccato**: normalizzato diventa `9780131103627`, già presente (CD-04 a);
- **inserendo di nuovo il libro senza ISBN** ("the C programming language.",
  autori Ritchie e Kernighan in ordine diverso, 1988) compare un **avviso**:
  stesso titolo normalizzato (`the c programming language`), stesso anno,
  stesso insieme di autori {1, 2}. L'utente può annullare o salvare comunque
  (CD-04 b);
- **inserendo la prima edizione** (stesso titolo e autori, 1978) nessun avviso:
  l'anno è diverso;
- **eliminando il tag "Linguaggio C"**: bloccato finché il tag è assegnato al
  libro (RT-03);
- **spostando "Programmazione" sotto "Linguaggio C"**: rifiutato, perché
  "Linguaggio C" è un sotto-tag di "Programmazione" e si creerebbe un ciclo
  (RT-05);
- **disattivando "giulia"**: l'account non può più accedere, ma il libro
  continua a mostrare che l'ha inserito "giulia" (RF-13);
- **eliminando "giulia"**: rifiutato, perché risulta in `created_by` del libro;
  l'applicazione propone di disattivarlo (RF-17);
- **se "andrea" prova a disattivare, eliminare o cambiare di ruolo il proprio
  account**: rifiutato perché è il suo account (RF-18). Anche se lo facesse un
  altro amministratore, finché "andrea" è l'unico amministratore attivo sarebbe
  rifiutato (RF-15); l'eliminazione lo sarebbe comunque, perché "andrea"
  risulta in `updated_by` del libro (RF-17);
- **eliminando il libro**, se non ci sono altri libri di Kernighan, di Ritchie,
  di Prentice Hall o donati da Mario Rossi, queste quattro voci vengono
  eliminate automaticamente; i tag restano (RF-16).

---

## Storico delle versioni

| Versione | Data | Cosa è cambiato |
|----------|------|-----------------|
| 12 | 15/10/2026 | Riscrittura nella forma, contenuto invariato; scelte di partenza rimandate al registro `decisioni.md` |
| 11 | 13/10/2026 | Aggiunto il controllo CD-09 sulle regole dello username (lunghezza, caratteri ammessi, salvato in minuscolo). Basata su `requisiti.md` versione 12. Nessuna entità né campo nuovo |
| 10 | 13/10/2026 | Aggiunto il controllo CD-08: nel cambio della propria password la nuova deve essere diversa da quella attuale |
| 9 | 12/10/2026 | Nuova gestione dei ruoli: eliminato il ruolo visualizzatore; i ruoli sono solo modificatore e amministratore |

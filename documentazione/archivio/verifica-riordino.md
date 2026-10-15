# Verifica del riordino dei documenti

> **Documento in archivio.** Dopo il riordino, `modello-dati.md`,
> `diagramma-er.png` e questo file sono stati spostati in `archivio/`
> (15 ottobre 2026). Il rimando di RF-17 a `modello-dati.md` §1.8, segnalato
> qui sotto in "Da sapere", ora punta alla decisione del 09/10/2026 in
> `decisioni.md`.

Riordino del 15 ottobre 2026. Per ogni voce dei file originali (versioni del
commit `33cc5bf`: `requisiti.md` versione 16, `modello-dati.md` versione 11)
la tabella dice dove si trova nella nuova versione e che cosa è cambiato nella
forma. Regola seguita: **nessun contenuto aggiunto, tolto o modificato nel
significato**; i codici (RF, RT, CD, RNF, PR, D) non sono stati rinumerati.

## Riepilogo

- **Voci senza un posto nella nuova versione: nessuna.**
- Controlli automatici (script sul confronto tra vecchi e nuovi file):
  - i 44 codici definiti in `requisiti.md` (RT-01…06, RF-01…20, CD-01…09,
    RNF-01…05, PR-01…04) ci sono tutti, nessuno in più;
  - tutti i codici citati nel vecchio `modello-dati.md` sono citati anche nel
    nuovo, nessuno in più;
  - le 71 decisioni del registro sono in `decisioni.md` con il testo identico,
    carattere per carattere.
- I numeri di sezione citati nei mockup sono rimasti uguali: §3 e §4 di
  `requisiti.md`; MD §1.1…§1.9 e MD §3 (con i titoli delle sottosezioni
  "Altri vincoli del modello", "Autori: stesso nome e cognome", "RF-19 e
  RF-20 — …") di `modello-dati.md`.

**Da controllare — piccole aggiunte di forma** (non cambiano il contenuto, ma
non c'erano):

1. `decisioni.md`: tre decisioni poi cambiate hanno una nota in corsivo che
   rimanda alla decisione successiva (DEC 12, DEC 15, DEC 22 qui sotto).
2. `decisioni.md`: un testo d'introduzione su come si usa il registro.
3. `requisiti.md`: i titoli dei gruppi in §5 e §6 e la sezione 8, che ora
   contiene solo il rimando a `decisioni.md`. La sezione 8 è rimasta perché
   "Punti da rivedere" resti la sezione 9, citata in `modello-dati.md` e
   nella decisione del 12/10/2026 sui dati visibili ai visitatori.
4. `modello-dati.md`: in §1.4 e §1.5 la frase "Elenco riutilizzabile, non testo
   libero nel libro", presa dalla scelta di partenza n. 2 (che non è più un
   elenco a sé).

**Da sapere**

- RF-17 rimanda ancora a `modello-dati.md`, §1.8: va aggiornato nel passo 2,
  quando il modello dei dati andrà in archivio. Anche i mockup HTML citano
  "MD §…" in molte note.
- `modello-dati.md` dice ancora "Basata su `requisiti.md` versione 12", come
  prima: le versioni 13–17 dei requisiti non hanno cambiato il modello.

---

## requisiti.md

| Voce originale | Dove era | Dove è ora | Cosa è cambiato |
|----------------|----------|------------|-----------------|
| Stato e versioni 10–16 | Inizio | Intestazione (versione 17) + "Storico delle versioni" in fondo | Da testo a tabella; aggiunta la versione 17 |
| Fonti | Inizio | Intestazione, "Fonti" | "(vedi sezione 8)" → link a `decisioni.md` |
| Obiettivo | §1 | §1 | Invariato |
| Consultazione libera, visitatore, login solo per modificatori e amministratori | §2 | §2 | Accorciato |
| Tabella dei ruoli (visitatore, modificatore, amministratore) | §2 | §2 | "Tutto ciò che fa il … più" → "Come il …, più:" |
| Significato di "utente" e "visitatore" | §2 | Intestazione, "Convenzioni" | Spostato |
| Una sola copia per libro | §3 | §3 | Invariato |
| Tabella dei 10 campi del libro | §3 | §3 | Invariata |
| Dati registrati in automatico (RF-14) | §3 | §3 | Accorciato |
| Due gerarchie di tag, estendibili | §4 | §4 | Invariato |
| Categorie iniziali *(proposta)* | §4 | §4, elenco | Invariato |
| Livelli iniziali, esempi di estensione, niente scuola dell'infanzia | §4 | §4, elenco | Riordinato |
| RT-01 … RT-06 | §4 | §4 | Testo identico |
| RF-01 | §5 | §5.1 Accesso | Testo identico |
| RF-02 | §5 | §5.2 Consultazione ed esportazione | "Tutti, anche i visitatori senza login, possono" spostato nel titolo del gruppo |
| RF-03 | §5 | §5.2 | Come RF-02 |
| RF-04 | §5 | §5.2 | Come RF-02 |
| RF-05 | §5 | §5.2 | Come RF-02 |
| RF-06 | §5 | §5.3 Libri | "Modificatori e amministratori possono" spostato nel titolo del gruppo |
| RF-07 | §5 | §5.3 | Come RF-06 |
| RF-08 | §5 | §5.3 | Come RF-06 |
| RF-09 | §5 | §5.2 | Come RF-02; frase divisa in punti separati da ";" |
| RF-10 | §5 | §5.2 | Come RF-02 |
| RF-11 | §5 | §5.5 Utenti e password | Testo identico |
| RF-12 | §5 | §5.4 Elenchi | Testo identico |
| RF-13 | §5 | §5.5 | Due frasi unite |
| RF-14 | §5 | §5.3 | "La pagina di dettaglio" → "Il dettaglio" |
| RF-15 | §5 | §5.5 | Testo identico |
| RF-16 | §5 | §5.4 | Frase girata ("Un autore … che resta senza libri …") |
| RF-17 | §5 | §5.5 | "Nota:" tolto; rimando a `modello-dati.md` §1.8 rimasto |
| RF-18 | §5 | §5.5 | Testo identico |
| RF-19 | §5 | §5.5 | Testo identico |
| RF-20 | §5 | §5.5 | "anche a un utente disattivato" spostato nella prima frase |
| CD-01 … CD-03 | §6 | §6.1 Libri | Testo identico |
| CD-04 | §6 | §6.1 | Le due regole scritte con "→"; contenuto identico |
| CD-05, CD-06 | §6 | §6.1 | Testo identico |
| CD-07 | §6 | §6.2 Utenti | "una lettera minuscola" → "una minuscola" |
| CD-08 | §6 | §6.2 | "la nuova password" → "la nuova" |
| CD-09 | §6 | §6.2 | Due frasi unite con ";" |
| RNF-01, RNF-02 | §7 | §7 | Testo identico |
| RNF-03 | §7 | §7 | Elenco delle operazioni riservate spostato in fondo |
| RNF-04 | §7 | §7 | Testo identico |
| RNF-05 | §7 | §7 | Testo identico |
| Registro delle decisioni (71 righe) | §8 | `decisioni.md` | Vedi la tabella "Decisioni" qui sotto |
| Significato di *(proposta)* | Sotto il registro (§8) | Intestazione, "Convenzioni" | Spostato |
| Introduzione ai punti da rivedere | §9 | §9 | Invariata |
| PR-01 … PR-04 | §9 | §9 | Testo identico |
| Il peso dei punti dipende da dove sarà pubblicata l'applicazione | §9, in fondo | §9, introduzione | Spostato prima della tabella |

## modello-dati.md

| Voce originale | Dove era | Dove è ora | Cosa è cambiato |
|----------------|----------|------------|-----------------|
| Stato, versioni 9–11, "basata su requisiti versione 12" | Inizio | Intestazione (versione 12) + "Storico delle versioni" in fondo | Da testo a tabella |
| È un modello logico; database e tipi si sceglieranno dopo | Inizio | Intestazione | Accorciato |
| Scelta di partenza 1: nome e cognome separati, enti nel cognome | Inizio | `decisioni.md` (8 ottobre, riga 1; enti: 9 ottobre, riga 17) + §1.2 | Elenco tolto, rimando nell'intestazione |
| Scelta di partenza 2: editore e donatore entità separate | Inizio | `decisioni.md` (8 ottobre, riga 2) + §1.4, §1.5 | Come sopra |
| Scelta di partenza 3: un'unica entità Tag con tipo e padre | Inizio | `decisioni.md` (8 ottobre, riga 3) + §1.6 | Come sopra |
| Scelta di partenza 4: lingua da elenco fisso | Inizio | `decisioni.md` (8 ottobre, riga 4) + §1.1 | Come sopra |
| Convenzioni (6 punti) | Inizio | "Convenzioni" (5 punti) | "Valori dei campi a elenco in inglese" unito al primo punto |
| Libro: una riga = un oggetto fisico | §1.1 | §1.1 | Invariato |
| Libro: tabella dei 12 campi | §1.1 | §1.1 | Descrizioni accorciate, stessi vincoli |
| Autori, categorie, livelli collegati con tabelle | §1.1 | §1.1 | Aggiunti i numeri di sezione §1.3, §1.7 |
| Cosa conta come modifica (RF-14) | §1.1 | §1.1 | Invariato |
| Cosa mostra il dettaglio, visibile ai visitatori (PR-01) | §1.1 | §1.1 | Accorciato |
| Tabella delle lingue (ISO 639-1) | §1.1 | §1.1 | Tabella girata in orizzontale |
| Autore: elenco condiviso, tabella dei campi | §1.2 | §1.2 | Invariato |
| Autore: nome + cognome unici, anche senza nome | §1.2 | §1.2, primo punto | Accorciato |
| Autore/editore/donatore esiste solo se ha libri | §1.2 | §1.2, secondo punto | Invariato |
| LibroAutore: tabella, chiave primaria, posizione unica | §1.3 | §1.3 | Invariato |
| Editore: tabella | §1.4 | §1.4 | Invariata |
| Donatore: tabella, solo il nome | §1.5 | §1.5 | Invariato |
| Tag: tabella dei campi | §1.6 | §1.6 | Invariata |
| Tag: le 5 regole sulla gerarchia | §1.6 | §1.6 | Il rimando a §3 spostato prima dell'elenco |
| Tag iniziali | §1.6 | §1.6 | Invariati |
| LibroTag: tabella e chiave primaria | §1.7 | §1.7 | Invariato |
| Utente: chi è registrato, tabella dei campi | §1.8 | §1.8 | Invariato |
| Utente: un solo ruolo; disattivato resta nel database | §1.8 | §1.8, elenco | Da paragrafi a punti |
| Eliminazione di un utente (RF-17) | §1.8 | §1.8, elenco | Da paragrafo a punto |
| Limite noto: nessuno storico delle modifiche | §1.8, dopo RF-17 | §1.8, in fondo | I due casi in una frase |
| Ultimo amministratore (RF-15) | §1.8 | §1.8, elenco | Da paragrafo a punto |
| Azioni sul proprio account (RF-18) | §1.8 | §1.8, elenco | Da paragrafo a punto |
| Password: cambio (RF-19) e reimpostazione (RF-20), CD-07, CD-08 | §1.8 | §1.8, elenco | Da paragrafi a sotto-punti |
| Voci senza libri: quando, come lo fa l'applicazione, perché non il database, conseguenza | §1.9 | §1.9 | Da paragrafi a punti |
| Rinomina e unione delle voci | §1.9 | §1.9 | Invariato |
| Tabella delle 7 relazioni | §2 | §2 | Accorciata ("Campo" tolto) |
| Cosa succede quando si elimina qualcosa | §2 | §2 | Invariato |
| Database e applicazione; regola generale | §3 | §3, introduzione | Invariato |
| Controlli sui permessi fatti dall'applicazione (ripetuto in RT-03/06, RT-05, RF-17) | §3, quattro sottosezioni | §3, introduzione | Scritto una volta sola |
| Tabella di riepilogo dei controlli | §3 | §3 | Invariata |
| CD-01 | §3 | §3, CD-01 | Accorciato |
| CD-02 e CD-03 | §3, due sottosezioni | §3, una sottosezione "CD-02 e CD-03" | Unite |
| CD-04 a) stesso ISBN | §3 | §3, CD-04 | Accorciato |
| CD-04 b) passi 1–5 dell'avviso | §3 | §3, CD-04 | La spiegazione su id e autori è entrata nel passo 4 |
| CD-04 effetto collaterale C / C++ | §3 | §3, CD-04 | Invariato |
| CD-05 | §3 | §3, CD-05 | Da sotto-elenchi a due punti |
| CD-06 passi 1–5, database, visualizzazione | §3 | §3, CD-06 | Invariato |
| CD-07 regole ed esempi | §3 | §3, CD-07 | Elenco delle regole in una frase |
| CD-08 | §3 | §3, CD-08 | Accorciato |
| CD-09 regole, esempi, database, applicazione | §3 | §3, CD-09 | Accorciato |
| RT-03 e RT-06 | §3 | §3 | Invariato (permessi → introduzione) |
| RT-05 | §3 | §3 | Invariato (permessi → introduzione) |
| RF-13 | §3 | §3 | Invariato |
| RF-15 e rapporto con RF-18 | §3 | §3 | Invariato |
| RF-16 | §3, dopo RF-17 | §3, prima di RF-17 | Sottosezioni RF in ordine di codice |
| RF-17 | §3, dopo RF-19/20 | §3, dopo RF-16 | Come sopra |
| RF-18 | §3 | §3 | Invariato |
| RF-19 e RF-20 | §3, prima di RF-17 | §3, dopo RF-18 | Come sopra |
| Unicità e valori vuoti (NULL), pulizia dei nomi | §3 | §3 | Accorciato |
| Tag: nome unico tra i fratelli e stesso tipo del padre | §3 | §3 | Accorciato |
| Autori: stesso nome e cognome | §3 | §3 | Accorciato |
| Altri vincoli del modello (10 righe) | §3 | §3 | Invariato |
| Nota sul filtro per tag (RT-04) | §3 | §3 | Invariata |
| Diagramma ER (Mermaid), immagine, nota sui vincoli su più colonne | §4 | §4 | Invariato |
| Esempio: libro, utenti, tag | §5 | §5 | Invariato |
| Esempio: tabelle publishers, donors, authors | §5, tre tabelle | §5, una tabella | Unite |
| Esempio: books, book_authors, book_tags | §5 | §5 | Invariato |
| Esempio: i 10 casi ("Con questi dati") | §5 | §5 | Accorciati |

## Decisioni (registro, prima in requisiti.md §8)

"DEC n" è solo il numero d'ordine della riga nel vecchio registro, usato in
questa tabella: non è un codice nuovo.

| # | Data — decisione | Dove è ora (`decisioni.md`) | Cosa è cambiato |
|---|------------------|-----------------------------|-----------------|
| DEC 1 | 08/10/2026 — Autori: nome e cognome in due campi separati | 8 ottobre 2026, riga 1 | Testo identico |
| DEC 2 | 08/10/2026 — Editore e donatore: elenchi separati (entità), non testo libero nel libro | 8 ottobre 2026, riga 2 | Testo identico |
| DEC 3 | 08/10/2026 — Categorie e livelli: un'unica entità Tag, con un campo "tipo" (categoria / livello) e… | 8 ottobre 2026, riga 3 | Testo identico |
| DEC 4 | 08/10/2026 — Lingua: elenco fisso (italiano, inglese, francese, tedesco, spagnolo, altro) | 8 ottobre 2026, riga 4 | Testo identico |
| DEC 5 | 09/10/2026 — Aggiungere l'ISBN tra i dati del libro | 9 ottobre 2026, riga 1 | Testo identico |
| DEC 6 | 09/10/2026 — Più autori per libro; più categorie e più livelli per libro | 9 ottobre 2026, riga 2 | Testo identico |
| DEC 7 | 09/10/2026 — Una sola copia per libro | 9 ottobre 2026, riga 3 | Testo identico |
| DEC 8 | 09/10/2026 — Del donatore si salva solo il nome | 9 ottobre 2026, riga 4 | Testo identico |
| DEC 9 | 09/10/2026 — Categorie e livelli: pochi tag iniziali, gerarchia estendibile dagli utenti | 9 ottobre 2026, riga 5 | Testo identico |
| DEC 10 | 09/10/2026 — Livelli: solo scolastici di base, senza scuola dell'infanzia | 9 ottobre 2026, riga 6 | Testo identico |
| DEC 11 | 09/10/2026 — Anno minimo di pubblicazione: 1940 | 9 ottobre 2026, riga 7 | Testo identico |
| DEC 12 | 09/10/2026 — Duplicati: ISBN, oppure titolo + autori + anno se l'ISBN manca | 9 ottobre 2026, riga 8 | Testo identico + nota di rimando alla decisione che la cambia |
| DEC 13 | 09/10/2026 — Eliminazione dei libri: modificatori e amministratori, con conferma | 9 ottobre 2026, riga 9 | Testo identico |
| DEC 14 | 09/10/2026 — Tag: i modificatori li aggiungono, solo gli amministratori li rinominano o eliminano | 9 ottobre 2026, riga 10 | Testo identico |
| DEC 15 | 09/10/2026 — Login obbligatorio anche per consultare | 9 ottobre 2026, riga 11 | Testo identico + nota di rimando alla decisione che la cambia |
| DEC 16 | 09/10/2026 — Aggiunte ricerca per testo e filtri | 9 ottobre 2026, riga 12 | Testo identico |
| DEC 17 | 09/10/2026 — Obbligatori: titolo, autori, anno, almeno una categoria | 9 ottobre 2026, riga 13 | Testo identico |
| DEC 18 | 09/10/2026 — Campi aggiuntivi: lingua e note | 9 ottobre 2026, riga 14 | Testo identico |
| DEC 19 | 09/10/2026 — Duplicati (modifica della decisione precedente): stesso ISBN → salvataggio bloccato;… | 9 ottobre 2026, riga 15 | Testo identico |
| DEC 20 | 09/10/2026 — ISBN: ammessa la X finale nell'ISBN-10; salvato sempre come ISBN-13 | 9 ottobre 2026, riga 16 | Testo identico |
| DEC 21 | 09/10/2026 — Autori: gli enti (es. Microsoft) si scrivono nel campo cognome; stesso nome e cognome… | 9 ottobre 2026, riga 17 | Testo identico |
| DEC 22 | 09/10/2026 — Elenchi di autori, editori e donatori: gestione (rinomina, unione delle voci doppie)… | 9 ottobre 2026, riga 18 | Testo identico + nota di rimando alla decisione che la cambia |
| DEC 23 | 09/10/2026 — Tag: l'amministratore può spostare un tag sotto un altro padre, senza creare cicli | 9 ottobre 2026, riga 19 | Testo identico |
| DEC 24 | 09/10/2026 — Tag: un tag con sotto-tag non può essere eliminato | 9 ottobre 2026, riga 20 | Testo identico |
| DEC 25 | 09/10/2026 — Tag: a un libro si possono assegnare insieme un tag e un suo sotto-tag | 9 ottobre 2026, riga 21 | Testo identico |
| DEC 26 | 09/10/2026 — Nessun campo numerico aggiuntivo (es. edizione, numero di pagine) | 9 ottobre 2026, riga 22 | Testo identico |
| DEC 27 | 09/10/2026 — Utenti: campo "attivo" per disattivarli senza eliminarli | 9 ottobre 2026, riga 23 | Testo identico |
| DEC 28 | 09/10/2026 — Libri: registrare data di inserimento, data di ultima modifica e gli utenti che le… | 9 ottobre 2026, riga 24 | Testo identico |
| DEC 29 | 09/10/2026 — Nomi di tabelle e campi del database in inglese | 9 ottobre 2026, riga 25 | Testo identico |
| DEC 30 | 09/10/2026 — Elenchi (modifica della decisione precedente): un autore, editore o donatore rimasto… | 9 ottobre 2026, riga 26 | Testo identico |
| DEC 31 | 09/10/2026 — Utenti: l'ultimo amministratore attivo non può essere eliminato, disattivato né… | 9 ottobre 2026, riga 27 | Testo identico |
| DEC 32 | 09/10/2026 — Dettaglio del libro: in fondo si mostrano chi l'ha inserito e quando, chi l'ha… | 9 ottobre 2026, riga 28 | Testo identico |
| DEC 33 | 09/10/2026 — Utenti: l'amministratore può eliminare un utente solo se non compare in nessun libro… | 9 ottobre 2026, riga 29 | Testo identico |
| DEC 34 | 09/10/2026 — Nessuno storico delle modifiche dei libri: si conserva solo l'ultima. Di conseguenza… | 9 ottobre 2026, riga 30 | Testo identico |
| DEC 35 | 09/10/2026 — Utenti: un amministratore non può eliminare, disattivare né cambiare il ruolo del… | 9 ottobre 2026, riga 31 | Testo identico |
| DEC 36 | 09/10/2026 — Password: ogni utente può cambiare la propria; l'amministratore può reimpostare quella… | 9 ottobre 2026, riga 32 | Testo identico |
| DEC 37 | 09/10/2026 — Password: almeno 8 caratteri, con almeno una maiuscola, una minuscola, un numero e un… | 9 ottobre 2026, riga 33 | Testo identico |
| DEC 38 | 09/10/2026 — Password: dopo una reimpostazione l'utente non è obbligato a cambiarla | 9 ottobre 2026, riga 34 | Testo identico |
| DEC 39 | 12/10/2026 — Consultazione libera (modifica della decisione "Login obbligatorio anche per… | 12 ottobre 2026, riga 1 | Testo identico |
| DEC 40 | 12/10/2026 — Ruoli: eliminato il ruolo visualizzatore; i ruoli degli utenti sono solo modificatore… | 12 ottobre 2026, riga 2 | Testo identico |
| DEC 41 | 12/10/2026 — Dati visibili ai visitatori: per ora tutti (chi ha inserito e modificato il libro,… | 12 ottobre 2026, riga 3 | Testo identico; "(sezione 9)" → "(`requisiti.md`, sezione 9)" |
| DEC 42 | 12/10/2026 — Utente disattivato mentre è collegato: la sessione viene chiusa e torna visitatore | 12 ottobre 2026, riga 4 | Testo identico |
| DEC 43 | 12/10/2026 — Sicurezza: i permessi si controllano sul server a ogni richiesta (RNF-03) | 12 ottobre 2026, riga 5 | Testo identico |
| DEC 44 | 12/10/2026 — Catalogo: colonne titolo, autori, anno, editore, categorie, livelli, donatore; ISBN,… | 12 ottobre 2026, riga 6 | Testo identico |
| DEC 45 | 12/10/2026 — Catalogo diviso in pagine da 25 libri (RF-02) | 12 ottobre 2026, riga 7 | Testo identico |
| DEC 46 | 12/10/2026 — Esportazione Excel e PDF: tutti i campi del libro (anche ISBN, lingua, note) e tutti i… | 12 ottobre 2026, riga 8 | Testo identico |
| DEC 47 | 12/10/2026 — Tag: il modificatore può aggiungerli sia dal modulo del libro sia dalla schermata di… | 12 ottobre 2026, riga 9 | Testo identico |
| DEC 48 | 12/10/2026 — "Modifica" ed "Elimina" di un libro solo nella pagina di dettaglio, non nelle righe… | 12 ottobre 2026, riga 10 | Testo identico |
| DEC 49 | 12/10/2026 — Ogni nuova password (cambio, creazione utente, reimpostazione) si scrive due volte per… | 12 ottobre 2026, riga 11 | Testo identico |
| DEC 50 | 12/10/2026 — Dopo il salvataggio di un libro si va al suo dettaglio, con il messaggio "Libro salvato." | 12 ottobre 2026, riga 12 | Testo identico |
| DEC 51 | 12/10/2026 — Chi apre una pagina che non può vedere riceve una pagina di errore con i link "Accedi"… | 12 ottobre 2026, riga 13 | Testo identico |
| DEC 52 | 12/10/2026 — Richiesta di conferma anche per eliminare un tag, eliminare o disattivare un utente,… | 12 ottobre 2026, riga 14 | Testo identico |
| DEC 53 | 13/10/2026 — Cambio della propria password: la nuova deve essere diversa da quella attuale (CD-08) | 13 ottobre 2026, riga 1 | Testo identico |
| DEC 54 | 13/10/2026 — Username: da 3 a 50 caratteri; solo lettere senza accenti, numeri, punto, trattino e… | 13 ottobre 2026, riga 2 | Testo identico |
| DEC 55 | 13/10/2026 — Login: lo username scritto viene trasformato in minuscolo, maiuscole e minuscole non… | 13 ottobre 2026, riga 3 | Testo identico |
| DEC 56 | 13/10/2026 — La regola "niente JavaScript" vale solo per i mockup: nell'applicazione JavaScript si… | 13 ottobre 2026, riga 4 | Testo identico |
| DEC 57 | 13/10/2026 — Dettaglio del libro: autori con il nome per esteso; ISBN nella forma ISBN-13 salvata,… | 13 ottobre 2026, riga 5 | Testo identico |
| DEC 58 | 13/10/2026 — Modulo del libro: suggerimenti sulle voci già presenti per il cognome degli autori,… | 13 ottobre 2026, riga 6 | Testo identico |
| DEC 59 | 13/10/2026 — Moduli con errori: riepilogo in cima e messaggio sotto ogni campo sbagliato; i dati… | 13 ottobre 2026, riga 7 | Testo identico |
| DEC 60 | 13/10/2026 — Cambio della propria password: dopo il cambio l'utente resta collegato; "Annulla"… | 13 ottobre 2026, riga 8 | Testo identico |
| DEC 61 | 13/10/2026 — Tag: in ogni sezione (categorie, livelli) un modulo "Aggiungi" senza il campo Tipo;… | 13 ottobre 2026, riga 9 | Testo identico |
| DEC 62 | 13/10/2026 — Tag: un solo testo per il nome già usato, nel modulo del libro e nella gestione dei… | 13 ottobre 2026, riga 10 | Testo identico |
| DEC 63 | 13/10/2026 — Utenti: nel modulo del nuovo utente nessun ruolo è preselezionato; se un utente non si… | 13 ottobre 2026, riga 11 | Testo identico |
| DEC 64 | 13/10/2026 — Utenti: la password si può reimpostare anche a un utente disattivato (RF-20) | 13 ottobre 2026, riga 12 | Testo identico |
| DEC 65 | 13/10/2026 — Elenchi: autori divisi in pagine da 25; l'unione si fa in due passi (scelta della voce… | 13 ottobre 2026, riga 13 | Testo identico |
| DEC 66 | 13/10/2026 — Login: se si arriva dalla pagina di accesso negato, dopo il login si torna alla pagina… | 13 ottobre 2026, riga 14 | Testo identico |
| DEC 67 | 13/10/2026 — Pagine di errore: oltre ad "Accesso negato" e "Libro non trovato", una pagina "Pagina… | 13 ottobre 2026, riga 15 | Testo identico |
| DEC 68 | 13/10/2026 — PDF esportato: in cima titolo, data e ora dell'esportazione, ricerca e filtri… | 13 ottobre 2026, riga 16 | Testo identico |
| DEC 69 | 13/10/2026 — Ogni operazione che va a buon fine mostra un messaggio di conferma (RNF-04); nei… | 13 ottobre 2026, riga 17 | Testo identico |
| DEC 70 | 13/10/2026 — Testi dell'interfaccia con linguaggio neutro rispetto al genere (RNF-05); dopo il… | 13 ottobre 2026, riga 18 | Testo identico |
| DEC 71 | 13/10/2026 — I messaggi sulle operazioni sugli utenti nominano l'utente (es. "Utente «sara»… | 13 ottobre 2026, riga 19 | Testo identico |

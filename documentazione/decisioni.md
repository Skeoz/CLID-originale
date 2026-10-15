# Registro delle decisioni

Le decisioni prese sul progetto, in ordine di data. Ogni nuova decisione si
aggiunge **in fondo**, sotto la sua data. Quando una decisione ne cambia una
precedente, lo dice nel testo ("modifica della decisione…"); la decisione
precedente resta nel registro, con una nota.

- **Chi**: chi ha preso la decisione (Andrea o la professoressa).
- I requisiti che ne derivano sono in [`requisiti.md`](requisiti.md); i
  codici tra parentesi (RF-xx, CD-xx…) rimandano lì, i codici D-xx alle
  decisioni sull'interfaccia in [`mockup/LEGGIMI.md`](mockup/LEGGIMI.md).

## 8 ottobre 2026

| Decisione | Chi |
|-----------|-----|
| Autori: nome e cognome in due campi separati | Andrea |
| Editore e donatore: elenchi separati (entità), non testo libero nel libro | Andrea |
| Categorie e livelli: un'unica entità Tag, con un campo "tipo" (categoria / livello) e un riferimento al tag padre per la gerarchia | Andrea |
| Lingua: elenco fisso (italiano, inglese, francese, tedesco, spagnolo, altro) | Andrea |

## 9 ottobre 2026

| Decisione | Chi |
|-----------|-----|
| Aggiungere l'ISBN tra i dati del libro | Professoressa |
| Più autori per libro; più categorie e più livelli per libro | Professoressa |
| Una sola copia per libro | Professoressa |
| Del donatore si salva solo il nome | Professoressa |
| Categorie e livelli: pochi tag iniziali, gerarchia estendibile dagli utenti | Professoressa |
| Livelli: solo scolastici di base, senza scuola dell'infanzia | Andrea |
| Anno minimo di pubblicazione: 1940 | Andrea |
| Duplicati: ISBN, oppure titolo + autori + anno se l'ISBN manca *(modificata lo stesso giorno, vedi più sotto)* | Andrea |
| Eliminazione dei libri: modificatori e amministratori, con conferma | Andrea |
| Tag: i modificatori li aggiungono, solo gli amministratori li rinominano o eliminano | Andrea |
| Login obbligatorio anche per consultare *(superata il 12/10/2026: consultazione libera)* | Andrea |
| Aggiunte ricerca per testo e filtri | Andrea |
| Obbligatori: titolo, autori, anno, almeno una categoria | Andrea |
| Campi aggiuntivi: lingua e note | Andrea |
| Duplicati (modifica della decisione precedente): stesso ISBN → salvataggio bloccato; stesso titolo + autori + anno, con almeno uno dei due libri senza ISBN → avviso e l'utente decide. Titoli confrontati ignorando maiuscole, accenti e punteggiatura; l'ordine degli autori non conta | Andrea |
| ISBN: ammessa la X finale nell'ISBN-10; salvato sempre come ISBN-13 | Andrea |
| Autori: gli enti (es. Microsoft) si scrivono nel campo cognome; stesso nome e cognome = stessa persona (lo stesso vale per editori e donatori) | Andrea |
| Elenchi di autori, editori e donatori: gestione (rinomina, unione delle voci doppie) solo per l'amministratore, a bassa priorità; le voci senza libri si tengono *(la parte "le voci senza libri si tengono" è stata modificata lo stesso giorno, vedi più sotto)* | Andrea |
| Tag: l'amministratore può spostare un tag sotto un altro padre, senza creare cicli | Andrea |
| Tag: un tag con sotto-tag non può essere eliminato | Andrea |
| Tag: a un libro si possono assegnare insieme un tag e un suo sotto-tag | Andrea |
| Nessun campo numerico aggiuntivo (es. edizione, numero di pagine) | Andrea |
| Utenti: campo "attivo" per disattivarli senza eliminarli | Andrea |
| Libri: registrare data di inserimento, data di ultima modifica e gli utenti che le hanno fatte | Andrea |
| Nomi di tabelle e campi del database in inglese | Andrea |
| Elenchi (modifica della decisione precedente): un autore, editore o donatore rimasto senza libri viene eliminato automaticamente | Andrea |
| Utenti: l'ultimo amministratore attivo non può essere eliminato, disattivato né cambiato di ruolo | Andrea |
| Dettaglio del libro: in fondo si mostrano chi l'ha inserito e quando, chi l'ha modificato per ultimo e quando | Andrea |
| Utenti: l'amministratore può eliminare un utente solo se non compare in nessun libro (né come chi l'ha inserito né come ultimo a modificarlo); gli altri si possono solo disattivare | Andrea |
| Nessuno storico delle modifiche dei libri: si conserva solo l'ultima. Di conseguenza un utente si può eliminare se non risulta come autore dell'inserimento o dell'ultima modifica di nessun libro presente nel catalogo | Andrea |
| Utenti: un amministratore non può eliminare, disattivare né cambiare il ruolo del proprio account; deve farlo un altro amministratore | Andrea |
| Password: ogni utente può cambiare la propria; l'amministratore può reimpostare quella di un altro utente | Andrea |
| Password: almeno 8 caratteri, con almeno una maiuscola, una minuscola, un numero e un carattere speciale | Andrea |
| Password: dopo una reimpostazione l'utente non è obbligato a cambiarla | Andrea |

## 12 ottobre 2026

| Decisione | Chi |
|-----------|-----|
| Consultazione libera (modifica della decisione "Login obbligatorio anche per consultare"): chi non ha fatto il login (visitatore) può consultare, cercare, filtrare, ordinare ed esportare il catalogo e vedere il dettaglio dei libri; il login serve solo a modificatori e amministratori | Andrea |
| Ruoli: eliminato il ruolo visualizzatore; i ruoli degli utenti sono solo modificatore e amministratore | Andrea |
| Dati visibili ai visitatori: per ora tutti (chi ha inserito e modificato il libro, donatore, note), anche nell'esportazione; i dati di inserimento e ultima modifica sono nel file Excel ma non nel PDF (precisazione del 13/10/2026); da rivedere se diventa un problema (`requisiti.md`, sezione 9) | Andrea |
| Utente disattivato mentre è collegato: la sessione viene chiusa e torna visitatore | Andrea |
| Sicurezza: i permessi si controllano sul server a ogni richiesta (RNF-03) | Andrea |
| Catalogo: colonne titolo, autori, anno, editore, categorie, livelli, donatore; ISBN, lingua e note solo nel dettaglio (RF-02) | Andrea |
| Catalogo diviso in pagine da 25 libri (RF-02) | Andrea |
| Esportazione Excel e PDF: tutti i campi del libro (anche ISBN, lingua, note) e tutti i libri trovati, non solo la pagina aperta, rispettando ricerca, filtri e ordinamento (RF-09, RF-10) | Andrea |
| Tag: il modificatore può aggiungerli sia dal modulo del libro sia dalla schermata di gestione dei tag (RT-01) | Andrea |
| "Modifica" ed "Elimina" di un libro solo nella pagina di dettaglio, non nelle righe del catalogo | Andrea |
| Ogni nuova password (cambio, creazione utente, reimpostazione) si scrive due volte per conferma | Andrea |
| Dopo il salvataggio di un libro si va al suo dettaglio, con il messaggio "Libro salvato." | Andrea |
| Chi apre una pagina che non può vedere riceve una pagina di errore con i link "Accedi" o "Torna al catalogo" (RNF-03) | Andrea |
| Richiesta di conferma anche per eliminare un tag, eliminare o disattivare un utente, unire due voci degli elenchi; non per il cambio di ruolo | Andrea |

## 13 ottobre 2026

| Decisione | Chi |
|-----------|-----|
| Cambio della propria password: la nuova deve essere diversa da quella attuale (CD-08) | Andrea |
| Username: da 3 a 50 caratteri; solo lettere senza accenti, numeri, punto, trattino e trattino basso; salvato sempre in minuscolo (CD-09) | Andrea |
| Login: lo username scritto viene trasformato in minuscolo, maiuscole e minuscole non contano (CD-09) | Andrea |
| La regola "niente JavaScript" vale solo per i mockup: nell'applicazione JavaScript si può usare, e i requisiti non riportano limiti che derivano da quella regola | Andrea |
| Dettaglio del libro: autori con il nome per esteso; ISBN nella forma ISBN-13 salvata, senza trattini; campi facoltativi vuoti mostrati come "—"; "Ultima modifica di …" compare solo se il libro è stato modificato dopo l'inserimento (RF-14) | Andrea |
| Modulo del libro: suggerimenti sulle voci già presenti per il cognome degli autori, l'editore e il donatore; con un solo autore "Rimuovi" è disattivato; nota "Solo cifre, dal 1940 al 2026" sotto l'anno e nota sui sotto-tag sotto le categorie; messaggi "Ogni autore deve avere il cognome." e, sotto il campo ISBN, "ISBN già presente nel catalogo." (CD-04, CD-05) | Andrea |
| Moduli con errori: riepilogo in cima e messaggio sotto ogni campo sbagliato; i dati scritti restano, tranne le password, che vanno riscritte | Andrea |
| Cambio della propria password: dopo il cambio l'utente resta collegato; "Annulla" torna al catalogo (RF-19) | Andrea |
| Tag: in ogni sezione (categorie, livelli) un modulo "Aggiungi" senza il campo Tipo; accanto a ogni tag il numero dei libri a cui è assegnato direttamente; nel menu "Sposta" mancano il tag stesso e i suoi sotto-tag; "Elimina" sempre attivo, con il messaggio di rifiuto per i tag con libri o sotto-tag; "Rinomina" con "Salva" e "Annulla" (RT-01…RT-06) | Andrea |
| Tag: un solo testo per il nome già usato, nel modulo del libro e nella gestione dei tag: "Esiste già un tag «Python» sotto «Programmazione»." (per i tag principali: "… tra i tag principali.") | Andrea |
| Utenti: nel modulo del nuovo utente nessun ruolo è preselezionato; se un utente non si può eliminare, il messaggio offre "Disattiva" (con conferma) e "Annulla" (RF-11, RF-17) | Andrea |
| Utenti: la password si può reimpostare anche a un utente disattivato (RF-20) | Andrea |
| Elenchi: autori divisi in pagine da 25; l'unione si fa in due passi (scelta della voce da tenere, poi conferma); il campo "Voce da tenere" ha i suggerimenti mentre si scrive; se una rinomina usa un nome già esistente si propone l'unione, con una seconda conferma perché l'unione non si può annullare (RF-12) | Andrea |
| Login: se si arriva dalla pagina di accesso negato, dopo il login si torna alla pagina che si voleva aprire (RF-01) | Andrea |
| Pagine di errore: oltre ad "Accesso negato" e "Libro non trovato", una pagina "Pagina non trovata" per gli indirizzi sbagliati (D-07) | Andrea |
| PDF esportato: in cima titolo, data e ora dell'esportazione, ricerca e filtri applicati; tabella con tutti i campi del libro; numero di pagina in fondo. Il file Excel ha le stesse colonne nello stesso ordine, più in fondo "Inserito da", "Inserito il", "Ultima modifica di" e "Ultima modifica il"; il PDF non le ha, per restare leggibile su A4. Colonne elencate in mockup/LEGGIMI.md (RF-09, RF-10) | Andrea |
| Ogni operazione che va a buon fine mostra un messaggio di conferma (RNF-04); nei mockup ogni operazione ha la sua variante con il messaggio, compresi login e logout | Andrea |
| Testi dell'interfaccia con linguaggio neutro rispetto al genere (RNF-05); dopo il logout: "Disconnessione effettuata: ora stai consultando il catalogo come visitatore." | Andrea |
| I messaggi sulle operazioni sugli utenti nominano l'utente (es. "Utente «sara» disattivato.", "Ruolo di «giulia» cambiato in amministratore.") | Andrea |

## 15 ottobre 2026

| Decisione | Chi |
|-----------|-----|
| Non occuparsi del database: il modello logico dei dati (`modello-dati.md`, `diagramma-er.png`) non è più un documento di riferimento e passa in `archivio/` | Professoressa |

# Requisiti

Stato: **versione 8** — aggiornata con le decisioni prese durante la progettazione
del modello dei dati (9 ottobre 2026).
Fonti: appunti del primo colloquio (ottobre 2026), risposte della professoressa
su Teams (9 ottobre 2026), decisioni prese da me (vedi sezione 8).

## 1. Obiettivo
Una web application per catalogare i libri di informatica posseduti da una
biblioteca, in modo da poterli consultare, cercare, tenere aggiornati ed esportare.

## 2. Utenti e ruoli

Per usare l'applicazione bisogna sempre accedere con un account, anche solo per
consultare il catalogo.

| Ruolo | Cosa può fare |
|-------|---------------|
| Visualizzatore | Consultare, cercare, filtrare, ordinare ed esportare il catalogo; cambiare la propria password |
| Modificatore | Tutto ciò che fa il visualizzatore, più aggiungere, modificare ed eliminare libri e aggiungere nuovi tag |
| Amministratore | Tutto ciò che fa il modificatore, più gestire gli utenti e i ruoli, reimpostare le password degli altri utenti, rinominare, spostare ed eliminare i tag, gestire gli elenchi di autori, editori e donatori |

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
| RF-01 | L'utente accede con le sue credenziali; ciò che può fare dipende dal suo ruolo. |
| RF-02 | Gli utenti possono vedere l'elenco dei libri e il dettaglio di ogni libro. |
| RF-03 | Gli utenti possono ordinare l'elenco per qualsiasi colonna. |
| RF-04 | Gli utenti possono cercare per testo in titolo, autori e ISBN. |
| RF-05 | Gli utenti possono filtrare l'elenco per categoria, livello di istruzione, donatore e anno (o intervallo di anni). |
| RF-06 | Modificatori e amministratori possono aggiungere un libro. |
| RF-07 | Modificatori e amministratori possono modificare un libro esistente. |
| RF-08 | Modificatori e amministratori possono eliminare un libro, dopo una richiesta di conferma. |
| RF-09 | Gli utenti possono esportare in Excel l'elenco così come lo vedono (con ricerca, filtri e ordinamento applicati) *(proposta)*. |
| RF-10 | Gli utenti possono esportare in PDF l'elenco così come lo vedono *(proposta)*. |
| RF-11 | Gli amministratori possono creare utenti e assegnare loro un ruolo. |
| RF-12 | Gli amministratori possono gestire gli elenchi di autori, editori e donatori: rinominare una voce e unire due voci doppie (es. "Prentice Hall" e "Prentice-Hall"). *Bassa priorità.* |
| RF-13 | Gli amministratori possono disattivare un utente (e riattivarlo): un utente disattivato non può più accedere, ma resta registrato. |
| RF-14 | Per ogni libro l'applicazione registra data e ora di inserimento, data e ora dell'ultima modifica e gli utenti che hanno fatto le due operazioni. La pagina di dettaglio del libro le mostra in fondo: chi ha inserito il libro e quando, chi lo ha modificato per ultimo e quando. |
| RF-15 | Deve esserci sempre almeno un amministratore attivo: l'ultimo amministratore attivo non può essere eliminato, disattivato né cambiato di ruolo. |
| RF-16 | Quando un autore, un editore o un donatore resta senza libri (perché un libro è stato eliminato o modificato), viene eliminato automaticamente. |
| RF-17 | Gli amministratori possono eliminare un utente solo se non risulta come autore dell'inserimento o dell'ultima modifica di nessun libro presente nel catalogo (RF-14). Gli altri utenti si possono solo disattivare (RF-13). Valgono sempre RF-15 e RF-18. Nota: non c'è uno storico delle modifiche, quindi conta solo chi ha fatto l'*ultima* modifica di un libro (vedi `modello-dati.md`, §1.8). |
| RF-18 | Un amministratore non può eliminare, disattivare né cambiare il ruolo del proprio account: deve farlo un altro amministratore. |
| RF-19 | Ogni utente, qualunque sia il suo ruolo, può cambiare la propria password. |
| RF-20 | Gli amministratori possono reimpostare la password di un altro utente (per esempio se l'ha dimenticata). Dopo la reimpostazione l'utente non è obbligato a cambiarla. |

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

## 7. Requisiti non funzionali

| ID | Requisito |
|----|-----------|
| RNF-01 | L'interfaccia è in italiano. |
| RNF-02 | Tutto il processo di sviluppo è documentato (prompt, tempi, token, risultati). |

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

Le voci segnate *(proposta)* nel documento sono scelte ragionevoli non ancora
confermate: si possono cambiare senza problemi.

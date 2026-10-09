# Requisiti

Stato: **versione 2** — aggiornata con le risposte della professoressa (9 ottobre 2026).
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
| Visualizzatore | Consultare, cercare, filtrare, ordinare ed esportare il catalogo |
| Modificatore | Tutto ciò che fa il visualizzatore, più aggiungere, modificare ed eliminare libri e aggiungere nuovi tag |
| Amministratore | Tutto ciò che fa il modificatore, più gestire gli utenti e i ruoli, rinominare ed eliminare i tag |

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
| Lingua | no | Es. italiano, inglese |
| Donatore | no | Solo il nome, per eventuali ringraziamenti. Vuoto se il libro non è stato donato |
| Note | no | Testo libero |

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
| RT-02 | Solo gli amministratori possono rinominare o eliminare un tag. |
| RT-03 | Un tag assegnato ad almeno un libro non può essere eliminato *(proposta)*: prima va tolto dai libri. |
| RT-04 | Filtrando per un tag si vedono anche i libri dei suoi sotto-tag *(proposta)*: es. filtrando "Programmazione" compaiono anche i libri di "Programmazione → Python". |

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

## 6. Controlli sui dati

| ID | Controllo |
|----|-----------|
| CD-01 | I campi numerici devono contenere numeri interi non negativi. |
| CD-02 | L'anno di pubblicazione non può essere nel futuro. |
| CD-03 | L'anno di pubblicazione non può essere precedente al **1940** (prima dei primi computer elettronici). |
| CD-04 | Un libro non può essere inserito due volte. È un duplicato se: **ha lo stesso ISBN** di un libro già presente, oppure, quando l'ISBN manca, ha **stesso titolo, stessi autori e stesso anno** (senza distinguere maiuscole e minuscole). |
| CD-05 | I campi obbligatori (sezione 3) non possono essere vuoti. |
| CD-06 | Se inserito, l'ISBN deve essere valido: 10 o 13 cifre (trattini e spazi ammessi) e cifra di controllo corretta. |

## 7. Requisiti non funzionali

| ID | Requisito |
|----|-----------|
| RNF-01 | L'interfaccia è in italiano. |
| RNF-02 | Tutto il processo di sviluppo è documentato (prompt, tempi, token, risultati). |

## 8. Registro delle decisioni

| Data | Decisione | Chi |
|------|-----------|-----|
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

Le voci segnate *(proposta)* nel documento sono scelte ragionevoli non ancora
confermate: si possono cambiare senza problemi.

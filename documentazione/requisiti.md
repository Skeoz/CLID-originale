# Requisiti

Stato: **bozza** — da rivedere con la professoressa.
Fonte: appunti del primo colloquio con la professoressa (ottobre 2026).

## 1. Obiettivo
Una web application per catalogare i libri di informatica posseduti da una
biblioteca, in modo da poterli consultare, tenere aggiornati ed esportare.

## 2. Utenti e ruoli

| Ruolo | Cosa può fare |
|-------|---------------|
| Visualizzatore | Consultare, cercare, ordinare ed esportare il catalogo |
| Modificatore | Tutto ciò che fa il visualizzatore, più aggiungere e modificare libri |
| Amministratore | Tutto ciò che fa il modificatore, più gestire utenti e ruoli |

## 3. Dati di un libro

| Campo | Note |
|-------|------|
| Titolo | Obbligatorio |
| Autore/i | Obbligatorio — uno o più? *(domanda D2)* |
| Editore | |
| Anno di pubblicazione | Vedi i controlli |
| Categoria | Area dell'informatica: programmazione, database, … *(elenco da definire, D4)* |
| Livello di istruzione | In che scuola si può usare il libro *(valori da definire, D4)* |
| Donatore | Chi ha donato il libro alla biblioteca *(D6)* |

## 4. Requisiti funzionali

| ID | Requisito |
|----|-----------|
| RF-01 | L'utente accede con le sue credenziali; ciò che può fare dipende dal suo ruolo. |
| RF-02 | Gli utenti possono vedere l'elenco dei libri. |
| RF-03 | Gli utenti possono ordinare l'elenco per qualsiasi colonna. |
| RF-04 | Modificatori e amministratori possono aggiungere un libro. |
| RF-05 | Modificatori e amministratori possono modificare un libro esistente. |
| RF-06 | Gli utenti possono esportare il catalogo in Excel. |
| RF-07 | Gli utenti possono esportare il catalogo in PDF. |
| RF-08 | Gli amministratori possono creare utenti e assegnare i ruoli. |

*Da discutere:* ricerca e filtri (per categoria, livello, donatore)? Eliminazione dei libri: chi può farla?

## 5. Controlli sui dati

| ID | Controllo |
|----|-----------|
| CD-01 | I campi numerici non possono essere negativi. |
| CD-02 | L'anno di pubblicazione non può essere nel futuro. |
| CD-03 | L'anno di pubblicazione non può essere troppo vecchio *(soglia: D5)*. |
| CD-04 | Uno stesso libro non può essere inserito due volte *(cosa conta come duplicato: D1)*. |
| CD-05 | I campi obbligatori non possono essere vuoti. |

## 6. Requisiti non funzionali

| ID | Requisito |
|----|-----------|
| RNF-01 | L'interfaccia è in italiano. |
| RNF-02 | Tutto il processo di sviluppo è documentato (prompt, tempi, token, risultati). |

## 7. Domande aperte per la professoressa

- **D1** — Usiamo l'ISBN? Come si riconosce un duplicato (ISBN, oppure titolo + autore + edizione)?
- **D2** — Un libro può avere più autori? E più categorie?
- **D3** — Teniamo traccia di più copie dello stesso libro (per esempio donate da persone diverse)?
- **D4** — Quali sono i valori possibili per categoria e livello di istruzione?
- **D5** — Quanto vecchio è "troppo vecchio" per l'anno di pubblicazione?
- **D6** — Il donatore è solo un nome o serve un'anagrafica con i contatti (privacy)?
- **D7** — I libri si possono eliminare? Da chi?

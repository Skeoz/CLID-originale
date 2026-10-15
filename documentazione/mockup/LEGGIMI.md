# Mockup

Stato: **versione 9** (13 ottobre 2026) — elenco delle schermate ricavato da
`requisiti.md` versione 16 e `modello-dati.md` versione 11. I punti da decidere
D-01…D-08 sono stati decisi (vedi in fondo). Rispetto alla versione 3: dopo la
revisione dei mockup 03 e 04, nuova variante `02-catalogo-libro-eliminato`,
riga "Ultima modifica" del dettaglio solo dopo una modifica, due note nel
modulo libro, messaggi sul cognome degli autori e sull'ISBN già presente.
Rispetto alla versione 4: dopo la revisione dei mockup 05 e 06, nuova password
diversa da quella attuale (CD-08), un modulo "Aggiungi" per ogni sezione dei
tag, nuove varianti `06-tag-aggiunto` e `06-tag-rinomina`, esempi dei messaggi
dei tag allineati ai mockup.
Rispetto alla versione 5: dopo la revisione dei mockup 07 e 08, nuova variante
`07-utenti-creato`, pulsante "Annulla" nell'errore di eliminazione di un
utente, regole e messaggi dello username (CD-09).
Rispetto alla versione 6: dopo la revisione dei mockup 09, 10 e 11 e il
controllo finale, ritorno alla pagina richiesta dopo il login, nuova variante
`11-errore-pagina-non-trovata`, campo con suggerimenti per l'unione delle voci,
un solo testo per il nome di tag già usato, nuova sezione 12 con il PDF
esportato e le colonne del file Excel.
Rispetto alla versione 7: ogni operazione riuscita mostra un messaggio di
conferma (RNF-04), con una variante per ognuna (login e logout, tag creato dal
modulo libro, tag rinominato, spostato ed eliminato, operazioni sugli utenti,
voci rinominate e unite); colonne di inserimento e ultima modifica nel file
Excel ma non nel PDF.
Rispetto alla versione 8: testi dell'interfaccia neutri rispetto al genere
(RNF-05), nuovo messaggio dopo il logout, messaggi sugli utenti con il nome
dell'utente.

- `html/` — mockup in HTML statico, stile wireframe. Si aprono con
  `html/index.html`, anche offline; i link tra le pagine funzionano.
- `screenshot/` — immagini PNG dei mockup (per la tesi e per i confronti).

I mockup **non** sono l'applicazione: servono solo a decidere cosa c'è in ogni
schermata e dove si trova. Il codice dell'applicazione è in `src/`.

## Nomi dei file

- Mockup: `html/NN-nome.html`, per esempio `01-accesso.html`, `02-catalogo-visitatore.html`.
  Se una schermata ha più varianti (per ruolo, con errori, con una richiesta di
  conferma), ogni variante è un file: `NN-nome-variante.html`.
- Screenshot: stesso nome del mockup, con estensione `.png`.
- Se una schermata cambia molto, si tiene la vecchia e si aggiunge la versione:
  `02-catalogo-visitatore-v2.html`.

## Legenda

- **Chi**: **V** = visitatore (senza login), **M** = modificatore, **A** = amministratore.
  "Tutti" = V, M e A.
- **Requisito**: RF-xx, RT-xx, CD-xx, RNF-xx sono in `requisiti.md`; "§3" è la
  sezione 3 di `requisiti.md`; "MD §x" è una sezione di `archivio/modello-dati.md`
  (in archivio dal 15/10/2026: non è più un documento di riferimento).
- *(proposta)*: elemento che non deriva direttamente da un requisito, ma che
  propongo io. Da confermare.
- "D-xx": una delle decisioni sull'interfaccia elencate in fondo, già
  riportate nel registro delle decisioni (`decisioni.md`).

## Elenco delle schermate

| # | Schermata | Chi la vede | Varianti (file) |
|---|-----------|-------------|-----------------|
| — | Indice dei mockup | — (solo per navigare i mockup) | `index.html` |
| 01 | Accesso (login) | V | `01-accesso`, `01-accesso-errore`, `01-accesso-disattivato` |
| 02 | Catalogo (elenco dei libri) | Tutti | `02-catalogo-visitatore`, `02-catalogo-modificatore`, `02-catalogo-amministratore`, `02-catalogo-nessun-risultato`, `02-catalogo-errore-anno`, `02-catalogo-errore-intervallo`, `02-catalogo-account-disattivato`, `02-catalogo-libro-eliminato`, `02-catalogo-accesso-effettuato`, `02-catalogo-uscito` |
| 03 | Dettaglio libro | Tutti | `03-dettaglio-visitatore`, `03-dettaglio-modificatore`, `03-dettaglio-conferma-eliminazione`, `03-dettaglio-salvato` |
| 04 | Modulo libro (aggiungi / modifica) | M, A | `04-libro-aggiungi`, `04-libro-modifica`, `04-libro-errori`, `04-libro-duplicato-isbn`, `04-libro-possibile-duplicato`, `04-libro-nuovo-tag`, `04-libro-tag-creato` |
| 05 | Gestione account (il proprio) | M, A | `05-account`, `05-account-errori`, `05-account-password-cambiata` |
| 06 | Gestione tag | M (solo aggiunta), A | `06-tag-modificatore`, `06-tag-aggiunto`, `06-tag-amministratore`, `06-tag-rinomina`, `06-tag-rinominato`, `06-tag-sposta`, `06-tag-spostato`, `06-tag-errori`, `06-tag-conferma-eliminazione`, `06-tag-eliminato` |
| 07 | Gestione utenti | A | `07-utenti`, `07-utenti-creato`, `07-utenti-ruolo-cambiato`, `07-utenti-conferma-disattivazione`, `07-utenti-disattivato`, `07-utenti-riattivato`, `07-utenti-conferma-eliminazione`, `07-utenti-eliminato`, `07-utenti-password-reimpostata`, `07-utenti-errore-eliminazione`, `07-utenti-errore-ultimo-admin` |
| 08 | Nuovo utente | A | `08-nuovo-utente`, `08-nuovo-utente-errori` |
| 09 | Reimposta la password di un utente | A | `09-reimposta-password`, `09-reimposta-password-errori` |
| 10 | Gestione elenchi (autori, editori, donatori) — *bassa priorità* | A | `10-elenchi-autori`, `10-elenchi-editori`, `10-elenchi-donatori`, `10-elenchi-unione`, `10-elenchi-nome-esistente`, `10-elenchi-rinominata`, `10-elenchi-unite` |
| 11 | Pagine di errore | Tutti | `11-errore-accesso-negato`, `11-errore-non-trovato`, `11-errore-pagina-non-trovata` |
| 12 | File esportati (PDF ed Excel) — non sono schermate | Tutti | `12-esportazione-pdf` |

Mappa della navigazione:

```
                     ┌──────────── 01 Accesso
                     │  "Accedi"       │ login riuscito
                     │                 ▼
  (apertura) ──► 02 Catalogo ◄──── "Esci" (torna visitatore)
                     │  clic su un titolo
                     ▼
               03 Dettaglio ──"Modifica"──► 04 Modulo libro ──"Salva"──► 03 (libro salvato)
                     │ "Elimina" + conferma
                     ▼
               02 Catalogo ("Libro eliminato")

  Intestazione (M, A):  Gestisci account → 05   ·   Tag → 06
  Intestazione (solo A): Utenti → 07 (→ 08 Nuovo utente, → 09 Reimposta password)
                         Elenchi → 10
  Catalogo: "Esporta in PDF" → 12 (file PDF esportato)
```

---

## Intestazione comune a tutte le pagine

Compare in cima a ogni schermata (tranne 01, che ha un'intestazione ridotta).

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Nome dell'applicazione "Catalogo Libri", link al catalogo (02) | Tutti | RF-02 |
| Link "Accedi" → 01 | V | RF-01 |
| Username e ruolo dell'utente collegato (es. "giulia · modificatore") | M, A | RF-01 |
| Link "Gestisci account" → 05, accanto a username e ruolo | M, A | RF-19 |
| Link "Esci": chiude la sessione e torna al catalogo come visitatore | M, A | RF-01 |
| Link "Tag" → 06 | M, A | RT-01, RT-02 |
| Link "Utenti" → 07 | A | RF-11, RF-13, RF-17, RF-20 |
| Link "Elenchi" → 10 | A | RF-12 |
| Messaggi di conferma o di errore, in un riquadro sotto l'intestazione. Ogni operazione riuscita ha il suo messaggio di conferma | Tutti | RNF-04 *(proposta: la posizione)* |

I link riservati non compaiono a chi non ha il ruolo, ma questo non basta: il
server controlla comunque i permessi a ogni richiesta (RNF-03, vedi schermata 11).

---

## 01 — Accesso (login)

**Chi la vede:** V (chi vuole accedere come modificatore o amministratore).
**Si raggiunge da:** link "Accedi" nell'intestazione del catalogo (RF-01).
**Dopo il login:** si torna al catalogo, nella versione per l'utente collegato *(proposta)*.
Se si è arrivati al login dalla pagina di accesso negato (11), si torna invece
alla pagina che si voleva aprire (RF-01).

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Intestazione ridotta: nome dell'applicazione + link "← Torna al catalogo" | V | RF-01 |
| Campo "Username" (maiuscole e minuscole non contano: viene trasformato in minuscolo) | V | RF-01, MD §1.8, CD-09 |
| Campo "Password" (caratteri nascosti) | V | RF-01, MD §1.8 |
| Pulsante "Accedi" | V | RF-01 |
| Nota "Hai dimenticato la password? Chiedi di reimpostarla a chi ha il ruolo di amministratore." | V | RF-20 *(proposta)* |

**Messaggi**

| Quando | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Username o password sbagliati (non si dice quale dei due, per sicurezza) | "Username o password non corretti." | RF-01 | `01-accesso-errore` |
| Un campo è vuoto | "Inserisci username e password." | RF-01 *(proposta)* | `01-accesso-errore` |
| Account disattivato, anche con la password giusta | "Il tuo account è stato disattivato: non puoi accedere. Puoi comunque consultare il catalogo senza login." | RF-13 | `01-accesso-disattivato` |

---

## 02 — Catalogo (elenco dei libri)

**Chi la vede:** tutti, anche senza login (RF-02). È la pagina iniziale.
**Varianti per ruolo:** cambiano l'intestazione e il pulsante "+ Aggiungi libro";
l'elenco, la ricerca, i filtri e l'esportazione sono uguali per tutti.

### Ricerca e filtri

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Casella di ricerca "Cerca per titolo, autore o ISBN" + pulsante "Cerca" | Tutti | RF-04 |
| Filtro "Categoria": menu a tendina con la gerarchia dei tag rientrata (es. "Programmazione", "— Linguaggio C"); include i libri dei sotto-tag | Tutti | RF-05, RT-04 |
| Filtro "Livello di istruzione": come il precedente, con la gerarchia dei livelli | Tutti | RF-05, RT-04 |
| Filtro "Donatore": menu a tendina con i donatori | Tutti | RF-05 |
| Filtro "Anno": due campi "dal" e "al" (uno solo compilato = anno minimo o massimo) | Tutti | RF-05 |
| Pulsanti "Applica filtri" e "Azzera filtri" | Tutti | RF-05 *(proposta)* |

### Elenco

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Contatore dei risultati (es. "24 libri") | Tutti | *(proposta)* |
| Tabella con le colonne: Titolo, Autori, Anno, Editore, Categorie, Livelli, Donatore (ISBN, lingua e note solo nel dettaglio) | Tutti | RF-02, D-01 |
| Il titolo è un link al dettaglio (03) | Tutti | RF-02 |
| Intestazioni di colonna cliccabili per ordinare; la colonna attiva mostra ▲ (crescente) o ▼ (decrescente) | Tutti | RF-03 |
| Ordinamento iniziale: per titolo, dalla A alla Z | Tutti | *(proposta)* |
| Autori mostrati nell'ordine della copertina (es. "B. W. Kernighan, D. M. Ritchie") | Tutti | MD §1.3 |
| Paginazione da 25 libri per pagina: "‹ Precedente · Pagina 1 di 3 · Successiva ›" | Tutti | RF-02, D-02 |
| Pulsante "+ Aggiungi libro" → 04 | M, A | RF-06 |

### Esportazione

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Pulsante "Esporta in Excel" | Tutti | RF-09 |
| Pulsante "Esporta in PDF" | Tutti | RF-10 |
| Se non ci sono libri trovati, i pulsanti di esportazione sono disattivati | Tutti | *(proposta)* |
| Nota accanto ai pulsanti: "Esporta tutti i libri trovati (non solo questa pagina), con ricerca, filtri e ordinamento attivi e con tutti i campi, compresi ISBN, lingua e note." | Tutti | RF-09, RF-10, D-01, D-02 |

**Messaggi**

| Quando | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Nessun libro corrisponde a ricerca e filtri | "Nessun libro corrisponde alla ricerca." + link "Azzera filtri" | RF-04, RF-05 | `02-catalogo-nessun-risultato` |
| Anno del filtro non valido (testo, decimali, segno meno) | "L'anno deve essere un numero intero positivo." | CD-01 | `02-catalogo-errore-anno` |
| Anno "dal" maggiore di "al" | "L'anno iniziale non può essere successivo all'anno finale." | RF-05 *(proposta)* | `02-catalogo-errore-intervallo` |
| Dopo il login | "Accesso effettuato come «giulia» (modificatore)." | RF-01, RNF-04 *(proposta: il testo)* | `02-catalogo-accesso-effettuato` |
| Dopo "Esci" | "Disconnessione effettuata: ora stai consultando il catalogo come visitatore." | RF-01, RNF-04 | `02-catalogo-uscito` |
| Account disattivato mentre l'utente era collegato | "Il tuo account è stato disattivato: la sessione è stata chiusa. Puoi continuare a consultare il catalogo." | RF-13 | `02-catalogo-account-disattivato` |
| Dopo l'eliminazione di un libro | "Il libro «…» è stato eliminato." | RF-08 | `02-catalogo-libro-eliminato` |

---

## 03 — Dettaglio libro

**Chi la vede:** tutti, anche senza login (RF-02).
**Varianti per ruolo:** M e A vedono in più i pulsanti "Modifica" ed "Elimina".
Il dettaglio dell'amministratore è uguale a quello del modificatore.

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Link "← Torna al catalogo" (mantiene ricerca, filtri e ordinamento) | Tutti | RF-02 *(proposta: mantenere i filtri)* |
| Titolo | Tutti | RF-02, §3 |
| Autori, nell'ordine della copertina | Tutti | §3, MD §1.3 |
| Anno di pubblicazione | Tutti | §3 |
| ISBN, nella forma ISBN-13 salvata | Tutti | §3, CD-06 |
| Editore | Tutti | §3 |
| Categorie, con il percorso nella gerarchia (es. "Programmazione → Linguaggio C") | Tutti | §3, §4 |
| Livelli di istruzione, con il percorso | Tutti | §3, §4 |
| Lingua | Tutti | §3 |
| Donatore | Tutti | §3 (visibile a tutti: PR-02) |
| Note | Tutti | §3 (visibili a tutti: PR-03) |
| I campi facoltativi vuoti si mostrano come "—" | Tutti | *(proposta)* |
| In fondo: "Inserito da giulia il 12/10/2026 alle 10:15 — Ultima modifica di andrea il 14/10/2026 alle 16:40". La parte "Ultima modifica di …" compare solo se il libro è stato modificato dopo l'inserimento; appena inserito si vede solo "Inserito da giulia il 15/10/2026 alle 11:02" | Tutti | RF-14 (visibile a tutti: PR-01) |
| Pulsante "Modifica" → 04 (solo qui, non nelle righe del catalogo) | M, A | RF-07, D-04 |
| Pulsante "Elimina" → richiesta di conferma (solo qui, non nelle righe del catalogo) | M, A | RF-08, D-04 |

**Richiesta di conferma** (variante `03-dettaglio-conferma-eliminazione`)

| Elemento | Requisito |
|----------|-----------|
| Riquadro sopra la pagina: "Vuoi eliminare il libro «The C Programming Language» (1988)? L'operazione non si può annullare." | RF-08 |
| Pulsanti "Annulla" (resta sul dettaglio) ed "Elimina" (elimina e torna al catalogo con il messaggio di conferma) | RF-08 |

**Messaggi**

| Quando | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Dopo aver aggiunto o modificato il libro (dopo il salvataggio si va al dettaglio) | "Libro salvato." | RF-06, RF-07, D-06 | `03-dettaglio-salvato` |

---

## 04 — Modulo libro (aggiungi / modifica)

**Chi la vede:** M, A (RF-06, RF-07).
**Si raggiunge da:** "+ Aggiungi libro" nel catalogo (modulo vuoto, titolo
"Aggiungi libro") oppure "Modifica" nel dettaglio (modulo già compilato, titolo
"Modifica libro"). Il modulo è uguale nei due casi e per i due ruoli.

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Legenda "* campo obbligatorio" | M, A | CD-05 |
| Titolo * | M, A | §3, CD-05 |
| Autori *: una riga per autore con i campi "Nome" e "Cognome"; pulsanti "↑" "↓" per cambiare l'ordine, "Rimuovi", e "+ Aggiungi autore" | M, A | §3, MD §1.2, MD §1.3 |
| Suggerimenti sugli autori già presenti mentre si scrive (elenco a discesa del browser) | M, A | MD §1.2 |
| Nota sotto gli autori: "Per un ente (es. Microsoft) scrivi il nome nel campo Cognome e lascia vuoto il Nome." | M, A | MD §1.2 |
| Anno di pubblicazione * (solo cifre), con la nota "Solo cifre, dal 1940 al 2026." (l'anno finale è quello in corso) | M, A | §3, CD-01, CD-02, CD-03 |
| ISBN, con la nota "10 o 13 caratteri; trattini e spazi ammessi. Facoltativo per i libri senza ISBN." | M, A | §3, CD-06 |
| Editore, con suggerimenti sugli editori già presenti | M, A | §3, MD §1.4 |
| Categorie *: albero dei tag di tipo categoria con caselle di spunta (si possono spuntare un tag e un suo sotto-tag) | M, A | §3, §4, MD §1.6 |
| Nota sotto le categorie: "Puoi spuntare anche un tag e un suo sotto-tag insieme." | M, A | MD §1.6 |
| Link "+ Nuovo tag" sotto le categorie | M, A | RT-01, D-03 |
| Livelli di istruzione: albero dei livelli con caselle di spunta | M, A | §3, §4 |
| Link "+ Nuovo tag" sotto i livelli | M, A | RT-01, D-03 |
| Lingua: menu a tendina (nessuna, italiano, inglese, francese, tedesco, spagnolo, altro) | M, A | §3, MD §1.1 |
| Donatore, con suggerimenti e la nota "Lascia vuoto se il libro non è stato donato." | M, A | §3, MD §1.5 |
| Note (testo su più righe) | M, A | §3 |
| Solo in modifica, in fondo e non modificabili: chi ha inserito il libro e quando, chi l'ha modificato per ultimo e quando | M, A | RF-14 *(proposta)* |
| Pulsanti "Salva" e "Annulla" (torna alla pagina di provenienza senza salvare) | M, A | RF-06, RF-07 |

**Nuovo tag dal modulo** (variante `04-libro-nuovo-tag`): cliccando "+ Nuovo tag"
si apre un piccolo riquadro sotto l'albero.

| Elemento | Requisito |
|----------|-----------|
| Campo "Nome del tag" | RT-01, MD §1.6 |
| Menu "Posizione": "— tag principale —" oppure uno dei tag dello stesso tipo (rientrati) | RT-01, MD §1.6 |
| Pulsanti "Crea tag" e "Annulla"; il nuovo tag compare già spuntato nell'albero, con il messaggio "Tag «JavaScript» aggiunto e spuntato. Il libro non è ancora stato salvato." (variante `04-libro-tag-creato`) | RT-01, RNF-04 |

**Messaggi di errore** (variante `04-libro-errori`): accanto al campo
sbagliato, più un riepilogo in cima "Il libro non è stato salvato: correggi i
campi evidenziati." *(proposta)*. I dati già scritti restano nel modulo.

| Controllo | Testo | Requisito |
|-----------|-------|-----------|
| Titolo vuoto | "Il titolo è obbligatorio." | CD-05 |
| Autore senza cognome (anche quando l'unica riga degli autori è vuota) | "Ogni autore deve avere il cognome." | CD-05, MD §1.2 |
| Stesso autore inserito due volte | "L'autore «Ritchie» è inserito due volte." | MD §1.3 |
| Anno vuoto | "L'anno di pubblicazione è obbligatorio." | CD-05 |
| Anno con lettere, decimali o segno meno | "L'anno deve essere un numero intero, senza segni né decimali." | CD-01 |
| Anno nel futuro | "L'anno di pubblicazione non può essere nel futuro (al massimo 2026)." | CD-02 |
| Anno prima del 1940 | "L'anno di pubblicazione non può essere precedente al 1940." | CD-03 |
| ISBN di lunghezza sbagliata | "L'ISBN deve avere 10 o 13 caratteri (trattini e spazi esclusi)." | CD-06 |
| ISBN con cifra di controllo sbagliata | "L'ISBN non è valido: la cifra di controllo non è corretta. Controlla di averlo copiato bene." | CD-06 |
| Nessuna categoria spuntata | "Scegli almeno una categoria." | CD-05 |
| Nuovo tag con nome vuoto | "Il nome del tag è obbligatorio." | CD-05 |
| Nuovo tag con un nome già usato nella stessa posizione | "Esiste già un tag «Python» sotto «Programmazione»." (per i tag principali: "Esiste già un tag «Reti» tra i tag principali.") | MD §1.6 |

**Duplicato certo — salvataggio bloccato** (variante `04-libro-duplicato-isbn`)

| Elemento | Requisito |
|----------|-----------|
| Riquadro di errore: "Esiste già un libro con questo ISBN: «The C Programming Language» di B. W. Kernighan, D. M. Ritchie (1988). Il libro non è stato salvato." | CD-04 (a) |
| Link "Apri il libro già presente" → 03 | CD-04 (a) |
| Il modulo resta compilato; il campo ISBN è evidenziato, con sotto il messaggio "ISBN già presente nel catalogo." | CD-04 (a) |

**Possibile duplicato — avviso** (variante `04-libro-possibile-duplicato`)

| Elemento | Requisito |
|----------|-----------|
| Riquadro di avviso: "Possibile duplicato: nel catalogo c'è già «The C Programming Language» di B. W. Kernighan, D. M. Ritchie (1988), con lo stesso titolo, gli stessi autori e lo stesso anno. Vuoi salvare comunque?" | CD-04 (b) |
| Link "Apri il libro già presente" → 03 | CD-04 (b) |
| Pulsanti "Torna al modulo" e "Salva comunque" | CD-04 (b) |

---

## 05 — Gestione account

**Chi la vede:** M, A, ognuno per il proprio account (RF-19).
**Si raggiunge da:** link "Gestisci account" nell'intestazione.
Per ora l'unica operazione sul proprio account è il cambio della password
(RF-19): username e ruolo si vedono ma non si possono cambiare (il ruolo lo
cambia un amministratore, RF-11, RF-18).

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Riquadro "Il tuo account": username e ruolo, in sola lettura | M, A | MD §1.8 *(proposta)* |
| Sezione "Cambia password" con i campi qui sotto | M, A | RF-19 |
| Campo "Password attuale" | M, A | RF-19, MD §3 (RF-19 e RF-20) |
| Campo "Nuova password" | M, A | RF-19 |
| Campo "Ripeti la nuova password" | M, A | D-05 |
| Regole della password elencate sotto il campo: almeno 8 caratteri, una maiuscola, una minuscola, un numero, un carattere speciale; diversa da quella attuale | M, A | CD-07, CD-08 |
| Pulsanti "Salva" e "Annulla" | M, A | RF-19 |

**Messaggi**

| Quando | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Password attuale sbagliata | "La password attuale non è corretta." | RF-19 | `05-account-errori` |
| Nuova password che non rispetta una regola (un messaggio per ogni regola mancante) | es. "La password deve contenere almeno un carattere speciale." | CD-07 | `05-account-errori` |
| Nuova password uguale a quella attuale | "La nuova password deve essere diversa da quella attuale." | CD-08 | `05-account-errori` |
| Le due nuove password sono diverse | "Le due password non coincidono." | D-05 | `05-account-errori` |
| Password cambiata | "La password è stata cambiata." | RF-19 | `05-account-password-cambiata` |

---

## 06 — Gestione tag

**Chi la vede:** M (solo per aggiungere tag, RT-01) e A (anche per rinominare,
spostare ed eliminare, RT-02).
**Si raggiunge da:** link "Tag" nell'intestazione.

| Elemento | Chi | Requisito |
|----------|-----|-----------|
| Due sezioni: "Categorie" e "Livelli di istruzione" | M, A | §4, MD §1.6 |
| In ogni sezione, l'albero dei tag rientrato, con accanto a ogni tag il numero dei libri a cui è assegnato direttamente, senza contare i sotto-tag (es. "Linguaggio C — 12 libri", "Istituto professionale — nessun libro") | M, A | §4, RT-03 |
| In fondo a ogni sezione, un modulo "Aggiungi una categoria" / "Aggiungi un livello di istruzione": Nome, Posizione ("— tag principale —" o un tag della stessa sezione), pulsante "Aggiungi". Il tipo del nuovo tag è quello della sezione | M, A | RT-01, MD §1.6, D-03 |
| Per ogni tag: "Rinomina" → il nome diventa un campo modificabile, con "Salva" e "Annulla" (variante `06-tag-rinomina`) | A | RT-02 |
| Per ogni tag: "Sposta" → menu "Nuova posizione" con "— tag principale —" e i tag dello stesso tipo, esclusi il tag stesso e i suoi sotto-tag; la posizione attuale è indicata; pulsante "Sposta" (variante `06-tag-sposta`) | A | RT-02, RT-05 |
| Per ogni tag: "Elimina" (sempre attivo) → richiesta di conferma; se il tag ha libri o sotto-tag, al posto della conferma compare il messaggio di rifiuto | A | RT-02, RT-03, RT-06 |

**Richiesta di conferma** (variante `06-tag-conferma-eliminazione`):
"Vuoi eliminare il tag «Istituto professionale»?" con "Annulla" ed "Elimina" (D-08).

**Messaggi** (variante `06-tag-errori`)

| Quando | Testo | Requisito |
|--------|-------|-----------|
| Nome vuoto | "Il nome del tag è obbligatorio." | CD-05 |
| Nome già usato nella stessa posizione (aggiunta o rinomina) | "Esiste già un tag «Python» sotto «Programmazione»." (per i tag principali: "Esiste già un tag «Reti» tra i tag principali."), come nel modulo libro | MD §1.6 |
| Eliminazione di un tag assegnato a dei libri | "Il tag «Linguaggio C» è assegnato a 12 libri: toglilo prima dai libri." | RT-03 |
| Eliminazione di un tag con sotto-tag | "Il tag «Programmazione» ha 5 sotto-tag: spostali o eliminali prima." | RT-06 |
| Spostamento sotto sé stesso o un suo sotto-tag | "Non puoi spostare «Programmazione» sotto un suo sotto-tag." | RT-05 |
| Operazione riuscita | "Tag aggiunto." (`06-tag-aggiunto`) / "Tag rinominato." (`06-tag-rinominato`) / "Tag spostato." (`06-tag-spostato`) / "Tag eliminato." (`06-tag-eliminato`) | RT-01, RT-02, RNF-04 |

---

## 07 — Gestione utenti

**Chi la vede:** A (RF-11).
**Si raggiunge da:** link "Utenti" nell'intestazione.

| Elemento | Requisito |
|----------|-----------|
| Pulsante "+ Nuovo utente" → 08 | RF-11 |
| Tabella degli utenti: Username, Ruolo (modificatore / amministratore), Stato (attivo / disattivato), Azioni | RF-11, RF-13, MD §1.8 |
| Azione "Rendi amministratore" / "Rendi modificatore" (senza richiesta di conferma, D-08) | RF-11, RF-15 |
| Azione "Disattiva" (utente attivo) oppure "Riattiva" (utente disattivato) | RF-13 |
| Azione "Reimposta password" → 09 | RF-20 |
| Azione "Elimina" | RF-17 |
| La riga del proprio account è segnata "(tu)" e non ha le azioni sopra: c'è solo il link "Gestisci account" → 05 | RF-18, RF-19 |

**Richieste di conferma**

| Azione | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Disattiva | "Vuoi disattivare l'utente «giulia»? Non potrà più accedere, ma l'account resterà registrato e i libri che ha inserito o modificato continueranno a mostrare il suo nome." — "Annulla" / "Disattiva" | RF-13 | `07-utenti-conferma-disattivazione` |
| Elimina | "Vuoi eliminare l'utente «marco»? L'operazione non si può annullare." — "Annulla" / "Elimina" | RF-17 | `07-utenti-conferma-eliminazione` |

**Messaggi**

| Quando | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Eliminazione di un utente che compare in dei libri | "L'utente «giulia» risulta in 5 libri (come chi li ha inseriti o modificati per ultimo): non può essere eliminato, ma puoi disattivarlo." + pulsanti "Disattiva" (porta alla richiesta di conferma della disattivazione) e "Annulla" | RF-17 | `07-utenti-errore-eliminazione` |
| Disattivazione, eliminazione o cambio di ruolo dell'ultimo account amministratore attivo | "Non puoi disattivare l'ultimo account amministratore attivo." (e varianti per "eliminare" e "cambiare il ruolo") | RF-15 | `07-utenti-errore-ultimo-admin` |
| Azione sul proprio account (solo se la richiesta arriva fuori dall'interfaccia, perché i comandi sono nascosti) | "Non puoi disattivare il tuo account: chiedilo a un'altra persona con il ruolo di amministratore." | RF-18, RNF-03 | — |
| Utente creato | "Utente «marco» creato." | RF-11, RNF-04 | `07-utenti-creato` |
| Ruolo cambiato | "Ruolo di «giulia» cambiato in amministratore." | RF-11, RNF-04 | `07-utenti-ruolo-cambiato` |
| Utente disattivato | "Utente «giulia» disattivato." | RF-13, RNF-04 | `07-utenti-disattivato` |
| Utente riattivato | "Utente «sara» riattivato." | RF-13, RNF-04 | `07-utenti-riattivato` |
| Utente eliminato | "Utente «marco» eliminato." | RF-17, RNF-04 | `07-utenti-eliminato` |
| Password reimpostata (dalla schermata 09) | "Password reimpostata per l'utente «sara»." | RF-20, RNF-04 | `07-utenti-password-reimpostata` |

---

## 08 — Nuovo utente

**Chi la vede:** A (RF-11).
**Si raggiunge da:** "+ Nuovo utente" nella gestione utenti.

| Elemento | Requisito |
|----------|-----------|
| Campo "Username" con le regole elencate sotto: da 3 a 50 caratteri; solo lettere senza accenti, numeri, punto, trattino e trattino basso, senza spazi; viene salvato in minuscolo ("Giulia" diventa "giulia") | RF-11, MD §1.8, CD-09 |
| Campo "Password" con le regole elencate sotto | RF-11, CD-07 |
| Campo "Ripeti la password" | D-05 |
| Scelta del ruolo: "Modificatore" / "Amministratore" (pulsanti di scelta) | RF-11 |
| Pulsanti "Crea utente" e "Annulla" (tornano a 07) | RF-11 |

**Messaggi** (variante `08-nuovo-utente-errori`)

| Quando | Testo | Requisito |
|--------|-------|-----------|
| Username vuoto | "Lo username è obbligatorio." | MD §1.8 |
| Username troppo corto o troppo lungo | "Lo username deve avere da 3 a 50 caratteri." | CD-09 |
| Username con spazi, lettere accentate o altri caratteri non ammessi | "Lo username può contenere solo lettere senza accenti, numeri, punto, trattino e trattino basso." | CD-09 |
| Username già usato (il confronto avviene dopo la trasformazione in minuscolo) | "Lo username «giulia» è già usato." | MD §1.8, MD §3 (Altri vincoli) |
| Password che non rispetta una regola | es. "La password deve contenere almeno una lettera maiuscola." | CD-07 |
| Le due password sono diverse | "Le due password non coincidono." | D-05 |
| Ruolo non scelto | "Scegli il ruolo." | RF-11 |

---

## 09 — Reimposta la password di un utente

**Chi la vede:** A, solo per un account diverso dal proprio (RF-20), anche se
l'utente è disattivato.
**Si raggiunge da:** "Reimposta password" nella riga di un utente (07).

| Elemento | Requisito |
|----------|-----------|
| Titolo "Reimposta la password di «sara»" (nell'esempio sara è disattivata) | RF-20 |
| Campo "Nuova password" con le regole elencate sotto | RF-20, CD-07 |
| Campo "Ripeti la nuova password" | D-05 |
| Nota: "sara non dovrà cambiarla al primo accesso: comunicagliela di persona." | RF-20 |
| Pulsanti "Reimposta" e "Annulla" (tornano a 07) | RF-20 |

**Messaggi** (variante `09-reimposta-password-errori`): gli stessi errori di
CD-07 e "Le due password non coincidono." Se va a buon fine si torna a 07 con
"Password reimpostata per l'utente «sara»." (variante `07-utenti-password-reimpostata`).

---

## 10 — Gestione elenchi (autori, editori, donatori)

**Chi la vede:** A (RF-12). *Bassa priorità.*
**Si raggiunge da:** link "Elenchi" nell'intestazione.

| Elemento | Requisito |
|----------|-----------|
| Tre schede: "Autori", "Editori", "Donatori" (una variante per scheda) | RF-12 |
| Tabella delle voci: nome (per gli autori: Nome e Cognome), numero di libri collegati | RF-12, MD §1.9 |
| Nota: "Le voci che restano senza libri vengono eliminate automaticamente." | RF-16 |
| Autori divisi in pagine da 25 voci, in ordine di cognome | RF-12 |
| Per ogni voce: "Rinomina" (campo modificabile + "Salva" e "Annulla"; per gli autori i campi Nome e Cognome) | RF-12, MD §1.9 |
| Per ogni voce: "Unisci con…" → riquadro sotto la riga con il campo "Voce da tenere" (con il numero di libri di ogni voce) e i pulsanti "Unisci" e "Annulla"; poi la richiesta di conferma. Nell'applicazione "Voce da tenere" è un campo con suggerimenti mentre si scrive | RF-12, MD §1.9 |

**Richiesta di conferma dell'unione** (variante `10-elenchi-unione`)

| Elemento | Requisito |
|----------|-----------|
| "Vuoi unire «Prentice-Hall» (3 libri) a «Prentice Hall» (12 libri)? I 3 libri passeranno a «Prentice Hall» e «Prentice-Hall» sarà eliminato." | RF-12, MD §1.9 |
| Pulsanti "Annulla" e "Unisci" | RF-12 |

**Messaggi**

| Quando | Testo | Requisito | Variante |
|--------|-------|-----------|----------|
| Rinomina con un nome già esistente | "Esiste già l'editore «Prentice Hall». Vuoi unire le due voci?" — "Annulla" / "Unisci". "Unisci" porta alla richiesta di conferma dell'unione: le conferme sono due perché l'unione non si può annullare | MD §1.9, MD §3 (Autori) | `10-elenchi-nome-esistente` |
| Nome vuoto (per gli autori: cognome vuoto) | "Il nome è obbligatorio." / "Il cognome è obbligatorio." | CD-05 | — |
| Voce rinominata | "Voce rinominata." | RF-12, RNF-04 | `10-elenchi-rinominata` |
| Voci unite | "Voci unite." | RF-12, RNF-04 | `10-elenchi-unite` |

---

## 11 — Pagine di errore

**Chi la vede:** chiunque arrivi a una pagina che non può vedere, per esempio
aprendo un link salvato o scritto a mano.

| Variante | Quando | Contenuto | Requisito |
|----------|--------|-----------|-----------|
| `11-errore-accesso-negato` | Un visitatore apre una pagina riservata (es. "Aggiungi libro"), oppure un modificatore apre una pagina dell'amministratore | "Non hai i permessi per questa pagina." Al visitatore anche: "Accedi per continuare." + link "Accedi"; a tutti link "Torna al catalogo" | RNF-03, D-07 |
| `11-errore-non-trovato` | Il libro cercato non esiste più (es. eliminato da un altro utente) | "Il libro che cerchi non esiste o è stato eliminato." + link "Torna al catalogo" | RF-02 *(proposta)* |
| `11-errore-pagina-non-trovata` | Un indirizzo sbagliato (es. scritto a mano con un errore) | "La pagina che cerchi non esiste: controlla l'indirizzo." + link "Torna al catalogo" | D-07 |

Dopo "Accedi" dalla pagina di accesso negato e il login, si torna alla pagina
che si voleva aprire (RF-01).

---

## 12 — File esportati (PDF ed Excel)

**Chi li ottiene:** tutti, anche senza login (RF-09, RF-10), con "Esporta in
PDF" ed "Esporta in Excel" nel catalogo (02). Non sono schermate: il mockup
`12-esportazione-pdf` mostra l'anteprima del PDF.
Entrambi i file contengono **tutti i libri trovati** (non solo la pagina
aperta), con ricerca, filtri e ordinamento attivi, e **tutti i campi del
libro** (D-01, D-02). Il file Excel ha in più, in fondo, i dati di inserimento
e ultima modifica (RF-14); il PDF no, per restare leggibile su A4.

**PDF** (variante `12-esportazione-pdf`)

| Elemento | Requisito |
|----------|-----------|
| Titolo "Catalogo Libri — Elenco dei libri" | RF-10 |
| Data e ora dell'esportazione (es. "Esportato il 13/10/2026 alle 11:30") | RF-10 |
| Numero di libri trovati, ricerca, filtri e ordinamento applicati (es. "Categoria: Programmazione (comprese le sottovoci) · Anno: dal 2000 · Ordinamento: titolo, dalla A alla Z") | RF-04, RF-05, RF-10 |
| Tabella con tutti i campi del libro, nell'ordine delle colonne 1–10 del file Excel qui sotto (senza i dati di inserimento e ultima modifica); campi vuoti mostrati come "—"; intestazioni ripetute su ogni pagina | RF-10, D-01 |
| In fondo a ogni pagina: data dell'esportazione e "Pagina N di M" | RF-10 |
| Formato A4 orizzontale, nome del file con la data (es. `catalogo-libri-2026-10-13.pdf`) | *(proposta)* |

**Excel** — una riga per libro, con i nomi delle colonne nella prima riga.
Colonne, in quest'ordine:

| # | Colonna | Contenuto |
|---|---------|-----------|
| 1 | Titolo | |
| 2 | Autori | Nome e cognome, nell'ordine della copertina, separati da virgola |
| 3 | Anno di pubblicazione | |
| 4 | ISBN | Forma ISBN-13 salvata, come testo (per non perdere cifre) |
| 5 | Editore | |
| 6 | Categorie | Separate da virgola |
| 7 | Livelli di istruzione | Separati da virgola |
| 8 | Lingua | Come nell'interfaccia (es. "inglese") |
| 9 | Donatore | |
| 10 | Note | |
| 11 | Inserito da | Username di chi ha inserito il libro (RF-14) |
| 12 | Inserito il | Data e ora dell'inserimento (es. 12/10/2026 10:15) |
| 13 | Ultima modifica di | Username di chi ha fatto l'ultima modifica; all'inserimento è chi ha inserito il libro (MD §1.1) |
| 14 | Ultima modifica il | Data e ora dell'ultima modifica |

---

## Ruoli × azioni

Il visitatore è chi usa l'applicazione senza login: non è un ruolo degli utenti.

| Azione | Visitatore (senza login) | Modificatore | Amministratore | Schermata | Requisito |
|--------|:------------------------:|:------------:|:--------------:|-----------|-----------|
| Vedere / cercare / filtrare / ordinare il catalogo | ✅ | ✅ | ✅ | 02 | RF-02…RF-05 |
| Esportare il catalogo in Excel e PDF | ✅ | ✅ | ✅ | 02, 12 | RF-09, RF-10 |
| Vedere il dettaglio di un libro | ✅ | ✅ | ✅ | 03 | RF-02, RF-14 |
| Fare il login | ✅ (per diventare M o A) | | | 01 | RF-01 |
| Cambiare la propria password | | ✅ | ✅ | 05 | RF-19 |
| Aggiungere / modificare / eliminare libri | | ✅ | ✅ | 03, 04 | RF-06…RF-08 |
| Aggiungere nuovi tag | | ✅ | ✅ | 04, 06 | RT-01 |
| Rinominare / spostare / eliminare tag | | | ✅ | 06 | RT-02, RT-05 |
| Gestire gli utenti (creare, cambiare ruolo, disattivare, eliminare) | | | ✅ | 07, 08 | RF-11, RF-13, RF-15, RF-17, RF-18 |
| Reimpostare la password di un altro utente | | | ✅ | 09 | RF-20 |
| Gestire gli elenchi di autori, editori e donatori | | | ✅ | 10 | RF-12 |

---

## Decisioni sull'interfaccia

Scelte che i requisiti non fissavano, decise da Andrea il 12/10/2026 e
riportate nel registro delle decisioni (allora in `requisiti.md` versione 10,
ora in `decisioni.md`).

| # | Domanda | Decisione |
|---|---------|-----------|
| D-01 | Quali colonne ha la tabella del catalogo? Cosa contiene l'esportazione? | Tabella: Titolo, Autori, Anno, Editore, Categorie, Livelli, Donatore; ISBN, lingua e note solo nel dettaglio. L'esportazione (Excel e PDF) contiene **tutti i campi** del libro, anche ISBN, lingua e note, rispettando ricerca, filtri e ordinamento attivi (RF-09, RF-10). Solo il file Excel contiene anche chi ha inserito e modificato il libro e quando (13/10/2026) |
| D-02 | Il catalogo è diviso in pagine? | Sì, 25 libri per pagina. L'esportazione comprende **tutti i libri trovati**, non solo quelli della pagina aperta |
| D-03 | Dove il modificatore aggiunge un tag (RT-01)? | In entrambi i posti: dal modulo del libro ("+ Nuovo tag") e dalla schermata Tag |
| D-04 | "Modifica" ed "Elimina" anche nelle righe del catalogo, o solo nel dettaglio? | Solo nel dettaglio: tabella più semplice e meno eliminazioni per errore |
| D-05 | Quando si sceglie una nuova password, si chiede di scriverla due volte? | Sì (05, 08, 09) |
| D-06 | Dopo aver salvato un libro, dove si va? | Al dettaglio del libro, con il messaggio "Libro salvato." |
| D-07 | Cosa vede chi apre una pagina che non può vedere (RNF-03)? | Una pagina di errore con link "Accedi" o "Torna al catalogo" (schermata 11) |
| D-08 | Serve una conferma anche per eliminare un tag, cambiare il ruolo di un utente o unire due voci? | Sì per eliminare un tag, eliminare o disattivare un utente, unire due voci; no per il cambio di ruolo (si annulla facilmente) |

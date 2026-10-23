# Mockup di CLID

Mockup delle schermate dell'applicazione, ricavati da
`../Requisiti/requisiti.md` e dal class diagram.

- `html/` — mockup in HTML statico. Si aprono con il browser, anche offline;
  i link tra le pagine già fatte funzionano.
- `screenshot/` — immagini PNG dei mockup, con lo stesso nome del file HTML.

I mockup **non** sono l'applicazione: servono a decidere cosa c'è in ogni
schermata e dove si trova. I dati di esempio rispettano le definizioni di
`requisiti.md`.

## Regole dei mockup

- **Collegati ai requisiti**: ogni requisito funzionale ha almeno una
  schermata; ogni pagina elenca in fondo i codici dei requisiti che copre.
- **Navigabili**: le pagine sono collegate come nell'applicazione vera. Un
  link verso una pagina non ancora fatta ha `href="#"`.
- **Tag come alberi**: i tag si vedono sempre come alberi che si aprono e si
  chiudono, in due blocchi, «Argomenti» e «Tipi di istruzione»; un tag con
  più super-tag compare sotto ognuno.
- **Messaggi**: si mostrano i messaggi di conferma e di errore e le richieste
  di conferma più importanti, ognuno in una variante.
- **Interfaccia in italiano, semplice (KISS)**, senza JavaScript e senza
  librerie esterne.

## Aspetto

Un solo foglio di stile, `html/stile.css`, comune a tutte le pagine. Tema
sobrio in blu di Prussia: niente gradienti, ombre, emoji.

| Uso | Colore |
|-----|--------|
| Colore principale (intestazione, pulsanti, link, titoli), pulsante + scelto | blu di Prussia `#003153` |
| Colore secondario (filetto sotto l'intestazione, «Libro in evidenza») | oro antico `#9a7b4f` |
| Sfondo della pagina / dei riquadri | `#faf7f2` / `#ffffff` |
| Testo | `#222629` |
| Conferma | verde `#44704a` |
| Errore, pulsante − scelto, azioni pericolose (Elimina, Rifiuta, Disattiva) | mattone `#b4432f` |
| Avviso, richiesta di conferma | ocra `#8a6a1f` |
| Tag di tipo argomento | verdino `#e2f2dc`, testo `#234d2b` |
| Tag di tipo tipo di istruzione | giallino `#fbf2c8`, testo `#4f420c` |

Tutti i testi hanno un contrasto di almeno 4,5:1 con il loro sfondo.

Font: Georgia per titoli e numeri grandi, Segoe UI per il testo.

## Nomi dei file

- `html/NN-nome-variante.html`, per esempio `01-pagina-iniziale-contributore.html`.
- Ogni variante (per ruolo, con un messaggio, con una richiesta di conferma)
  è un file a parte.
- Lo screenshot ha lo stesso nome, con estensione `.png`.

## Intestazione

Compare in cima a ogni pagina. A sinistra «CLID» con sotto il nome esteso
«Collezione Libri di Informatica per la Didattica»; porta alla pagina
iniziale. Cambia secondo chi usa l'applicazione:

- **Visitatore**: Ricerca per condizioni (02); a destra «Accedi» (06).
- **Contributore**: Ricerca per condizioni (02), + Inserisci libro (07),
  Gestione Dati (08: Autori, Editori, Donatori, Locazioni, Tag), Le mie
  richieste (10); a destra il menu dell'account.
- **Amministratore**: Ricerca per condizioni (02), Tag (09), Richieste in
  attesa (11), Importa da Excel (12), Contributori (13); a destra il menu
  dell'account.

Il menu dell'account è un menu a tendina che mostra «username · ruolo ▾»
(per esempio «giulia.bianchi · contributore ▾»); aperto, ha le voci «Il mio
account» (14) ed «Esci» (pagina iniziale del visitatore).

I messaggi di conferma e di errore e le richieste di conferma compaiono in
un riquadro colorato sotto l'intestazione.

## Elenco delle schermate

V = visitatore, C = contributore, A = amministratore.

| # | Schermata | Chi | Requisiti | Porta a | Stato |
|---|-----------|-----|-----------|---------|-------|
| 00 | Indice dei mockup (solo per navigarli) | — | — | tutte | fatta |
| 01 | Pagina iniziale | V, C, A | RF-02, RF-05, RF-06 | 03, 04, 02 | fatta |
| 02 | Ricerca per condizioni | V, C, A | RF-07 | 03 | fatta |
| 03 | Libri selezionati | V, C, A | RF-03, RF-05, RF-06, RF-08, RF-09, RF-10, RF-11 | 04, 05, 01 | fatta |
| 04 | Dettaglio libro | V, C, A | RF-04, RF-13, RF-14, RF-27 | 07, 03, 04 | fatta |
| 05 | File esportati (non sono schermate) | V, C, A | RF-10, RF-11 | 03 | fatta |
| 06 | Login | V | RF-01 | 01 | fatta |
| 07 | Modulo libro (inserimento e modifica) | C | RF-12, RF-13 | 10 | da fare |
| 08 | Gestione Dati (Autori, Editori, Donatori, Locazioni, Tag) | C | RF-15 … RF-26, RT-01 | 10 | da fare |
| 09 | Tag | A | RT-02, RT-03, RT-04 | 09 | da fare |
| 10 | Le mie richieste | C | RF-28, RF-29 | — | da fare |
| 11 | Richieste in attesa | A | RF-30, RF-31, RF-32 | 04 | da fare |
| 12 | Importa da Excel | A | RF-33 | — | da fare |
| 13 | Contributori | A | RF-34 … RF-38, RF-40 | — | da fare |
| 14 | Il mio account | C, A | RF-39 | — | da fare |

## Varianti

✔ = fatta.

**00 · Indice**: tutte le schermate con le loro varianti e i percorsi; in
fondo a ogni mockup il link «Indice dei mockup» riporta qui.
- ✔ `index`

**01 · Pagina iniziale**: dati sulla collezione (libri in totale, a stampa e
digitali, numero di argomenti e di tipi di istruzione), libro in evidenza,
ricerca per testo, ricerca per tag con la riga «Selezione: +tag −tag» e i
due blocchi «Argomenti» e «Tipi di istruzione», con i pulsanti + e − accanto
a ogni tag.
- ✔ `01-pagina-iniziale-visitatore`
- ✔ `01-pagina-iniziale-contributore`
- ✔ `01-pagina-iniziale-amministratore`
- ✔ `01-pagina-iniziale-accesso-effettuato` (messaggio dopo il login)

**02 · Ricerca per condizioni**: una condizione per ogni dato di RF-07; per
edizione e anno si sceglie uguale a, maggiore di, minore di, compreso tra.
- ✔ `02-ricerca-condizioni-contributore`

**03 · Libri selezionati**: riepilogo della ricerca, ricerca per testo,
tabella (titolo, autori, anno, editore, tag), ordinamento crescente o
decrescente sulle colonne, libri per pagina, paginazione, esportazione in
Excel e PDF, link alla pagina iniziale.
- ✔ `03-libri-selezionati-ricerca-tag`
- ✔ `03-libri-selezionati-ricerca-testo`
- ✔ `03-libri-selezionati-ricerca-condizioni` (risultato della 02)
- ✔ `03-libri-selezionati-nessun-libro`

**04 · Dettaglio libro**: tutti i dati del libro; il contributore ha
Modifica ed Elimina, l'amministratore «Metti in evidenza».
- ✔ `04-dettaglio-visitatore`
- ✔ `04-dettaglio-contributore`
- ✔ `04-dettaglio-conferma-eliminazione` (richiesta di conferma)
- ✔ `04-dettaglio-contributore-originale` (libro che ha una traduzione)
- ✔ `04-dettaglio-eliminazione-rifiutata` (il libro ha una traduzione)
- ✔ `04-dettaglio-amministratore`
- ✔ `04-dettaglio-conferma-evidenza` (richiesta di conferma)
- ✔ `04-dettaglio-evidenza-salvata` (messaggio di conferma)

**05 · File esportati**: anteprima dei file con i libri selezionati in 03,
nel loro ordine.
- ✔ `05-esportazione-excel` (anteprima del foglio Excel dei libri)
- ✔ `05-esportazione-pdf` (anteprima del PDF)

**06 · Login**: username e password; dopo il login si va alla pagina
iniziale.
- ✔ `06-login`
- ✔ `06-login-errore` («Username o password sbagliati.»)
- ✔ `06-login-disattivato` («Il tuo account è disattivato. Contatta
  l'amministratore.», solo se username e password sono corretti)

**07 · Modulo libro**: titolo, edizione, anno, ISBN, lingua, formato, note;
autori ordinati, editore, donatore, locazione e libro di cui è la traduzione
scelti tra quelli presenti; tag scelti sugli alberi; periodi di utilizzo.
- `07-libro-inserimento`
- `07-libro-modifica`
- `07-libro-errori` (libro non corretto)
- `07-libro-possibile-duplicato` (segnalazione e domanda se proseguire)
- `07-libro-conferma` (richiesta di conferma)

**08 · Gestione Dati**: una pagina con cinque schede, una per ogni elenco:
Autori, Editori, Donatori, Locazioni, Tag. Nelle prime quattro: elenco, modulo
«Inserisci», Modifica ed Elimina su ogni riga; la locazione «non presente al
momento» non ha Modifica né Elimina. Nella scheda Tag: gli alberi dei tag e
il modulo «Aggiungi tag» (nome, tipo, super-tag scelti sugli alberi).
- `08-autori`
- `08-autori-modifica`
- `08-autori-errore` (autore non corretto)
- `08-autori-simile` (segnalazione e domanda se proseguire)
- `08-autori-conferma-eliminazione`
- `08-autori-eliminazione-rifiutata`
- `08-editori`
- `08-editori-simile`
- `08-donatori`
- `08-locazioni`
- `08-locazioni-eliminazione-rifiutata`
- `08-tag`
- `08-tag-aggiunta-rifiutata` (gerarchia non ben formata)

**09 · Tag** (amministratore): gli alberi dei tag; su ogni tag Rinomina,
Super-tag ed Elimina.
- `09-tag-amministratore`
- `09-tag-rinomina`
- `09-tag-super-tag`
- `09-tag-super-tag-rifiutato` (ciclo)
- `09-tag-conferma-eliminazione`
- `09-tag-eliminazione-rifiutata`
- `09-tag-eliminato`

**10 · Le mie richieste**
- `10-mie-richieste`
- `10-mie-richieste-registrata` (messaggio dopo una richiesta)
- `10-mie-richieste-conferma-ritiro`
- `10-mie-richieste-ritirata`

**11 · Richieste in attesa**: per ogni richiesta contributore, data,
operazione, dati (prima e dopo, per una modifica), Approva e Rifiuta con un
motivo facoltativo.
- `11-richieste-in-attesa`
- `11-richieste-conferma-approvazione`
- `11-richieste-rifiuto` (motivo e richiesta di conferma)
- `11-richieste-approvata`

**12 · Importa da Excel**
- `12-import`
- `12-import-conferma`
- `12-import-resoconto` (libri importati, righe non importate con il motivo,
  possibili duplicati)

**13 · Contributori**: elenco con username, email e stato; Cambia email,
Disattiva o Riattiva, Reimposta password, Elimina; modulo «Crea
contributore».
- `13-contributori`
- `13-contributori-errori-creazione`
- `13-contributori-creato`
- `13-contributori-cambia-email`
- `13-contributori-reimposta-password`
- `13-contributori-conferma-disattivazione`
- `13-contributori-conferma-eliminazione` (elimina anche le sue richieste)

**14 · Il mio account**
- `14-account`
- `14-account-errori`
- `14-account-password-cambiata`

## Percorsi

- **Ricerca e dettaglio**: 01 → ricerca per tag con + e − → 03 → «Il
  linguaggio C» → 04 → «The C Programming Language» → «Elimina» →
  eliminazione rifiutata.
- **Ricerca per testo**: 01 → «Cerca» nella casella di testo → 03.
- **Ricerca per condizioni**: 01 → «Ricerca per condizioni» → 02 → 03.
- **Esportazione**: 03 → «Esporta in Excel» o «Esporta in PDF» → 05.
- **Gestione dei dati** (contributore): «Gestione Dati» → 08 → scheda
  Autori, Editori, Donatori, Locazioni o Tag → inserimento, modifica o
  eliminazione → conferma → 10.
- **Account**: menu «giulia.bianchi · contributore ▾» → «Il mio account»
  (14) oppure «Esci» → 01 del visitatore.
- **Accesso**: 01 del visitatore → «Accedi» → 06 → «Accedi» → 01 con il
  messaggio di accesso effettuato.
- **Modifica di un libro**: 04 → «Modifica» → 07 → conferma → 10.
- **Inserimento di un libro**: «+ Inserisci libro» → 07 → possibile
  duplicato → conferma → 10.
- **Approvazione**: 06 login come amministratore → 01 → 11 → Approva →
  conferma → messaggio.

## Requisito → schermata

| Requisito | Schermata |
|-----------|-----------|
| RF-01 Login | 06 |
| RF-02 Pagina iniziale | 01 |
| RF-03 Vedere i libri selezionati | 03 |
| RF-04 Vedere il dettaglio di un libro | 04 |
| RF-05 Ricerca per testo | 01, 03 |
| RF-06 Ricerca per tag | 01, 03 |
| RF-07 Ricerca per condizioni | 02 |
| RF-08 Tornare alla pagina iniziale | 03 |
| RF-09 Ordinare | 03 |
| RF-10 Esportare in Excel | 03, 05 |
| RF-11 Esportare in PDF | 03, 05 |
| RF-12 Inserire un libro | 07 |
| RF-13 Modificare un libro | 04, 07 |
| RF-14 Eliminare un libro | 04 |
| RF-15 Inserire un autore | 08 |
| RF-16 Modificare un autore | 08 |
| RF-17 Eliminare un autore | 08 |
| RF-18 Inserire un editore | 08 |
| RF-19 Modificare un editore | 08 |
| RF-20 Eliminare un editore | 08 |
| RF-21 Inserire un donatore | 08 |
| RF-22 Modificare un donatore | 08 |
| RF-23 Eliminare un donatore | 08 |
| RF-24 Inserire una locazione | 08 |
| RF-25 Modificare una locazione | 08 |
| RF-26 Eliminare una locazione | 08 |
| RT-01 Aggiungere un tag | 08 |
| RT-02 Rinominare un tag | 09 |
| RT-03 Cambiare i super-tag di un tag | 09 |
| RT-04 Eliminare un tag | 09 |
| RF-27 Scegliere il libro in evidenza | 04 |
| RF-28 Vedere le proprie richieste | 10 |
| RF-29 Ritirare una richiesta | 10 |
| RF-30 Vedere le richieste in attesa | 11 |
| RF-31 Approvare una richiesta | 11 |
| RF-32 Rifiutare una richiesta | 11 |
| RF-33 Importare libri da Excel | 12 |
| RF-34 Creare un contributore | 13 |
| RF-35 Cambiare l'email di un contributore | 13 |
| RF-36 Disattivare un contributore | 13 |
| RF-37 Riattivare un contributore | 13 |
| RF-38 Eliminare un contributore | 13 |
| RF-39 Cambiare la propria password | 14 |
| RF-40 Reimpostare la password di un contributore | 13 |
| RNF-01 Interfaccia in italiano | tutte |
| RNF-02 Messaggio di conferma | le varianti con un messaggio di conferma |

## Decisioni sull'interfaccia

- **Nome**: l'applicazione si chiama CLID (Collezione Libri di Informatica
  per la Didattica).
- **Tag nella pagina iniziale**: due blocchi distinti, «Argomenti» e «Tipi
  di istruzione», che si aprono e si chiudono ognuno per conto suo. Dentro
  ogni blocco i tag dello stesso livello sono in ordine alfabetico. Il
  triangolino accanto a un tag apre e chiude il suo sottoalbero; i tag senza
  sotto-tag non hanno il triangolino.
- **Richiesto e vietato**: accanto a ogni tag due piccoli pulsanti, + e −;
  quello scelto è pieno (blu per +, rosso per −), con colori diversi da
  quelli dei tag.
- **Selezione visibile**: sopra i blocchi c'è sempre la riga con la
  selezione attuale nella forma «+tag1 +tag2 −tag3» (+ richiesto,
  − vietato); il riepilogo della ricerca in 03 usa la stessa forma.
- **Dopo una richiesta del contributore** (inserimento, modifica,
  eliminazione): si va a «Le mie richieste» (10) con il messaggio di
  conferma.
- **Login di un contributore disattivato**: il messaggio «Il tuo account è
  disattivato. Contatta l'amministratore.» compare solo se username e
  password sono corretti; altrimenti «Username o password sbagliati.».
- **Approvazione di una richiesta i cui dati non sono più corretti**: non è
  mostrata nei mockup (domanda aperta per la professoressa).
- **Gestione Dati**: per il contributore autori, editori, donatori,
  locazioni e tag stanno sotto un'unica voce del menu, «Gestione Dati», che
  porta a una pagina con cinque schede. Per l'amministratore, che tra questi
  elenchi gestisce solo i tag, «Tag» resta una voce a sé.
- **Menu dell'account**: username, ruolo, «Il mio account» ed «Esci» stanno
  in un unico menu a tendina in alto a destra. «Esci» c'è anche se nessun
  requisito lo chiede.
- **Login sbagliato**: il messaggio non dice se è sbagliato lo username o la
  password; lo username resta scritto, la password va riscritta.

## Note sui mockup (non valgono per l'applicazione)

- I blocchi e gli alberi dei tag e il menu dell'account si aprono e si
  chiudono con `<details>` e `<summary>`, senza JavaScript.
- Nell'applicazione + e − dello stesso tag si escludono; nel mockup si
  possono scegliere entrambi.
- Un tag con più super-tag compare sotto ognuno; nell'applicazione la scelta
  richiesto / vietato fatta in un punto vale anche negli altri, nel mockup no.
- La riga «Selezione» e gli elenchi dei moduli sono fissi; nell'applicazione
  si aggiornano e contengono tutti i dati.
- Data di riferimento dei dati di esempio: 23/10/2026, quindi l'anno
  accademico in corso è il 2025/26.

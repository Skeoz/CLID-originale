# Mockup di CLID

Mockup delle schermate dell'applicazione, ricavati da
`../Requisiti/requisiti.md` e dal class diagram. Le schermate sono quelle
scelte dalla professoressa: pagina iniziale, ricerca per condizioni, libri
selezionati, inserimento di un libro, richieste in attesa.

- `html/` — mockup in HTML statico. Si aprono con `html/index.html`, anche
  offline; i link tra le pagine funzionano.
- `screenshot/` — immagini PNG dei mockup, con lo stesso nome del file HTML.

I mockup **non** sono l'applicazione: servono a decidere cosa c'è in ogni
schermata e dove si trova. I dati di esempio rispettano le definizioni di
`requisiti.md`.

## Regole dei mockup

- **Collegati ai requisiti**: ogni pagina elenca in fondo i codici dei
  requisiti che copre.
- **Navigabili**: le pagine sono collegate come nell'applicazione vera. Un
  link verso una schermata che non c'è ha `href="#"`.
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
| Errore, pulsante − scelto, azioni pericolose (Rifiuta, Ritira) | mattone `#b4432f` |
| Avviso, richiesta di conferma | ocra `#8a6a1f` |
| Tag di tipo argomento | verdino `#e2f2dc`, testo `#234d2b` |
| Tag di tipo tipo di istruzione | giallino `#fbf2c8`, testo `#4f420c` |
| Richiesta di aggiunta (pallino e bordo laterale / parola) | verde `#5f9a6b` / `#2e6b3a` |
| Richiesta di modifica (pallino e bordo laterale / parola) | giallo `#d9ae4a` / `#7a5c00` |
| Richiesta di eliminazione (pallino e bordo laterale / parola) | rosso `#c86a5a` / `#9c3d33` |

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

- **Visitatore**: Ricerca per condizioni; a destra «Accedi».
- **Contributore**: Ricerca per condizioni (02), + Inserisci libro (07),
  Gestione Dati, Le mie richieste (10); a destra il menu dell'account.
- **Amministratore**: Ricerca per condizioni, Tag, Richieste in attesa (11),
  Importa da Excel, Contributori; a destra il menu dell'account.

Il menu dell'account è un menu a tendina che mostra «username · ruolo ▾»
(per esempio «giulia.bianchi · contributore ▾»); aperto, ha le voci «Il mio
account» ed «Esci» (pagina iniziale del visitatore).

Le voci senza numero portano a schermate che non sono tra i mockup.

I messaggi di conferma e di errore e le richieste di conferma compaiono in
un riquadro colorato sotto l'intestazione.

## Elenco delle schermate

V = visitatore, C = contributore, A = amministratore.

| # | Schermata | Chi | Requisiti | Porta a |
|---|-----------|-----|-----------|---------|
| 00 | Indice dei mockup (solo per navigarli) | — | — | tutte |
| 01 | Pagina iniziale | V, C, A | RF-02, RF-05, RF-06 | 02, 03, 07, 10, 11 |
| 02 | Ricerca per condizioni | C | RF-07 | 03 |
| 03 | Libri selezionati | V, C, A | RF-03, RF-05, RF-06, RF-07, RF-08, RF-09, RF-10, RF-11 | 01, 02 |
| 07 | Inserimento di un libro | C | RF-12 | 10 |
| 10 | Richieste in attesa di un contributore | C, A | RF-28, RF-29, RF-30, RF-31, RF-32 | 11 |
| 11 | Richieste in attesa | A | RF-30, RF-31, RF-32 | 10 |

## Varianti

**00 · Indice**: tutte le schermate con le loro varianti e i percorsi; in
fondo a ogni mockup il link «Indice dei mockup» riporta qui.
- `index`

**01 · Pagina iniziale**: dati sulla collezione (libri in totale, a stampa e
digitali, numero di argomenti e di tipi di istruzione), libro in evidenza,
ricerca per testo, ricerca per tag con la riga «Selezione: +tag −tag» e i
due blocchi «Argomenti» e «Tipi di istruzione», con i pulsanti + e − accanto
a ogni tag.
- `01-pagina-iniziale-visitatore`
- `01-pagina-iniziale-contributore`
- `01-pagina-iniziale-amministratore`
- `01-pagina-iniziale-accesso-effettuato` (messaggio dopo il login)

**02 · Ricerca per condizioni**: una condizione per ogni dato del libro;
per edizione e anno si sceglie uguale a, maggiore di, minore di, compreso
tra; gli autori scelti compaiono sotto il campo.
- `02-ricerca-condizioni-contributore`

**03 · Libri selezionati**: riepilogo della ricerca, ricerca per testo,
tabella (titolo, autori, anno, editore, tag), ordinamento crescente o
decrescente sulle colonne, libri per pagina, paginazione, esportazione in
Excel e PDF, link alla pagina iniziale.
- `03-libri-selezionati-ricerca-tag`
- `03-libri-selezionati-ricerca-testo`
- `03-libri-selezionati-ricerca-condizioni`
- `03-libri-selezionati-nessun-libro`

**07 · Inserimento di un libro**: titolo, autori ordinati, edizione, anno,
ISBN, lingua, formato; editore, locazione, donatore e libro di cui è la
traduzione scelti tra quelli presenti; tag scelti sugli alberi dei due
blocchi; periodi di utilizzo; note.
- `07-inserimento` (modulo vuoto)
- `07-inserimento-errori` (libro non corretto)
- `07-inserimento-possibile-duplicato` (segnalazione e domanda se proseguire)
- `07-inserimento-conferma` (richiesta di conferma)
- `07-inserimento-richiesta-registrata` (messaggio in «Le mie richieste»)

**10 · Richieste in attesa di un contributore**: solo le richieste in
attesa, dalla più vecchia, con la legenda dei tipi di richiesta; per ognuna
il tipo, la data e i dati (prima e dopo, se è una modifica).
- `10-richieste-contributore-vista-contributore` («Le mie richieste», con
  «Ritira» su ogni richiesta)
- `10-richieste-contributore-vista-amministratore` («Richieste di
  giulia.bianchi», con il link «← Tutte le richieste» e «Approva» e
  «Rifiuta»)

**11 · Richieste in attesa**: la schermata principale dell'area
dell'amministratore. In cima alla lista il filtro «Contributore: Tutti ▾» e
la legenda dei tipi di richiesta. Per ogni richiesta il tipo, il
contributore, la data e i dati (prima e dopo, se è una modifica); «Approva»
e «Rifiuta» con un motivo facoltativo.
- `11-richieste-in-attesa`
- `11-richieste-conferma-approvazione` (richiesta di conferma)
- `11-richieste-rifiuto` (motivo facoltativo e richiesta di conferma)
- `11-richieste-approvata` (messaggio di conferma)

## Percorsi

- **Ricerca per tag**: 01 → + e − accanto ai tag → «Cerca» → 03.
- **Ricerca per testo**: 01 → «Cerca» nella casella di testo → 03.
- **Ricerca per condizioni**: «Ricerca per condizioni» → 02 → «Cerca» → 03
  → «Modifica la ricerca» → 02.
- **Inserimento di un libro**: «+ Inserisci libro» → 07 → «Inserisci» →
  libro non corretto → «Inserisci» → possibile duplicato → «Prosegui» →
  richiesta di conferma → «Chiedi l'inserimento» → «Le mie richieste» con il
  messaggio di conferma.
- **Le mie richieste**: «Le mie richieste» → 10 (vista dal contributore).
- **Approvazione**: «Richieste in attesa» → 11 → «Approva» su «Python Crash
  Course» → richiesta di conferma → «Approva» → messaggio di conferma.
- **Rifiuto**: 11 → «Rifiuta» su «Rust» → motivo e richiesta di conferma.
- **Richieste di un contributore**: 11 → filtro «Contributore: Tutti ▾» →
  «giulia.bianchi» (oppure il suo nome sotto una richiesta) → 10 (vista
  dall'amministratore) → «← Tutte le richieste» → 11.
- **Uscita**: menu dell'account → «Esci» → 01 del visitatore.

## Requisito → schermata

«—» = nessun mockup per questo requisito.

| Requisito | Schermata |
|-----------|-----------|
| RF-01 Login | — (01 mostra il messaggio dopo il login) |
| RF-02 Pagina iniziale | 01 |
| RF-03 Vedere i libri selezionati | 03 |
| RF-04 Vedere il dettaglio di un libro | — |
| RF-05 Ricerca per testo | 01, 03 |
| RF-06 Ricerca per tag | 01, 03 |
| RF-07 Ricerca per condizioni | 02, 03 |
| RF-08 Tornare alla pagina iniziale | 03 |
| RF-09 Ordinare | 03 |
| RF-10 Esportare in Excel | 03 |
| RF-11 Esportare in PDF | 03 |
| RF-12 Inserire un libro | 07 |
| RF-13 Modificare un libro | — |
| RF-14 Eliminare un libro | — |
| RF-15 Inserire un autore | — |
| RF-16 Modificare un autore | — |
| RF-17 Eliminare un autore | — |
| RF-18 Inserire un editore | — |
| RF-19 Modificare un editore | — |
| RF-20 Eliminare un editore | — |
| RF-21 Inserire un donatore | — |
| RF-22 Modificare un donatore | — |
| RF-23 Eliminare un donatore | — |
| RF-24 Inserire una locazione | — |
| RF-25 Modificare una locazione | — |
| RF-26 Eliminare una locazione | — |
| RT-01 Aggiungere un tag | — |
| RT-02 Rinominare un tag | — |
| RT-03 Cambiare i super-tag di un tag | — |
| RT-04 Eliminare un tag | — |
| RF-27 Scegliere il libro in evidenza | — |
| RF-28 Vedere le proprie richieste | 10 (vista dal contributore), 07 |
| RF-29 Ritirare una richiesta | 10 (vista dal contributore) |
| RF-30 Vedere le richieste in attesa | 11, 10 (vista dall'amministratore) |
| RF-31 Approvare una richiesta | 11, 10 (vista dall'amministratore) |
| RF-32 Rifiutare una richiesta | 11, 10 (vista dall'amministratore) |
| RF-33 Importare libri da Excel | — |
| RF-34 Creare un contributore | — |
| RF-35 Cambiare l'email di un contributore | — |
| RF-36 Disattivare un contributore | — |
| RF-37 Riattivare un contributore | — |
| RF-38 Eliminare un contributore | — |
| RF-39 Cambiare la propria password | — |
| RF-40 Reimpostare la password di un contributore | — |
| RNF-01 Interfaccia in italiano | tutte |
| RNF-02 Messaggio di conferma | 01, 07, 11 |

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
- **Tag di un libro**: nel modulo di inserimento i tag si scelgono sugli
  stessi alberi della pagina iniziale, con una casella accanto a ogni tag.
- **Dopo una richiesta del contributore**: si va a «Le mie richieste» con il
  messaggio di conferma.
- **Solo richieste in attesa**: le richieste approvate o rifiutate non si
  conservano; il contributore riceve l'esito per email.
- **Tipi di richiesta**: ogni richiesta ha la parola («Aggiunta»,
  «Modifica», «Eliminazione») preceduta da un pallino colorato e un sottile
  bordo laterale dello stesso colore (verde, giallo, rosso); in cima alla
  lista c'è la legenda, nella stessa forma. Non hanno lo sfondo colorato dei
  tag, così non si confondono.
- **Richieste di un contributore**: l'amministratore le vede scegliendo il
  contributore nel filtro «Contributore» in cima alla 11, oppure cliccando
  sul suo nome sotto una richiesta. Sono le stesse richieste in attesa di
  RF-30, solo quelle di un contributore, con gli stessi comandi.
- **Gestione Dati**: per il contributore autori, editori, donatori,
  locazioni e tag stanno sotto un'unica voce del menu, «Gestione Dati». Per
  l'amministratore, che tra questi elenchi gestisce solo i tag, «Tag» resta
  una voce a sé.
- **Menu dell'account**: username, ruolo, «Il mio account» ed «Esci» stanno
  in un unico menu a tendina in alto a destra. «Esci» c'è anche se nessun
  requisito lo chiede.
- **Login di un contributore disattivato**: il messaggio «Il tuo account è
  disattivato. Contatta l'amministratore.» compare solo se username e
  password sono corretti; altrimenti «Username o password sbagliati.».
- **Approvazione di una richiesta i cui dati non sono più corretti**: non è
  mostrata nei mockup (domanda aperta per la professoressa).

## Note sui mockup (non valgono per l'applicazione)

- I blocchi e gli alberi dei tag, il menu dell'account e il filtro dei
  contributori si aprono e si chiudono con `<details>` e `<summary>`, senza
  JavaScript.
- Nell'applicazione + e − dello stesso tag si escludono; nel mockup si
  possono scegliere entrambi.
- Un tag con più super-tag compare sotto ognuno; nell'applicazione la scelta
  fatta in un punto vale anche negli altri, nel mockup no.
- La riga «Selezione», la riga «Tag scelti» e gli elenchi dei moduli sono
  fissi; nell'applicazione si aggiornano e contengono tutti i dati.
- Data di riferimento dei dati di esempio: 27/10/2026, quindi l'anno
  accademico in corso è il 2025/26.

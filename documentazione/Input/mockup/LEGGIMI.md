# Mockup di CLID

Mockup delle schermate dell'applicazione, ricavati da
`../Requisiti/requisiti.md` e dal class diagram. Le schermate sono quelle
scelte dalla professoressa: pagina iniziale, ricerca per condizioni, libri
selezionati, inserimento di un libro, richieste in attesa.

I mockup sono le immagini PNG nella cartella `screenshot/`, una per ogni
variante di una schermata.

I mockup **non** sono l'applicazione e su alcuni aspetti le immagini sono
superate (per esempio come compaiono le richieste di conferma, alcune
diciture e alcune voci del menu): dove serve, questo documento dice com'è
invece l'applicazione. Servono soprattutto a impostare i colori e lo stile
dell'interfaccia. Quando sono diversi dai requisiti, dal class diagram o da
`CLAUDE.md`, hanno la priorità questi ultimi. I dati di esempio rispettano le
definizioni di `requisiti.md`.

## Regole dei mockup

- **Collegati ai requisiti**: ogni immagine elenca in fondo, nel riquadro
  tratteggiato, i codici dei requisiti che copre e alcune note. Il riquadro
  non fa parte della schermata.
- **Tag come alberi**: i tag si vedono sempre come alberi che si aprono e si
  chiudono, in due blocchi, «Argomenti» e «Tipi di istruzione»; un tag con
  più super-tag compare sotto ognuno.
- **Messaggi**: si mostrano i messaggi di conferma e di errore e le richieste
  di conferma più importanti, ognuno in una variante.
- **Interfaccia in italiano, semplice (KISS)**.

## Aspetto

Tema sobrio in blu di Prussia: niente gradienti, ombre, emoji.

| Uso | Colore |
|-----|--------|
| Colore principale (intestazione, pulsanti, link, titoli), pulsante + scelto | blu di Prussia `#003153` |
| Colore secondario (filetto sotto l'intestazione, «Libro in evidenza») | oro antico `#9a7b4f` |
| Sfondo della pagina / dei riquadri | `#faf7f2` / `#ffffff` |
| Testo | `#222629` |
| Conferma | verde `#44704a` |
| Errore, pulsante − scelto, azioni pericolose (Rifiuta, Ritira, Elimina) | mattone `#b4432f` |
| Avviso, richiesta di conferma | ocra `#8a6a1f` |
| Tag di tipo argomento | verdino `#e2f2dc`, testo `#234d2b` |
| Tag di tipo tipo di istruzione | giallino `#fbf2c8`, testo `#4f420c` |
| Richiesta di aggiunta (pallino e bordo laterale / parola) | verde `#5f9a6b` / `#2e6b3a` |
| Richiesta di modifica (pallino e bordo laterale / parola) | giallo `#d9ae4a` / `#7a5c00` |
| Richiesta di eliminazione (pallino e bordo laterale / parola) | rosso `#c86a5a` / `#9c3d33` |
| Esito «Approvata» (etichetta) | sfondo `#e5eee6`, testo `#2f5234` |
| Esito «Rifiutata» (etichetta) | sfondo `#f8e8e3`, testo `#8a3324` |

Tutti i testi hanno un contrasto di almeno 4,5:1 con il loro sfondo.

Font: Georgia per titoli e numeri grandi, Segoe UI per il testo.

## Nomi dei file

- `screenshot/NN-nome-variante.png`, per esempio
  `01-pagina-iniziale-contributore.png`; NN è il numero della schermata.
- Ogni variante (per ruolo, con un messaggio, con una richiesta di conferma)
  è un'immagine a parte.

## Intestazione

Compare in cima a ogni schermata. A sinistra «CLID» con sotto il nome esteso
«Collezione Libri di Informatica per la Didattica»; porta alla pagina
iniziale. Cambia secondo chi usa l'applicazione:

- **Visitatore**: Tutti i libri, Ricerca per condizioni; a destra «Accedi».
- **Contributore**: Tutti i libri, Ricerca per condizioni (02), Inserisci
  libro (07), Gestione Dati, Le mie richieste (10); a destra il menu
  dell'account.
- **Amministratore**: Tutti i libri, Ricerca per condizioni, Tag, Richieste
  in attesa (11), Importa da Excel, Contributori; a destra il menu
  dell'account.

Tutte le voci del menu hanno lo stesso aspetto ed è evidenziata solo quella
della pagina aperta (nelle immagini «+ Inserisci libro» è evidenziata e ha il
«+», e manca «Tutti i libri»).

In ogni schermata, nella riga del menu a destra, alla stessa altezza di
«Tutti i libri» (sotto «Accedi» o sotto il menu dell'account), c'è il bottone
«i». Apre la finestra in primo piano «Informazioni su CLID», con una breve
descrizione dell'applicazione e il significato di tutti i dati di un libro;
si chiude con «Chiudi» o con il tasto Esc. Nelle immagini il bottone non c'è.

Il menu dell'account è un menu a tendina che mostra «username · ruolo ▾»
(per esempio «giulia.bianchi · contributore ▾»); aperto, ha le voci «Il mio
account» ed «Esci» (pagina iniziale del visitatore).

Le voci senza numero portano a schermate che non sono tra i mockup.

I messaggi di conferma e di errore compaiono in un riquadro colorato sotto
l'intestazione. Le richieste di conferma, e gli avvisi che chiedono se
proseguire, compaiono in una finestra in primo piano sopra la pagina (nelle
immagini sono nel riquadro colorato sotto l'intestazione).

## Elenco delle schermate

V = visitatore, C = contributore, A = amministratore.

| # | Schermata | Chi | Requisiti | Porta a |
|---|-----------|-----|-----------|---------|
| 01 | Pagina iniziale | V, C, A | RF-01, RF-02, RF-06, RF-07, RNF-02 | 02, 03, 07, 10, 11 |
| 02 | Ricerca per condizioni | C | RF-08 | 03 |
| 03 | Libri selezionati | V, C, A | RF-03, RF-06, RF-07, RF-08, RF-09, RF-10, RF-11, RF-12 | 01, 02 |
| 07 | Inserimento di un libro | C | RF-13, RF-29, RNF-02 | — |
| 10 | Richieste di un contributore | C, A | RF-29, RF-30, RF-31, RF-32, RF-33, RF-34, RF-35 | 11 |
| 11 | Richieste in attesa | A | RF-33, RF-34, RF-35, RNF-02 | 10 |

Tutte le schermate coprono anche RNF-01 (interfaccia in italiano).

## Schermate e immagini

### 01 · Pagina iniziale

Dati sulla collezione (libri in totale, a stampa e digitali, numero di
argomenti e di tipi di istruzione), libro in evidenza con il motivo per cui
è stato scelto, ricerca per testo, ricerca per tag con la riga «Selezione:
+tag −tag» e i due blocchi «Argomenti» e «Tipi di istruzione», con i
pulsanti + e − accanto a ogni tag. Nelle immagini manca il motivo del libro
in evidenza e il riquadro della ricerca per tag si chiama «Cerca per tag»
invece di «Ricerca per tag».

- `01-pagina-iniziale-visitatore.png` — come la vede il visitatore, con
  «Accedi». Requisiti: RF-02, RF-06, RF-07.
- `01-pagina-iniziale-contributore.png` — come la vede il contributore, con
  il suo menu. Requisiti: RF-02, RF-06, RF-07.
- `01-pagina-iniziale-amministratore.png` — come la vede l'amministratore,
  con il suo menu. Requisiti: RF-02, RF-06, RF-07.
- `01-pagina-iniziale-accesso-effettuato.png` — il messaggio di conferma
  dopo il login. Requisiti: RF-01, RF-02, RNF-02.

### 02 · Ricerca per condizioni

Una condizione per ogni dato del libro, compresi il codice e l'anno di
scrittura; per edizione, anno di pubblicazione e anno di scrittura si sceglie
uguale a, maggiore di, minore di, compreso tra. «Autore(i) comprende»,
«Curatore(i) comprende» e «Traduttore(i) comprende» stanno in un riquadro a
sé; quelli scelti compaiono sotto il campo. Nelle immagini mancano il codice,
l'anno di scrittura, curatore(i) e traduttore(i), e la condizione sugli autori
si chiama «Gli autori comprendono».

- `02-ricerca-condizioni-contributore.png` — il modulo della ricerca, visto
  dal contributore. Requisiti: RF-08.

### 03 · Libri selezionati

Riepilogo della ricerca (oppure «Tutti i libri»), ricerca per testo,
tabella (titolo, Autore(i), anno, editore, tag), ordinamento crescente o
decrescente sulle colonne, libri per pagina, paginazione, esportazione in
Excel e PDF, bottone «← Pagina iniziale». Dopo una ricerca con un testo,
«Ricerca per testo» compare una sola volta: il riepilogo a sinistra, a tutta
larghezza, senza il riquadro di destra per cercare un testo, che c'è solo
dopo una ricerca per tag, per condizioni o «Tutti i libri». Nelle immagini la
colonna si chiama «Autori» e dopo una ricerca per testo il riquadro di destra
c'è ancora.

- `03-libri-selezionati-ricerca-tag.png` — i risultati di una ricerca per
  tag. Requisiti: RF-03, RF-06, RF-07, RF-09, RF-10, RF-11, RF-12.
- `03-libri-selezionati-ricerca-testo.png` — i risultati di una ricerca per
  testo. Requisiti: RF-03, RF-06, RF-09, RF-10, RF-11, RF-12.
- `03-libri-selezionati-ricerca-condizioni.png` — i risultati di una ricerca
  per condizioni, con «Modifica la ricerca». Requisiti: RF-03, RF-08, RF-09,
  RF-10, RF-11, RF-12.
- `03-libri-selezionati-nessun-libro.png` — una ricerca che non trova
  nessun libro. Requisiti: RF-03, RF-07, RF-09.

### 07 · Inserimento di un libro

Codice (già compilato con il primo libero, che si può cambiare), titolo,
edizione, anno di pubblicazione, anno di scrittura (facoltativo), ISBN,
lingua, formato; un riquadro con Autore(i) (ordinati), Curatore(i) e
Traduttore(i); editore, locazione, donatore e libro di cui è la traduzione
scelti tra quelli presenti; tag scelti sugli alberi dei due blocchi; periodi
di utilizzo; note. Un autore, un curatore, un traduttore, un editore, una
locazione o un donatore che non c'è ancora si aggiunge con «+ Nuovo autore»,
«+ Nuovo curatore», «+ Nuovo traduttore», «+ Nuovo editore», «+ Nuova
locazione» o «+ Nuovo donatore», in una finestra sopra il modulo. Nelle
immagini mancano il codice, l'anno di scrittura, curatore(i), traduttore(i) e
questi bottoni, e «Autori» sta accanto al titolo.

- `07-inserimento.png` — il modulo vuoto. Requisiti: RF-13.
- `07-inserimento-errori.png` — il modulo con i dati di un libro non
  corretto e i messaggi di errore. Requisiti: RF-13.
- `07-inserimento-possibile-duplicato.png` — la segnalazione di un possibile
  duplicato e la domanda se proseguire. Requisiti: RF-13.
- `07-inserimento-conferma.png` — la richiesta di conferma prima di
  registrare la richiesta. Requisiti: RF-13.
- `07-inserimento-richiesta-registrata.png` — «Le mie richieste» con il
  messaggio di conferma; la nuova richiesta è l'ultima di quelle in attesa.
  Nell'applicazione invece si resta nel modulo, vuoto, con il messaggio di
  conferma in alto. Requisiti: RF-13, RF-29, RNF-02.

### 10 · Richieste di un contributore

Le richieste in attesa, dalla più vecchia, con la legenda dei tipi di
richiesta; per ognuna il tipo, la data e i dati (prima e dopo, se è una
modifica).

- `10-richieste-contributore-vista-contributore.png` — «Le mie richieste»:
  le richieste in attesa, con «Ritira»; sotto, la sezione «Richieste
  concluse», dalla più recente, ognuna con il tipo, il nome, l'esito con la
  data, il messaggio dell'amministratore se è rifiutata e ne ha uno, ed
  «Elimina»; in cima anche la legenda degli esiti. Nell'applicazione le
  richieste in attesa e quelle concluse sono in due schede di «Le mie
  richieste», «In attesa» ed «Esiti». Requisiti: RF-29, RF-30, RF-31, RF-32.
- `10-richieste-contributore-vista-amministratore.png` — «Richieste di
  giulia.bianchi»: le sole richieste in attesa di un contributore, con il
  link «← Tutte le richieste» e «Approva» e «Rifiuta». Requisiti: RF-33,
  RF-34, RF-35.

### 11 · Richieste in attesa

La schermata principale dell'area dell'amministratore. In cima alla lista il
filtro «Contributore: Tutti ▾» e la legenda dei tipi di richiesta. Per ogni
richiesta il tipo, il contributore, la data e i dati (prima e dopo, se è una
modifica); «Approva», senza messaggio, e «Rifiuta», con un messaggio
facoltativo per il contributore.

- `11-richieste-in-attesa.png` — l'elenco delle richieste in attesa.
  Requisiti: RF-33, RF-34, RF-35.
- `11-richieste-conferma-approvazione.png` — la richiesta di conferma prima
  di approvare. Requisiti: RF-34.
- `11-richieste-rifiuto.png` — il campo facoltativo «Messaggio per il
  contributore» e la richiesta di conferma prima di rifiutare. Requisiti:
  RF-35.
- `11-richieste-approvata.png` — il messaggio di conferma dopo
  l'approvazione. Requisiti: RF-34, RNF-02.

## Percorsi

- **Tutti i libri**: «Tutti i libri» nel menu → 03 con tutti i libri.
- **Ricerca per tag**: 01 → + e − accanto ai tag → «Cerca» → 03.
- **Ricerca per testo**: 01 → «Cerca» nella casella di testo → 03.
- **Ricerca per condizioni**: «Ricerca per condizioni» → 02 → «Cerca» → 03
  → «Modifica la ricerca» → 02.
- **Inserimento di un libro**: «Inserisci libro» → 07 → «Inserisci» →
  libro non corretto → «Inserisci» → possibile duplicato → «Prosegui» →
  richiesta di conferma → «Chiedi l'inserimento» → 07, con il modulo vuoto e
  il messaggio di conferma.
- **Le mie richieste**: «Le mie richieste» → 10 (vista dal contributore):
  scheda «In attesa» con le richieste in attesa e scheda «Esiti» con le
  richieste concluse.
- **Approvazione**: «Richieste in attesa» → 11 → «Approva» su «Python Crash
  Course» → richiesta di conferma → «Approva» → messaggio di conferma.
- **Rifiuto**: 11 → «Rifiuta» su «Rust» → messaggio per il contributore e
  richiesta di conferma.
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
| RF-05 Vedere tutti i libri | — |
| RF-06 Ricerca per testo | 01, 03 |
| RF-07 Ricerca per tag | 01, 03 |
| RF-08 Ricerca per condizioni | 02, 03 |
| RF-09 Tornare alla pagina iniziale | 03 |
| RF-10 Ordinare | 03 |
| RF-11 Esportare in Excel | 03 |
| RF-12 Esportare in PDF | 03 |
| RF-13 Inserire un libro | 07 |
| RF-14 Modificare un libro | — |
| RF-15 Aggiungere dati nuovi a un libro | — |
| RF-16 Eliminare un libro | — |
| RF-17 Inserire un autore | — |
| RF-18 Modificare un autore | — |
| RF-19 Eliminare un autore | — |
| RF-20 Inserire un editore | — |
| RF-21 Modificare un editore | — |
| RF-22 Eliminare un editore | — |
| RF-23 Inserire un donatore, un curatore o un traduttore | — |
| RF-24 Modificare un donatore, un curatore o un traduttore | — |
| RF-25 Eliminare un donatore, un curatore o un traduttore | — |
| RF-26 Inserire una locazione | — |
| RF-27 Modificare una locazione | — |
| RF-28 Eliminare una locazione | — |
| RT-01 Aggiungere un tag | — |
| RT-02 Rinominare un tag | — |
| RT-03 Cambiare i super-tag di un tag | — |
| RT-04 Eliminare un tag | — |
| RF-29 Vedere le proprie richieste in attesa | 10 (vista dal contributore), 07 |
| RF-30 Ritirare una richiesta | 10 (vista dal contributore) |
| RF-31 Vedere gli esiti delle proprie richieste | 10 (vista dal contributore) |
| RF-32 Eliminare una richiesta conclusa | 10 (vista dal contributore) |
| RF-33 Vedere le richieste in attesa | 11, 10 (vista dall'amministratore) |
| RF-34 Approvare una richiesta | 11, 10 (vista dall'amministratore) |
| RF-35 Rifiutare una richiesta | 11, 10 (vista dall'amministratore) |
| RF-36 Importare libri da Excel | — |
| RF-37 Creare un contributore | — |
| RF-38 Cambiare l'email di un contributore | — |
| RF-39 Disattivare un contributore | — |
| RF-40 Riattivare un contributore | — |
| RF-41 Eliminare un contributore | — |
| RF-42 Cambiare la propria password | — |
| RF-43 Reimpostare la password di un contributore | — |
| RF-44 Vedere le informazioni sull'applicazione | — (bottone «i» in ogni schermata) |
| RNF-01 Interfaccia in italiano | tutte |
| RNF-02 Messaggio di conferma | 01, 07, 11 |
| RNF-03 Autore(i), Curatore(i), Traduttore(i) | 02, 03, 07 (nelle immagini «Autori») |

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
  quelli dei tag. + e − dello stesso tag si escludono. Un tag con più
  super-tag compare sotto ognuno, e la scelta fatta in un punto vale anche
  negli altri.
- **Selezione visibile**: sopra i blocchi c'è sempre la riga con la
  selezione attuale nella forma «+tag1 +tag2 −tag3» (+ richiesto,
  − vietato); il riepilogo della ricerca in 03 usa la stessa forma.
- **Tag di un libro**: nel modulo di inserimento i tag si scelgono sugli
  stessi alberi della pagina iniziale, con una casella accanto a ogni tag.
- **Dopo una richiesta del contributore**: si resta dove si sta lavorando
  (modulo vuoto dopo un inserimento, dettaglio dopo una modifica, elenco dopo
  un'eliminazione), con il messaggio di conferma in alto.
- **Esito delle richieste**: niente email. Il contributore vede l'esito in
  «Le mie richieste», nella scheda «Esiti», con un'etichetta
  colorata (verde «Approvata», rossa «Rifiutata»), la data e, per una
  richiesta rifiutata, il messaggio dell'amministratore se c'è. L'elenco
  dell'amministratore (11 e 10 vista dall'amministratore) ha solo le
  richieste in attesa.
- **Tipi di richiesta**: ogni richiesta ha la parola («Aggiunta»,
  «Modifica», «Eliminazione») preceduta da un pallino colorato e un sottile
  bordo laterale dello stesso colore (verde, giallo, rosso); in cima alla
  lista c'è la legenda, nella stessa forma. Non hanno lo sfondo colorato dei
  tag, così non si confondono.
- **Richieste di un contributore**: l'amministratore le vede scegliendo il
  contributore nel filtro «Contributore» in cima alla 11, oppure cliccando
  sul suo nome sotto una richiesta. Sono le stesse richieste in attesa di
  RF-33, solo quelle di un contributore, con gli stessi comandi.
- **Gestione Dati**: per il contributore autori, curatori, traduttori,
  editori, donatori, locazioni e tag stanno sotto un'unica voce del menu,
  «Gestione Dati», divisa in schede. Per
  l'amministratore, che tra questi elenchi gestisce solo i tag, «Tag» resta
  una voce a sé.
- **Nomi dei dati**: autori, curatori e traduttori si chiamano Autore(i),
  Curatore(i) e Traduttore(i) in tutte le schermate e le esportazioni; nei
  riquadri dove i nomi dei dati sono tutti in maiuscolo la «(i)» resta
  minuscola («AUTORE(i)»). La locazione speciale si scrive «Non presente al
  momento», con la maiuscola.
- **Menu dell'account**: username, ruolo, «Il mio account» ed «Esci» stanno
  in un unico menu a tendina in alto a destra. «Esci» c'è anche se nessun
  requisito lo chiede.
- **Login di un contributore disattivato**: il messaggio «Il tuo account è
  disattivato. Contatta l'amministratore.» compare solo se username e
  password sono corretti; altrimenti «Username o password sbagliati.».
- **Approvazione di una richiesta i cui dati non sono più corretti**: non si
  può approvare; l'applicazione lo spiega e la richiesta resta in attesa,
  così l'amministratore può rifiutarla con un messaggio. Non è mostrata nei
  mockup.

## Note sui mockup (non valgono per l'applicazione)

- La riga «Selezione», la riga «Tag scelti» e gli elenchi dei moduli
  mostrano dati fissi di esempio; nell'applicazione si aggiornano e
  contengono tutti i dati.
- Il link «Indice dei mockup» in fondo alle immagini serviva solo per
  sfogliare i mockup: non fa parte dell'applicazione.
- Data di riferimento dei dati di esempio: 27/10/2026, quindi l'anno
  accademico in corso è il 2025/26.

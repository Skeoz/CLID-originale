# CLID — Stato dello sviluppo

Quali requisiti di `Input/Requisiti/requisiti.md` sono sviluppati, in corso
o da sviluppare. I test che li controllano sono in `test-accettazione.md`.

## Riepilogo

| Stato | Requisiti |
|-------|-----------|
| Sviluppati e accettati | tutti: RF-01…RF-44, RT-01…RT-04, RNF-01…RNF-04, compresi i requisiti e il class diagram del 27/11/2026 (accettati dall'utente il 27/11/2026): due libri possono avere lo stesso ISBN, che li rende solo possibili duplicati (sezione 2.2 «Libro corretto» e «Possibile duplicato»), con l'avviso nel modulo del libro (RF-13, RF-14), quando l'amministratore approva (RF-34) e nel resoconto dell'import (RF-36), la modifica dell'interfaccia UI-19 (modulo del libro e ricerca per condizioni più scorrevoli) e la versione 1.5 nella riga in fondo (RNF-04); i requisiti del 24/11/2026 (accettati dall'utente il 24/11/2026): autori, curatori e traduttori scelti tra le persone (sezione 2.3, RF-15, RF-17…RF-19, RF-36; prima si chiamavano «professionisti»), tag nuovo nel modulo del libro (RF-13, RF-14, RF-15), eliminazione di tutte le richieste concluse ed eliminazione automatica dopo un mese (RF-32), versione 1.4 nella riga in fondo (RNF-04); i requisiti del 18/11/2026 (accettati dall'utente il 18/11/2026): professionisti (autori, curatori e traduttori scelti tra gli stessi professionisti: sezione 2.3, RF-15, RF-17…RF-19, RF-36), esportazioni nell'ordine della lista o in ordine di codice (RF-11, RF-12), «Traduzione di» con il codice e il titolo nel foglio Excel, nel PDF e nell'import (sezione 2.2, RF-12, RF-36), riga con chi ha creato l'applicazione, lo strumento e la versione (RNF-04), RF-23…RF-25 solo per i donatori, e le modifiche all'interfaccia chieste dopo la prova dei professionisti (riquadro «Professionisti», UI-15; riga di spiegazione nella scheda «Professionisti», UI-16; professionisti nella finestra delle informazioni, UI-17; «Applicazione creata da Peri Andrea» nella riga in fondo, UI-18), accettate il 18/11/2026; inoltre i curatori e i traduttori del libro e i nomi «Autore(i)», «Curatore(i)», «Traduttore(i)» (requisiti del 16/11/2026), le informazioni sull'applicazione nella finestra del bottone «i» nella riga del menu (RF-44, UI-13), l'anno di scrittura facoltativo del libro, i due casi di possibile duplicato (anche lo stesso titolo con al massimo due dati diversi; curatori e traduttori contano come gli autori), la locazione speciale «Non presente al momento» scritta con la maiuscola (UI-14), la locazione speciale «Archivio digitale» e i controlli su formato e locazione (un libro a stampa non è nell'«Archivio digitale»; un libro digitale è solo nell'«Archivio digitale» o «Non presente al momento»), il codice del libro (unico, proposto all'inserimento, nel foglio Excel dei libri, nel PDF e nel dettaglio) e il codice e l'anno di scrittura nella ricerca per testo e nella ricerca per condizioni |
| In corso | nessuno |
| Da sviluppare | nessuno |

## Requisiti sviluppati

| Area | Requisiti | Dove si trovano nell'applicazione |
|------|-----------|-----------------------------------|
| Accesso | RF-01 | «Accedi», menu dell'account («Esci») |
| Consultazione | RF-02…RF-10 | pagina iniziale (con il libro in evidenza scelto a caso), «Tutti i libri», «Ricerca per condizioni» (anche «Curatore(i) comprende» e «Traduttore(i) comprende»), «Libri selezionati», dettaglio del libro (con Curatore(i) e Traduttore(i)) |
| Esportazione | RF-11, RF-12 | «Esporta in Excel», «Esporta in PDF» nei libri selezionati, con accanto la scelta «nell'ordine della lista» / «in ordine di codice» (con le colonne e le righe Curatore(i) e Traduttore(i)) |
| Libri | RF-13…RF-16 | «Inserisci libro» (con il codice proposto); «Modifica» ed «Elimina» nel dettaglio del libro; «+ Nuovo autore», «+ Nuovo curatore», «+ Nuovo traduttore» (tutti per una persona nuova), «+ Nuovo editore», «+ Nuova locazione», «+ Nuovo donatore» e «+ Nuovo tag» nel modulo del libro |
| Persone, editori, donatori, locazioni | RF-17…RF-28 | «Gestione Dati», schede Persone, Editori, Donatori, Locazioni (le locazioni speciali «Non presente al momento» e «Archivio digitale» non hanno «Modifica» né «Elimina») |
| Tag | RT-01 (contributore), RT-02…RT-04 (amministratore) | «Gestione Dati» → «Tag»; «Tag» |
| Richieste | RF-29…RF-35 | «Le mie richieste» (schede «In attesa» ed «Esiti», con «Elimina» su ogni richiesta conclusa ed «Elimina tutte»); «Richieste in attesa» |
| Import da Excel | RF-36 | «Importa da Excel» |
| Utenti e password | RF-37…RF-43 | «Contributori»; «Il mio account» |
| Informazioni | RF-44 | bottone «i» in ogni pagina, nella riga del menu, a destra (sotto «Accedi», o sotto il nome e il ruolo di chi ha fatto l'accesso), che apre la finestra «Informazioni su CLID» |
| Non funzionali | RNF-01…RNF-04 | tutte le schermate, il foglio Excel e il PDF; RNF-04: la riga in fondo a ogni pagina |

## Richieste sull'interfaccia (accettate)

Chieste dall'utente dopo la prima prova:

- Moduli piccoli centrati nella pagina (test UI-1).
- Bottone «← …» per tornare indietro in ogni schermata tranne la pagina
  iniziale (test UI-2).
- Niente suggerimenti del browser nelle caselle di testo (test UI-3).

Chieste dalla professoressa dopo la prova del sito pubblicato:

- Bottone «Mostra» / «Nascondi» accanto a ogni casella della password
  (test UI-4).
- Le richieste di conferma e gli avvisi che chiedono se proseguire compaiono
  in una finestra in primo piano (pop-up) sopra la pagina da cui si arriva;
  il tasto Esc equivale ad «Annulla» (test UI-5). È una differenza voluta
  rispetto ai mockup, dove compaiono in un riquadro colorato sotto
  l'intestazione.
- PDF dei libri selezionati più leggibile: senza i dati vuoti, con una tabella
  per libro, un libro mai diviso tra due pagine e i numeri di pagina
  (test UI-6).

Chieste dall'utente dopo la prova delle nuove funzioni (RF-02, RF-05, RF-15,
RF-29, RF-31):

- Niente testi di spiegazione sotto «+ Nuovo autore».
- Sotto «Libro in evidenza» solo il motivo, per esempio «Il libro più vecchio
  della collezione (1968).».
- Niente bottone «Vedi tutti i libri» nella pagina iniziale: basta la voce
  «Tutti i libri» del menu.
- Le richieste del contributore stanno in un'unica voce del menu, «Le mie
  richieste», divisa in due schede, «In attesa» ed «Esiti», come «Gestione
  Dati». Nel mockup 10 le richieste in attesa e quelle concluse sono invece
  nella stessa pagina.

Chieste dall'utente dopo la prova dell'anno di scrittura:

- Gli autori compaiono una sola volta nel dettaglio del libro e nel PDF
  (test UI-7); dal dettaglio del libro in evidenza si torna alla pagina
  iniziale (test RF-04.2).

Chieste dall'utente insieme ai nuovi controlli sui duplicati e sulle locazioni:

- «Cerca per testo» e «Cerca per tag» diventano «Ricerca per testo» e
  «Ricerca per tag», come «Ricerca per condizioni» (test UI-8, UI-10).
- «Inserisci libro» ha lo stesso aspetto delle altre voci del menu, senza
  riquadro bianco e senza «+»; è evidenziata solo nella sua pagina (test
  UI-9). Nei mockup la voce è evidenziata.
- Dopo una richiesta il contributore non va a «Le mie richieste» ma resta
  dove stava lavorando, con il messaggio «Richiesta registrata: …»: il modulo
  vuoto di «Inserisci libro»; il dettaglio del libro modificato; l'elenco dei
  libri da cui ha aperto il libro eliminato (o la pagina iniziale, se era il
  libro in evidenza); l'elenco della scheda di «Gestione Dati» in cui stava
  lavorando (test UI-11, RF-16.1, RF-16.4). Nel mockup 07 dopo l'inserimento
  si va a «Le mie richieste».

Chiesta dall'utente dopo la prova del codice del libro:

- Dopo una ricerca con un testo, nella pagina dei libri selezionati
  «Ricerca per testo» compare una sola volta: resta il riepilogo a sinistra,
  a tutta larghezza, con «Modifica la ricerca», e non c'è il riquadro di
  destra per cercare un altro testo; dopo una ricerca per tag, per condizioni
  o «Tutti i libri» il riquadro di destra resta (test UI-12). Nel mockup 03 il
  riquadro di destra c'è sempre.

## Curatori, traduttori e informazioni (16/11/2026)

Requisiti e class diagram del 16/11/2026 (confrontati con la versione
precedente): un libro può avere più curatori e più traduttori, con il solo
nome, facoltativi e senza ordine; gli autori, i curatori e i traduttori di un
libro si chiamano «Autore(i)», «Curatore(i)» e «Traduttore(i)» (RNF-03); nuovo
RF-44 (informazioni sull'applicazione). Tra requisiti e class diagram non ci
sono vincoli diversi da segnalare: «tutti i curatori (traduttori) hanno nomi
diversi» è in tutti e due. Sviluppati e accettati dall'utente il 16/11/2026,
con le scelte elencate in «Scelte confermate dall'utente».

Differenze dai mockup:

- in ogni pagina c'è il bottone «i» (una «i» in un cerchio) nella riga del
  menu, a destra, alla stessa altezza di «Tutti i libri», sotto «Accedi» o
  sotto il nome e il ruolo di chi ha fatto l'accesso; apre la finestra
  «Informazioni su CLID» (descrizione dell'applicazione e significato di tutti
  i dati di un libro), che si chiude con «Chiudi» o con Esc;
- nel modulo del libro (mockup 07) «Autore(i)» non sta più accanto al titolo:
  c'è un riquadro (dal 18/11/2026 si chiama «Professionisti», UI-15; prima
  «Autore(i), curatore(i) e traduttore(i)») con le tre caselle
  una accanto all'altra, ognuna con il suo bottone «+ Nuovo …»; allo stesso
  modo la ricerca per condizioni (mockup 02) ha il riquadro con «Autore(i)
  comprende», «Curatore(i) comprende» e «Traduttore(i) comprende» (prima «Gli
  autori comprendono»);
- nei riquadri dove i nomi dei dati sono tutti in maiuscolo (dettaglio del
  libro, dati delle richieste) si legge «AUTORE(i)», «CURATORE(i)»,
  «TRADUTTORE(i)»: la «(i)» resta minuscola, per non sembrare un numero romano.

Chieste dall'utente dopo la prova di curatori e traduttori (sviluppate e
accettate il 16/11/2026):

- curatori e traduttori contano per i possibili duplicati, come gli autori
  (test RF-13.16): nel primo caso servono anche gli stessi curatori e gli
  stessi traduttori, nel secondo caso sono tra i dati che possono essere
  diversi (al massimo due). L'utente l'ha poi scritto anche nella sezione 2.2
  di `requisiti.md` («Possibile duplicato»);
- la descrizione della finestra «Informazioni» inizia con «CLID (Collezione
  Libri di Informatica per la Didattica) è il catalogo dei libri di
  informatica di cui l'università è in possesso e che usa per insegnare la
  materia.»; il secondo paragrafo (a che cosa serve l'applicazione) resta;
- la «i» delle informazioni sta sotto la riga che separa il nome
  dell'applicazione dal menu, nella riga del menu, alla stessa altezza di
  «Tutti i libri» (test UI-13); prima era subito sotto «Accedi»;
- la locazione speciale si scrive «Non presente al momento», con la
  maiuscola, in tutte le pagine, i messaggi, la finestra delle informazioni,
  il foglio Excel e il PDF (test UI-14). Il database già in uso (anche
  quello del sito pubblicato) si aggiorna da solo all'avvio: la locazione
  cambia solo il nome, resta speciale e i suoi libri restano lì (test SRV-7);
  nell'import la locazione scritta con le minuscole è quella speciale e non ne
  viene aggiunta un'altra.

## Professionisti, esportazioni e versione (18/11/2026)

(Dal 24/11/2026 i professionisti si chiamano di nuovo **persone**: vedi la sezione seguente. Questa sezione
racconta le scelte del 18/11/2026 con i nomi di allora.)

Requisiti e class diagram del 18/11/2026, confrontati con la versione
precedente (git): autori, curatori e traduttori sono scelti tra gli stessi
**professionisti** (cognome, nome facoltativo, data di nascita facoltativa);
RF-17…RF-19 riguardano i professionisti e RF-23…RF-25 solo i donatori; chi
esporta sceglie l'ordine (RF-11, RF-12); «Traduzione di» è indicata con il
codice e il titolo (foglio Excel, PDF, import); nuovo RNF-04. Tra requisiti e
class diagram non ci sono vincoli diversi da segnalare: «due professionisti
omonimi hanno entrambi la data di nascita, e date diverse» è in tutti e due, e
da tutti e due è stato tolto «tutti i curatori (traduttori) hanno nomi
diversi». Tolto dal codice quello che i requisiti non chiedono più: le schede
Autori, Curatori e Traduttori, le finestre «nuovo curatore/traduttore» con il
solo nome, l'ISBN in «Traduzione di».

Scelte prese, accettate dall'utente con la prova del 18/11/2026:

- **Regola usata per i curatori e i traduttori già salvati** (sul sito hanno
  solo il nome): ognuno diventa un professionista; se il nome ha una virgola,
  prima della virgola c'è il cognome e dopo il nome («De Luca, Maria»);
  altrimenti l'ultima parola è il cognome e le parole prima sono il nome
  («Giorgio Valli» → cognome Valli, nome Giorgio); un nome di una sola parola
  diventa il cognome. La data di nascita resta vuota. Se c'è già un
  professionista con lo stesso cognome e lo stesso nome (un autore, o lo
  stesso nome tra curatori e traduttori) diventa quel professionista, così
  non nascono doppioni. Un cognome di più parole scritto senza virgola
  («Maria De Luca») diventa cognome «Luca» e nome «Maria De»: si corregge con
  «Modifica» in «Gestione Dati» → «Professionisti». Gli autori restano uguali,
  con gli stessi numeri; ogni libro tiene gli stessi autori (nello stesso
  ordine), curatori e traduttori; le richieste in attesa diventano richieste
  sui professionisti, con gli stessi dati (test SRV-8);
- nel modulo del libro restano i tre bottoni «+ Nuovo autore», «+ Nuovo
  curatore», «+ Nuovo traduttore»: aprono la stessa finestra (cognome, nome,
  data di nascita), come era quella dell'autore; un professionista nuovo
  aggiunto in un ruolo si può scegliere subito anche negli altri ruoli dello
  stesso libro, e con gli stessi dati è sempre lo stesso professionista;
- nell'elenco «Professionisti» la colonna «Libri» conta i libri in cui il
  professionista compare in qualunque ruolo; il messaggio che impedisce di
  eliminarlo elenca i ruoli («è autore di 1 libro e traduttore di 1 libro»);
- curatori e traduttori si scrivono come gli autori: nel dettaglio «Nome
  Cognome (data di nascita)», nel foglio Excel e nel PDF «Cognome, Nome
  (GG/MM/AAAA)»; sono in ordine alfabetico di cognome;
- nell'import un professionista esiste già se ha lo stesso cognome, nome e
  data di nascita, in qualunque colonna; «Traduzione di» è riconosciuta dal
  codice (il titolo dopo il codice serve solo a chi legge; basta anche il
  solo codice); un foglio esportato prima del 18/11/2026, con l'ISBN in
  «Traduzione di», non importa quelle righe e dice di scrivere il codice;
- per coerenza (regola 16) il libro originale è indicato con codice e titolo
  anche nel dettaglio del libro («Traduzione di» e «Traduzioni»), nelle
  richieste, nel riepilogo della ricerca («È la traduzione di …») e nelle
  caselle dove lo si sceglie («A002 - The C Programming Language (1988)»);
- l'ordine scelto per l'esportazione non cambia l'ordine della lista nella
  pagina; il PDF scrive sotto il titolo l'ordine dei libri (per esempio «3
  libri · in ordine di codice · esportato il …»);
- la riga di RNF-04 è «Applicazione creata da Peri Andrea · Sviluppata con
  Claude Code · Versione 1.3» (all'inizio era «Creata da Andrea»: cambiata su
  richiesta dell'utente, UI-18), in fondo a ogni pagina (anche corta: resta in fondo alla
  finestra); non compare nel foglio Excel e nel PDF; la versione si cambia in
  un solo punto del codice (`clid/about.py`);
- un collegamento salvato a una ricerca per curatore o traduttore fatta prima
  dell'aggiornamento può indicare un altro professionista (i curatori e i
  traduttori hanno ricevuto numeri nuovi).

Differenze dai mockup:

- nella pagina dei libri selezionati, accanto a «Esporta in Excel» ed
  «Esporta in PDF», c'è la scelta dell'ordine («nell'ordine della lista» /
  «in ordine di codice»), al posto della scritta «…, in quest'ordine»;
- in fondo a ogni pagina c'è la riga di RNF-04;
- in «Gestione Dati» c'è la scheda «Professionisti» al posto della scheda
  «Autori» del mockup.

Chieste dall'utente dopo la prova dei professionisti (sviluppate e accettate il
18/11/2026):

- il riquadro con autori, curatori e traduttori si chiama «Professionisti»
  nella ricerca per condizioni e, per coerenza, anche nel modulo del libro
  (UI-15); le caselle dentro mantengono i nomi «Autore(i)…», «Curatore(i)…»,
  «Traduttore(i)…» (RNF-03). Nei mockup 02 e 07 il riquadro non ha questo titolo;
- nella scheda «Professionisti» di «Gestione Dati», prima dell'elenco, c'è la
  riga «Ogni professionista dell'elenco può essere autore, curatore o
  traduttore di un libro, anche con ruoli diversi in libri diversi.» (UI-16);
- nella finestra «Informazioni» il significato di «Autore(i)», «Curatore(i)»
  e «Traduttore(i)» finisce con «Si scelgono dall'elenco «Professionisti».»
  (UI-17);
- la riga in fondo a ogni pagina inizia con «Applicazione creata da Peri
  Andrea» (UI-18).

## Persone, richieste concluse e tag nuovi (24/11/2026)

Requisiti e class diagram del 24/11/2026, confrontati con la versione
precedente (git, commit del 24/11/2026 rispetto al precedente) e riletti per
intero:

- autori, curatori e traduttori sono scelti tra le stesse **persone** (sezione
  2.3, RF-15, RF-17…RF-19, RF-36 e la classe «Persona» del class diagram);
  prima si chiamavano «professionisti»;
- RF-13, RF-14, RF-15: anche i tag del libro possono essere nuovi; un tag nuovo
  ha nome, tipo e super-tag come in RT-01 ed è corretto se dopo l'aggiunta la
  gerarchia dei tag è ben formata;
- RF-32: il contributore può eliminare tutte le proprie richieste concluse con
  un'unica operazione; una richiesta conclusa che non ha eliminato viene
  eliminata dall'applicazione un mese dopo la sua conclusione.

Nessun requisito è stato tolto o rinumerato. Tra requisiti e class diagram non
ci sono vincoli diversi da segnalare: «due persone omonime hanno entrambe la
data di nascita, e date diverse» è in tutti e due; l'eliminazione dopo un mese
riguarda il comportamento dell'applicazione e non i dati, quindi non è nel
class diagram.

Scelte prese, accettate dall'utente con la prova del 24/11/2026:

- **Il nome «persone» dappertutto**: pagine, messaggi, scheda «Persone» di
  «Gestione Dati», riquadro «Persone» (UI-15), riga di spiegazione della
  scheda («Ogni persona dell'elenco può essere autore, curatore o traduttore di
  un libro, anche con ruoli diversi in libri diversi.», UI-16), finestra
  «Informazioni» («Si scelgono dall'elenco «Persone».», UI-17), import da
  Excel, test e nomi nel codice e nel database. Le frasi sono al femminile:
  «la persona «Hopper, Grace» sarà inserita», «(persona nuova)». Un test
  automatico controlla che la parola vecchia non compaia più (SRV-9). Il
  foglio Excel e il PDF non usavano la parola: non cambiano.
- **Database già in uso** (anche quello del sito pubblicato, versione 1.3): si
  aggiorna da solo all'avvio. La tabella delle persone e i collegamenti ai
  libri prendono i nomi nuovi; ogni persona tiene lo stesso numero e gli
  stessi dati, ogni libro gli stessi autori (nello stesso ordine), curatori e
  traduttori; le richieste in attesa e concluse sui professionisti diventano
  richieste sulle persone con gli stessi dati. Nessun valore cambia (SRV-9).
  Un database ancora più vecchio (versione 1.2) passa direttamente alle
  persone (SRV-8).
- **Tag nuovo nel modulo del libro**: sotto gli alberi dei tag c'è il bottone
  «+ Nuovo tag», come «+ Nuovo editore»; apre la finestra «Nuovo tag» con nome,
  tipo e super-tag (solo quelli del tipo scelto, come in «Gestione Dati» →
  «Tag»), senza frasi di spiegazione. Il tag nuovo compare tra i «Tag scelti»
  come «Robotica · nuovo», con × per toglierlo, e nelle richieste come
  «Robotica (tag nuovo)». I super-tag di un tag nuovo si scelgono tra i tag
  già presenti (come in RT-01). Un libro può avere più tag nuovi, ma con nomi
  diversi; un tag nuovo di tipo argomento basta per avere «almeno un tag tra
  gli argomenti». Come gli altri dati nuovi, il tag nuovo è controllato di
  nuovo quando l'amministratore approva: se nel frattempo è stato aggiunto un
  tag con lo stesso nome, la richiesta non si approva e resta in attesa.
  Per i tag non c'è l'avviso dei nomi simili, perché RF-15 e RT-01 non lo
  chiedono.
- **Elimina tutte**: nella scheda «Esiti», accanto al titolo, c'è il bottone
  «Elimina tutte» (solo se ci sono richieste concluse); chiede conferma in una
  finestra («Vuoi eliminare tutte le tue 3 richieste concluse? Non
  compariranno più nell'elenco.») e poi mostra «Richieste concluse eliminate:
  3.». Le richieste in attesa non vengono toccate.
- **Un mese dopo**: una richiesta conclusa viene eliminata allo stesso giorno
  e alla stessa ora del mese dopo la conclusione (per esempio dal 16/10 alle
  10:00 al 16/11 alle 10:00); se quel giorno non esiste, l'ultimo giorno del
  mese (31/10 → 30/11). L'applicazione le elimina quando si avvia e ogni volta
  che un contributore apre la scheda «Esiti», cioè l'unico posto dove le
  richieste concluse si vedono. Le richieste in attesa non scadono mai.
- **Dati di esempio**: le date delle richieste sono quelle dei mockup se i dati
  si caricano il 27/10/2026; caricati un altro giorno, tutte le date si
  spostano degli stessi giorni, altrimenti le richieste concluse (di ottobre)
  sarebbero eliminate subito. I test automatici usano sempre il 27/10/2026.
- **Versione**: la riga in fondo è «Applicazione creata da Peri Andrea ·
  Sviluppata con Claude Code · Versione 1.4», come chiesto dall'utente (dal
  27/11/2026 «Versione 1.5»).

Differenze dai mockup:

- nel modulo del libro (mockup 07) c'è il bottone «+ Nuovo tag» sotto gli
  alberi dei tag, con la sua finestra;
- nella scheda «Esiti» delle richieste (mockup 10) c'è il bottone «Elimina
  tutte» accanto al titolo;
- in «Gestione Dati» la scheda si chiama «Persone» (nel mockup «Autori»).

## ISBN non più unico e moduli più scorrevoli (27/11/2026)

Sviluppati e accettati dall'utente il 27/11/2026, insieme alla versione 1.5 nella riga in fondo a ogni pagina
(«Applicazione creata da Peri Andrea · Sviluppata con Claude Code · Versione 1.5», decisa dall'utente).

Requisiti e class diagram del 27/11/2026, confrontati con la versione
precedente (git) e riletti per intero:

- sezione 2.2, «Libro corretto»: tolto «nessun altro libro ha lo stesso
  ISBN»; tolto anche dal class diagram («Due libri non hanno lo stesso
  ISBN»);
- sezione 2.2, «Possibile duplicato»: nuovo terzo caso, «hanno lo stesso
  ISBN»; «In entrambi i casi» diventa «In tutti i casi».

Nessun requisito è stato tolto o rinumerato. Sul vincolo cambiato requisiti e
class diagram dicono la stessa cosa. Da segnalare, già presente prima di
questa modifica: i requisiti dicono che un editore è corretto se nessun altro
editore ha lo stesso nome («Editore corretto», sezione 2.3), ma tra i vincoli
del class diagram («Altri dati») ci sono solo i donatori e le locazioni con
nomi diversi, non gli editori. L'applicazione segue i requisiti (due editori
non hanno lo stesso nome); i documenti di Input non sono stati modificati.

Scelte prese, accettate dall'utente il 27/11/2026:

- **Stesso ISBN**: non è più un errore, né nel modulo del libro (inserimento e
  modifica), né quando l'amministratore approva, né nell'import. L'ISBN si
  confronta senza trattini, anche se scritto nella forma a 10 cifre (è salvato
  sempre come ISBN-13). L'avviso dice «con lo stesso ISBN 978-…» al posto di
  «con ISBN 978-…», e se i titoli sono diversi elenca anche «il titolo» tra i
  dati diversi (per esempio «diverso solo per il titolo»);
- **All'approvazione** (chiesto dall'utente, RF-34.4): prima della richiesta
  di conferma, se il libro da inserire o il libro modificato è ora un
  possibile duplicato di un libro del catalogo (in uno qualunque dei tre
  casi, non solo per l'ISBN), una finestra in primo piano «Attenzione» mostra
  lo stesso avviso del modulo del libro, che finisce con «Vuoi proseguire con
  l'approvazione?», con «Annulla» (o Esc) e «Prosegui»; «Prosegui» porta alla
  solita richiesta di conferma. Per coerenza l'avviso compare anche quando il
  possibile duplicato era già noto al contributore (per esempio «Python Crash
  Course» dei dati di esempio, RF-34.2);
- **Import**: una riga con l'ISBN di un libro del catalogo, o di una riga
  importata prima nello stesso foglio, è importata ed elencata tra i
  «possibili duplicati» del resoconto, con «(stesso ISBN)» accanto al titolo
  del libro simile;
- **Database già in uso** (anche quello del sito pubblicato, versione 1.4): si
  aggiorna da solo all'avvio togliendo la regola che vietava due libri con lo
  stesso ISBN; nessun dato cambia, anche nelle richieste in attesa (SRV-10).
  Una richiesta che prima non si poteva approvare per l'ISBN ora si può
  approvare, dopo l'avviso.

Modifica dell'interfaccia chiesta dall'utente il 27/11/2026 (UI-19): le
pagine «Inserisci libro» (e «Modifica» di un libro) e «Ricerca per
condizioni» erano divise in troppi riquadri con un titolo, a scapito
dell'usabilità.

- Le sezioni non hanno più il riquadro intorno: sono separate da una riga
  sottile, con un titolo piccolo. Nella ricerca: «Testo» (con accanto
  «maiuscole e minuscole non contano»), «Persone», «Altri dati» (prima cinque
  riquadri). Nel modulo del libro: «Il libro» (codice, titolo, edizione, anno
  di pubblicazione, anno di scrittura, ISBN, lingua, formato, traduzione di,
  editore, locazione, donatore), «Persone», «Tag» (con accanto «almeno uno tra
  gli argomenti»), e in fondo, senza titolo, «Anni accademici di utilizzo» e
  «Note» affiancati (prima sei riquadri). Il riquadro «Persone» richiesto da
  UI-15 resta, come sezione con quel titolo.
- Nella ricerca, per edizione, anno di pubblicazione e anno di scrittura,
  sotto la scelta compaiono solo le caselle che servono (nessuna con
  «qualsiasi», una con «uguale a», «maggiore di», «minore di», due con
  «compreso tra»); per questo è stata tolta la frase «Il secondo valore serve
  solo per…». Un valore nascosto non conta nella ricerca.
- I bottoni («Cerca»; «Inserisci» o «Salva le modifiche» e «Annulla») restano
  sempre visibili in fondo alla finestra mentre si scorre il modulo.
- Il formato del libro si sceglie con due bottoni («stampa», «digitale») alti
  come le altre caselle; il titolo occupa tutta la riga accanto al codice;
  negli alberi dei tag del modulo non c'è più il riquadro intorno ad
  «Argomenti» e «Tipi di istruzione».
- I nomi dei campi, i messaggi e i controlli non cambiano.

Differenze dai mockup:

- nei mockup 02 e 07 ogni gruppo di dati è in un riquadro con il suo titolo
  (nel 02 anche la frase sul secondo valore); nell'applicazione le sezioni
  sono meno e senza riquadro, le caselle dei valori compaiono solo quando
  servono e i bottoni restano visibili in fondo alla finestra;
- nel mockup 11 l'approvazione di una richiesta ha solo la richiesta di
  conferma; nell'applicazione, per un libro che è un possibile duplicato,
  prima c'è l'avviso.

## Pubblicazione

Il sito è pubblicato su PythonAnywhere ed è stato provato da un altro
computer (test SRV-1).

## Scelte confermate dall'utente

Punti che `requisiti.md` non stabilisce e che sono stati decisi così:

- una richiesta i cui dati non sono più corretti non si può approvare:
  l'applicazione lo spiega e la richiesta resta in attesa, così
  l'amministratore può rifiutarla con un messaggio;
- «stesso nome» vuol dire nome identico; i nomi che differiscono solo per
  maiuscole, accenti, spazi o punteggiatura sono «simili» e danno solo
  l'avviso;
- una richiesta di modifica contiene solo i dati cambiati, che sono
  controllati di nuovo al momento dell'approvazione; una modifica che non
  cambia niente è rifiutata;
- per cambiare la propria password si scrive anche quella attuale e si
  ripete quella nuova;
- dopo 10 login sbagliati in 10 minuti l'accesso si blocca per qualche
  minuto; una data di nascita nel futuro è rifiutata;
- i contributori hanno username ed email separati e accedono con lo
  username;
- il libro in evidenza è scelto tra tutti i libri a pari merito (per esempio
  tutti quelli con l'edizione più alta); se nessun libro è mai stato usato in
  un anno accademico, il gruppo dei libri più usati è vuoto; l'amministratore
  non lo sceglie più («Metti in evidenza» è stato tolto, come il requisito);
- gli autori nuovi di un libro sono controllati anche tra loro (non si
  possono aggiungere due omonimi senza data di nascita) e di nuovo quando
  l'amministratore approva la richiesta: se nel frattempo non sono più
  corretti, la richiesta non si approva e resta in attesa;
- allo stesso modo l'editore, la locazione e il donatore nuovi di un libro
  sono controllati di nuovo quando l'amministratore approva la richiesta (per
  esempio se nel frattempo è stato inserito un editore con lo stesso nome);
  ogni libro ha al massimo un editore, una locazione e un donatore nuovi: se
  se ne aggiunge un altro, prende il posto di quello aggiunto prima;
- le finestre «Nuovo editore», «Nuova locazione» e «Nuovo donatore» hanno solo
  il titolo, il nome e i bottoni, senza frasi di spiegazione;
- l'anno di scrittura non si usa nell'ordinamento e nel riquadro del libro in
  evidenza, perché i requisiti non lo elencano lì (dall'11/11/2026 i
  requisiti lo mettono nella ricerca per testo e nella ricerca per
  condizioni, e lì si usa: un libro senza anno di scrittura non soddisfa
  nessuna condizione sull'anno di scrittura);
- un foglio Excel senza la colonna «Anno di scrittura» (per esempio uno
  esportato prima che ci fosse) non si importa: l'applicazione elenca le
  colonne giuste;
- un database creato prima dell'anno di scrittura (anche quello del sito
  pubblicato) riceve il nuovo dato da solo all'avvio, senza perdere niente;
- l'avviso di possibile duplicato mostra, per ogni libro simile, editore,
  edizione, anno, lingua, formato e ISBN e dice per cosa è diverso (per
  esempio «diverso solo per l'edizione e l'anno di pubblicazione»; dal
  27/11/2026 anche «il titolo», per un libro con lo stesso ISBN);
- nel secondo caso di possibile duplicato («stesso titolo, senza distinguere
  maiuscole e minuscole») accenti e punteggiatura contano; un autore o un
  editore nuovo (aggiunto nel modulo del libro) conta come dato diverso;
- un database creato prima dell'«Archivio digitale» (anche quello del sito
  pubblicato) lo riceve da solo all'avvio come locazione speciale; i libri che
  vi si trovavano restano lì;
- i libri già salvati che non rispettano i nuovi controlli su formato e
  locazione restano come sono; per modificarli bisogna prima correggere la
  locazione;
- il codice proposto in «Inserisci libro» salta anche i codici già scritti in
  una richiesta in attesa (con i dati di esempio il primo proposto è A015, e
  dopo una richiesta con A015 diventa A016); un codice liberato (libro
  eliminato o codice cambiato) viene proposto di nuovo se è il primo;
- se due richieste in attesa hanno lo stesso codice (scritto a mano), la
  seconda non si può approvare (dal 27/11/2026 lo stesso ISBN invece è
  ammesso: la seconda si approva dopo l'avviso di possibile duplicato);
- un codice scritto con la lettera minuscola (`b001`) è salvato con la
  maiuscola (B001), nel modulo e nell'import;
- i libri salvati prima del codice (anche quelli del sito pubblicato) lo
  ricevono da soli all'avvio, nell'ordine in cui sono stati inseriti (A001,
  A002, …) e si possono cambiare con «Modifica»; una richiesta di inserimento
  fatta prima del codice riceve all'approvazione il primo codice libero;
- nell'import una riga senza codice non è importata; un foglio Excel senza la
  colonna «Codice» non si importa;
- il codice compare nel dettaglio del libro e nel PDF subito dopo gli autori,
  nel modulo del libro come prima casella; non compare nell'elenco dei libri
  selezionati, nell'ordinamento e nel riquadro del libro in evidenza;
- dal 13/11/2026 requisiti e class diagram chiamano «codice» il dato che prima
  si chiamava «targa»: l'applicazione non usa più la parola «targa» in nessuna
  pagina, messaggio, foglio Excel o PDF; un database della versione con la
  targa (anche quello del sito pubblicato) si aggiorna da solo all'avvio e ogni
  libro, e ogni richiesta in attesa, tiene come codice la targa che aveva;
- un foglio Excel con la colonna «Targa» al posto di «Codice» (esportato prima
  del 13/11/2026) non si importa: basta rinominare la colonna in «Codice»; un
  collegamento salvato a una ricerca con la vecchia condizione sulla targa
  ignora quella condizione;
- nella ricerca per condizioni, per edizione, anno di pubblicazione e anno di
  scrittura la scelta («uguale a», «compreso tra»…) sta sopra i due valori;
- curatori e traduttori (dal 16/11/2026) non hanno un ordine (class diagram):
  sono mostrati in ordine alfabetico nel dettaglio, nelle richieste, nel PDF e
  nel foglio Excel; cambiare solo l'ordine in cui si scelgono non è una
  modifica del libro;
- curatori e traduttori si trovano con la ricerca per testo e con la ricerca
  per condizioni; contano per i possibili duplicati (chiesto dall'utente, vedi
  sopra); non compaiono nell'elenco dei libri selezionati, nell'ordinamento e
  nel riquadro del libro in evidenza, perché i requisiti (RF-02, RF-03, RF-10)
  non li elencano lì;
- nel modulo del libro si possono aggiungere più curatori e più traduttori
  nuovi nella stessa richiesta (editore, locazione e donatore nuovi invece
  sono al massimo uno); due nuovi con lo stesso nome non sono ammessi, come per
  gli autori; sono controllati di nuovo quando l'amministratore approva;
- «Autore(i)», «Curatore(i)» e «Traduttore(i)» sono i nomi dei dati di un
  libro (etichette, colonne, righe del PDF); restano invece le parole nelle
  frasi (per esempio «Scegli almeno un autore.» e il suggerimento «Cerca nel
  codice, nel titolo, negli autori…» nella casella della ricerca); le schede
  «Autori», «Curatori» e «Traduttori» di «Gestione Dati» dal 18/11/2026 sono
  diventate la sola scheda «Professionisti»;
- un foglio Excel esportato prima del 16/11/2026 (con la colonna «Autori» e
  senza «Curatore(i)» e «Traduttore(i)») non si importa: l'applicazione elenca
  le colonne giuste; basta rinominare la colonna in «Autore(i)» e aggiungere
  dopo di essa le due colonne, anche vuote;
- un database creato prima di curatori e traduttori (anche quello del sito
  pubblicato) si aggiorna da solo all'avvio: riceve le tabelle nuove, vuote, e
  la tabella delle richieste accetta anche le richieste su curatori e
  traduttori; nessun dato cambia, anche nelle richieste in attesa. I libri già
  salvati non hanno curatori né traduttori: si aggiungono con «Modifica»;
- i dati di esempio hanno curatori e traduttori con nomi inventati (Giorgio
  Valli, Paola Conti; Laura Ferri, Marco Gallo, Francesca Moretti).

## Limiti noti

- Avviata con `start.py`, l'applicazione si apre solo dal computer su cui
  gira (http://127.0.0.1:5000); da altri computer si usa il sito pubblicato.
- Il piano gratuito di PythonAnywhere spegne il sito se non viene prolungato
  almeno una volta al mese (pannello «Web»).
- Il sito pubblicato non si aggiorna da solo: dopo ogni modifica il codice va
  caricato di nuovo.
- La password dimenticata dell'amministratore non è gestita, come dicono i
  requisiti.
- Nelle caselle della password il browser può proporre le password salvate:
  dipende dal gestore delle password del browser.
- Il bottone «i» delle informazioni, come le finestre «+ Nuovo …» del modulo
  del libro, funziona solo con JavaScript attivo nel browser (lo è sempre,
  salvo che venga spento apposta).

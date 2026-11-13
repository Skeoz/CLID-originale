# CLID — Stato dello sviluppo

Quali requisiti di `Input/Requisiti/requisiti.md` sono sviluppati, in corso
o da sviluppare. I test che li controllano sono in `test-accettazione.md`.

## Riepilogo

| Stato | Requisiti |
|-------|-----------|
| Sviluppati e accettati | tutti: RF-01…RF-43, RT-01…RT-04, RNF-01, RNF-02, compresi l'anno di scrittura facoltativo del libro, i due casi di possibile duplicato (anche lo stesso titolo con al massimo due dati diversi), la locazione speciale «Archivio digitale» e i controlli su formato e locazione (un libro a stampa non è nell'«Archivio digitale»; un libro digitale è solo nell'«Archivio digitale» o «non presente al momento»), il codice del libro (unico, proposto all'inserimento, nel foglio Excel dei libri, nel PDF e nel dettaglio) e il codice e l'anno di scrittura nella ricerca per testo e nella ricerca per condizioni |
| In corso | nessuno |
| Da sviluppare | nessuno |

## Requisiti sviluppati

| Area | Requisiti | Dove si trovano nell'applicazione |
|------|-----------|-----------------------------------|
| Accesso | RF-01 | «Accedi», menu dell'account («Esci») |
| Consultazione | RF-02…RF-10 | pagina iniziale (con il libro in evidenza scelto a caso), «Tutti i libri», «Ricerca per condizioni», «Libri selezionati», dettaglio del libro |
| Esportazione | RF-11, RF-12 | «Esporta in Excel», «Esporta in PDF» nei libri selezionati |
| Libri | RF-13…RF-16 | «Inserisci libro» (con il codice proposto); «Modifica» ed «Elimina» nel dettaglio del libro; «+ Nuovo autore», «+ Nuovo editore», «+ Nuova locazione» e «+ Nuovo donatore» nel modulo del libro |
| Autori, editori, donatori, locazioni | RF-17…RF-28 | «Gestione Dati» (le locazioni speciali «non presente al momento» e «Archivio digitale» non hanno «Modifica» né «Elimina») |
| Tag | RT-01 (contributore), RT-02…RT-04 (amministratore) | «Gestione Dati» → «Tag»; «Tag» |
| Richieste | RF-29…RF-35 | «Le mie richieste» (schede «In attesa» ed «Esiti»); «Richieste in attesa» |
| Import da Excel | RF-36 | «Importa da Excel» |
| Utenti e password | RF-37…RF-43 | «Contributori»; «Il mio account» |
| Non funzionali | RNF-01, RNF-02 | tutte le schermate |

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

## Pubblicazione

Il sito è pubblicato su PythonAnywhere ed è stato provato da un altro
computer (test SRV-1). Le istruzioni sono nel README.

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
  esempio «diverso solo per l'edizione e l'anno di pubblicazione»);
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
  seconda non si può approvare, come per l'ISBN;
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
  scrittura la scelta («uguale a», «compreso tra»…) sta sopra i due valori.

## Limiti noti

- Avviata con `start.py`, l'applicazione si apre solo dal computer su cui
  gira (http://127.0.0.1:5000); da altri computer si usa il sito pubblicato.
- Il piano gratuito di PythonAnywhere spegne il sito se non viene prolungato
  almeno una volta al mese (pannello «Web»).
- Il sito pubblicato non si aggiorna da solo: dopo ogni modifica il codice va
  caricato di nuovo (istruzioni nel README).
- La password dimenticata dell'amministratore non è gestita, come dicono i
  requisiti.
- Nelle caselle della password il browser può proporre le password salvate:
  dipende dal gestore delle password del browser.

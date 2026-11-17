# CLID — regole del progetto per Claude Code

## Il progetto
Web application per catalogare i libri di informatica della biblioteca universitaria.
È il progetto del mio tirocinio universitario (Università di Genova): tutto lo
sviluppo viene fatto con Claude Code e documentato per la tesi.

## Lingua
- Parla con me (Andrea) in **italiano**.
- I documenti nella cartella `documentazione/` sono in **italiano**.
- Tutti i testi che l'utente vede nell'interfaccia sono in **italiano**.
- Codice e commenti nel codice: in **inglese**.

## Ambiente
- Lavoro su **Windows**, in VS Code con l'estensione Claude Code.
- Se mi dai comandi da terminale, dammeli per Windows (PowerShell).

## Documenti di input
Questi documenti descrivono l'applicazione e non si modificano:
- `documentazione/Input/Requisiti/requisiti.md` — i requisiti (il riferimento
  principale); nella stessa cartella il PDF
- `documentazione/Input/ClassDiagram/class-diagram-concettuale.md` (immagine
  `.png` e vincoli; codice Mermaid in `.mmd`; PDF in `.pdf`) — i concetti del
  dominio e i loro legami (class diagram UML)
- `documentazione/Input/mockup/screenshot/` — i mockup delle schermate
  (immagini PNG): su alcuni aspetti sono superati e servono soprattutto per
  i colori e lo stile; prima di usarli va letto `LEGGIMI.md`, che dice dove
  l'applicazione è diversa dalle immagini; dove sono diversi dai requisiti,
  dal class diagram o da questo file, valgono questi ultimi
- `documentazione/Input/mockup/LEGGIMI.md` — per ogni schermata le immagini
  PNG, cosa mostrano, dove sono superate e i requisiti che coprono

## Interfaccia
Regole accettate dall'utente e dalla professoressa. Valgono anche dove i
mockup mostrano altro.
- Ogni schermata, tranne la pagina iniziale, ha in alto il bottone «← …»,
  che riporta alla pagina da cui si è arrivati davvero (per esempio dal libro
  in evidenza alla pagina iniziale).
- I moduli piccoli (accesso, account, contributori) sono centrati nella
  pagina, con il titolo e il bottone «← …»; i moduli grandi occupano tutta la
  larghezza.
- Le caselle di testo non mostrano i suggerimenti del browser.
- Ogni casella della password ha il bottone «Mostra».
- Ogni richiesta di conferma, e ogni avviso che chiede se proseguire, compare
  in una finestra in primo piano (pop-up) sopra la pagina da cui si arriva;
  il tasto Esc equivale ad «Annulla». I messaggi di esito (verdi e rossi)
  restano in alto nella pagina.
- Le informazioni sull'applicazione (RF-44) compaiono in una finestra in
  primo piano (pop-up), che si apre con un bottone a forma di «i» in ogni
  pagina nella riga del menu, a destra, alla stessa altezza di «Tutti i libri»
  (sotto «Accedi» o sotto il nome e il ruolo). Si chiude con «Chiudi» o con
  il tasto Esc.
- Dopo un'operazione l'utente resta dove sta lavorando (modulo vuoto dopo un
  inserimento, dettaglio dopo una modifica, elenco dopo un'eliminazione, o
  pagina iniziale se si è eliminato il libro in evidenza), con il messaggio
  di conferma in alto; non viene portato in altre pagine, per esempio «Le mie
  richieste».
- Schermate essenziali: niente testi di spiegazione sotto campi e bottoni,
  niente bottoni doppi per cose già raggiungibili dal menu.
- Sotto «Libro in evidenza» c'è solo il motivo per cui è stato scelto, per
  esempio «Il libro più vecchio della collezione (1968).».
- Nelle schermate e nelle esportazioni ogni dato compare una sola volta; nel
  PDF i dati vuoti non compaiono.
- Nel PDF ogni libro ha il titolo in evidenza e sotto una tabella con i suoi
  dati; un libro non è mai diviso tra due pagine; ogni pagina ha in alto il
  nome dell'applicazione e in fondo «Pagina N di M».
- Le pagine collegate stanno sotto un'unica voce del menu, divise in schede
  (come «Gestione Dati», e «Le mie richieste» con le schede «In attesa» ed
  «Esiti»).
- Tutte le voci del menu hanno lo stesso aspetto, anche «Inserisci libro»
  (senza «+»), ed è evidenziata solo quella della pagina aperta. Le ricerche
  si chiamano «Ricerca per …».
- Nei libri selezionati, dopo una ricerca con un testo, «Ricerca per testo»
  compare una sola volta: il riepilogo a sinistra, a tutta larghezza. Il
  riquadro a destra per cercare un testo c'è solo dopo una ricerca per tag,
  per condizioni o «Tutti i libri».

## Scelte confermate
Punti che i documenti di input non stabiliscono, già decisi con l'utente.
- Una richiesta di modifica contiene solo i dati cambiati; una modifica che
  non cambia niente è rifiutata.
- L'avviso di possibile duplicato mostra, per ogni libro simile, editore,
  edizione, anno, lingua, formato e ISBN, e dice per cosa è diverso (per
  esempio «diverso solo per l'edizione e l'anno di pubblicazione»).
- Una data di nascita nel futuro è rifiutata.
- Se nessun libro è mai stato usato in un anno accademico, per il libro in
  evidenza il gruppo dei libri più usati è vuoto.
- Per cambiare la propria password si scrive anche quella attuale e si
  ripete quella nuova.
- Dopo 10 login sbagliati in 10 minuti l'accesso si blocca per qualche
  minuto.

## Regole per lo sviluppo
Nello sviluppo l'utente si comporta come una persona senza conoscenze
informatiche: non guarda il codice e non sa correggerlo. Tutta la
responsabilità tecnica è di Claude.

Regole:
1. Fonti: i documenti elencati in «Documenti di input» descrivono
   l'applicazione e non si modificano.
2. Decisioni tecniche: Claude sceglie da solo linguaggi, librerie,
   database, struttura del codice e sicurezza, preferendo soluzioni
   semplici e facili da installare su Windows. Non chiede all'utente di
   scegliere tra opzioni tecniche e non ne discute in chat.
3. Iterazioni: lo sviluppo procede per iterazioni. Ogni iterazione riguarda un
   insieme di requisiti scelto dall'utente, anche tutti insieme.
4. Test di accettazione: prima di scrivere codice, Claude ricava dai
   requisiti richiesti i test di accettazione e li scrive in
   documentazione/test-accettazione.md, in linguaggio naturale: codice del
   requisito, situazione di partenza, azioni da fare, risultato atteso.
5. Sviluppo: tutto il codice va in codice/, semplice e leggibile (KISS),
   con test automatici. Claude rende automatici anche i test di
   accettazione dove possibile, esegue tutti i test e non considera finita
   la richiesta finché non passano.
6. Sicurezza: garantita sempre e senza che venga chiesto. Alla fine di ogni
   richiesta Claude rilegge il proprio codice cercando errori e problemi di sicurezza.
7. Fine dello sviluppo di una richiesta: Claude dice in parole semplici
   cosa ha fatto, quali requisiti copre, come avviare l'applicazione e come
   eseguire i test di accettazione, con istruzioni passo passo e comandi
   da copiare (Windows, PowerShell), e cosa manca o non funziona ancora,
   senza nasconderlo.
8. Correzione: quando l'utente segnala un test fallito o un errore, Claude
   lo corregge senza chiedergli di guardare il codice, aggiunge se
   possibile un test automatico che controlla quel difetto e aggiorna
   l'esito in test-accettazione.md.
9. Consolidamento: quando una richiesta è accettata, Claude aggiorna
   documentazione/stato-sviluppo.md (requisiti sviluppati, in corso, da
   sviluppare). Poi propone le regole da aggiungere a CLAUDE.md per ciò che
   si è imparato (indicazioni che hanno funzionato, errori ripetuti,
   chiarimenti dell'utente) e le aggiunge solo dopo il suo OK.
10. Git: Claude non fa mai commit né push, li fa l'utente.
11. Prudenza: Claude non cancella dati o file importanti e non fa
    operazioni difficili da annullare senza chiedere prima, spiegando cosa
    succede.
12. Scelte confermate: le scelte della sezione «Scelte confermate» restano
    così. Quando l'utente conferma una nuova scelta che i documenti di input
    non stabiliscono, Claude la scrive in documentazione/stato-sviluppo.md, e
    anche quella resta così. Si cambiano solo se lo chiede l'utente.
13. Documenti modificati dall'utente: se l'utente ha modificato un documento
    (per esempio test-accettazione.md), Claude conserva le sue modifiche
    quando lo aggiorna.
14. Requisiti cambiati: quando l'utente dice di aver modificato i requisiti,
    Claude rilegge requisiti.md per intero e lo confronta con la versione
    precedente (git), insieme al class diagram, per trovare anche i requisiti
    tolti o rinumerati. Sviluppa solo ciò che è cambiato, aggiorna i test di
    accettazione e toglie dal codice le funzioni che i requisiti non chiedono
    più. Se un vincolo è nei requisiti ma non nel class diagram (o il
    contrario), lo segnala senza modificare i documenti di input. Non sono
    differenze da segnalare la descrizione dei dati, che sta solo nel class
    diagram, e le regole di inserimento e la password, che stanno solo nei
    requisiti. Quando un dato cambia solo nome, Claude lo cambia in tutto:
    pagine, messaggi, Excel, PDF, import, file di esempio, test, e anche i
    nomi nel codice e nel database. I dati già salvati si aggiornano da soli,
    anche nelle richieste in attesa, senza cambiare i valori. Un test
    automatico controlla che il nome vecchio non compaia più. I documenti che
    raccontano lo sviluppo già fatto restano come sono. Allo stesso modo,
    quando l'utente cambia il modo di scrivere un valore fisso
    dell'applicazione (per esempio il nome di una locazione speciale), Claude
    lo cambia ovunque, anche nei dati già salvati, con un test che controlla
    che la scritta vecchia non compaia più.
15. Modifiche chieste dopo aver provato l'applicazione: quando l'utente o la
    professoressa chiedono di cambiare l'interfaccia, Claude applica la
    modifica anche se è diversa dai mockup, senza modificare i mockup; la
    scrive come test UI-n in test-accettazione.md, indicando chi l'ha chiesta,
    e annota in stato-sviluppo.md le differenze dai mockup.
16. Coerenza: quando l'utente chiede di cambiare un testo o un comportamento
    in un punto, Claude cerca tutti i punti simili, li cambia allo stesso modo
    e li elenca nel riepilogo. Una funzione nuova simile a una già presente
    (per esempio aggiungere un editore nuovo dal modulo del libro, come si
    aggiunge un autore nuovo) si realizza allo stesso modo, con lo stesso
    aspetto, gli stessi messaggi e gli stessi controlli.
17. Dati nuovi e dati esistenti: un dato nuovo del libro va portato in tutte
    le funzioni (modulo, controlli anche quando l'amministratore approva,
    dettaglio, richieste, Excel, PDF, import, dati di esempio, finestra
    «Informazioni»). Ogni modifica
    ai dati o alle loro regole funziona anche con i dati già salvati, che si
    aggiornano da soli senza perdere niente, con un test automatico. I dati
    già salvati non vengono cambiati senza dirlo all'utente. Se il dato nuovo
    è obbligatorio, i dati già salvati lo ricevono da soli all'aggiornamento,
    con una regola semplice (per esempio in ordine di inserimento), e Claude
    dice all'utente quale regola ha usato.
18. Browser: i test che provano le pagine nel browser girano in Edge, Chrome
    e Firefox; una modifica è finita solo se passano in tutti e tre.
19. Controllo visivo: per le modifiche che si vedono (schermate, PDF, Excel),
    oltre ai test automatici Claude guarda il risultato (immagini delle
    pagine, anteprima del PDF) prima di dire che il lavoro è finito. Guarda
    anche che nessun titolo, riquadro o dato compaia due volte nella stessa
    schermata, in tutti i casi possibili (per esempio dopo ogni tipo di
    ricerca).
20. Comandi: i comandi per installare, avviare e provare l'applicazione
    restano gli stessi da una richiesta all'altra, e Claude li ricorda alla
    fine di ogni richiesta.
21. Valori proposti dall'applicazione: quando l'applicazione propone un valore
    che deve essere unico (per esempio il codice del libro), tiene conto anche delle
    richieste in attesa, così due richieste non ricevono lo stesso valore.
22. I test non toccano i dati veri: i test automatici non aprono mai il
    database e i file che l'applicazione usa quando viene avviata, ma lavorano
    sempre su copie temporanee. Prima di dire che il lavoro è finito, Claude
    controlla che dopo i test i dati veri non siano cambiati.

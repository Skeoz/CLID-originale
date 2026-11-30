# CLID — regole del progetto per Claude Code

## Il progetto
Web application per catalogare i libri di informatica della biblioteca universitaria.
È il progetto del mio tirocinio universitario (Università di Genova): tutto lo
sviluppo viene fatto con Claude Code e documentato per la tesi.

## Lingua
- Parla con me (Andrea) in **italiano**. Anche il riepilogo finale e i
  messaggi lunghi sono in italiano.
- I documenti nella cartella `documentazione/` sono in **italiano**.
- Tutti i testi che l'utente vede nell'interfaccia sono in **italiano**.
- Codice e commenti nel codice: in **inglese**.

## Ambiente
- Lavoro su **Windows**, in VS Code con l'estensione Claude Code.
- Se mi dai comandi da terminale, dammeli per Windows (PowerShell).

## Il dominio (riassunto — i dettagli sono in `documentazione/Input/Requisiti/requisiti.md`)
- Un libro ha: codice (unico, per esempio A001), titolo, autore(i), curatore(i)
  e traduttore(i) (facoltativi, anche più di uno, senza ordine); autori,
  curatori e traduttori sono scelti tra le stesse persone, con nome, cognome
  e data di nascita facoltativa; edizione, anno di pubblicazione, anno di
  scrittura (facoltativo), editore, tag (argomenti come programmazione, basi di dati…, e tipi di istruzione, cioè in
  che scuola si può usare), locazione (dove si trova), traduzione di (un altro
  libro), anni accademici di utilizzo, donatore (chi lo ha donato alla biblioteca).
  Nell'interfaccia e nelle esportazioni si chiamano Autore(i), Curatore(i),
  Traduttore(i).
- Il catalogo si consulta **senza login**: il **visitatore** (non ha un account)
  consulta, cerca, filtra, ordina, esporta e vede il dettaglio dei libri.
- Ruoli degli utenti (servono il login): **contributore** (inserisce, modifica ed
  elimina libri, persone, editori, donatori e locazioni;
  aggiunge tag),
  **amministratore** (uno solo: gestisce i contributori; rinomina, sposta ed
  elimina i tag; non gestisce i libri).
- Funzioni: aggiunta e modifica dei libri, ordinamento, esportazione in Excel e PDF.
- Controlli: niente numeri negativi, niente anni futuri o troppo vecchi,
  niente libri duplicati.

## Dove si trovano le cose
- `documentazione/Input/Requisiti/requisiti.md` — i requisiti (il riferimento principale); nella stessa cartella il PDF
- `documentazione/Input/ClassDiagram/class-diagram-concettuale.md` (immagine `.png` e vincoli; codice Mermaid in `.mmd`; PDF in `.pdf`) — i concetti del dominio e i loro legami (class diagram UML)
- `documentazione/Input/mockup/screenshot/` — i mockup delle schermate (immagini PNG): servono soprattutto per i colori e lo stile; dove sono diversi dai requisiti, dal class diagram o da questo file, valgono questi ultimi
- `documentazione/Input/mockup/LEGGIMI.md` — per ogni schermata le immagini PNG, cosa mostrano e i requisiti che coprono
- `documentazione/archivio/` — materiale archiviato (per esempio il vecchio codice HTML dei mockup): non usarlo e non modificarlo
- `.claude/registratore/registratore.py` — il registratore dei prompt, sospeso: non modificarlo se non te lo chiedo
- `codice/` — il codice dell'applicazione

## Interfaccia (regole accettate dopo le prove)
Valgono anche dove i mockup mostrano altro.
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
- Autori, curatori e traduttori si scelgono dall'elenco «Persone»; il
  riquadro che li raggruppa, nei moduli e nella ricerca, si chiama
  «Persone».
- I dati nuovi aggiunti dal modulo del libro (persone, editore, donatore,
  locazione, tag) si aggiungono tutti allo stesso modo: bottone «+ Nuovo …»
  che apre una finestra senza testi di spiegazione, il dato nuovo nel modulo
  scritto «… · nuovo» e nelle richieste «(… nuovo/a)». Sono controllati di
  nuovo quando l'amministratore approva.
- I moduli lunghi (modulo del libro, ricerca per condizioni) hanno poche
  sezioni, senza riquadri intorno, separate da una riga sottile; i bottoni
  restano sempre visibili in fondo alla finestra; le caselle compaiono solo
  quando servono (per esempio il secondo valore solo con «compreso tra»).
- Quando l'amministratore approva l'inserimento o la modifica di un libro che
  è un possibile duplicato, prima della conferma compare l'avviso in una
  finestra in primo piano, con «Annulla» e «Prosegui», come nel modulo del
  libro.

## Regole per lo sviluppo
Nello sviluppo l'utente si comporta come una persona senza conoscenze
informatiche: non guarda il codice e non sa correggerlo. Tutta la
responsabilità tecnica è di Claude.

Regole:
1. Fonti: requisiti.md, il class diagram e le immagini PNG dei mockup in
   documentazione/Input/ descrivono l'applicazione e non si modificano.
   documentazione/archivio/ non va usata. 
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
12. Scelte confermate: le scelte elencate in documentazione/stato-sviluppo.md
    (per esempio: i contributori hanno username ed email separati e accedono
    con lo username) restano così; si cambiano solo se lo chiede l'utente.
13. Documenti modificati dall'utente: se l'utente ha modificato un documento
    (per esempio test-accettazione.md), Claude conserva le sue modifiche
    quando lo aggiorna.
14. Requisiti cambiati: quando l'utente dice di aver modificato i requisiti,
    Claude rilegge requisiti.md per intero e lo confronta con la versione
    precedente (git), insieme al class diagram, per trovare anche i requisiti
    tolti o rinumerati. Sviluppa solo ciò che è cambiato, aggiorna i test di
    accettazione e toglie dal codice le funzioni che i requisiti non chiedono
    più. Se un vincolo è nei requisiti ma non nel class diagram (o il
    contrario), lo segnala senza modificare i documenti di Input. Non sono
    differenze da segnalare la descrizione dei dati, che sta solo nel class
    diagram, e le regole di inserimento e la password, che stanno solo nei
    requisiti. Quando un dato cambia solo nome (per esempio da «targa» a
    «codice»), Claude lo cambia in tutto: pagine, messaggi, Excel, PDF,
    import, file di esempio, test, e anche i nomi nel codice e nel database.
    Se il nome nuovo ha un genere diverso (per esempio da «professionista» a
    «persona»), Claude adatta anche articoli e concordanze in tutte le frasi
    («la persona «Rossi, Mario» sarà inserita», «(persona nuova)»), anche
    quando la frase è spezzata su più righe del codice.
    Il database già in uso si aggiorna da solo, anche nelle richieste in
    attesa, senza cambiare i valori. Un test automatico controlla che il nome
    vecchio non compaia più. I documenti storici (diario, registro dei prompt)
    restano come sono. Allo stesso modo, quando l'utente cambia il modo di
    scrivere un valore fisso dell'applicazione (per esempio la locazione
    speciale «Non presente al momento»), Claude lo cambia ovunque, anche nel
    database in uso, con un test che controlla che la scritta vecchia non
    compaia più.
15. Modifiche chieste dopo le prove: quando l'utente o la professoressa
    chiedono di cambiare l'interfaccia, Claude applica la modifica anche se è
    diversa dai mockup, senza modificare i mockup; la scrive come test UI-n in
    test-accettazione.md, indicando chi l'ha chiesta, e annota in
    stato-sviluppo.md le differenze dai mockup.
16. Coerenza: quando l'utente chiede di cambiare un testo o un comportamento
    in un punto, Claude cerca tutti i punti simili, li cambia allo stesso modo
    e li elenca nel riepilogo. Una funzione nuova simile a una già presente
    (per esempio «+ Nuovo editore» come «+ Nuovo autore») si realizza allo
    stesso modo, con lo stesso aspetto, gli stessi messaggi e gli stessi
    controlli.
17. Dati nuovi e dati esistenti: un dato nuovo del libro va portato in tutte
    le funzioni (modulo, controlli anche quando l'amministratore approva,
    dettaglio, richieste, Excel, PDF, import, dati di esempio, finestra
    «Informazioni»). Ogni modifica
    al database o alle regole dei dati funziona anche sul database già in uso,
    compreso quello del sito pubblicato, che si aggiorna da solo all'avvio
    senza perdere dati, con un test automatico. I dati già salvati non vengono
    cambiati senza dirlo all'utente. Se il dato nuovo è obbligatorio, i dati
    già salvati lo ricevono da soli all'aggiornamento, con una regola semplice
    (per esempio in ordine di inserimento), e Claude dice all'utente quale
    regola ha usato. Quando dati che avevano solo un nome diventano dati con
    più parti (per esempio cognome e nome), Claude li converte con una regola
    semplice, la scrive in stato-sviluppo.md, la dice all'utente con i casi da
    correggere a mano, e prova l'aggiornamento con un database della versione
    precedente che contenga anche richieste in attesa.
18. Browser: i test che provano le pagine nel browser girano in Edge, Chrome
    e Firefox; una modifica è finita solo se passano in tutti e tre.
19. Controllo visivo: per le modifiche che si vedono (schermate, PDF, Excel),
    oltre ai test automatici Claude guarda il risultato (immagini delle
    pagine, anteprima del PDF) prima di dire che il lavoro è finito. Guarda
    anche che nessun titolo, riquadro o dato compaia due volte nella stessa
    schermata, in tutti i casi possibili (per esempio dopo ogni tipo di
    ricerca).
20. Comandi e sito pubblicato: alla fine di ogni richiesta Claude ricorda i
    comandi, sempre gli stessi, dalla cartella codice (python start.py,
    python initialize.py, python -m pytest), e ricorda che il sito su
    PythonAnywhere non si aggiorna da solo, con i passi per caricare la nuova
    versione.
21. Valori proposti dall'applicazione: quando l'applicazione propone un valore
    che deve essere unico (per esempio il codice del libro), tiene conto anche delle
    richieste in attesa, così due richieste non ricevono lo stesso valore.
22. I test non toccano il database vero: i test automatici non aprono mai il
    database e i file della cartella codice/instance, ma lavorano sempre su
    copie temporanee. Prima di dire che il lavoro è finito, Claude controlla
    che dopo i test quel database non sia cambiato.
23. Riga in fondo alle pagine: ha il nome «Peri Andrea» e la versione
    dell'applicazione. Claude non cambia la versione da solo: la decide
    l'utente.
24. Dati che scadono: quando un requisito chiede di eliminare dati da soli
    dopo un certo tempo (per esempio le richieste concluse dopo un mese),
    Claude dice all'utente quali dati già salvati, anche sul sito pubblicato,
    verranno eliminati al primo avvio. Le date dei dati di esempio dipendono
    dal giorno in cui si caricano, così quei dati non vengono eliminati
    subito.
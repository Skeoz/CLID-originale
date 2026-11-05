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

## Il dominio (riassunto — i dettagli sono in `documentazione/Input/Requisiti/requisiti.md`)
- Un libro ha: titolo, autore/i, edizione, anno di pubblicazione, anno di
  scrittura (facoltativo), editore, tag (argomenti come programmazione, basi di dati…, e tipi di istruzione, cioè in
  che scuola si può usare), locazione (dove si trova), traduzione di (un altro
  libro), anni accademici di utilizzo, donatore (chi lo ha donato alla biblioteca).
- Il catalogo si consulta **senza login**: il **visitatore** (non ha un account)
  consulta, cerca, filtra, ordina, esporta e vede il dettaglio dei libri.
- Ruoli degli utenti (servono il login): **contributore** (inserisce, modifica ed
  elimina libri, autori, editori, donatori e locazioni; aggiunge tag),
  **amministratore** (uno solo: gestisce i contributori; rinomina, sposta ed
  elimina i tag; non gestisce i libri).
- Funzioni: aggiunta e modifica dei libri, ordinamento, esportazione in Excel e PDF.
- Controlli: niente numeri negativi, niente anni futuri o troppo vecchi,
  niente libri duplicati.

## Dove si trovano le cose
- `documentazione/Input/Requisiti/requisiti.md` — i requisiti (il riferimento principale); nella stessa cartella il PDF
- `documentazione/Input/ClassDiagram/class-diagram-concettuale.md` (immagine `.png` e vincoli; codice Mermaid in `.mmd`; PDF in `.pdf`) — i concetti del dominio e i loro legami (class diagram UML)
- `documentazione/Input/mockup/screenshot/` — i mockup delle schermate (immagini PNG): le schermate vanno realizzate seguendo questi
- `documentazione/Input/mockup/LEGGIMI.md` — per ogni schermata le immagini PNG, cosa mostrano e i requisiti che coprono
- `documentazione/archivio/` — materiale archiviato (per esempio il vecchio codice HTML dei mockup): non usarlo e non modificarlo
- `.claude/registratore/registratore.py` — il registratore dei prompt, sospeso: non modificarlo se non te lo chiedo
- `codice/` — il codice dell'applicazione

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
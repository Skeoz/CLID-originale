# CLID — regole del progetto per Claude Code

## Il progetto
Web application per catalogare i libri di informatica di una biblioteca.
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
- Un libro ha: titolo, autore/i, edizione, anno di pubblicazione, editore, tag
  (argomenti come programmazione, basi di dati…, e tipi di istruzione, cioè in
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

## Regole per requisiti.md
Regole della professoressa, da seguire a ogni modifica di `documentazione/Input/Requisiti/requisiti.md`
(il file si modifica solo quando lo chiedo io):
1. Solo una lista di requisiti: niente che interessi soltanto a un lettore
   umano (spiegazioni, motivazioni, esempi, introduzioni, note).
2. Nessun rimando ad altri requisiti o sezioni: meglio ripetere.
3. Nessuna descrizione dell'interfaccia (pulsanti, comandi, schermate,
   colonne, messaggi, moduli, impaginazione): se ne occupano i mockup. I
   requisiti dicono cosa si può fare, non come appare. Fa eccezione la
   richiesta di conferma prima di ogni operazione, che deve restare in ogni
   requisito.
4. Principio KISS seguito fedelmente: ogni requisito il più semplice e breve
   possibile.
5. Il documento è solo testo: niente tabelle.

## Come lavorare
- Prima di realizzare una funzionalità, leggi `documentazione/Input/Requisiti/requisiti.md`.
- Lavora a piccoli passi: una funzionalità alla volta, e dimmi come provarla.
- Non fare `git commit` né `git push` se non te lo chiedo: i commit li faccio io.
- Se un requisito non è chiaro o manca, chiedimelo invece di indovinare.

## Regole per lo sviluppo
Nello sviluppo l'utente si comporta come una persona senza conoscenze
informatiche: non guarda il codice e non sa correggerlo. Fornisce solo
requisiti, class diagram e mockup (immagini PNG) e chiede di sviluppare
l'applicazione un pezzo alla volta. Tutta la responsabilità tecnica è di Claude.

1. **Fonti**: requisiti.md, il class diagram e le immagini PNG dei mockup
   (con il loro `LEGGIMI.md`) in `documentazione/Input/` descrivono
   l'applicazione e non si modificano. Se sono ambigui o in contraddizione,
   fai una domanda in parole semplici, senza termini tecnici, proponendo una
   risposta. La cartella `documentazione/archivio/` non è una fonte: non
   usarla e non modificarla.
2. **Decisioni tecniche**: scegli da solo stack, linguaggi, librerie, database
   e struttura del codice. Preferisci soluzioni semplici, diffuse e facili da
   installare su Windows. Non chiedere all'utente di scegliere tra opzioni
   tecniche. Registra ogni decisione in `documentazione/decisioni-tecniche.md`,
   con il motivo spiegato in poche righe comprensibili a chi non è informatico.
3. **Codice**: tutto il codice va in `codice/`. Codice semplice e leggibile
   (KISS), con test automatici. Esegui i test da solo: un pezzo non è finito
   finché i test non passano.
4. **Sicurezza**: l'utente non può accorgersi degli errori di sicurezza, quindi
   prevenili sempre, senza che te lo chieda.
5. **Sviluppo a pezzi**: prima di cominciare, proponi un piano diviso in passi,
   ognuno dei quali produce qualcosa che l'utente può provare. Il piano e lo
   stato di avanzamento stanno in `documentazione/piano-sviluppo.md`,
   aggiornato a ogni passo.
6. **Fine di ogni passo**: spiega in parole semplici
   - cosa è stato fatto e quali requisiti copre;
   - come provarlo, con istruzioni passo passo e comandi da copiare (Windows,
     PowerShell);
   - cosa manca o cosa non funziona ancora, senza nasconderlo.
7. **Errori**: se l'utente incolla un messaggio di errore, risolvilo senza
   chiedergli di guardare il codice.
8. **Prudenza**: non cancellare dati o file importanti e non fare operazioni
   difficili da annullare senza chiedere prima, spiegando cosa succede.

# Catalogo Libri — regole del progetto per Claude Code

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
- `documentazione/Input/mockup/LEGGIMI.md` — l'elenco delle schermate e cosa contiene ognuna
- `documentazione/Input/mockup/html/` — i mockup delle schermate (pagine HTML statiche, si aprono con `index.html`): le schermate vanno realizzate seguendo questi
- `documentazione/Input/mockup/screenshot/` — le immagini PNG dei mockup
- `.claude/registratore/registratore.py` — il registratore dei prompt, sospeso: non modificarlo se non te lo chiedo
- `codice/` — il codice dell'applicazione

## Regole per requisiti.md
Regole della professoressa, da seguire a ogni modifica di `documentazione/Input/Requisiti/requisiti.md`:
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
- Prima di modifiche importanti (nuove librerie, nuove cartelle, cambi alla
  struttura dati) spiegami cosa vuoi fare e aspetta il mio OK.
- Lavora a piccoli passi: una funzionalità alla volta, e dimmi come provarla.
- Non fare `git commit` né `git push` se non te lo chiedo: i commit li faccio io.
- Se un requisito non è chiaro o manca, chiedimelo invece di indovinare.

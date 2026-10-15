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

## Il dominio (riassunto — i dettagli sono in `documentazione/requisiti.md`)
- Un libro ha: titolo, autore/i, editore, anno di pubblicazione, categoria
  informatica (programmazione, database…), livello di istruzione (in che scuola
  si può usare), donatore (chi lo ha donato alla biblioteca).
- Il catalogo si consulta **senza login**: il **visitatore** (non ha un account)
  consulta, cerca, filtra, ordina, esporta e vede il dettaglio dei libri.
- Ruoli degli utenti (servono il login): **modificatore** (aggiunge, modifica ed
  elimina libri, crea tag), **amministratore** (tutto, compresi utenti e tag).
- Funzioni: aggiunta e modifica dei libri, ordinamento, esportazione in Excel e PDF.
- Controlli: niente numeri negativi, niente anni futuri o troppo vecchi,
  niente libri duplicati.

## Dove si trovano le cose
- `documentazione/requisiti.md` — i requisiti (il riferimento principale)
- `documentazione/decisioni.md` — il registro delle decisioni, in ordine di data
- `documentazione/class-diagram-concettuale.md` — i concetti del dominio e i loro legami (class diagram UML)
- `documentazione/archivio/` — documenti non più di riferimento (tra cui il
  vecchio modello tecnico dei dati `modello-dati.md`): non usarli come base per
  il lavoro
- `documentazione/mockup/LEGGIMI.md` — l'elenco delle schermate e cosa contiene ognuna
- `documentazione/mockup/html/` — i mockup delle schermate (pagine HTML statiche, si aprono con `index.html`): le schermate vanno realizzate seguendo questi
- `documentazione/mockup/screenshot/` — le immagini PNG dei mockup
- `documentazione/diario.md` — il mio diario delle sessioni (non modificarlo se non te lo chiedo)
- `documentazione/registro-prompt/` — generato in automatico: **non modificarlo e non cancellarlo mai**
- `.claude/hooks/registratore.py` — il registratore dei prompt: non modificarlo se non te lo chiedo
- `src/` — il codice dell'applicazione

## Come lavorare
- Prima di realizzare una funzionalità, leggi `documentazione/requisiti.md`.
- Prima di modifiche importanti (nuove librerie, nuove cartelle, cambi alla
  struttura dati) spiegami cosa vuoi fare e aspetta il mio OK.
- Lavora a piccoli passi: una funzionalità alla volta, e dimmi come provarla.
- Non fare `git commit` né `git push` se non te lo chiedo: i commit li faccio io.
- Se un requisito non è chiaro o manca, chiedimelo invece di indovinare.
- Ogni nuova decisione va scritta in fondo a `documentazione/decisioni.md`
  (data, decisione, chi l'ha presa), non in `requisiti.md`.

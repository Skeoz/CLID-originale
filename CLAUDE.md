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
- - Ruoli: **visualizzatore** (consulta), **modificatore** (aggiunge, modifica ed
  elimina libri, crea tag), **amministratore** (tutto, compresi utenti e tag).
- Funzioni: aggiunta e modifica dei libri, ordinamento, esportazione in Excel e PDF.
- Controlli: niente numeri negativi, niente anni futuri o troppo vecchi,
  niente libri duplicati.

## Dove si trovano le cose
- `documentazione/requisiti.md` — i requisiti (il riferimento principale)
- `documentazione/modello-dati.md` — la struttura dati
- `documentazione/mockup/definitivi/` — i mockup delle schermate (PNG): le schermate vanno realizzate seguendo questi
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

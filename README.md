# Catalogo Libri

Web application per catalogare i libri di informatica di una biblioteca.
Progetto di tirocinio — Università di Genova — sviluppato con Claude Code.

## Struttura delle cartelle

```
CollezioneLibri-Tirocinio/
├── CLAUDE.md               regole che Claude Code legge a ogni sessione
├── README.md               questo file
├── .gitignore              file che git deve ignorare
├── .claude/                impostazioni di Claude Code + registratore dei prompt
├── documentazione/
│   ├── requisiti.md        requisiti
│   ├── decisioni.md        registro delle decisioni
│   ├── class-diagram-concettuale.md   concetti del dominio (class diagram UML)
│   ├── diario.md           diario delle sessioni
│   ├── archivio/           documenti non più di riferimento (modello dei dati…)
│   ├── mockup/             mockup dell'interfaccia
│   │   ├── LEGGIMI.md      elenco delle schermate e loro contenuto
│   │   ├── html/           mockup in HTML statico (aprire index.html)
│   │   └── screenshot/     immagini PNG dei mockup
│   └── registro-prompt/    registro automatico di ogni prompt (non modificare)
└── src/                    codice dell'applicazione
```
## Comandi utili

Da eseguire nel terminale di VS Code (menu **Terminale** → **Nuovo terminale**),
uno alla volta, premendo Invio dopo ciascuno.

### Salvare il lavoro con git (a fine sessione)

```powershell
git status
git add -A
git commit -m "Descrizione del lavoro - sessione AAAA-MM-GG_HHMM_xxxxxxxx"
git log --oneline
```

- `git status` — mostra i file modificati, nuovi e cancellati.
- `git add -A` — prepara tutte le modifiche, comprese le cancellazioni.
  Gli avvisi su `LF`/`CRLF` sono normali.
- `git commit -m "..."` — salva le modifiche. Nel messaggio scrivi cosa hai
  fatto e il nome del file della sessione (lo trovi in
  `documentazione/registro-prompt/sessioni/`).
- `git log --oneline` — controllo: il commit appena fatto compare in cima.
  Se il terminale resta fermo con `:` in basso, premi `q`.

### Aggiornare il registro dei prompt

Da usare solo dopo una modifica al registratore: rigenera i file di tutte le
sessioni già registrate.

```powershell
python .claude\hooks\registratore.py --ricostruisci
```
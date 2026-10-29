# CLID — Collezione Libri di Informatica per la Didattica

Web application per catalogare i libri di informatica della biblioteca universitaria.
Progetto di tirocinio — Università di Genova — sviluppato con Claude Code.

## Struttura delle cartelle

```
CollezioneLibri-Tirocinio/
├── CLAUDE.md               regole che Claude Code legge a ogni sessione
├── README.md               questo file
├── .gitignore              file che git deve ignorare
├── .claude/                impostazioni di Claude Code
│   └── registratore/
│       └── registratore.py registratore dei prompt (sospeso)
├── documentazione/
│   ├── archivio/
│   │   └── mockup-html/    vecchio codice HTML dei mockup e immagine del suo indice (archiviati, non usati)
│   └── Input/
│       ├── Requisiti/
│       │   ├── requisiti.md    requisiti
│       │   └── requisiti.pdf   requisiti in PDF (A4 verticale)
│       ├── ClassDiagram/
│       │   ├── class-diagram-concettuale.md   concetti del dominio (class diagram UML) e vincoli
│       │   ├── class-diagram-concettuale.mmd  codice Mermaid del class diagram
│       │   ├── class-diagram-concettuale.png  immagine del class diagram
│       │   └── class-diagram-concettuale.pdf  class diagram in PDF (A4 orizzontale)
│       └── mockup/         mockup dell'interfaccia
│           ├── LEGGIMI.md  elenco delle schermate, delle immagini e dei requisiti coperti
│           └── screenshot/ i mockup: immagini PNG delle schermate
└── codice/                 codice dell'applicazione
```
## Comandi utili

Da eseguire nel terminale di VS Code (menu **Terminale** → **Nuovo terminale**),
uno alla volta, premendo Invio dopo ciascuno.

### Salvare il lavoro con git (a fine sessione)

```powershell
git status
git add -A
git commit -m "Descrizione del lavoro"
git log --oneline
```

- `git status` — mostra i file modificati, nuovi e cancellati.
- `git add -A` — prepara tutte le modifiche, comprese le cancellazioni.
  Gli avvisi su `LF`/`CRLF` sono normali.
- `git commit -m "..."` — salva le modifiche. Nel messaggio scrivi cosa hai
  fatto.
- `git log --oneline` — controllo: il commit appena fatto compare in cima.
  Se il terminale resta fermo con `:` in basso, premi `q`.

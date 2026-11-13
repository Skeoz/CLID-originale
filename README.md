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
│   ├── Input/
│   │   ├── Requisiti/
│   │   │   ├── requisiti.md    requisiti
│   │   │   └── requisiti.pdf   requisiti in PDF (A4 verticale)
│   │   ├── ClassDiagram/
│   │   │   ├── class-diagram-concettuale.md   concetti del dominio (class diagram UML) e vincoli
│   │   │   ├── class-diagram-concettuale.mmd  codice Mermaid del class diagram
│   │   │   ├── class-diagram-concettuale.png  immagine del class diagram
│   │   │   └── class-diagram-concettuale.pdf  class diagram in PDF (A4 orizzontale)
│   │   └── mockup/         mockup dell'interfaccia
│   │       ├── LEGGIMI.md  elenco delle schermate, delle immagini e dei requisiti coperti
│   │       └── screenshot/ i mockup: immagini PNG delle schermate
│   └── test-accettazione.md  test di accettazione: azioni, risultati attesi, esiti
└── codice/                 codice dell'applicazione
    ├── requirements.txt    librerie Python da installare
    ├── initialize.py       crea il database (una volta, all'installazione)
    ├── start.py            avvia l'applicazione
    ├── clid/               l'applicazione (Python, Flask, SQLite)
    ├── tests/              test automatici
    ├── esempi/             file Excel di esempio per l'importazione
    └── instance/           database e chiave segreta (creati da initialize.py, non vanno in git)
```
## Comandi utili

### Installare l'applicazione (una volta)

Serve Python (già installato). Nel terminale di VS Code:

```powershell
cd codice
python -m pip install --user -r requirements.txt
python initialize.py
```

`initialize.py` chiede la password dell'amministratore (username `admin`) e se
caricare i dati di esempio. Se il database esiste già, prima di crearne uno
nuovo ne salva una copia.

### Avviare l'applicazione

```powershell
cd codice
python start.py
```

Si apre il browser all'indirizzo http://127.0.0.1:5000. Per fermare
l'applicazione: Ctrl+C nel terminale.

### Eseguire i test automatici

La prima volta vanno installate le librerie dei test e preparato Firefox
(Edge e Chrome si usano già installati):

```powershell
cd codice
python -m pip install --user -r requirements-test.txt
python -m playwright install firefox
```

Poi, ogni volta:

```powershell
cd codice
python -m pytest
```

Alla fine deve comparire «passed» e nessun «failed». I test che provano le
pagine nel browser girano in Edge, Chrome e Firefox, senza aprire finestre.
I test di accettazione, con le azioni da fare a mano, sono in
`documentazione/test-accettazione.md`.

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

### Pubblicare il sito su PythonAnywhere

Serve un account gratuito su https://www.pythonanywhere.com (piano
«Beginner»). Il sito sarà all'indirizzo `https://USERNAME.pythonanywhere.com`.

1. Sul computer, dopo il commit, crea lo zip con solo il codice (il comando
   funziona da qualunque cartella del progetto, anche da `codice`):
   ```powershell
   git -C (git rev-parse --show-toplevel) archive --format=zip -o "$([Environment]::GetFolderPath('Desktop'))\CLID-codice.zip" HEAD codice
   ```
   Controllo: sul Desktop `CLID-codice.zip` deve pesare circa 150 KB. Se pesa
   0 KB lo zip è vuoto: non caricarlo e rifai il comando.
2. **Files**: carica `CLID-codice.zip` nella cartella principale.
3. **Consoles → Bash**, uno alla volta:
   ```bash
   unzip CLID-codice.zip
   cd codice
   python3.13 -m pip install --user -r requirements.txt
   python3.13 initialize.py
   ```
   (`initialize.py` chiede la password dell'amministratore del sito e se
   caricare i dati di esempio.)
4. **Web → Add a new web app** → **Manual configuration** → **Python 3.13**.
5. Nella pagina **Web**, apri il file indicato in **WSGI configuration file**,
   cancella tutto il contenuto e scrivi (con il tuo username):
   ```python
   import sys
   sys.path.insert(0, "/home/USERNAME/codice")
   from wsgi import application
   ```
   Salva.
6. Sempre in **Web**: attiva **Force HTTPS**, poi premi **Reload**.

Il piano gratuito spegne il sito se non viene rinnovato: almeno una volta al
mese, in **Web**, premi il pulsante per prolungarlo («Run until 1 month from
today»). Per pubblicare una nuova versione del codice: rifai lo zip, caricalo,
nella console `unzip -o CLID-codice.zip` e poi **Reload** (il database in
`codice/instance` resta; se la nuova versione ha dati nuovi, per esempio
l'anno di scrittura o il codice dei libri, il database si aggiorna da solo
all'avvio).

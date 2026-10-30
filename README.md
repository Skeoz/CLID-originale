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

### Pubblicare il sito su Railway

Serve un account su https://railway.com e, una volta sola, lo strumento di
Railway (Node.js è già installato):

```powershell
npm install -g @railway/cli
```

Poi, dalla cartella `codice` (viene caricato solo il codice dell'applicazione,
non il database del computer né i test):

```powershell
cd codice
railway login
railway init
railway up
```

Nel sito di Railway, nel servizio creato:

1. **Variables**: `CLID_ADMIN_PASSWORD` = la password dell'amministratore del
   sito pubblicato; `CLID_DATI_ESEMPIO` = `si` per caricare i dati di esempio.
2. **Volume**: aggiungere un volume collegato al servizio, con percorso
   (mount path) `/data`: lì restano i dati anche dopo i riavvii.
3. **Settings → Networking → Generate Domain**: crea l'indirizzo pubblico.
4. Fare di nuovo il deploy (pulsante «Deploy»), poi aprire l'indirizzo.

La password e i dati di esempio si usano solo al primo avvio: dopo, cambiare
le variabili non cambia i dati. Per pubblicare una nuova versione del codice:
`railway up` dalla cartella `codice`.

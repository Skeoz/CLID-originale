# CLID — Collezione Libri di Informatica per la Didattica

Web application per catalogare i libri di informatica della biblioteca universitaria.
Progetto di tirocinio — Università di Genova — sviluppato con Claude Code.

Questa è la versione originale, sviluppata durante il tirocinio. Per la relazione l'applicazione è stata poi rigenerata da zero con input diversi:

- [CLID-prova1-requisiti-corretti](https://github.com/Skeoz/CLID-prova1-requisiti-corretti): requisiti e class diagram corretti e completi
- [CLID-prova1bis-requisiti-corretti](https://github.com/Skeoz/CLID-prova1bis-requisiti-corretti): stessi input della prova 1, generazione ripetuta
- [CLID-prova2-descrizione](https://github.com/Skeoz/CLID-prova2-descrizione): requisiti e descrizione dei dati in linguaggio naturale al posto del class diagram
- [CLID-prova3-user-story](https://github.com/Skeoz/CLID-prova3-user-story): user stories al posto dei requisiti, con il class diagram

## Struttura delle cartelle

```
ProgettoTesi-CollezioneLibri/
├── CLAUDE.md               regole che Claude Code legge a ogni sessione
├── README.md               questo file
├── .gitignore              file che git deve ignorare
├── CLID-codice.zip         zip del codice per PythonAnywhere (creato da make_zip.py, non va in git)
├── .claude/                impostazioni di Claude Code
│   ├── settings.sospeso.json  impostazioni del registratore: rinominato in settings.json lo attiva
│   └── registratore/
│       └── registratore.py registratore dei prompt (sospeso)
├── documentazione/
│   ├── archivio/           materiale archiviato, non usato
│   │   ├── index.png       immagine dell'indice dei vecchi mockup HTML
│   │   ├── requisiti-vecchio.pdf  versione precedente dei requisiti
│   │   └── mockup-html/    vecchio codice HTML dei mockup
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
│   │       ├── LEGGIMI.md  schermate, immagini, requisiti coperti e dove l'applicazione è diversa dalle immagini
│   │       └── screenshot/ i mockup: immagini PNG delle schermate
│   ├── registro-prompt/    prompt delle sessioni registrate dal registratore
│   │   ├── prompt.csv      un prompt per riga, con durata e token
│   │   ├── sessioni.csv    una sessione per riga
│   │   └── sessioni/       ogni sessione: prompt, file modificati e risposte di Claude
│   ├── diario.md           diario dello sviluppo, giorno per giorno
│   ├── stato-sviluppo.md   requisiti sviluppati, in corso e da sviluppare; scelte confermate
│   └── test-accettazione.md  test di accettazione: azioni, risultati attesi, esiti
└── codice/                 codice dell'applicazione
    ├── requirements.txt    librerie Python da installare
    ├── requirements-test.txt  librerie in più per i test automatici
    ├── initialize.py       crea il database (una volta, all'installazione)
    ├── start.py            avvia l'applicazione sul computer
    ├── wsgi.py             punto di avvio usato da PythonAnywhere
    ├── server.py           avvio su un server senza domande (non usato da PythonAnywhere)
    ├── make_zip.py         crea CLID-codice.zip, accanto alla cartella codice, da caricare su PythonAnywhere
    ├── pytest.ini          impostazioni dei test automatici
    ├── .python-version     versione di Python per il server
    ├── clid/               l'applicazione (Python, Flask, SQLite)
    ├── tests/              test automatici
    ├── esempi/             file Excel di esempio per l'importazione
    └── instance/           database e chiave segreta (creati da initialize.py, non vanno in git)
```

## Comandi utili

I comandi vanno scritti nel terminale di VS Code (menu **Terminale** →
**Nuovo terminale**), uno alla volta, premendo Invio dopo ciascuno.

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

### Creare lo zip per PythonAnywhere

```powershell
cd codice
python make_zip.py
```

Crea `CLID-codice.zip` nella cartella principale del progetto, accanto a
`codice`. Lo zip non contiene il database e la chiave segreta.



# Diario delle sessioni

Due minuti alla fine di ogni sessione. I numeri (token, tempi, prompt) li
registra da solo il registratore in `registro-prompt/`: qui scrivi solo quello
che la macchina non può sapere.

Per ogni nuova sessione copia il modello qui sotto e incollalo **in cima**
all'elenco.

<!--
## AAAA-MM-GG — Titolo della sessione
- **File del registro:** registro-prompt/sessioni/AAAA-MM-GG_HHMM_xxxxxxxx.md
- **Obiettivo:**
- **Com'è andata:** ✅ funziona / ⚠️ ho corretto io / ❌ da rifare
- **Cosa ho dovuto sistemare io:**
- **Note per la tesi:**
-->

---

## 2026-10-08 — Impostazione del progetto
- **File del registro:** (pianificazione fatta nell'app Claude, non in VS Code)
- **Obiettivo:** decidere come organizzare il progetto e come tenere traccia di prompt e token.
- **Com'è andata:** ✅ registratore installato e provato; struttura delle cartelle creata.
- **Cosa ho dovuto sistemare io:** ho installato Python.
- **Note per la tesi:** il registratore raccoglie in automatico token e tempi, quindi a mano scrivo solo le osservazioni qualitative.

## 2026-10-09 — Requisiti versione 2 e modello logico dei dati
- **File del registro:** registro-prompt/sessioni/2026-10-09_HHMM_xxxxxxxx.md
  (l'aggiornamento dei requisiti è stato fatto nell'app Claude, non in VS Code)
- **Obiettivo:** aggiornare i requisiti con le risposte della professoressa e
  progettare il modello logico dei dati.
- **Com'è andata:** ✅ requisiti alla versione 2 con registro delle decisioni;
  modello logico completo di 8 entità, vincoli e diagramma ER.
- **Cosa ho dovuto sistemare io:**
  - prese le decisioni sui 18 punti che Claude Code ha segnalato come scelte non
    coperte dai requisiti (duplicati, ISBN, tag, utenti, date di modifica…);
  - risolta una contraddizione sull'eliminazione degli utenti (prima si potevano
    solo disattivare, poi si è aggiunta l'eliminazione per chi non ha mai
    inserito o modificato libri);
  - il diagramma ER non compariva nell'anteprima di VS Code: risolto;
  - nella revisione del diagramma ho trovato 4 vincoli mancanti (nomi dei tag,
    autori omonimi, posizione degli autori, lingua facoltativa) e li ho fatti aggiungere.
- **Note per la tesi:**
  - Claude Code, invece di decidere da solo, ha elencato le scelte non previste
    dai requisiti: il prompt chiedeva esplicitamente di farlo, e ha funzionato bene.
  - Le decisioni sono state prese in più passaggi (domanda → risposta → nuovo dubbio):
    la revisione umana resta indispensabile anche su un documento di progettazione.
  - Il controllo dei duplicati senza ISBN è diventato un avviso invece di un blocco,
    perché il confronto automatico tra titoli non può essere perfetto.

## 2026-10-12 — Catalogo pubblico senza login
- **File del registro:** registro-prompt/sessioni/2026-10-12_HHMM_xxxxxxxx.md
- **Obiettivo:** rendere il catalogo consultabile senza login.
- **Com'è andata:** ✅ aggiornati requisiti, modello dei dati (ruoli: solo
  modificatore e amministratore), tabella dei ruoli dei mockup e CLAUDE.md.
- **Cosa ho dovuto sistemare io:**
  - deciso di eliminare il ruolo "visualizzatore": chi consulta non ha bisogno
    di un account;
  - deciso di lasciare per ora visibili a tutti donatori, note e autori delle
    modifiche (scelta provvisoria, registrata come tale);
  - confermato il cognome come campo obbligatorio degli autori (come nei
    cataloghi delle biblioteche; enti e nomi singoli nel campo cognome).
- **Note per la tesi:**
  - Claude Code ha segnalato da solo un requisito di sicurezza mancante (RNF):
    con parti pubbliche e riservate, i permessi vanno controllati dal server,
    non basta nascondere i pulsanti.
  - Fuori da Claude Code: il registratore ora annota anche il modello usato
    per ogni prompt; le sessioni già registrate sono state aggiornate con il
    comando --ricostruisci.

## 2026-10-12 — Mockup dell'interfaccia (parte 1)
- **File del registro:** registro-prompt/sessioni/2026-10-12_HHMM_xxxxxxxx.md
- **Obiettivo:** definire l'elenco delle schermate e iniziare i mockup.
- **Com'è andata:** ⚠️ in corso. Fatti: riorganizzazione della cartella mockup
  (html/ e screenshot/ al posto di bozze/ e definitivi/), elenco completo delle
  schermate in LEGGIMI.md, mockup delle schermate 01 e 02. Le altre domani.
- **Cosa ho dovuto sistemare io:**
  - decise le 8 scelte di interfaccia non coperte dai requisiti (D-01…D-08:
    colonne del catalogo, paginazione, conferme…);
  - corretta la proposta sull'esportazione: comprende tutti i campi e tutti i
    libri trovati, non solo la pagina visibile.
- **Note per la tesi:**
  - Non sapendo disegnare, ho scelto di far creare i mockup all'IA come pagine
    HTML statiche: si correggono a parole e sono registrati come il resto.
  - Stile volutamente in bianco e nero (wireframe): prima si valida la struttura,
    i colori dopo, per non distrarre la revisione.
  - Lavoro a tappe dentro la stessa sessione (elenco → 2 schermate → resto),
    per correggere presto ed evitare di rifare molte pagine.

## 2026-10-13 — Mockup dell'interfaccia (parte 2, completamento)
- **File del registro:** registro-prompt/sessioni/2026-10-13_HHMM_xxxxxxxx.md
- **Obiettivo:** completare i mockup di tutte le schermate.
- **Com'è andata:** ✅ completate le schermate 03–11 (dettaglio libro, modulo
  libro, account, tag, utenti, nuovo utente, reimposta password, elenchi,
  pagine di errore), più il mockup del PDF esportato: 49 pagine HTML con
  indice e screenshot. Controllo finale di coerenza su link, dati di esempio
  e copertura dei requisiti.
- **Cosa ho dovuto sistemare io:**
  - risposto ai dubbi di Claude Code su ogni coppia di schermate (circa 40
    punti tra scelte confermate e corrette);
  - nuove regole emerse dai mockup: nuova password diversa dall'attuale,
    regole dello username (3–50 caratteri, niente spazi e accenti, salvato in
    minuscolo), ritorno alla pagina richiesta dopo il login, pagina "non trovata";
  - aggiunto il pulsante "Annulla" accanto a "Disattiva" nel messaggio di errore
    sull'eliminazione degli utenti;
  - richiesto che ogni operazione riuscita mostri un messaggio di conferma
    (prima alcuni messaggi erano solo nelle note).
  - risolta una contraddizione tra RF-09 e il registro delle decisioni sui dati di inserimento e modifica nelle esportazioni”.
  - testi dell’interfaccia resi neutri rispetto al genere e messaggi sugli utenti con il nome dell’utente
- **Note per la tesi:**
  - Lavorare due schermate alla volta, con revisione dopo ogni coppia, ha
    permesso di correggere presto: le correzioni si sono ridotte man mano.
  - Realizzare i mockup ha fatto emergere requisiti mancanti (regole dello
    username, messaggi di conferma, comportamento dopo il login).
  - La regola "niente JavaScript" valeva solo per i mockup: è stato necessario
    precisarlo per evitare che i limiti dei mockup finissero nei requisiti.
  - Claude Code ha eseguito da solo il controllo finale di coerenza su 49 pagine.

## 2026-10-15 — Riordino documenti e class diagram concettuale
- **File del registro:** registro-prompt/sessioni/2026-10-15_HHMM_xxxxxxxx.md
- **Obiettivo:** applicare le indicazioni della professoressa: niente database
  né diagramma ER, sì a un class diagram concettuale; documenti in PDF.
- **Com'è andata:** ✅ requisiti.md riscritto in modo più chiaro e conciso,
  senza cambiarne il contenuto (verificato con la tabella di
  verifica-riordino.md); registro delle decisioni spostato in decisioni.md;
  modello dei dati tecnico e diagramma ER spostati in archivio/; creato il
  class diagram concettuale con la spiegazione di classi e associazioni.
- **Cosa ho dovuto sistemare io:**
  - imposto che il riordino non cambiasse il contenuto né i codici dei requisiti,
    chiedendo una tabella di verifica voce per voce;
  - controllato il class diagram (molteplicità e scelte di modellazione)
    prima di mandarlo alla professoressa.
- **Note per la tesi:**
  - Cambio di approccio richiesto dalla professoressa: chi usa l'IA deve
    comportarsi come un utente senza conoscenze informatiche. Descrive il
    dominio (class diagram concettuale), mentre le scelte tecniche (database,
    tabelle) spettano all'IA. Il modello tecnico è stato archiviato, non cancellato.
  - Claude Code ha fatto scelte di modellazione corrette e motivate (ruolo come
    attributo, gerarchia dei tag separata per categorie e livelli, esclusione di
    concetti che sono solo funzioni dell'applicazione).
  - I documenti vengono tenuti in Markdown nel progetto e convertiti in PDF
    per la docente.
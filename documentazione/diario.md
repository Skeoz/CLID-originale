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
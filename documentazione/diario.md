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
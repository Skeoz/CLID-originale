# Mockup

- `bozze/` — schizzi a bassa fedeltà (foto di disegni su carta o esportazioni da Excalidraw)
- `definitivi/` — mockup finali (esportati da Figma/Penpot), da dare a Claude Code

## Nomi dei file
`NN-nome-schermata.png`, per esempio `01-accesso.png`, `02-catalogo.png`.
Se una schermata cambia, tieni la vecchia e aggiungi la versione: `02-catalogo-v2.png`.

## Schermate da disegnare

| # | Schermata | Chi la vede | Note |
|---|-----------|-------------|------|
| 01 | Accesso (login) | tutti | |
| 02 | Catalogo (elenco libri) | tutti | tabella, ordinamento per colonna, pulsanti esporta Excel/PDF |
| 03 | Dettaglio libro | tutti | |
| 04 | Modulo aggiungi / modifica libro | modificatore, amministratore | disegna anche i messaggi di errore (CD-01…CD-05) |
| 05 | Gestione utenti | amministratore | creare utenti, assegnare ruoli |

## Ruoli × azioni

| Azione | Visualizzatore | Modificatore | Amministratore |
|--------|:--------------:|:------------:|:--------------:|
| Vedere / ordinare / esportare | ✅ | ✅ | ✅ |
| Aggiungere / modificare libri | | ✅ | ✅ |
| Gestire gli utenti | | | ✅ |

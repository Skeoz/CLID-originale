#!/usr/bin/env python3
"""
Registratore dei prompt per Claude Code (funziona nell'estensione di VS Code
e nel terminale).

Parte da solo alla fine di ogni risposta di Claude (hook "Stop") e quando una
sessione si chiude (hook "SessionEnd"). Legge la conversazione che Claude Code
salva già sul computer e scrive, dentro la cartella del progetto:

  documentazione/registro-prompt/sessioni/<data>_<ora>_<id>.md
        un file per sessione: ogni prompt, la risposta di Claude,
        i file modificati e i token usati
  documentazione/registro-prompt/prompt.csv     una riga per ogni prompt
  documentazione/registro-prompt/sessioni.csv   una riga per ogni sessione

A ogni esecuzione i file della sessione corrente vengono ricostruiti da zero
partendo dalla conversazione completa: niente va perso e niente viene contato
due volte. Per eliminare una sessione basta cancellare il suo file .md: le sue
righe nei .csv spariscono all'esecuzione successiva.

Per aggiornare i file delle sessioni già registrate (per esempio dopo una
modifica a questo script), dalla cartella del progetto:

  python .claude/registratore/registratore.py --ricostruisci

Rigenera solo le sessioni che hanno ancora il loro file .md, purché la
conversazione sia ancora salvata da Claude Code (di norma per 30 giorni).
"""
import csv
import glob
import json
import os
import re
import sys
from datetime import datetime

CARTELLA_REGISTRO = os.path.join("documentazione", "registro-prompt")
CARTELLA_SESSIONI = "sessioni"

CAMPI_PROMPT = ["file_sessione", "titolo_sessione", "n", "inizio", "fine",
                "durata_s", "modello", "input", "cache_write", "cache_read",
                "output", "totale", "righe_aggiunte", "righe_tolte",
                "file_modificati", "anteprima_prompt"]
CAMPI_SESSIONE = ["file_sessione", "titolo_sessione", "id_sessione", "inizio",
                  "fine", "durata_min", "prompt", "modelli", "input", "cache_write",
                  "cache_read", "output", "totale"]
TIPI_TOKEN = ["input", "cache_write", "cache_read", "output"]
STRUMENTI_MODIFICA = {"Write", "Edit", "MultiEdit", "NotebookEdit"}

# Blocchi aggiunti automaticamente al prompt (non scritti da te): vengono tolti
BLOCCHI_AUTOMATICI = re.compile(r"<(system-reminder|ide_[a-z_]+|local-command-[a-z]+|"
                                r"command-message|command-args)>.*?</\1>", re.S)


def leggi_orario(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone()


def testo_prompt(voce):
    """Restituisce il testo scritto da te, o None se la voce non è un tuo prompt."""
    if voce.get("type") != "user" or voce.get("isMeta") or voce.get("isSidechain"):
        return None
    if voce.get("isCompactSummary") or voce.get("toolUseResult") is not None:
        return None
    contenuto = voce.get("message", {}).get("content")
    blocchi = [{"type": "text", "text": contenuto}] if isinstance(contenuto, str) else contenuto
    if not isinstance(blocchi, list):
        return None
    parti = []
    for b in blocchi:
        if not isinstance(b, dict):
            continue
        if b.get("type") == "tool_result":
            return None
        if b.get("type") == "image":
            parti.append("[immagine allegata]")
        elif b.get("type") == "text":
            t = b.get("text", "")
            comando = re.search(r"<command-name>(.*?)</command-name>", t, re.S)
            if comando:   # comandi tipo /clear o /usage
                arg = re.search(r"<command-args>(.*?)</command-args>", t, re.S)
                t = comando.group(1).strip() + (" " + arg.group(1).strip() if arg and arg.group(1).strip() else "")
            t = BLOCCHI_AUTOMATICI.sub("", t).strip()
            if t and not t.startswith("[Request interrupted") and not t.startswith("Caveat:"):
                parti.append(t)
    testo = "\n".join(parti).strip()
    return testo or None


def conta_righe(testo):
    return len(testo.splitlines()) if testo else 0


def raccogli_risposta(turno, voce, progetto):
    """Salva il testo della risposta di Claude e i file che ha modificato."""
    for i, b in enumerate(voce.get("message", {}).get("content") or []):
        if not isinstance(b, dict):
            continue
        id_blocco = b.get("id") or f"{voce.get('uuid')}:{i}"
        if id_blocco in turno["blocchi_visti"]:
            continue
        turno["blocchi_visti"].add(id_blocco)
        if b.get("type") == "text" and b.get("text", "").strip():
            turno["risposte"].append(b["text"].strip())
        elif b.get("type") == "tool_use" and b.get("name") in STRUMENTI_MODIFICA:
            dati = b.get("input") or {}
            percorso = dati.get("file_path") or dati.get("notebook_path") or "?"
            try:
                if os.path.isabs(percorso):
                    relativo = os.path.relpath(percorso, progetto)
                    # i file fuori dal progetto restano con il percorso completo
                    percorso = percorso if relativo.startswith("..") else relativo
            except ValueError:
                pass
            if b["name"] == "Write":
                aggiunte, tolte = conta_righe(dati.get("content")), 0
            elif b["name"] == "MultiEdit":
                modifiche = dati.get("edits") or []
                aggiunte = sum(conta_righe(m.get("new_string")) for m in modifiche)
                tolte = sum(conta_righe(m.get("old_string")) for m in modifiche)
            elif b["name"] == "NotebookEdit":
                aggiunte, tolte = conta_righe(dati.get("new_source")), 0
            else:
                aggiunte, tolte = conta_righe(dati.get("new_string")), conta_righe(dati.get("old_string"))
            a, t = turno["file"].get(percorso, (0, 0))
            turno["file"][percorso] = (a + aggiunte, t + tolte)


def ricostruisci_turni(percorso_conversazione, progetto):
    turni, titolo, titolo_utente, risposte_contate = [], None, None, set()
    with open(percorso_conversazione, encoding="utf-8") as f:
        for riga in f:
            try:
                v = json.loads(riga)
            except json.JSONDecodeError:
                continue
            tipo = v.get("type")
            if tipo == "ai-title":
                titolo = v.get("aiTitle") or titolo
            elif tipo == "custom-title":
                titolo_utente = v.get("customTitle") or titolo_utente
            testo = testo_prompt(v)
            if testo is not None and v.get("timestamp"):
                turni.append({"prompt": testo, "inizio": leggi_orario(v["timestamp"]),
                              "fine": leggi_orario(v["timestamp"]), "modelli": set(),
                              "risposte": [], "file": {}, "blocchi_visti": set(),
                              **{k: 0 for k in TIPI_TOKEN}})
                continue
            if tipo == "assistant" and turni and not v.get("isSidechain"):
                msg = v.get("message", {})
                if v.get("timestamp"):
                    turni[-1]["fine"] = max(turni[-1]["fine"], leggi_orario(v["timestamp"]))
                raccogli_risposta(turni[-1], v, progetto)
                chiave = msg.get("id") or v.get("requestId") or v.get("uuid")
                uso = msg.get("usage")
                # una stessa risposta è divisa su più righe: i token si contano una volta sola
                if not uso or chiave in risposte_contate:
                    continue
                risposte_contate.add(chiave)
                t = turni[-1]
                t["input"] += uso.get("input_tokens", 0) or 0
                t["cache_write"] += uso.get("cache_creation_input_tokens", 0) or 0
                t["cache_read"] += uso.get("cache_read_input_tokens", 0) or 0
                t["output"] += uso.get("output_tokens", 0) or 0
                if msg.get("model") and not msg["model"].startswith("<"):
                    t["modelli"].add(msg["model"])
    return turni, titolo_utente or titolo or ""


def riscrivi_csv(percorso, campi, file_sessione, righe_nuove):
    righe = []
    if os.path.exists(percorso):
        with open(percorso, encoding="utf-8-sig", newline="") as f:
            righe = [r for r in csv.DictReader(f, delimiter=";")
                     if r.get("file_sessione") != file_sessione]
    # toglie le righe delle sessioni il cui file .md è stato cancellato a mano
    cartella = os.path.join(os.path.dirname(percorso), CARTELLA_SESSIONI)
    righe = [r for r in righe if os.path.exists(os.path.join(cartella, r.get("file_sessione", "")))]
    righe.extend(righe_nuove)
    righe.sort(key=lambda r: (r.get("inizio", ""), int(r.get("n", 0) or 0)))
    # utf-8-sig e il separatore ";" fanno aprire il file correttamente in Excel italiano
    with open(percorso, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campi, delimiter=";", restval="", extrasaction="ignore")
        w.writeheader()
        w.writerows(righe)


def numero(n):
    return f"{n:,}".replace(",", ".")


def elabora(conversazione, id_sessione, progetto):
    if not conversazione or not os.path.exists(conversazione):
        return
    turni, titolo = ricostruisci_turni(conversazione, progetto)
    if not turni:
        return

    base = os.path.join(progetto, CARTELLA_REGISTRO)
    os.makedirs(os.path.join(base, CARTELLA_SESSIONI), exist_ok=True)
    inizio = turni[0]["inizio"]
    fine = max(t["fine"] for t in turni)
    file_sessione = f"{inizio:%Y-%m-%d_%H%M}_{id_sessione[:8]}.md"
    totali = {k: sum(t[k] for t in turni) for k in TIPI_TOKEN}
    totale = sum(totali.values())
    modelli = sorted(set().union(*(t["modelli"] for t in turni)))

    # --- un file Markdown per sessione ------------------------------------
    md = [f"# Sessione {inizio:%d/%m/%Y %H:%M}" + (f" — {titolo}" if titolo else ""), "",
          f"- **ID sessione:** `{id_sessione}`",
          f"- **Durata:** {inizio:%H:%M} → {fine:%H:%M} ({(fine - inizio).seconds // 60} min)",
          f"- **Prompt:** {len(turni)}",
          f"- **Modello:** {', '.join(modelli) or 'non indicato'}",
          f"- **Token totali:** {numero(totale)} (input {numero(totali['input'])}, "
          f"cache write {numero(totali['cache_write'])}, cache read {numero(totali['cache_read'])}, "
          f"output {numero(totali['output'])})", "",
          "| # | Ora | Durata | Modello | Input | Cache write | Cache read | Output | Totale |",
          "|---|-----|--------|---------|------:|------------:|-----------:|-------:|-------:|"]
    for i, t in enumerate(turni, 1):
        tot = sum(t[k] for k in TIPI_TOKEN)
        md.append(f"| {i} | {t['inizio']:%H:%M:%S} | {(t['fine'] - t['inizio']).seconds}s | "
                  f"{', '.join(sorted(t['modelli'])) or '-'} | "
                  f"{numero(t['input'])} | {numero(t['cache_write'])} | {numero(t['cache_read'])} | "
                  f"{numero(t['output'])} | {numero(tot)} |")
    md.append("")
    for i, t in enumerate(turni, 1):
        md += [f"## Prompt {i} — {t['inizio']:%H:%M:%S}"
               + (f" · {', '.join(sorted(t['modelli']))}" if t["modelli"] else ""),
               "", "```text", t["prompt"], "```", ""]
        if t["file"]:
            md.append("**File modificati da Claude:**")
            md += [f"- `{f}` (+{a} / -{r} righe)" for f, (a, r) in sorted(t["file"].items())]
            md.append("")
        if t["risposte"]:
            md += ["<details><summary><b>Risposta di Claude</b></summary>", "",
                   "\n\n".join(t["risposte"]), "", "</details>", ""]
        md += ["---", ""]
    with open(os.path.join(base, CARTELLA_SESSIONI, file_sessione), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # --- file CSV (si aprono in Excel) --------------------------------------
    righe_prompt = []
    for i, t in enumerate(turni, 1):
        righe_prompt.append({
            "file_sessione": file_sessione, "titolo_sessione": titolo, "n": i,
            "inizio": f"{t['inizio']:%Y-%m-%d %H:%M:%S}", "fine": f"{t['fine']:%Y-%m-%d %H:%M:%S}",
            "durata_s": (t["fine"] - t["inizio"]).seconds, "modello": " ".join(sorted(t["modelli"])),
            **{k: t[k] for k in TIPI_TOKEN}, "totale": sum(t[k] for k in TIPI_TOKEN),
            "righe_aggiunte": sum(a for a, _ in t["file"].values()),
            "righe_tolte": sum(r for _, r in t["file"].values()),
            "file_modificati": " ".join(sorted(t["file"])),
            "anteprima_prompt": " ".join(t["prompt"].split())[:150]})
    riscrivi_csv(os.path.join(base, "prompt.csv"), CAMPI_PROMPT, file_sessione, righe_prompt)
    riscrivi_csv(os.path.join(base, "sessioni.csv"), CAMPI_SESSIONE, file_sessione, [{
        "file_sessione": file_sessione, "titolo_sessione": titolo, "id_sessione": id_sessione,
        "inizio": f"{inizio:%Y-%m-%d %H:%M:%S}", "fine": f"{fine:%Y-%m-%d %H:%M:%S}",
        "durata_min": round((fine - inizio).total_seconds() / 60, 1), "prompt": len(turni),
        "modelli": " ".join(modelli),
        **totali, "totale": totale}])


def ricostruisci(progetto):
    """Rigenera i file di tutte le sessioni che hanno ancora il loro .md."""
    cartella = os.path.join(progetto, CARTELLA_REGISTRO, CARTELLA_SESSIONI)
    radice = os.path.join(os.path.expanduser("~"), ".claude", "projects")
    for md in sorted(glob.glob(os.path.join(cartella, "*.md"))):
        with open(md, encoding="utf-8") as f:
            trovato = re.search(r"\*\*ID sessione:\*\* `([^`]+)`", f.read())
        if not trovato:
            print(f"  saltato (ID non trovato): {os.path.basename(md)}")
            continue
        id_sessione = trovato.group(1)
        candidati = glob.glob(os.path.join(radice, "*", id_sessione + ".jsonl"))
        if not candidati:
            print(f"  saltato (conversazione non più disponibile): {os.path.basename(md)}")
            continue
        elabora(candidati[0], id_sessione, progetto)
        print(f"  aggiornato: {os.path.basename(md)}")


def main():
    if "--ricostruisci" in sys.argv:
        progetto = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
        print(f"Ricostruisco le sessioni in {progetto}")
        ricostruisci(progetto)
        return
    dati = json.load(sys.stdin)
    progetto = os.environ.get("CLAUDE_PROJECT_DIR") or dati.get("cwd") or os.getcwd()
    elabora(dati.get("transcript_path"), dati.get("session_id", "sconosciuto"), progetto)


if __name__ == "__main__":
    try:
        main()
    except Exception as errore:      # il registratore non deve mai bloccare Claude
        print(f"registratore: {errore}", file=sys.stderr)
    sys.exit(0)

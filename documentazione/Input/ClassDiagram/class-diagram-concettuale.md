<img src="class-diagram-concettuale.png" alt="Class diagram concettuale" width="100%">

## Vincoli che il diagramma non mostra

**Anni**

- Un Anno ha un valore da 1942 in su.
- L'Anno accademico con primo anno X si scrive X/X+1 (es. 2023/24) e va dal
  1° novembre dell'anno X al 31 ottobre dell'anno X+1. L'anno accademico in
  corso è quello che contiene la data di oggi.

**Libro**

- Il codice è una lettera maiuscola da A a Z seguita da tre cifre (es. A001).
  Due libri non hanno lo stesso codice.
- L'edizione è un numero intero da 1 in su.
- L'anno di pubblicazione va dal 1942 all'anno in corso.
- L'anno di scrittura, se presente, non è successivo all'anno di pubblicazione.
- L'ISBN, se presente, è valido (10 o 13 caratteri, cifra di controllo
  corretta) ed è salvato nella forma ISBN-13. Due libri non hanno lo stesso
  ISBN.
- Ogni libro ha almeno un tag di tipo argomento.
- Un libro a stampa non ha come locazione "Archivio digitale".
- Un libro digitale ha come locazione "Archivio digitale" oppure "non
  presente al momento".
- Un libro non è traduzione di sé stesso, né di un libro che è, direttamente o
  attraverso altre traduzioni, una sua traduzione.
- Periodi di utilizzo di un libro:
  - in ogni periodo, "dal" non è successivo ad "al" (un singolo anno
    accademico ha "dal" uguale ad "al");
  - il primo anno accademico di ogni periodo finisce nell'anno di
    pubblicazione o dopo;
  - nessun periodo finisce dopo l'anno accademico in corso;
  - i periodi dello stesso libro non hanno anni accademici in comune.

**Tag**

- Nessun tag è super-tag di sé stesso, né direttamente né attraverso altri
  tag (nessun ciclo).
- Tutti i tag hanno nomi diversi.

**Altri dati**

- Due autori con lo stesso nome e lo stesso cognome hanno entrambi la data di
  nascita, e le due date sono diverse.
- Tutti i donatori hanno nomi diversi.
- Tutti i curatori hanno nomi diversi.
- Tutti i traduttori hanno nomi diversi.
- Tutte le locazioni hanno nomi diversi.
- Tra le locazioni ci sono sempre le locazioni speciali "non presente al
  momento" e "Archivio digitale", che non si possono rinominare né eliminare.
- Tutti gli utenti hanno username diversi, senza distinguere maiuscole e
  minuscole.
- Esattamente un utente ha il ruolo di amministratore, ed è sempre attivo.
- Ogni contributore ha un'email.

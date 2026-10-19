# Requisiti

## 1. Obiettivo

Una web application per gestire una collezione di libri utilizzati per
l'insegnamento dell'informatica.

## 2. Definizioni

I dati sono descritti nel class diagram; ogni operazione li lascia conformi
al class diagram.

### 2.1 Utenti

| Termine | Definizione |
|---------|-------------|
| Utente | Chi ha un account, con il ruolo di contributore o di amministratore. |
| Amministratore | C'è un unico amministratore. Il suo account viene creato all'installazione dell'applicazione e non si può eliminare né disattivare. La sua password dimenticata non è gestita dall'applicazione. Non inserisce, modifica né elimina singoli libri. |
| Username corretto | Uno username è **corretto** se ha da 3 a 50 caratteri, contiene solo lettere senza accenti, numeri, punto, trattino e trattino basso, ed è diverso da quello di tutti gli altri utenti, senza distinguere maiuscole e minuscole. |
| Email corretta | Un indirizzo email è **corretto** se ha la forma nome@dominio, con almeno un punto nel dominio. |
| Password ben formata | Una password è **ben formata** se ha almeno 8 caratteri e contiene almeno una lettera maiuscola, una minuscola, un numero e un carattere speciale. |

### 2.2 Libri

| Termine | Definizione |
|---------|-------------|
| Libro corretto | Un libro è **corretto** se:<br>• l'edizione è un numero intero da 1 in su;<br>• l'anno di pubblicazione va dal 1942 all'anno in corso;<br>• almeno uno dei suoi tag è di tipo argomento;<br>• l'ISBN, se presente, ha 10 o 13 caratteri, esclusi trattini e spazi (nell'ISBN-10 l'ultimo carattere può essere una X), e la cifra di controllo corretta;<br>• nessun altro libro ha lo stesso ISBN;<br>• non è la traduzione di sé stesso, né di un libro che è, direttamente o attraverso altre traduzioni, una sua traduzione;<br>• in ogni periodo di utilizzo il primo anno accademico non è successivo all'ultimo;<br>• nessun periodo di utilizzo comincia con un anno accademico che finisce prima dell'anno di pubblicazione;<br>• nessun periodo di utilizzo finisce dopo l'anno accademico in corso, cioè quello che contiene la data di oggi;<br>• i periodi di utilizzo non hanno anni accademici in comune. |
| Possibile duplicato | Un libro è un **possibile duplicato** di un altro libro se hanno lo stesso titolo, gli stessi autori, la stessa edizione e lo stesso anno di pubblicazione, e almeno uno dei due non ha l'ISBN. I titoli si confrontano ignorando maiuscole e minuscole, accenti e punteggiatura; l'ordine degli autori non conta. |
| Libri selezionati | I **libri selezionati** sono i libri mostrati. All'inizio sono tutti i libri, ordinati per titolo in ordine alfabetico. Una ricerca li cambia e mantiene l'ordinamento scelto. |
| Foglio Excel dei libri | Un foglio Excel con una riga per libro e, nella prima riga, i nomi di queste colonne, in quest'ordine:<br>• **Titolo**;<br>• **Autori**: nell'ordine, separati da punto e virgola, ognuno nella forma "Cognome, Nome" oppure "Cognome";<br>• **Edizione**;<br>• **Anno di pubblicazione**;<br>• **Formato**;<br>• **Lingua**;<br>• **ISBN**;<br>• **Editore**;<br>• **Locazione**;<br>• **Argomenti**: i tag di tipo argomento, separati da punto e virgola;<br>• **Tipi di istruzione**: i tag di tipo tipo di istruzione, separati da punto e virgola;<br>• **Traduzione di**: l'ISBN del libro di cui è la traduzione;<br>• **Anni accademici di utilizzo**: i periodi, separati da punto e virgola, ognuno nella forma AAAA/AA oppure AAAA/AA-AAAA/AA;<br>• **Donatore**;<br>• **Note**. |

### 2.3 Autori, editori, donatori e locazioni

| Termine | Definizione |
|---------|-------------|
| Autore corretto | Un autore è **corretto** se nessun altro autore ha lo stesso nome e lo stesso cognome. |
| Editore corretto | Un editore è **corretto** se nessun altro editore ha lo stesso nome. |
| Donatore corretto | Un donatore è **corretto** se nessun altro donatore ha lo stesso nome. |
| Locazione corretta | Una locazione è **corretta** se nessun'altra locazione ha lo stesso nome. |
| Nomi simili | Due nomi sono **simili** se sono uguali ignorando maiuscole e minuscole, accenti, spazi e punteggiatura. Due autori sono simili se hanno cognomi simili e nomi simili, oppure cognomi simili ed entrambi nessun nome. |

### 2.4 Tag

| Termine | Definizione |
|---------|-------------|
| Super-tag, sotto-tag | I **super-tag** di un tag sono i tag che specializza. I **sotto-tag** di un tag sono i tag che lo specializzano. |
| Discendenti | I **discendenti** di un tag sono i suoi sotto-tag, i sotto-tag dei suoi sotto-tag, e così via. |
| Rientrare in un tag | Un libro **rientra** in un tag se ha quel tag o uno dei suoi discendenti. |
| Gerarchia dei tag ben formata | La gerarchia dei tag è **ben formata** se:<br>• nessun tag è discendente di sé stesso;<br>• ogni tag è dello stesso tipo dei suoi super-tag;<br>• tutti i tag hanno nomi diversi. |
| Tag iniziali | Tag senza super-tag presenti all'installazione:<br>• di tipo argomento: Programmazione, Basi di dati, Reti, Sistemi operativi, Architettura degli elaboratori;<br>• di tipo tipo di istruzione: Scuola primaria, Scuola secondaria di primo grado, Scuola secondaria di secondo grado, Università. |

### 2.5 Richieste

| Termine | Definizione |
|---------|-------------|
| Richiesta in attesa | Ogni inserimento, modifica o eliminazione di libri, autori, editori, donatori, locazioni e tag chiesta da un contributore diventa una **richiesta in attesa**, e viene eseguita solo quando l'amministratore approva la richiesta. |

## 3. Requisiti funzionali

### 3.1 Accesso

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-01 | **Login**<br>Gli utenti accedono con username e password. | — |

### 3.2 Consultazione ed esportazione

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-02 | **Vedere i libri selezionati**<br>Chiunque può vedere i libri selezionati, con titolo, autori, anno di pubblicazione, editore e tag, divisi in pagine con il numero di libri che sceglie. | — |
| RF-03 | **Vedere il dettaglio di un libro**<br>Chiunque può vedere tutti i dati di un libro selezionato. | — |
| RF-04 | **Ricerca per testo**<br>Chiunque può cercare un testo: i libri selezionati diventano tutti i libri che lo contengono, senza distinguere maiuscole e minuscole, nel titolo, nel nome o cognome di un autore, nell'edizione, nell'anno di pubblicazione, nella locazione, nell'editore, nell'ISBN, nel titolo del libro di cui sono la traduzione, nel donatore o nelle note. | — |
| RF-05 | **Ricerca per tag**<br>Chiunque può cercare indicando tag richiesti e tag vietati: i libri selezionati diventano tutti i libri che rientrano in tutti i tag richiesti e in nessun tag vietato. | — |
| RF-06 | **Ricerca per condizioni**<br>Chiunque può cercare indicando condizioni su uno o più dati del libro: i libri selezionati diventano tutti i libri che soddisfano tutte le condizioni. Le condizioni possibili sono:<br>• titolo, ISBN, note: contengono un testo, senza distinguere maiuscole e minuscole;<br>• autori: comprendono gli autori indicati;<br>• editore, donatore, locazione, libro di cui è la traduzione: sono quelli indicati;<br>• edizione, anno di pubblicazione: sono uguali a un valore o compresi in un intervallo, estremi compresi;<br>• formato, lingua: sono uguali a un valore;<br>• anni accademici di utilizzo: comprendono un anno accademico. | — |
| RF-07 | **Tornare a tutti i libri**<br>Chiunque, dopo una ricerca, può tornare a selezionare tutti i libri. | — |
| RF-08 | **Ordinare**<br>Chiunque può ordinare i libri selezionati, in ordine crescente o decrescente, per titolo, autori (cognome del primo autore), anno di pubblicazione o editore. | — |
| RF-09 | **Esportare in Excel**<br>Chiunque può esportare tutti i libri selezionati, nel loro ordine, in un foglio Excel dei libri. | — |
| RF-10 | **Esportare in PDF**<br>Chiunque può esportare tutti i libri selezionati, nel loro ordine e con tutti i loro dati, in un file PDF. | — |

### 3.3 Libri

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-11 | **Inserire un libro**<br>Un contributore può chiedere di inserire un libro, con autori, editore, donatore, locazione, tag e libro di cui è la traduzione scelti tra quelli presenti. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se il libro è un possibile duplicato di un libro presente, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • il libro è corretto. |
| RF-12 | **Modificare un libro**<br>Un contributore può chiedere di modificare tutti i dati di un libro, con autori, editore, donatore, locazione, tag e libro di cui è la traduzione scelti tra quelli presenti. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se il libro modificato è un possibile duplicato di un altro libro, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • il libro modificato è corretto. |
| RF-13 | **Eliminare un libro**<br>Un contributore può chiedere di eliminare un libro. Se l'eliminazione è possibile, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione. | • nessun altro libro è la traduzione del libro. |

### 3.4 Autori

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-14 | **Inserire un autore**<br>Un contributore può chiedere di inserire un autore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un autore simile, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • l'autore è corretto. |
| RF-15 | **Modificare un autore**<br>Un contributore può chiedere di modificare il nome e il cognome di un autore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un altro autore simile, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • l'autore modificato è corretto. |
| RF-16 | **Eliminare un autore**<br>Un contributore può chiedere di eliminare un autore. Se l'eliminazione è possibile, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione. | • l'autore non è autore di nessun libro. |

### 3.5 Editori

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-17 | **Inserire un editore**<br>Un contributore può chiedere di inserire un editore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un editore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • l'editore è corretto. |
| RF-18 | **Modificare un editore**<br>Un contributore può chiedere di modificare il nome di un editore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un altro editore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • l'editore modificato è corretto. |
| RF-19 | **Eliminare un editore**<br>Un contributore può chiedere di eliminare un editore. Se l'eliminazione è possibile, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione. | • l'editore non è editore di nessun libro. |

### 3.6 Donatori

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-20 | **Inserire un donatore**<br>Un contributore può chiedere di inserire un donatore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un donatore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • il donatore è corretto. |
| RF-21 | **Modificare un donatore**<br>Un contributore può chiedere di modificare il nome di un donatore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un altro donatore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire. | • il donatore modificato è corretto. |
| RF-22 | **Eliminare un donatore**<br>Un contributore può chiedere di eliminare un donatore. Se l'eliminazione è possibile, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione. | • il donatore non ha donato nessun libro. |

### 3.7 Locazioni

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-23 | **Inserire una locazione**<br>Un contributore può chiedere di inserire una locazione. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • la locazione è corretta. |
| RF-24 | **Modificare una locazione**<br>Un contributore può chiedere di modificare il nome di una locazione. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • la locazione non è la locazione speciale "non presente al momento";<br>• la locazione modificata è corretta. |
| RF-25 | **Eliminare una locazione**<br>Un contributore può chiedere di eliminare una locazione. Se l'eliminazione è possibile, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione. | • la locazione non è la locazione speciale "non presente al momento";<br>• nella locazione non si trova nessun libro. |

### 3.8 Tag

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RT-01 | **Aggiungere un tag**<br>Un contributore può chiedere di aggiungere un tag, con nome, tipo e super-tag scelti tra i tag esistenti (anche nessuno). Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • dopo l'aggiunta la gerarchia dei tag è ben formata. |
| RT-02 | **Rinominare un tag**<br>L'amministratore può rinominare un tag. Se i dati sono corretti, l'applicazione chiede conferma e rinomina il tag; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • dopo la modifica la gerarchia dei tag è ben formata. |
| RT-03 | **Cambiare i super-tag di un tag**<br>L'amministratore può aggiungere o togliere super-tag a un tag. Se i dati sono corretti, l'applicazione chiede conferma e cambia i super-tag; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • dopo la modifica la gerarchia dei tag è ben formata. |
| RT-04 | **Eliminare un tag**<br>L'amministratore può eliminare un tag. Se l'eliminazione è possibile, l'applicazione chiede conferma ed elimina il tag; altrimenti rifiuta l'operazione. | • il tag non è assegnato a nessun libro;<br>• il tag non ha sotto-tag;<br>• dopo l'eliminazione la gerarchia dei tag è ben formata. |

### 3.9 Richieste

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-26 | **Vedere le proprie richieste**<br>Un contributore può vedere le proprie richieste in attesa. | — |
| RF-27 | **Ritirare una richiesta**<br>Un contributore può ritirare una propria richiesta in attesa. L'applicazione chiede conferma e scarta la richiesta. | — |
| RF-28 | **Vedere le richieste in attesa**<br>L'amministratore può vedere le richieste in attesa, con il contributore che le ha fatte, la data, l'operazione chiesta e i dati, prima e dopo la modifica nel caso di una modifica. | — |
| RF-29 | **Approvare una richiesta**<br>L'amministratore può approvare una richiesta in attesa. Se i dati sono corretti, l'applicazione chiede conferma, esegue l'operazione e invia al contributore un'email con l'esito; altrimenti rifiuta l'approvazione. | Al momento dell'approvazione:<br>• libro inserito o modificato: il libro è corretto;<br>• autore, editore, donatore o locazione inseriti o modificati: sono corretti;<br>• locazione modificata o eliminata: non è la locazione speciale "non presente al momento";<br>• tag aggiunto: dopo l'aggiunta la gerarchia dei tag è ben formata;<br>• libro eliminato: nessun altro libro è la sua traduzione;<br>• autore, editore o donatore eliminati: non sono collegati a nessun libro;<br>• locazione eliminata: non vi si trova nessun libro. |
| RF-30 | **Rifiutare una richiesta**<br>L'amministratore può rifiutare una richiesta in attesa, con un motivo facoltativo. L'applicazione chiede conferma, scarta la richiesta e invia al contributore un'email con l'esito e il motivo. | — |

### 3.10 Import da Excel

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-31 | **Importare libri da Excel**<br>L'amministratore può importare libri da un foglio Excel dei libri. L'applicazione chiede conferma e importa le righe nell'ordine del foglio, senza richieste in attesa. Per ogni riga corretta, aggiunge il libro e gli autori, editori, donatori, locazioni e tag che non esistono ancora; un tag aggiunto prende il tipo della sua colonna e non ha super-tag. Una riga non corretta non aggiunge niente. Alla fine l'applicazione mostra un resoconto con i libri importati, le righe non importate con il motivo e i libri importati che sono un possibile duplicato. | Una riga è corretta se:<br>• il libro è corretto;<br>• il libro indicato in "Traduzione di", se c'è, è nel catalogo;<br>• i tag già esistenti della colonna Argomenti sono di tipo argomento e quelli della colonna Tipi di istruzione sono di tipo tipo di istruzione;<br>• gli autori, editori, donatori e locazioni aggiunti sono corretti;<br>• dopo l'aggiunta dei tag la gerarchia dei tag è ben formata. |

### 3.11 Utenti e password

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-32 | **Creare un contributore**<br>L'amministratore può creare un contributore, con username, email e password. Se i dati sono corretti, l'applicazione chiede conferma e crea il contributore; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • lo username è corretto;<br>• l'email è corretta;<br>• la password è ben formata. |
| RF-33 | **Cambiare l'email di un contributore**<br>L'amministratore può cambiare l'email di un contributore. Se i dati sono corretti, l'applicazione chiede conferma e cambia l'email; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • l'email è corretta. |
| RF-34 | **Disattivare un contributore**<br>L'amministratore può disattivare un contributore, che non può più fare il login. L'applicazione chiede conferma e disattiva il contributore. | — |
| RF-35 | **Riattivare un contributore**<br>L'amministratore può riattivare un contributore disattivato, che può di nuovo fare il login. L'applicazione chiede conferma e riattiva il contributore. | — |
| RF-36 | **Eliminare un contributore**<br>L'amministratore può eliminare un contributore. L'applicazione chiede conferma ed elimina il contributore e le sue richieste in attesa. | — |
| RF-37 | **Cambiare la propria password**<br>Ogni utente può cambiare la propria password. Se i dati sono corretti, l'applicazione chiede conferma e cambia la password; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • la nuova password è ben formata;<br>• la nuova password è diversa da quella attuale. |
| RF-38 | **Reimpostare la password di un contributore**<br>L'amministratore può reimpostare la password di un contributore, anche disattivato. Se i dati sono corretti, l'applicazione chiede conferma e reimposta la password; altrimenti rifiuta l'operazione e chiede di correggere i dati. | • la nuova password è ben formata. |

## 4. Requisiti non funzionali

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RNF-01 | L'interfaccia è in italiano. | — |
| RNF-02 | Ogni operazione che va a buon fine mostra un messaggio di conferma. | — |

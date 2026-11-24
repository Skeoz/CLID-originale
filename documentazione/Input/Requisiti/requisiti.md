# CLID — Requisiti

## 1. Obiettivo

Una web application per gestire una collezione di libri utilizzati per
l'insegnamento dell'informatica.

## 2. Definizioni

I dati sono descritti nel class diagram; ogni operazione li lascia conformi
al class diagram.

### 2.1 Utenti

**Utente**  
Chi ha un account, con il ruolo di contributore o di amministratore.

**Amministratore**  
C'è un unico amministratore. Il suo account viene creato all'installazione dell'applicazione e non si può eliminare né disattivare. La sua password dimenticata non è gestita dall'applicazione. Non inserisce, modifica né elimina singoli libri.

**Username corretto**  
Uno username è **corretto** se ha da 3 a 50 caratteri, contiene solo lettere senza accenti, numeri, punto, trattino e trattino basso, ed è diverso da quello di tutti gli altri utenti, senza distinguere maiuscole e minuscole.

**Email corretta**  
Un indirizzo email è **corretto** se ha la forma nome@dominio, con almeno un punto nel dominio.

**Password ben formata**  
Una password è **ben formata** se ha almeno 8 caratteri e contiene almeno una lettera maiuscola, una minuscola, un numero e un carattere speciale.

### 2.2 Libri

**Anno accademico**  
Un **anno accademico** va dal 1° novembre di un anno al 31 ottobre dell'anno successivo. L'**anno accademico in corso** è quello che contiene la data di oggi.

**Libro corretto**  
Un libro è **corretto** se:

- il codice è formato da una lettera maiuscola da A a Z seguita da tre cifre (per esempio A001);
- nessun altro libro ha lo stesso codice;
- l'edizione è maggiore o uguale a 1;
- l'anno di pubblicazione è maggiore o uguale a 1942 e non successivo all'anno in corso;
- l'anno di scrittura, se presente, è maggiore o uguale a 1942 e non successivo all'anno di pubblicazione;
- almeno uno dei suoi tag è di tipo argomento;
- se è a stampa, la sua locazione non è "Archivio digitale";
- se è digitale, la sua locazione è "Archivio digitale" oppure "Non presente al momento";
- l'ISBN, se presente, ha 10 o 13 caratteri, esclusi trattini e spazi (nell'ISBN-10 l'ultimo carattere può essere una X), e la cifra di controllo corretta;
- nessun altro libro ha lo stesso ISBN;
- non è la traduzione di sé stesso, né di un libro che è, direttamente o attraverso altre traduzioni, una sua traduzione;
- in ogni periodo di utilizzo il primo anno accademico non è successivo all'ultimo;
- il primo anno accademico di ogni periodo di utilizzo finisce nell'anno di pubblicazione o dopo;
- nessun periodo di utilizzo finisce dopo l'anno accademico in corso;
- i periodi di utilizzo non si sovrappongono.

**Possibile duplicato**  
Un libro è un **possibile duplicato** di un altro libro se:

- hanno lo stesso titolo, gli stessi autori, gli stessi curatori, gli stessi traduttori, la stessa edizione e lo stesso anno di pubblicazione, e almeno uno dei due non ha l'ISBN; i titoli si confrontano ignorando maiuscole e minuscole, accenti e punteggiatura;
- oppure hanno lo stesso titolo, senza distinguere maiuscole e minuscole, e al massimo due dati diversi tra autori, curatori, traduttori, editore, edizione, anno di pubblicazione, lingua e formato.

In entrambi i casi l'ordine degli autori, dei curatori e dei traduttori non conta.

**Libri selezionati**  
I **libri selezionati** sono i libri trovati dall'ultima ricerca, ordinati per titolo in ordine alfabetico o secondo l'ordinamento scelto.

**Libro in evidenza**  
Il **libro in evidenza** è un libro scelto a caso, a ogni visita della pagina iniziale, tra i libri con l'anno di pubblicazione più vecchio, i libri con l'edizione più alta e i libri usati per il maggior numero di anni accademici.

**Foglio Excel dei libri**  
Un foglio Excel con una riga per libro e, nella prima riga, i nomi di queste colonne, in quest'ordine:

- **Codice**;
- **Titolo**;
- **Autore(i)**: nell'ordine, separati da punto e virgola, ognuno nella forma "Cognome, Nome" oppure "Cognome", seguita, se l'autore ha la data di nascita, dalla data tra parentesi nella forma GG/MM/AAAA;
- **Curatore(i)**: separati da punto e virgola, ognuno nella stessa forma di Autore(i);
- **Traduttore(i)**: separati da punto e virgola, ognuno nella stessa forma di Autore(i);
- **Edizione**;
- **Anno di pubblicazione**;
- **Anno di scrittura**;
- **Formato**;
- **Lingua**;
- **ISBN**;
- **Editore**;
- **Locazione**;
- **Argomenti**: i tag di tipo argomento, separati da punto e virgola;
- **Tipi di istruzione**: i tag di tipo tipo di istruzione, separati da punto e virgola;
- **Traduzione di**: il codice e il titolo del libro di cui è la traduzione, nella forma "A001 - Titolo";
- **Anni accademici di utilizzo**: i periodi, separati da punto e virgola, ognuno nella forma AAAA/AA oppure AAAA/AA-AAAA/AA;
- **Donatore**;
- **Note**.

**Riga corretta**  
Una riga di un foglio Excel dei libri è **corretta** se:

- il libro è corretto;
- il libro indicato in "Traduzione di", se c'è, è nel catalogo;
- i tag già esistenti della colonna Argomenti sono di tipo argomento e quelli della colonna Tipi di istruzione sono di tipo tipo di istruzione;
- le persone, gli editori, i donatori e le locazioni da aggiungere sono corretti;
- dopo l'aggiunta dei tag la gerarchia dei tag è ben formata.

### 2.3 Persone, editori, donatori e locazioni

**Persone**  
Gli autori, i curatori e i traduttori dei libri sono scelti tra le stesse **persone**: per esempio, una persona può essere autore di un libro e traduttore di un altro.

**Persona corretta**  
Una persona è **corretta** se, per ogni altra persona con lo stesso nome e lo stesso cognome, entrambe hanno la data di nascita e le due date sono diverse.

**Editore corretto**  
Un editore è **corretto** se nessun altro editore ha lo stesso nome.

**Donatore corretto**  
Un donatore è **corretto** se nessun altro donatore ha lo stesso nome.

**Locazione corretta**  
Una locazione è **corretta** se nessun'altra locazione ha lo stesso nome.

**Nomi simili**  
Due nomi sono **simili** se sono uguali ignorando maiuscole e minuscole, accenti, spazi e punteggiatura. Due persone sono simili se hanno cognomi simili e nomi simili, oppure cognomi simili ed entrambi nessun nome.

### 2.4 Tag

**Super-tag, sotto-tag**  
I **super-tag** di un tag sono i tag che specializza. I **sotto-tag** di un tag sono i tag che lo specializzano.

**Discendenti**  
I **discendenti** di un tag sono i suoi sotto-tag, i sotto-tag dei suoi sotto-tag, e così via.

**Rientrare in un tag**  
Un libro **rientra** in un tag se ha quel tag o uno dei suoi discendenti.

**Gerarchia dei tag ben formata**  
La gerarchia dei tag è **ben formata** se:

- nessun tag è discendente di sé stesso;
- ogni tag è dello stesso tipo dei suoi super-tag;
- tutti i tag hanno nomi diversi.

**Tag iniziali**  
Tag senza super-tag presenti all'installazione:

- di tipo argomento: Programmazione, Basi di dati, Reti, Sistemi operativi, Architettura degli elaboratori;
- di tipo tipo di istruzione: Scuola primaria, Scuola secondaria di primo grado, Scuola secondaria di secondo grado, Università.

### 2.5 Richieste

**Richiesta in attesa**  
Ogni inserimento, modifica o eliminazione di libri, persone, editori, donatori, locazioni e tag chiesta da un contributore diventa una **richiesta in attesa**, e viene eseguita solo quando l'amministratore approva la richiesta.

**Richiesta conclusa**  
Una richiesta è **conclusa** quando l'amministratore l'ha approvata o rifiutata.

## 3. Requisiti funzionali

### 3.1 Accesso

**RF-01 Login**  
Gli utenti accedono con username e password.

### 3.2 Consultazione ed esportazione

**RF-02 Pagina iniziale**  
Chiunque vede all'inizio una pagina iniziale con il numero di libri (in totale, a stampa e digitali), il numero di argomenti e il numero di tipi di istruzione, e il libro in evidenza.

**RF-03 Vedere i libri selezionati**  
Chiunque può vedere i libri selezionati, con titolo, autori, anno di pubblicazione, editore e tag, divisi in pagine con il numero di libri che sceglie.

**RF-04 Vedere il dettaglio di un libro**  
Chiunque può vedere tutti i dati di un libro selezionato o del libro in evidenza.

**RF-05 Vedere tutti i libri**  
Chiunque può vedere tutti i libri, con una ricerca senza condizioni: i libri selezionati diventano tutti i libri.

**RF-06 Ricerca per testo**  
Chiunque può cercare un testo: i libri selezionati diventano tutti i libri che lo contengono, senza distinguere maiuscole e minuscole, nel codice, nel titolo, nel nome o cognome di un autore, di un curatore o di un traduttore, nell'edizione, nell'anno di pubblicazione, nell'anno di scrittura, nella locazione, nell'editore, nell'ISBN, nel titolo del libro di cui sono la traduzione, nel donatore o nelle note.

**RF-07 Ricerca per tag**  
Chiunque può cercare indicando tag richiesti e tag vietati: i libri selezionati diventano tutti i libri che rientrano in tutti i tag richiesti e in nessun tag vietato.

**RF-08 Ricerca per condizioni**  
Chiunque può cercare indicando condizioni su uno o più dati del libro: i libri selezionati diventano tutti i libri che soddisfano tutte le condizioni. Le condizioni possibili sono:

- codice, titolo, ISBN, note: contengono un testo, senza distinguere maiuscole e minuscole;
- autori, curatori, traduttori: comprendono quelli indicati;
- editore, donatore, locazione, libro di cui è la traduzione: sono quelli indicati;
- edizione, anno di pubblicazione, anno di scrittura: sono uguali a un valore, maggiori di un valore, minori di un valore oppure compresi in un intervallo, estremi compresi;
- formato, lingua: sono uguali a un valore;
- anni accademici di utilizzo: comprendono un anno accademico.

**RF-09 Tornare alla pagina iniziale**  
Chiunque, dopo una ricerca, può tornare alla pagina iniziale.

**RF-10 Ordinare**  
Chiunque può ordinare i libri selezionati, in ordine crescente o decrescente, per titolo, autori (cognome del primo autore), anno di pubblicazione o editore.

**RF-11 Esportare in Excel**  
Chiunque può esportare tutti i libri selezionati in un foglio Excel dei libri, a sua scelta nel loro ordine oppure in ordine di codice.

**RF-12 Esportare in PDF**  
Chiunque può esportare tutti i libri selezionati, con tutti i loro dati, in un file PDF, a sua scelta nel loro ordine oppure in ordine di codice. Il libro di cui un libro è la traduzione è indicato con il codice e il titolo.

### 3.3 Libri

**RF-13 Inserire un libro**  
Un contributore può chiedere di inserire un libro, con autori, curatori, traduttori, editore, donatore, locazione, tag e libro di cui è la traduzione scelti tra quelli presenti; autori, curatori, traduttori, editore, donatore, locazione e tag possono essere anche nuovi. L'applicazione suggerisce come codice il primo che nessun libro ha, nell'ordine A001, A002, …, A999, B001, …, Z999. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se il libro è un possibile duplicato di un libro presente, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-14 Modificare un libro**  
Un contributore può chiedere di modificare tutti i dati di un libro, con autori, curatori, traduttori, editore, donatore, locazione, tag e libro di cui è la traduzione scelti tra quelli presenti; autori, curatori, traduttori, editore, donatore, locazione e tag possono essere anche nuovi. Se i dati modificati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se il libro modificato è un possibile duplicato di un altro libro, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-15 Aggiungere dati nuovi a un libro**  
Mentre chiede di inserire o modificare un libro, un contributore può aggiungere una persona, un editore, un donatore, una locazione o un tag che non è presente, senza interrompere l'inserimento o la modifica del libro; un tag nuovo ha nome, tipo e super-tag, come in RT-01. Se i dati sono corretti (per un tag: se dopo l'aggiunta la gerarchia dei tag è ben formata), il dato nuovo diventa uno degli autori, dei curatori o dei traduttori, l'editore, il donatore, la locazione o uno dei tag del libro; altrimenti l'applicazione rifiuta l'aggiunta e chiede di correggere i dati. Se esiste una persona simile, o un editore, un donatore o una locazione con un nome simile, l'applicazione lo segnala e chiede se proseguire. Il dato nuovo fa parte della stessa richiesta in attesa del libro e viene inserito solo se la richiesta è approvata.

**RF-16 Eliminare un libro**  
Un contributore può chiedere di eliminare un libro. Se nessun altro libro è la traduzione del libro, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione.

### 3.4 Persone

**RF-17 Inserire una persona**  
Un contributore può chiedere di inserire una persona. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste una persona simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-18 Modificare una persona**  
Un contributore può chiedere di modificare il nome, il cognome e la data di nascita di una persona. Se i dati modificati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un'altra persona simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-19 Eliminare una persona**  
Un contributore può chiedere di eliminare una persona. Se la persona non è autore, curatore o traduttore di nessun libro, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione.

### 3.5 Editori

**RF-20 Inserire un editore**  
Un contributore può chiedere di inserire un editore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un editore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-21 Modificare un editore**  
Un contributore può chiedere di modificare il nome di un editore. Se i dati modificati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un altro editore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-22 Eliminare un editore**  
Un contributore può chiedere di eliminare un editore. Se l'editore non è editore di nessun libro, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione.

### 3.6 Donatori

**RF-23 Inserire un donatore**  
Un contributore può chiedere di inserire un donatore. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un donatore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-24 Modificare un donatore**  
Un contributore può chiedere di modificare il nome di un donatore. Se i dati modificati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un altro donatore con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-25 Eliminare un donatore**  
Un contributore può chiedere di eliminare un donatore. Se il donatore non ha donato nessun libro, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione.

### 3.7 Locazioni

**RF-26 Inserire una locazione**  
Un contributore può chiedere di inserire una locazione. Se i dati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste una locazione con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-27 Modificare una locazione**  
Un contributore può chiedere di modificare il nome di una locazione. Se la locazione non è una delle locazioni speciali "Non presente al momento" e "Archivio digitale" e i dati modificati sono corretti, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati. Se esiste un'altra locazione con un nome simile, prima della conferma l'applicazione lo segnala e chiede se proseguire.

**RF-28 Eliminare una locazione**  
Un contributore può chiedere di eliminare una locazione. Se la locazione non è una delle locazioni speciali "Non presente al momento" e "Archivio digitale" e non vi si trova nessun libro, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione.

### 3.8 Tag

**RT-01 Aggiungere un tag**  
Un contributore può chiedere di aggiungere un tag, con nome, tipo e super-tag scelti tra i tag esistenti (anche nessuno). Se dopo l'aggiunta la gerarchia dei tag è ben formata, l'applicazione chiede conferma e registra la richiesta in attesa; altrimenti rifiuta l'operazione e chiede di correggere i dati.

**RT-02 Rinominare un tag**  
L'amministratore può rinominare un tag. Se dopo la modifica la gerarchia dei tag è ben formata, l'applicazione chiede conferma e rinomina il tag; altrimenti rifiuta l'operazione e chiede di correggere i dati.

**RT-03 Cambiare i super-tag di un tag**  
L'amministratore può aggiungere o togliere super-tag a un tag. Se dopo la modifica la gerarchia dei tag è ben formata, l'applicazione chiede conferma e cambia i super-tag; altrimenti rifiuta l'operazione e chiede di correggere i dati.

**RT-04 Eliminare un tag**  
L'amministratore può eliminare un tag. Se il tag non è assegnato a nessun libro e non ha sotto-tag, l'applicazione chiede conferma ed elimina il tag; altrimenti rifiuta l'operazione.

### 3.9 Richieste

**RF-29 Vedere le proprie richieste in attesa**  
Un contributore può vedere le proprie richieste in attesa.

**RF-30 Ritirare una richiesta**  
Un contributore può ritirare una propria richiesta in attesa. L'applicazione chiede conferma e scarta la richiesta.

**RF-31 Vedere gli esiti delle proprie richieste**  
Un contributore può vedere, separate dalle richieste in attesa, le proprie richieste concluse, con l'esito e l'eventuale messaggio dell'amministratore.

**RF-32 Eliminare le richieste concluse**  
Un contributore può eliminare una propria richiesta conclusa, oppure tutte le proprie richieste concluse con un'unica operazione. L'applicazione chiede conferma ed elimina la richiesta o le richieste. Una richiesta conclusa che il contributore non ha eliminato viene eliminata dall'applicazione un mese dopo la sua conclusione.

**RF-33 Vedere le richieste in attesa**  
L'amministratore può vedere le richieste in attesa, con il contributore che le ha fatte, la data, l'operazione chiesta e i dati, prima e dopo la modifica nel caso di una modifica.

**RF-34 Approvare una richiesta**  
L'amministratore può approvare una richiesta in attesa. L'applicazione chiede conferma, esegue l'operazione e la richiesta diventa approvata.

**RF-35 Rifiutare una richiesta**  
L'amministratore può rifiutare una richiesta in attesa, con un messaggio facoltativo per il contributore. L'applicazione chiede conferma e la richiesta diventa rifiutata.

### 3.10 Import da Excel

**RF-36 Importare libri da Excel**  
L'amministratore può importare libri da un foglio Excel dei libri. L'applicazione chiede conferma e importa le righe nell'ordine del foglio, senza richieste in attesa. Per ogni riga corretta, aggiunge il libro e le persone, gli editori, i donatori, le locazioni e i tag che non esistono ancora; una persona esiste già se c'è una persona con lo stesso nome, cognome e data di nascita; un tag aggiunto prende il tipo della sua colonna e non ha super-tag. Una riga non corretta non aggiunge niente. Alla fine l'applicazione mostra un resoconto con i libri importati, le righe non importate con il motivo e i libri importati che sono un possibile duplicato.

### 3.11 Utenti e password

**RF-37 Creare un contributore**  
L'amministratore può creare un contributore, con username, email e password. Se lo username e l'email sono corretti e la password è ben formata, l'applicazione chiede conferma e crea il contributore; altrimenti rifiuta l'operazione e chiede di correggere i dati.

**RF-38 Cambiare l'email di un contributore**  
L'amministratore può cambiare l'email di un contributore. Se la nuova email è corretta, l'applicazione chiede conferma e cambia l'email; altrimenti rifiuta l'operazione e chiede di correggere i dati.

**RF-39 Disattivare un contributore**  
L'amministratore può disattivare un contributore, che non può più fare il login. L'applicazione chiede conferma e disattiva il contributore.

**RF-40 Riattivare un contributore**  
L'amministratore può riattivare un contributore disattivato, che può di nuovo fare il login. L'applicazione chiede conferma e riattiva il contributore.

**RF-41 Eliminare un contributore**  
L'amministratore può eliminare un contributore. L'applicazione chiede conferma ed elimina il contributore e le sue richieste.

**RF-42 Cambiare la propria password**  
Ogni utente può cambiare la propria password. Se la nuova password è ben formata e diversa da quella attuale, l'applicazione chiede conferma e cambia la password; altrimenti rifiuta l'operazione e chiede di correggere i dati.

**RF-43 Reimpostare la password di un contributore**  
L'amministratore può reimpostare la password di un contributore, anche disattivato. Se la nuova password è ben formata, l'applicazione chiede conferma e reimposta la password; altrimenti rifiuta l'operazione e chiede di correggere i dati.

### 3.12 Informazioni

**RF-44 Vedere le informazioni sull'applicazione**  
Chiunque può vedere una breve descrizione di che cos'è l'applicazione e a che cosa serve, seguita dall'elenco di tutti i dati che un libro può avere, ognuno con il suo significato.

## 4. Requisiti non funzionali

**RNF-01**  
L'interfaccia è in italiano.

**RNF-02**  
Ogni operazione che va a buon fine mostra un messaggio di conferma.

**RNF-03**  
Nell'interfaccia e nelle esportazioni gli autori, i curatori e i traduttori di un libro si chiamano Autore(i), Curatore(i) e Traduttore(i).

**RNF-04**  
L'applicazione mostra una riga con il nome di chi l'ha creata, lo strumento con cui è stata sviluppata e la versione attuale.


# Requisiti

## 1. Obiettivo

Una web application per gestire una collezione di libri utilizzati per
l'insegnamento dell'informatica.

## 2. Utenti e ruoli

Chiunque può consultare il catalogo **senza login**. Chi lo usa senza login è
un **visitatore**: non ha un account.
Gli **utenti** hanno un account (username e password) e il ruolo di
**contributore** o di **amministratore**.

C'è un **unico amministratore**, che non si può eliminare né disattivare. Il
suo account viene creato all'installazione dell'applicazione. La password
dimenticata dell'amministratore non è gestita dall'applicazione.
L'amministratore non gestisce i libri.

| Chi | Login | Cosa può fare |
|-----|:-----:|---------------|
| Visitatore | no | Consultare, cercare, filtrare, ordinare ed esportare il catalogo; vedere il dettaglio dei libri |
| Contributore | sì | Inserire, modificare ed eliminare libri, autori, editori, donatori e locazioni; aggiungere tag; cambiare la propria password |
| Amministratore | sì | Creare, disattivare, riattivare ed eliminare i contributori; reimpostarne la password; rinominare i tag, cambiarne i super-tag ed eliminarli; cambiare la propria password |

## 3. Dati

### 3.1 Libro

| Dato | Obbligatorio | Note |
|------|:------------:|------|
| Titolo | sì | |
| Autori | sì | Uno o più, in ordine |
| Edizione | sì | Prima, seconda, …: un numero intero da 1 in su |
| Anno di pubblicazione | sì | Un anno |
| Tag | sì | Uno o più; almeno uno di tipo argomento |
| Locazione | sì | Dove si trova il libro: una delle locazioni, compresa la locazione speciale "non presente al momento" |
| Editore | sì | |
| Lingua | sì | Uno dei valori: italiano, inglese, francese, tedesco, spagnolo |
| ISBN | no | |
| Traduzione di | no | Il libro del catalogo di cui questo libro è la traduzione |
| Anni accademici di utilizzo | no | Zero, uno o più periodi. Un periodo è un singolo anno accademico (es. 2023/24) oppure un intervallo di anni accademici (es. dal 2019/20 al 2022/23) |
| Donatore | no | |
| Note | no | Testo libero |

Un **anno** è un numero intero da 1 in su. Un **anno accademico** è
individuato dal suo primo anno X, si scrive X/X+1 (es. 2023/24) e va dal
1° settembre dell'anno X al 31 agosto dell'anno X+1. L'**anno accademico in
corso** è quello che contiene la data di oggi. In un periodo di utilizzo
formato da un singolo anno accademico, il primo e l'ultimo anno accademico
coincidono.

### 3.2 Autori, editori, donatori e locazioni

Un autore ha un nome (facoltativo) e un cognome; un editore, un donatore e
una locazione hanno un nome.

Tra le locazioni c'è sempre la **locazione speciale** "non presente al
momento", che non si può rinominare né eliminare.

Due nomi sono **simili** se sono uguali ignorando maiuscole e minuscole,
accenti, spazi e punteggiatura (es. "Prentice Hall" e "prentice-hall"). Due
autori sono simili se hanno cognomi simili e nomi simili, oppure cognomi
simili ed entrambi nessun nome.

## 4. Tag

Argomenti e tipi di istruzione sono **tag**. Ogni tag ha un nome e un tipo:
**argomento** o **tipo di istruzione**.

I tag formano una gerarchia di specializzazione: un tag può specializzare uno o
più tag, i suoi **super-tag**. I **sotto-tag** di un tag sono i tag che lo
specializzano. Un tag senza super-tag è un **tag principale**. I
**discendenti** di un tag sono i suoi sotto-tag, i sotto-tag dei suoi
sotto-tag, e così via. Un libro **rientra** in un tag se ha quel tag o uno dei
suoi discendenti.

La gerarchia dei tag è **ben formata** se:

- non ci sono cicli: nessun tag è discendente di sé stesso;
- ogni tag è dello stesso tipo dei suoi super-tag;
- tutti i tag hanno nomi diversi.

Tag iniziali (tutti tag principali):

- argomenti: Programmazione, Basi di dati, Reti, Sistemi operativi,
  Architettura degli elaboratori;
- tipi di istruzione: Scuola primaria, Scuola secondaria di primo grado,
  Scuola secondaria di secondo grado, Università.

## 5. Requisiti funzionali

### 5.1 Accesso

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-01 | **Login**<br>Il catalogo si consulta senza login. Gli utenti accedono con username e password. | — |

### 5.2 Consultazione ed esportazione

I **libri selezionati** sono i libri mostrati a schermo. All'inizio sono tutti
i libri, ordinati per titolo in ordine alfabetico; poi sono il risultato delle
ricerche, dei filtri e degli ordinamenti. Ricerca e filtri si combinano: un
libro è selezionato se soddisfa la ricerca e tutti i filtri attivi.

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-02 | **Vedere i libri selezionati**<br>Chiunque, anche senza login, può vedere l'elenco dei libri selezionati, con titolo, autori, anno di pubblicazione, editore e tag di ogni libro. L'elenco mostra tutti i libri selezionati, senza dividerli in pagine. | — |
| RF-03 | **Vedere il dettaglio di un libro**<br>Chiunque, anche senza login, può vedere il dettaglio di uno dei libri selezionati, con tutti i suoi dati: titolo, autori, edizione, anno di pubblicazione, tag, locazione, editore, lingua, ISBN, libro di cui è la traduzione, anni accademici di utilizzo, donatore, note. | — |
| RF-04 | **Cercare per testo**<br>Chiunque, anche senza login, può cercare un testo: i libri selezionati diventano i libri che contengono il testo, ignorando maiuscole e minuscole, in almeno uno dei loro dati: titolo, nome e cognome degli autori, edizione, anno di pubblicazione, nomi dei tag, locazione, editore, lingua, ISBN, titolo del libro di cui è la traduzione, anni accademici di utilizzo, donatore, note. La ricerca si combina con i filtri attivi e mantiene l'ordinamento attivo. | — |
| RF-05 | **Filtrare**<br>Chiunque, anche senza login, può filtrare i libri: i libri selezionati diventano i libri che soddisfano tutti i filtri indicati e la ricerca attiva. I filtri sono:<br>• **tag richiesti**: il libro rientra in ognuno di questi tag, cioè ha il tag o uno dei suoi discendenti;<br>• **tag vietati**: il libro non rientra in nessuno di questi tag, cioè non ha né il tag né uno dei suoi discendenti;<br>• **donatore**: il libro è stato donato da questo donatore;<br>• **anno di pubblicazione**: un singolo anno oppure un intervallo di anni, estremi compresi. Gli anni sono numeri interi da 1 in su; in un intervallo il primo anno non è successivo all'ultimo.<br>Tag richiesti e tag vietati si scelgono tra tutti i tag, di qualunque tipo. Il filtro mantiene l'ordinamento attivo. Togliendo ricerca e filtri, i libri selezionati tornano a essere tutti i libri. | — |
| RF-06 | **Ordinare**<br>Chiunque, anche senza login, può ordinare i libri selezionati, in ordine crescente o decrescente, per: titolo, autori (cognome del primo autore), anno di pubblicazione, editore. | — |
| RF-07 | **Esportare in Excel**<br>Chiunque, anche senza login, può esportare in un file **Excel** tutti i libri selezionati, nell'ordine in cui sono mostrati, con tutti i loro dati: titolo, autori, edizione, anno di pubblicazione, tag, locazione, editore, lingua, ISBN, libro di cui è la traduzione, anni accademici di utilizzo, donatore, note. | — |
| RF-08 | **Esportare in PDF**<br>Chiunque, anche senza login, può esportare in un file **PDF** tutti i libri selezionati, nell'ordine in cui sono mostrati, con tutti i loro dati: titolo, autori, edizione, anno di pubblicazione, tag, locazione, editore, lingua, ISBN, libro di cui è la traduzione, anni accademici di utilizzo, donatore, note. | — |

### 5.3 Libri

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-09 | **Inserire un libro**<br>Un contributore può inserire un libro con i suoi dati: titolo, autori e il loro ordine, edizione, anno di pubblicazione, tag, locazione, editore, lingua; facoltativi ISBN, libro di cui è la traduzione, anni accademici di utilizzo, donatore, note. Autori, editore, donatore e locazione si scelgono tra quelli già presenti; i tag tra i tag esistenti; il libro di cui è la traduzione tra i libri già presenti.<br>Prima di inserire il libro, l'applicazione chiede conferma. | • titolo, autori, edizione, anno di pubblicazione, tag, locazione, editore e lingua non possono mancare;<br>• lo stesso autore non può comparire due volte tra gli autori del libro;<br>• l'edizione è un numero intero da 1 in su;<br>• l'anno di pubblicazione è un numero intero, dal 1940 all'anno in corso;<br>• almeno uno dei tag è di tipo argomento;<br>• l'ISBN, se presente, è valido: 10 o 13 caratteri (trattini e spazi ammessi; nell'ISBN-10 l'ultimo carattere può essere una X) e cifra di controllo corretta. L'ISBN viene salvato sempre nella forma ISBN-13;<br>• il libro non può essere la traduzione di sé stesso, né di un libro che è, direttamente o attraverso altre traduzioni, una sua traduzione;<br>• anni accademici di utilizzo: in un intervallo il primo anno accademico non è successivo all'ultimo; nessun periodo comincia con un anno accademico che finisce prima dell'anno di pubblicazione (per un libro del 2020 il primo anno accademico possibile è il 2019/20); nessun periodo finisce dopo l'anno accademico in corso; i periodi del libro non hanno anni accademici in comune;<br>• se un libro già presente ha lo stesso ISBN, il libro non viene inserito (duplicato certo);<br>• se un libro già presente ha lo stesso titolo, gli stessi autori, la stessa edizione e lo stesso anno di pubblicazione, e almeno uno dei due libri non ha l'ISBN, l'applicazione mostra un avviso e il contributore decide se inserirlo comunque (possibile duplicato). I titoli si confrontano ignorando maiuscole e minuscole, accenti e punteggiatura; l'ordine degli autori non conta. |
| RF-10 | **Modificare un libro**<br>Un contributore può modificare un libro: può cambiarne tutti i dati (titolo, autori e il loro ordine, edizione, anno di pubblicazione, tag, locazione, editore, lingua, ISBN, libro di cui è la traduzione, anni accademici di utilizzo, donatore, note). Autori, editore, donatore e locazione si scelgono tra quelli già presenti; i tag tra i tag esistenti; il libro di cui è la traduzione tra gli altri libri già presenti.<br>Prima di salvare la modifica, l'applicazione chiede conferma. | • titolo, autori, edizione, anno di pubblicazione, tag, locazione, editore e lingua non possono mancare;<br>• lo stesso autore non può comparire due volte tra gli autori del libro;<br>• l'edizione è un numero intero da 1 in su;<br>• l'anno di pubblicazione è un numero intero, dal 1940 all'anno in corso;<br>• almeno uno dei tag è di tipo argomento;<br>• l'ISBN, se presente, è valido: 10 o 13 caratteri (trattini e spazi ammessi; nell'ISBN-10 l'ultimo carattere può essere una X) e cifra di controllo corretta. L'ISBN viene salvato sempre nella forma ISBN-13;<br>• il libro non può essere la traduzione di sé stesso, né di un libro che è, direttamente o attraverso altre traduzioni, una sua traduzione;<br>• anni accademici di utilizzo: in un intervallo il primo anno accademico non è successivo all'ultimo; nessun periodo comincia con un anno accademico che finisce prima dell'anno di pubblicazione (per un libro del 2020 il primo anno accademico possibile è il 2019/20); nessun periodo finisce dopo l'anno accademico in corso; i periodi del libro non hanno anni accademici in comune;<br>• se un altro libro ha lo stesso ISBN, la modifica non viene salvata (duplicato certo);<br>• se un altro libro ha lo stesso titolo, gli stessi autori, la stessa edizione e lo stesso anno di pubblicazione, e almeno uno dei due libri non ha l'ISBN, l'applicazione mostra un avviso e il contributore decide se salvare comunque (possibile duplicato). I titoli si confrontano ignorando maiuscole e minuscole, accenti e punteggiatura; l'ordine degli autori non conta. |
| RF-11 | **Eliminare un libro**<br>Un contributore può eliminare un libro.<br>Prima di eliminare il libro, l'applicazione chiede conferma. | • un libro di cui un altro libro è la traduzione non può essere eliminato. |

### 5.4 Autori

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-12 | **Inserire un autore**<br>Un contributore può inserire un autore, con nome (facoltativo) e cognome.<br>Prima di inserire l'autore, l'applicazione chiede conferma. | • il cognome non può mancare;<br>• se esiste già un autore simile (cognomi simili e nomi simili, oppure cognomi simili ed entrambi senza nome), l'applicazione lo segnala e il contributore decide se inserirlo comunque. |
| RF-13 | **Modificare un autore**<br>Un contributore può modificare il nome e il cognome di un autore.<br>Prima di salvare la modifica, l'applicazione chiede conferma. | • il cognome non può mancare;<br>• se esiste già un altro autore simile (cognomi simili e nomi simili, oppure cognomi simili ed entrambi senza nome), l'applicazione lo segnala e il contributore decide se salvare comunque. |
| RF-14 | **Eliminare un autore**<br>Un contributore può eliminare un autore.<br>Prima di eliminare l'autore, l'applicazione chiede conferma. | • un autore di almeno un libro non può essere eliminato. |

### 5.5 Editori

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-15 | **Inserire un editore**<br>Un contributore può inserire un editore, con il suo nome.<br>Prima di inserire l'editore, l'applicazione chiede conferma. | • il nome non può mancare;<br>• se esiste già un editore con un nome simile, l'applicazione lo segnala e il contributore decide se inserirlo comunque. |
| RF-16 | **Modificare un editore**<br>Un contributore può modificare il nome di un editore.<br>Prima di salvare la modifica, l'applicazione chiede conferma. | • il nome non può mancare;<br>• se esiste già un altro editore con un nome simile, l'applicazione lo segnala e il contributore decide se salvare comunque. |
| RF-17 | **Eliminare un editore**<br>Un contributore può eliminare un editore.<br>Prima di eliminare l'editore, l'applicazione chiede conferma. | • un editore di almeno un libro non può essere eliminato. |

### 5.6 Donatori

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-18 | **Inserire un donatore**<br>Un contributore può inserire un donatore, con il suo nome.<br>Prima di inserire il donatore, l'applicazione chiede conferma. | • il nome non può mancare;<br>• il nome è diverso da quello di tutti gli altri donatori;<br>• se esiste già un donatore con un nome simile, l'applicazione lo segnala e il contributore decide se inserirlo comunque. |
| RF-19 | **Modificare un donatore**<br>Un contributore può modificare il nome di un donatore.<br>Prima di salvare la modifica, l'applicazione chiede conferma. | • il nome non può mancare;<br>• il nome è diverso da quello di tutti gli altri donatori;<br>• se esiste già un altro donatore con un nome simile, l'applicazione lo segnala e il contributore decide se salvare comunque. |
| RF-20 | **Eliminare un donatore**<br>Un contributore può eliminare un donatore.<br>Prima di eliminare il donatore, l'applicazione chiede conferma. | • un donatore che ha donato almeno un libro non può essere eliminato. |

### 5.7 Locazioni

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-21 | **Inserire una locazione**<br>Un contributore può inserire una locazione, con il suo nome.<br>Prima di inserire la locazione, l'applicazione chiede conferma. | • il nome non può mancare;<br>• il nome è diverso da quello di tutte le altre locazioni. |
| RF-22 | **Modificare una locazione**<br>Un contributore può modificare il nome di una locazione.<br>Prima di salvare la modifica, l'applicazione chiede conferma. | • la locazione speciale "non presente al momento" non può essere rinominata;<br>• il nome non può mancare;<br>• il nome è diverso da quello di tutte le altre locazioni. |
| RF-23 | **Eliminare una locazione**<br>Un contributore può eliminare una locazione.<br>Prima di eliminare la locazione, l'applicazione chiede conferma. | • la locazione speciale "non presente al momento" non può essere eliminata;<br>• una locazione in cui si trova almeno un libro non può essere eliminata. |

### 5.8 Tag

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RT-01 | **Aggiungere un tag**<br>Un contributore può aggiungere un tag, indicando il nome, il tipo (argomento o tipo di istruzione) e i super-tag: nessuno (tag principale), uno o più tra i tag esistenti.<br>Prima di aggiungere il tag, l'applicazione chiede conferma. | • il nome non può mancare;<br>• dopo l'aggiunta la gerarchia dei tag è ben formata. |
| RT-02 | **Rinominare un tag**<br>L'amministratore può rinominare un tag.<br>Prima di rinominare il tag, l'applicazione chiede conferma. | • il nome non può mancare;<br>• dopo la modifica la gerarchia dei tag è ben formata. |
| RT-03 | **Cambiare i super-tag di un tag**<br>L'amministratore può cambiare i super-tag di un tag: aggiungerne, toglierne o toglierli tutti, rendendolo un tag principale. I sotto-tag del tag restano invariati.<br>Prima di cambiare i super-tag, l'applicazione chiede conferma. | • dopo la modifica la gerarchia dei tag è ben formata. |
| RT-04 | **Eliminare un tag**<br>L'amministratore può eliminare un tag.<br>Prima di eliminare il tag, l'applicazione chiede conferma. | • un tag assegnato ad almeno un libro non può essere eliminato;<br>• un tag che ha dei sotto-tag non può essere eliminato;<br>• dopo l'eliminazione la gerarchia dei tag è ben formata. |

### 5.9 Utenti e password

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RF-24 | **Creare un contributore**<br>L'amministratore può creare un contributore, con username e password.<br>Prima di creare il contributore, l'applicazione chiede conferma. | • lo username ha da 3 a 50 caratteri e contiene solo lettere senza accenti, numeri, punto, trattino e trattino basso;<br>• lo username è diverso da quello di tutti gli altri utenti; maiuscole e minuscole non contano;<br>• la password ha almeno 8 caratteri e contiene almeno una lettera maiuscola, una minuscola, un numero e un carattere speciale. |
| RF-25 | **Disattivare un contributore**<br>L'amministratore può disattivare un contributore. Un contributore disattivato non può fare il login.<br>Prima di disattivare il contributore, l'applicazione chiede conferma. | — |
| RF-26 | **Riattivare un contributore**<br>L'amministratore può riattivare un contributore disattivato, che può di nuovo fare il login.<br>Prima di riattivare il contributore, l'applicazione chiede conferma. | — |
| RF-27 | **Eliminare un contributore**<br>L'amministratore può eliminare un contributore.<br>Prima di eliminare il contributore, l'applicazione chiede conferma. | — |
| RF-28 | **Cambiare la propria password**<br>Ogni utente può cambiare la propria password.<br>Prima di cambiare la password, l'applicazione chiede conferma. | • la nuova password ha almeno 8 caratteri e contiene almeno una lettera maiuscola, una minuscola, un numero e un carattere speciale;<br>• la nuova password è diversa da quella attuale. |
| RF-29 | **Reimpostare la password di un contributore**<br>L'amministratore può reimpostare la password di un contributore, anche disattivato.<br>Prima di reimpostare la password, l'applicazione chiede conferma. | • la nuova password ha almeno 8 caratteri e contiene almeno una lettera maiuscola, una minuscola, un numero e un carattere speciale. |

## 6. Requisiti non funzionali

| ID | Requisito | Vincoli |
|----|-----------|---------|
| RNF-01 | L'interfaccia è in italiano. | — |
| RNF-02 | Ogni operazione che va a buon fine mostra un messaggio di conferma: login e logout; inserimento, modifica ed eliminazione di libri, autori, editori, donatori e locazioni; operazioni sui tag e sugli utenti; cambio e reimpostazione della password. Ricerca, filtri, ordinamento ed esportazione non mostrano un messaggio di conferma. | — |

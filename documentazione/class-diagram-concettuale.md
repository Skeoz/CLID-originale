# Class diagram concettuale

**Versione 2** (15 ottobre 2026), ricavata da [`requisiti.md`](requisiti.md)
versione 17. Rispetto alla versione 1: valori possibili del ruolo accanto
all'attributo; Tag indicata come astratta con la notazione UML standard.

Il diagramma descrive i **concetti del mondo reale** di cui si occupa il
catalogo, le loro caratteristiche principali e i legami tra loro. Non descrive
come i dati verranno salvati: niente identificativi, tipi di dato, tabelle o
password.

Il diagramma è scritto in Mermaid. Per vederlo su <https://mermaid.live> copia
solo le righe **tra** ```` ```mermaid ```` e ```` ``` ````, a partire da
`classDiagram`.

```mermaid
classDiagram
    direction LR

    class Libro {
        titolo
        anno di pubblicazione
        ISBN [0..1]
        lingua [0..1]
        note [0..1]
    }
    class Autore {
        nome [0..1]
        cognome
    }
    class Editore {
        nome
    }
    class Donatore {
        nome
    }
    class Tag["*Tag* {abstract}"] {
        nome
    }
    class Categoria
    class LivelloDiIstruzione["Livello di istruzione"]
    class Utente {
        username
        ruolo: modificatore, amministratore
        attivo
    }

    Tag <|-- Categoria
    Tag <|-- LivelloDiIstruzione

    Libro "1..*" -- "1..*" Autore : scritto da {ordinati}
    Editore "0..1" -- "1..*" Libro : pubblica
    Donatore "0..1" -- "1..*" Libro : ha donato
    Libro "*" -- "1..*" Categoria : classificato in
    Libro "*" -- "*" LivelloDiIstruzione : adatto a
    Categoria "0..1" -- "*" Categoria : contiene
    LivelloDiIstruzione "0..1" -- "*" LivelloDiIstruzione : contiene
    Utente "1" -- "*" Libro : ha inserito
    Utente "0..1" -- "*" Libro : ha modificato per ultimo
```

![Class diagram concettuale](class-diagram-concettuale.png)

## Come si legge

- Ogni **riquadro** è un concetto (una *classe*); sotto il nome ci sono le sue
  caratteristiche (gli *attributi*). `[0..1]` vuol dire che la caratteristica
  è facoltativa: può mancare.
- Ogni **linea** è un legame (un'*associazione*) tra due concetti, con una
  frase che lo descrive.
- I **numeri alle estremità** di una linea (le *molteplicità*) dicono quanti
  elementi possono essere legati: `1` = esattamente uno, `0..1` = nessuno o
  uno, `1..*` = almeno uno, `*` = quanti si vuole, anche nessuno. Si leggono
  dal lato opposto: "un libro è scritto da `1..*` autori" si legge all'estremità
  vicina ad Autore.
- La **freccia con il triangolo vuoto** indica un caso particolare: una
  Categoria *è un* Tag, un Livello di istruzione *è un* Tag.
- Un nome in *corsivo* con accanto `{abstract}` indica una classe
  **astratta**: un concetto che non esiste da solo, ma solo attraverso i suoi
  casi particolari.

## Le classi

| Classe | Che cos'è | Attributi |
|--------|-----------|-----------|
| **Libro** | Un libro posseduto dalla biblioteca. Esiste una sola copia di ogni libro, quindi un Libro è un oggetto fisico sullo scaffale | Titolo, anno di pubblicazione; facoltativi l'ISBN (i libri più vecchi non ce l'hanno), la lingua (italiano, inglese, francese, tedesco, spagnolo o altro) e le note |
| **Autore** | Una persona, o un ente come Microsoft, che ha scritto almeno un libro del catalogo | Nome (facoltativo: manca per gli enti e per chi è noto con un solo nome) e cognome |
| **Editore** | La casa editrice che ha pubblicato almeno un libro del catalogo | Nome |
| **Donatore** | Chi ha regalato almeno un libro alla biblioteca. Se ne conosce solo il nome, per i ringraziamenti | Nome |
| **Tag** | Un'etichetta per classificare i libri. Non esiste da sola: è sempre una Categoria o un Livello di istruzione (per questo è una classe astratta: nome in corsivo e `{abstract}`) | Nome |
| **Categoria** | Un argomento di informatica (es. Programmazione, Reti) | Il nome, che ha come Tag |
| **Livello di istruzione** | Il tipo di scuola in cui il libro si può usare (es. Scuola primaria, Università) | Il nome, che ha come Tag |
| **Utente** | Una persona registrata che può modificare il catalogo dopo aver fatto l'accesso | Username (il nome con cui accede), ruolo (modificatore o amministratore), se è attivo o disattivato |

Chi consulta il catalogo senza accesso (il **visitatore**) non compare nel
diagramma: l'applicazione non lo registra e non conserva nulla che lo
riguardi.

## Le associazioni

| Associazione | Che cosa dice |
|--------------|---------------|
| Libro **scritto da** Autore | Un libro ha uno o più autori, in un ordine preciso: quello della copertina ({ordinati}). Un autore ha scritto almeno un libro del catalogo: se non ne resta nessuno, l'autore viene tolto dall'elenco |
| Editore **pubblica** Libro | Un libro ha al massimo un editore (può non essere noto). Un editore ha almeno un libro nel catalogo, altrimenti viene tolto dall'elenco |
| Donatore **ha donato** Libro | Un libro è stato donato al massimo da un donatore (o non è stato donato). Un donatore ha donato almeno un libro, altrimenti viene tolto dall'elenco |
| Libro **classificato in** Categoria | Un libro appartiene ad almeno una categoria, anche a più di una. Una categoria può avere quanti libri si vuole, anche nessuno |
| Libro **adatto a** Livello di istruzione | Un libro può essere adatto a nessuno, uno o più livelli. Un livello può avere quanti libri si vuole |
| Categoria **contiene** Categoria | Le categorie formano un albero: una categoria può contenere delle sotto-categorie (es. Programmazione contiene Linguaggio C) e sta al massimo dentro un'altra categoria. Quelle che non stanno dentro nessuna sono le categorie principali |
| Livello di istruzione **contiene** Livello di istruzione | Lo stesso per i livelli (es. Scuola secondaria di secondo grado contiene Liceo). Un livello sta solo dentro un altro livello, mai dentro una categoria |
| Utente **ha inserito** Libro | Ogni libro è stato inserito nel catalogo da un utente; un utente può averne inseriti quanti si vuole |
| Utente **ha modificato per ultimo** Libro | Un libro modificato dopo l'inserimento ricorda chi l'ha modificato l'ultima volta (solo l'ultima: non c'è uno storico delle modifiche). Un libro mai modificato non ha questo legame |

## Regole che il disegno non mostra

Alcune regole del dominio non si vedono nelle linee e nei numeri; sono
descritte in `requisiti.md`:

- un libro non si può inserire due volte: con lo stesso ISBN il salvataggio
  è bloccato; con stesso titolo, stessi autori e stesso anno (e almeno uno dei
  due libri senza ISBN) compare un avviso (CD-04);
- l'anno di pubblicazione va dal 1940 all'anno in corso (CD-02, CD-03);
- un tag non può stare dentro sé stesso né dentro uno dei suoi sotto-tag
  (RT-05);
- deve esserci sempre almeno un utente amministratore attivo (RF-15);
- un utente che ha inserito un libro, o lo ha modificato per ultimo, non si
  può eliminare finché il libro è nel catalogo: si può solo disattivare (RF-17).

"""RF-44: what the application is and what it is for, and what each datum of a book means.
Shown in the window «Informazioni» of every page (base.html)."""

TITLE = "Informazioni su CLID"

# RNF-04: who created the application, the tool it was developed with and the version, in the line at the bottom of
# every page (base.html).
CREATOR = "Peri Andrea"
TOOL = "Claude Code"
VERSION = "1.3"
CREDITS = f"Applicazione creata da {CREATOR} · Sviluppata con {TOOL} · Versione {VERSION}"  # as asked (UI-18)

# UI-17 (asked by the user): the authors, curators and translators are chosen from the list «Professionisti».
_FROM_PROFESSIONALS = " Si scelgono dall'elenco «Professionisti»."

DESCRIPTION = [
    # the first sentence as written by the user (16/11/2026)
    "CLID (Collezione Libri di Informatica per la Didattica) è il catalogo dei libri di informatica di cui "
    "l'università è in possesso e che usa per insegnare la materia.",
    "Serve a trovare i libri e a sapere dove sono: chiunque, anche senza accedere, può cercarli, ordinarli, vederne "
    "tutti i dati ed esportarli in Excel o in PDF. I contributori chiedono di inserire, modificare o eliminare i "
    "libri e i loro dati; le richieste diventano effettive quando l'amministratore le approva.",
]

# All the data a book can have, in the order of the columns of the Excel sheet of the books (section 2.2),
# each with its meaning in simple words.
BOOK_DATA = [
    ("Codice", "il codice che identifica il libro nella biblioteca: una lettera maiuscola e tre cifre, per esempio "
               "A001. Due libri non hanno mai lo stesso codice."),
    ("Titolo", "il titolo del libro."),
    ("Autore(i)", "chi ha scritto il libro; se sono più di uno, nell'ordine in cui compaiono sul libro."
                  + _FROM_PROFESSIONALS),
    ("Curatore(i)", "chi ha curato il libro, cioè ne ha preparato e rivisto i testi, per esempio raccogliendo scritti "
                    "di autori diversi o preparando l'edizione italiana." + _FROM_PROFESSIONALS),
    ("Traduttore(i)", "chi ha tradotto il libro da un'altra lingua." + _FROM_PROFESSIONALS),
    ("Edizione", "il numero dell'edizione: 1 per la prima, 2 per la seconda e così via."),
    ("Anno di pubblicazione", "l'anno in cui questa edizione del libro è stata pubblicata."),
    ("Anno di scrittura", "l'anno in cui il testo è stato scritto, se è noto; può essere precedente all'anno di "
                          "pubblicazione, per esempio in una traduzione."),
    ("Formato", "«stampa» se il libro è di carta, «digitale» se è un file."),
    ("Lingua", "la lingua in cui è scritto il libro."),
    ("ISBN", "il codice internazionale del libro, di 10 o 13 cifre, che di solito si trova sul retro della "
             "copertina."),
    ("Editore", "la casa editrice che ha pubblicato il libro."),
    ("Locazione", "dove si trova il libro, per esempio una sala e uno scaffale della biblioteca; i libri digitali "
                  "sono nell'«Archivio digitale»; «Non presente al momento» vuol dire che ora il libro non c'è, per "
                  "esempio perché è in prestito."),
    ("Argomenti", "gli argomenti di informatica di cui parla il libro, per esempio Programmazione o Basi di dati."),
    ("Tipi di istruzione", "le scuole in cui si può usare il libro, dalla scuola primaria all'università."),
    ("Traduzione di", "il libro del catalogo di cui questo libro è la traduzione, indicato con il suo codice e il "
                      "suo titolo, per esempio «A001 - Titolo»."),
    ("Anni accademici di utilizzo", "gli anni accademici in cui il libro è stato usato nei corsi; un anno accademico "
                                    "va dal 1° novembre al 31 ottobre dell'anno dopo."),
    ("Donatore", "chi ha regalato il libro alla biblioteca."),
    ("Note", "altre informazioni utili sul libro."),
]

"""Export of the selected books: Excel sheet of the books (RF-11) and PDF file (RF-12)."""
import io
import logging
from pathlib import Path

from fpdf import FPDF
from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Font

from clid import clock, entities, rules
from clid.text import format_date

COLUMNS = ["Codice", "Titolo", "Autore(i)", "Curatore(i)", "Traduttore(i)", "Edizione", "Anno di pubblicazione",
           "Anno di scrittura", "Formato", "Lingua", "ISBN", "Editore", "Locazione", "Argomenti", "Tipi di istruzione",
           "Traduzione di", "Anni accademici di utilizzo", "Donatore", "Note"]
logging.getLogger("fontTools").setLevel(logging.ERROR)  # font subsetting notes are not errors

WIDTHS = [8, 40, 35, 25, 25, 10, 12, 12, 10, 10, 20, 20, 25, 25, 25, 20, 25, 20, 30]


def authors_cell(authors):
    """"Cognome, Nome" or "Cognome", then the birth date in brackets, separated by semicolons."""
    parts = []
    for author in authors:
        text = entities.author_name(author)
        if author["birth_date"]:
            text += f" ({format_date(author['birth_date'])})"
        parts.append(text)
    return "; ".join(parts)


def names(items, separator="; "):
    """The names of the curators or translators of a book (in alphabetical order)."""
    return separator.join(item["name"] for item in items)


def tags_cell(book, kind):
    return "; ".join(tag["name"] for tag in book["tags"] if tag["kind"] == kind)


def periods_cell(periods):
    """AAAA/AA or AAAA/AA-AAAA/AA, separated by semicolons."""
    return "; ".join(rules.period_label(period, dash="-") for period in periods)


def excel_row(book):
    return [book["code"], book["title"], authors_cell(book["authors"]), names(book["curators"]),
            names(book["translators"]), book["edition"], book["year"],
            book["written_year"], book["format"], book["language"], book["isbn"], book["publisher_name"],
            book["location_name"], tags_cell(book, "argomento"), tags_cell(book, "tipo di istruzione"),
            book["original_isbn"], periods_cell(book["periods"]), book["donor_name"], book["notes"]]


def excel(books):
    """Bytes of an .xlsx file with one row per book, in the given order."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Libri"
    sheet.append(COLUMNS)
    for cell in sheet[1]:
        cell.font = Font(bold=True)
    for index, width in enumerate(WIDTHS, start=1):
        sheet.column_dimensions[sheet.cell(row=1, column=index).column_letter].width = width
    for row_number, book in enumerate(books, start=2):
        for column, value in enumerate(excel_row(book), start=1):
            cell = sheet.cell(row=row_number, column=column)
            if isinstance(value, str):
                cell.value = ILLEGAL_CHARACTERS_RE.sub("", value)
                cell.data_type = "s"  # a text that starts with "=" must not become a formula
            else:
                cell.value = value
    sheet.freeze_panes = "A2"
    output = io.BytesIO()
    workbook.save(output)
    return output.getvalue()


# --- PDF ----------------------------------------------------------------------------------

_FONT_DIRS = [Path("C:/Windows/Fonts"), Path("/usr/share/fonts/truetype/dejavu")]
_FONT_FILES = [("segoeui.ttf", "segoeuib.ttf"), ("arial.ttf", "arialbd.ttf"), ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf")]


_SIMPLER = str.maketrans({"–": "-", "—": "-", "’": "'", "‘": "'", "“": '"', "”": '"', "…": "...", "−": "-"})


# Colours of the pages of the application (see static/style.css).
_BLUE = (0, 49, 83)
_GOLD = (154, 123, 79)
_TEXT = (34, 38, 41)
_MUTED = (93, 99, 106)
_STRIPE = (243, 238, 230)  # one row out of two in the table of a book
_BORDER = (221, 213, 201)

_LABEL_WIDTH = 42  # mm, names of the data in the table of a book
_LINE = 4.6  # mm, height of a line of text in the table
_PAD = 1.3  # mm, space above and below the text of a line of the table
_PAIRED = {"Curatore(i)", "Traduttore(i)", "Codice", "Edizione", "Anno di pubblicazione", "Anno di scrittura", "ISBN",
           "Lingua", "Formato", "Editore", "Locazione", "Donatore"}


class _Pdf(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.body_font = "Helvetica"
        self.has_unicode_font = False
        for regular, bold in _FONT_FILES:
            for folder in _FONT_DIRS:
                if (folder / regular).exists() and (folder / bold).exists():
                    self.add_font("Testo", "", str(folder / regular))
                    self.add_font("Testo", "B", str(folder / bold))
                    self.body_font, self.has_unicode_font = "Testo", True
                    break
            if self.has_unicode_font:
                break
        self.set_margins(18, 12, 18)
        self.set_auto_page_break(auto=True, margin=18)
        self.content_top = 0  # where the text of a page starts, below the header

    def safe(self, value):
        """Without a Unicode font, common typographic characters are simplified, the others become "?"."""
        value = "" if value is None else str(value)
        if self.has_unicode_font:
            return value
        value = value.translate(_SIMPLER)
        return value.encode("latin-1", "replace").decode("latin-1")

    def header(self):
        self.set_font(self.body_font, "B", 8)
        self.set_text_color(*_BLUE)
        self.cell(0, 5, self.safe("CLID · Collezione Libri di Informatica per la Didattica"))
        line_y = self.get_y() + 6.5
        self.set_draw_color(*_GOLD)
        self.set_line_width(0.4)
        self.line(self.l_margin, line_y, self.w - self.r_margin, line_y)
        self.set_xy(self.l_margin, line_y + 6)
        self.content_top = self.get_y()

    def footer(self):
        self.set_y(-13)
        self.set_font(self.body_font, size=8)
        self.set_text_color(*_MUTED)
        self.cell(0, 5, f"Pagina {self.page_no()} di {{nb}}", align="C")

    def title_block(self, description, count):
        self.set_font(self.body_font, "B", 18)
        self.set_text_color(*_BLUE)
        self.cell(0, 9, "Libri selezionati", new_x="LMARGIN", new_y="NEXT")
        self.set_font(self.body_font, size=9.5)
        self.set_text_color(*_MUTED)
        self.multi_cell(0, 5, self.safe(description), align="L", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 5, self.safe(f"{count} · esportato il {format_date(clock.today())}"),
                  new_x="LMARGIN", new_y="NEXT")
        self.ln(4)

    def _heading(self, number, book, dry_run=False):
        """Number and title (authors, publisher and year are in the table, only once); returns the height."""
        self.set_font(self.body_font, "B", 12.5)
        self.set_text_color(*_BLUE)
        return self.multi_cell(0, 6.5, self.safe(f"{number}. {book['title']}"), align="L", new_x="LMARGIN",
                               new_y="NEXT", dry_run=dry_run, output="HEIGHT")

    def _texts(self, line):
        """Each field of a line of the table: name, value, where it starts and how wide its value is."""
        width = self.epw / len(line)
        return [(label, value, self.l_margin + index * width, width - _LABEL_WIDTH - 3)
                for index, (label, value) in enumerate(line)]

    def _line_height(self, line):
        heights = []
        for label, value, _x, value_width in self._texts(line):
            self.set_font(self.body_font, "B", 8)
            heights.append(self.multi_cell(_LABEL_WIDTH - 3, _LINE, self.safe(label), align="L", dry_run=True,
                                           output="HEIGHT"))
            self.set_font(self.body_font, size=9.5)
            heights.append(self.multi_cell(value_width, _LINE, self.safe(value), align="L", dry_run=True,
                                           output="HEIGHT"))
        return max(heights) + 2 * _PAD

    def _line(self, line, striped):
        height = self._line_height(line)
        if self.get_y() + height > self.page_break_trigger:
            self.add_page()
        top = self.get_y()
        if striped:
            self.set_fill_color(*_STRIPE)
            self.rect(self.l_margin, top, self.epw, height, style="F")
        for label, value, x, value_width in self._texts(line):
            self.set_xy(x + 2, top + _PAD)
            self.set_font(self.body_font, "B", 8)
            self.set_text_color(*_MUTED)
            self.multi_cell(_LABEL_WIDTH - 3, _LINE, self.safe(label), align="L")
            self.set_xy(x + _LABEL_WIDTH, top + _PAD)
            self.set_font(self.body_font, size=9.5)
            self.set_text_color(*_TEXT)
            self.multi_cell(value_width, _LINE, self.safe(value), align="L")
        self.set_xy(self.l_margin, top + height)

    def book(self, number, book):
        """A book that fits in a page is never divided between two pages."""
        lines = pdf_lines(pdf_rows(book))
        height = self._heading(number, book, dry_run=True) + 2 + sum(self._line_height(line) for line in lines)
        if self.get_y() + height > self.page_break_trigger and self.get_y() > self.content_top:
            self.add_page()
        self._heading(number, book)
        self.ln(2)
        for index, line in enumerate(lines):
            self._line(line, striped=index % 2 == 0)
        self.set_draw_color(*_BORDER)
        self.set_line_width(0.3)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(8)


def pdf_rows(book):
    """Names and values of the data of a book, without the empty ones."""
    rows = [("Autore(i)", "; ".join(entities.author_label(a) for a in book["authors"])),
            ("Curatore(i)", names(book["curators"], ", ")), ("Traduttore(i)", names(book["translators"], ", ")),
            ("Codice", book["code"]),
            ("Edizione", book["edition"]), ("Anno di pubblicazione", book["year"]),
            ("Anno di scrittura", book["written_year"]), ("ISBN", book["isbn"]), ("Lingua", book["language"]),
            ("Formato", book["format"]),
            ("Editore", book["publisher_name"]), ("Locazione", book["location_name"]),
            ("Donatore", book["donor_name"]), ("Traduzione di", book["original_title"]),
            ("Argomenti", tags_cell(book, "argomento").replace("; ", ", ")),
            ("Tipi di istruzione", tags_cell(book, "tipo di istruzione").replace("; ", ", ")),
            ("Anni accademici di utilizzo", ", ".join(rules.period_label(p) for p in book["periods"])),
            ("Note", book["notes"])]
    return [(label, str(value).strip()) for label, value in rows if value is not None and str(value).strip()]


def pdf_lines(rows):
    """Lines of the table of a book: the short data two by two, the others alone."""
    lines = []
    for label, value in rows:
        if label in _PAIRED and lines and len(lines[-1]) == 1 and lines[-1][0][0] in _PAIRED:
            lines[-1].append((label, value))
        else:
            lines.append([(label, value)])
    return lines


def pdf(books, description):
    """Bytes of a PDF file with all the data of the books, in the given order."""
    document = _Pdf()
    document.set_title("CLID - Libri selezionati")
    document.add_page()
    document.title_block(description, f"{len(books)} {'libro' if len(books) == 1 else 'libri'}")
    for number, book in enumerate(books, start=1):
        document.book(number, book)
    return bytes(document.output())

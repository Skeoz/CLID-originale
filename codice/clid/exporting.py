"""Export of the selected books: Excel sheet of the books (RF-10) and PDF file (RF-11)."""
import io
import logging
from pathlib import Path

from fpdf import FPDF
from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Font

from clid import clock, entities, rules
from clid.text import format_date

COLUMNS = ["Titolo", "Autori", "Edizione", "Anno di pubblicazione", "Formato", "Lingua", "ISBN", "Editore",
           "Locazione", "Argomenti", "Tipi di istruzione", "Traduzione di", "Anni accademici di utilizzo",
           "Donatore", "Note"]
logging.getLogger("fontTools").setLevel(logging.ERROR)  # font subsetting notes are not errors

WIDTHS = [40, 35, 10, 12, 10, 10, 20, 20, 25, 25, 25, 20, 25, 20, 30]


def authors_cell(authors):
    """"Cognome, Nome" or "Cognome", then the birth date in brackets, separated by semicolons."""
    parts = []
    for author in authors:
        text = entities.author_name(author)
        if author["birth_date"]:
            text += f" ({format_date(author['birth_date'])})"
        parts.append(text)
    return "; ".join(parts)


def tags_cell(book, kind):
    return "; ".join(tag["name"] for tag in book["tags"] if tag["kind"] == kind)


def periods_cell(periods):
    """AAAA/AA or AAAA/AA-AAAA/AA, separated by semicolons."""
    return "; ".join(rules.period_label(period, dash="-") for period in periods)


def excel_row(book):
    return [book["title"], authors_cell(book["authors"]), book["edition"], book["year"], book["format"],
            book["language"], book["isbn"], book["publisher_name"], book["location_name"],
            tags_cell(book, "argomento"), tags_cell(book, "tipo di istruzione"), book["original_isbn"],
            periods_cell(book["periods"]), book["donor_name"], book["notes"]]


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
        self.set_auto_page_break(auto=True, margin=15)
        self.set_margins(15, 15, 15)

    def safe(self, value):
        """Without a Unicode font, common typographic characters are simplified, the others become "?"."""
        value = "" if value is None else str(value)
        if self.has_unicode_font:
            return value
        value = value.translate(_SIMPLER)
        return value.encode("latin-1", "replace").decode("latin-1")

    def footer(self):
        self.set_y(-12)
        self.set_font(self.body_font, size=8)
        self.set_text_color(110)
        self.cell(0, 5, self.safe(f"CLID — pagina {self.page_no()} di {{nb}}"), align="C")


def pdf_rows(book):
    return [("Autori", ", ".join(entities.author_label(a) for a in book["authors"])),
            ("Edizione", book["edition"]), ("Anno di pubblicazione", book["year"]),
            ("Editore", book["publisher_name"]), ("ISBN", book["isbn"] or "—"),
            ("Lingua", book["language"]), ("Formato", book["format"]), ("Locazione", book["location_name"]),
            ("Donatore", book["donor_name"] or "—"), ("Traduzione di", book["original_title"] or "—"),
            ("Argomenti", tags_cell(book, "argomento").replace("; ", ", ") or "—"),
            ("Tipi di istruzione", tags_cell(book, "tipo di istruzione").replace("; ", ", ") or "—"),
            ("Anni accademici di utilizzo", ", ".join(rules.period_label(p) for p in book["periods"]) or "—"),
            ("Note", book["notes"] or "—")]


def pdf(books, description):
    """Bytes of a PDF file with all the data of the books, in the given order."""
    document = _Pdf()
    document.set_title("CLID - Libri selezionati")
    document.add_page()
    document.set_font(document.body_font, "B", 16)
    document.set_text_color(0, 49, 83)
    document.cell(0, 9, document.safe("CLID — Libri selezionati"), new_x="LMARGIN", new_y="NEXT")
    document.set_font(document.body_font, size=9)
    document.set_text_color(80)
    count = f"{len(books)} {'libro' if len(books) == 1 else 'libri'}"
    document.multi_cell(0, 5, document.safe(f"{description} · {count} · esportato il {format_date(clock.today())}"),
                        new_x="LMARGIN", new_y="NEXT")
    for number, book in enumerate(books, start=1):
        document.ln(4)
        document.set_draw_color(154, 123, 79)
        document.line(document.l_margin, document.get_y(), document.w - document.r_margin, document.get_y())
        document.ln(2)
        document.set_font(document.body_font, "B", 12)
        document.set_text_color(0, 49, 83)
        document.multi_cell(0, 6, document.safe(f"{number}. {book['title']}"), new_x="LMARGIN", new_y="NEXT")
        document.set_text_color(34, 38, 41)
        for label, value in pdf_rows(book):
            document.set_font(document.body_font, "B", 9)
            document.cell(48, 5, document.safe(label))
            document.set_font(document.body_font, size=9)
            document.multi_cell(0, 5, document.safe(value), new_x="LMARGIN", new_y="NEXT")
    return bytes(document.output())

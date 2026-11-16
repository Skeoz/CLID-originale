"""Helpers for the tests: a browser that sends forms like a user does, and access to the test database."""
import html
import json
import re

from clid import books, db

ADMIN_PASSWORD = "Admin.Pass1"
SAMPLE_PASSWORD = "Prova.2026"


def page_text(response):
    """The text a user reads on the page (without tags, scripts, styles and templates)."""
    body = response.get_data(as_text=True)
    body = re.sub(r"<(script|style|template)\b.*?</\1>", " ", body, flags=re.S)
    body = info_window_removed(body)
    body = re.sub(r'<span class="plural">\(i\)</span>', "(i)", body)  # «Autore(i)»: one word on the screen
    body = re.sub(r"<[^>]+>", " ", body)
    return " ".join(html.unescape(body).split())


INFO_WINDOW = re.compile(r'<dialog class="modal modal-info" id="info".*?</dialog>', re.S)


def info_window_removed(html_text):
    """The window «Informazioni» (RF-44) is in every page, but closed: the user reads it only after pressing «i»."""
    return INFO_WINDOW.sub(" ", html_text)


def titles(response):
    """Titles in the table of the selected books, in their order."""
    found = re.findall(r'<td class="title-cell"><a [^>]*>(.*?)</a>', response.get_data(as_text=True))
    return [html.unescape(title) for title in found]


class Browser:
    def __init__(self, app):
        self.client = app.test_client()

    def get(self, url, follow=True):
        return self.client.get(url, follow_redirects=follow)

    def text(self, url):
        return page_text(self.get(url))

    def csrf(self):
        with self.client.session_transaction() as session:
            session.setdefault("csrf", "token-dei-test")
            return session["csrf"]

    def post(self, url, data=None, follow=True, **kwargs):
        fields = dict(data or {})
        fields["csrf_token"] = self.csrf()
        return self.client.post(url, data=fields, follow_redirects=follow, **kwargs)

    def login(self, username, password=None):
        if password is None:
            password = ADMIN_PASSWORD if username == "admin" else SAMPLE_PASSWORD
        return self.post("/accedi", {"username": username, "password": password})

    def logout(self):
        return self.post("/esci")


class Data:
    """Reads the database of a test: ids of the sample data and results of the operations."""

    def __init__(self, app):
        self.path = app.config["DATABASE"]

    def all(self, sql, *params):
        connection = db.connect(self.path)
        try:
            return connection.execute(sql, params).fetchall()
        finally:
            connection.close()

    def value(self, sql, *params):
        rows = self.all(sql, *params)
        return rows[0][0] if rows else None

    def book(self, title):
        return self.value("SELECT id FROM books WHERE title = ?", title)

    def author(self, last_name, first_name=None):
        return self.value("SELECT id FROM authors WHERE last_name = ? AND COALESCE(first_name, '') = ?",
                          last_name, first_name or "")

    def tag(self, name):
        return self.value("SELECT id FROM tags WHERE name = ?", name)

    def publisher(self, name):
        return self.value("SELECT id FROM publishers WHERE name = ?", name)

    def donor(self, name):
        return self.value("SELECT id FROM donors WHERE name = ?", name)

    def curator(self, name):
        return self.value("SELECT id FROM curators WHERE name = ?", name)

    def translator(self, name):
        return self.value("SELECT id FROM translators WHERE name = ?", name)

    def location(self, name):
        return self.value("SELECT id FROM locations WHERE name = ?", name)

    def user(self, username):
        return self.value("SELECT id FROM users WHERE username = ?", username)

    def count(self, table, where="1 = 1", *params):
        return self.value(f"SELECT COUNT(*) FROM {table} WHERE {where}", *params)

    def request_id(self, name, status="pending"):
        return self.value("SELECT id FROM requests WHERE name = ? AND status = ? ORDER BY id DESC", name, status)

    def request_data(self, request_id):
        return json.loads(self.value("SELECT data FROM requests WHERE id = ?", request_id))

    def book_data(self, book_id):
        connection = db.connect(self.path)
        try:
            return books.load_data(connection, book_id)
        finally:
            connection.close()

    def book_form(self, book_id, **changes):
        """The fields of the book form, filled with the data of a saved book."""
        data = self.book_data(book_id)
        form = {"code": data["code"] or "", "title": data["title"], "author": data["authors"],
                "curator": data["curators"], "translator": data["translators"], "edition": str(data["edition"]), "year": str(data["year"]),
                "written_year": str(data["written_year"] or ""), "isbn": data["isbn"] or "", "language": data["language"],
                "format": data["format"], "publisher": data["publisher"], "location": data["location"],
                "donor": data["donor"] or "", "original": data["original"] or "", "tag": data["tags"],
                "period_first": [first for first, _ in data["periods"]],
                "period_last": [last for _, last in data["periods"]], "notes": data["notes"] or ""}
        form.update(changes)
        return form

    def new_book_form(self, **changes):
        """The example of the mockups: «Python Crash Course», already in the catalogue without ISBN, with the code
        suggested for the sample data."""
        form = {"code": "A015", "title": "Python Crash Course", "author": [self.author("Matthes", "Eric")], "edition": "3",
                "year": "2023", "written_year": "", "isbn": "978-1-7185-0270-3", "language": "inglese", "format": "stampa",
                "publisher": self.publisher("No Starch Press"), "location": self.location("Sala lettura, scaffale A2"),
                "donor": "", "original": "",
                "tag": [self.tag("Python"), self.tag("Liceo scientifico"), self.tag("Laurea triennale")],
                "period_first": ["2024"], "period_last": ["2025"], "notes": ""}
        form.update(changes)
        return form

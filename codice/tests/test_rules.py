"""Unit tests of the rules of the requirements (sections 2.1-2.4)."""
from datetime import date

import pytest

from clid import clock, rules, tags
from clid.text import similar_key, title_key


@pytest.mark.parametrize("isbn", ["978-1-7185-0270-3", "9781718502703", "0-13-110362-8", "013937681X",
                                  "0 13 937681 x", "978 0 262 03384 8"])
def test_isbn_validi(isbn):
    assert rules.isbn_error(isbn) is None


@pytest.mark.parametrize("isbn, message", [
    ("978-1-7185-0270-4", "cifra di controllo"),
    ("0-13-110362-9", "cifra di controllo"),
    ("978-1-7185-0270", "10 o 13 caratteri"),
    ("97817185027031", "10 o 13 caratteri"),
    ("978-1-7185-027X-3", "solo cifre"),
    ("isbn 9781718502703", "solo cifre"),
])
def test_isbn_non_validi(isbn, message):
    assert message in rules.isbn_error(isbn)


def test_isbn_salvato_come_isbn13():
    assert rules.normalize_isbn("0-13-110362-8") == "978-0-13-110362-7"
    assert rules.normalize_isbn("0131103628") == "9780131103627"
    assert rules.normalize_isbn("0 13 937681 x") == "978-0-13-937681-8"
    assert rules.normalize_isbn("978-1-7185-0270-3") == "978-1-7185-0270-3"
    assert rules.normalize_isbn(" 978 1 7185 0270 3 ") == "978-1-7185-0270-3"


def test_username():
    assert rules.username_error("giulia.bianchi") is None
    assert rules.username_error("a_b-c.9") is None
    assert "da 3 a 50" in rules.username_error("ab")
    assert "da 3 a 50" in rules.username_error("a" * 51)
    assert rules.username_error("a" * 50) is None
    assert "solo lettere senza accenti" in rules.username_error("giulià")
    assert "solo lettere senza accenti" in rules.username_error("giulia bianchi")


def test_email():
    assert rules.email_error("nome@dominio.it") is None
    assert rules.email_error("a.b@c.d.e") is None
    for wrong in ("nome@dominio", "nomedominio.it", "@dominio.it", "nome@.it", "nome@dominio.", "a b@c.it"):
        assert rules.email_error(wrong) is not None, wrong


def test_password():
    assert rules.password_error("Prova.2026") is None
    for wrong in ("Pr.2026", "prova.2026", "PROVA.2026", "Prova.abcd", "Prova2026x", "Prova 2026"):
        assert rules.password_error(wrong) is not None, wrong


@pytest.mark.parametrize("today, academic_year", [
    (date(2026, 10, 31), 2025), (date(2026, 11, 1), 2026), (date(2027, 1, 15), 2026), (date(2026, 10, 27), 2025)])
def test_anno_accademico_in_corso(monkeypatch, today, academic_year):
    monkeypatch.setattr(clock, "today", lambda: today)
    assert rules.current_academic_year() == academic_year


def test_etichette_anni_accademici():
    assert rules.academic_year_label(2023) == "2023/24"
    assert rules.academic_year_label(1999) == "1999/00"
    assert rules.period_label((2019, 2022)) == "2019/20–2022/23"
    assert rules.period_label((2024, 2024), dash="-") == "2024/25"
    choices = rules.academic_year_choices()
    assert choices[0] == (1942, "1942/43") and choices[-1] == (2025, "2025/26")


def test_periodi():
    assert rules.period_errors([[2019, 2022], [2024, 2025]], 2004) == []
    assert rules.period_errors([[2023, 2023]], 2024) == []  # 2023/24 ends in 2024
    assert "deve finire nell'anno di pubblicazione" in rules.period_errors([[2022, 2023]], 2024)[0]
    assert "successivo all'ultimo" in rules.period_errors([[2024, 2023]], 2020)[0]
    assert "dopo l'anno accademico in corso" in rules.period_errors([[2024, 2026]], 2020)[0]
    assert "sovrapporsi" in rules.period_errors([[2019, 2021], [2021, 2023]], 2010)[0]
    assert rules.period_errors([[2019, 2020], [2021, 2023]], 2010) == []
    assert "1942/43" in rules.period_errors([[1941, 1950]], None)[0]


def test_titoli_e_nomi_simili():
    assert title_key("JavaScript: The Good Parts!") == title_key("javascript the good parts")
    assert title_key("Perché l'informatica") == title_key("perche linformatica")
    assert title_key("Python Crash Course") != title_key("Python Crash Course 2")
    assert similar_key("O'Reilly Media") == similar_key("oreilly media") == similar_key("O REILLY MEDIA")
    assert similar_key("Università") == similar_key("universita")
    assert similar_key("C++") != similar_key("C")


def test_gerarchia_dei_tag():
    hierarchy = tags.Hierarchy(
        {1: {"id": 1, "name": "A", "kind": "argomento"}, 2: {"id": 2, "name": "B", "kind": "argomento"},
         3: {"id": 3, "name": "C", "kind": "argomento"}, 4: {"id": 4, "name": "U", "kind": "tipo di istruzione"}},
        {2: {1}, 3: {2, 1}})
    assert hierarchy.descendants(1) == {2, 3}
    assert hierarchy.covered(2) == {2, 3}
    assert hierarchy.errors() == []
    assert "discendente di sé stesso" in hierarchy.changed(1, parents=[3]).errors()[0]
    assert "dello stesso tipo" in hierarchy.changed(4, parents=[1]).errors()[0]
    assert "nome «A»" in hierarchy.changed(tags.NEW_TAG, name="A", kind="argomento", parents=[]).errors()[0]
    forest = hierarchy.forest()
    names = [node["name"] for node in forest["argomento"]]
    assert names == ["A"]
    under_a = forest["argomento"][0]["children"]
    assert [node["name"] for node in under_a] == ["B", "C"]
    assert under_a[1]["also_under"] == ["B"]

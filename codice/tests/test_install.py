"""Installation: initialize.py creates the database with the administrator (and the sample data if asked)."""
import initialize
import start
from clid import db


def answers(monkeypatch, passwords, replies):
    passwords, replies = iter(passwords), iter(replies)
    monkeypatch.setattr(initialize.getpass, "getpass", lambda prompt="": next(passwords))
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_inizializzazione(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(initialize, "INSTANCE_DIR", tmp_path)
    monkeypatch.setattr(initialize, "DATABASE", tmp_path / "clid.sqlite3")
    answers(monkeypatch, ["debole", "Admin.Pass1", "Admin.Pass1"], ["s"])
    assert initialize.main() == 0
    assert "La password deve avere almeno 8 caratteri" in capsys.readouterr().out
    connection = db.connect(tmp_path / "clid.sqlite3")
    assert connection.execute("SELECT username FROM users WHERE role = 'amministratore'").fetchone()[0] == "admin"
    assert connection.execute("SELECT COUNT(*) FROM books").fetchone()[0] == 14
    assert connection.execute("SELECT special FROM locations WHERE name = 'non presente al momento'").fetchone()[0]
    assert connection.execute("SELECT special FROM locations WHERE name = 'Archivio digitale'").fetchone()[0]
    connection.close()

    # a second installation keeps a copy of the database and starts empty (without sample data)
    answers(monkeypatch, ["Admin.Pass2", "Admin.Pass2"], ["SI", "n"])
    assert initialize.main() == 0
    assert len(list(tmp_path.glob("clid-copia-*.sqlite3"))) == 1
    connection = db.connect(tmp_path / "clid.sqlite3")
    assert connection.execute("SELECT COUNT(*) FROM books").fetchone()[0] == 0
    assert connection.execute("SELECT COUNT(*) FROM tags").fetchone()[0] == 9  # the initial tags
    assert [tuple(row) for row in connection.execute("SELECT name, special FROM locations ORDER BY id")] == [
        ("non presente al momento", 1), ("Archivio digitale", 1)]  # the special locations
    connection.close()

    # without SI nothing changes
    answers(monkeypatch, [], [""])
    assert initialize.main() == 1
    assert len(list(tmp_path.glob("clid-copia-*.sqlite3"))) == 1


def test_avvio_senza_database(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(start, "INSTANCE_DIR", tmp_path)
    assert start.main() == 1
    assert "python initialize.py" in capsys.readouterr().out

"""Publishing: make_zip.py creates the zip for PythonAnywhere with the code and without the data."""
import zipfile

import make_zip


def test_zip_senza_dati(tmp_path):
    code = tmp_path / "codice"
    for name in ["wsgi.py", "clid/__init__.py", "clid/templates/base.html", "esempi/libri.xlsx",
                 "instance/clid.sqlite3", "instance/secret_key", "__pycache__/wsgi.cpython-313.pyc",
                 "clid/__pycache__/x.pyc", ".pytest_cache/v/cache", "clid/old.pyc"]:
        (code / name).parent.mkdir(parents=True, exist_ok=True)
        (code / name).write_text("x", encoding="utf-8")
    target = tmp_path / "CLID-codice.zip"
    target.write_text("vecchio zip", encoding="utf-8")

    assert make_zip.build_zip(code, target) == 4
    with zipfile.ZipFile(target) as archive:
        assert sorted(archive.namelist()) == [
            "codice/clid/__init__.py", "codice/clid/templates/base.html",
            "codice/esempi/libri.xlsx", "codice/wsgi.py"]
    assert not (tmp_path / "CLID-codice.zip.tmp").exists()


def test_zip_del_codice_vero(tmp_path):
    """The real code: everything needed by PythonAnywhere is there, the database is not."""
    target = tmp_path / "CLID-codice.zip"
    make_zip.build_zip(make_zip.CODE_DIR, target)
    with zipfile.ZipFile(target) as archive:
        names = archive.namelist()
        assert archive.testzip() is None
    for needed in ["codice/wsgi.py", "codice/initialize.py", "codice/requirements.txt", "codice/clid/__init__.py"]:
        assert needed in names
    assert all(name.startswith("codice/") and "\\" not in name for name in names)
    assert not any("/instance/" in name or "__pycache__" in name or name.endswith(".pyc") for name in names)

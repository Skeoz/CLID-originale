"""Every test starts from a fresh copy of the sample data, with today fixed at 27/10/2026
(the date of the mockups: the academic year in progress is 2025/26)."""
import shutil
from datetime import date, datetime

import pytest

import clid
from clid import clock, create_app, db, sample_data, users
from clid.views import auth
from helpers import ADMIN_PASSWORD, Browser, Data

TODAY = date(2026, 10, 27)


@pytest.fixture(autouse=True)
def own_instance_folder(monkeypatch, tmp_path):
    """No test opens the database or the secret key of the real installation (the folder codice/instance)."""
    monkeypatch.setattr(clid, "INSTANCE_DIR", tmp_path / "instance")


@pytest.fixture(autouse=True)
def fixed_today(monkeypatch):
    monkeypatch.setattr(clock, "today", lambda: TODAY)
    monkeypatch.setattr(clock, "now", lambda: datetime(2026, 10, 27, 12, 0))


@pytest.fixture(scope="session")
def sample_database(tmp_path_factory):
    """The sample database, created once; each test works on its own copy."""
    users.HASH_METHOD = "pbkdf2:sha256:1000"  # quick password hashes, only for the tests
    path = tmp_path_factory.mktemp("sample") / "clid.sqlite3"
    db.create_database(path, ADMIN_PASSWORD)
    connection = db.connect(path)
    real_today = clock.today
    clock.today = lambda: TODAY  # the dates of the sample requests are those of the mockups
    try:
        sample_data.load(connection)
    finally:
        clock.today = real_today
        connection.close()
    return path


@pytest.fixture
def app(sample_database, tmp_path):
    path = tmp_path / "clid.sqlite3"
    shutil.copy(sample_database, path)
    application = create_app({"DATABASE": str(path), "SECRET_KEY": "chiave-dei-test", "TESTING": True})
    application.instance_path = str(tmp_path)
    auth.limiter.failures.clear()
    return application


@pytest.fixture
def browser(app):
    return Browser(app)


@pytest.fixture
def other_browser(app):
    """A second user, at the same time."""
    return Browser(app)


@pytest.fixture
def data(app):
    return Data(app)

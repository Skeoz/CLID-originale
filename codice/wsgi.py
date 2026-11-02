"""Entry point for hosting services that run WSGI applications (for example PythonAnywhere).
The database is created first with: python initialize.py"""
from clid import create_app

application = create_app({"BEHIND_PROXY": True})

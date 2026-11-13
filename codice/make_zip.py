"""Creates CLID-codice.zip with the code to upload to PythonAnywhere.

Run it from the folder codice:   python make_zip.py

The zip is written next to the folder codice and contains only the code: the folder
instance (database, secret key, uploaded files) and the Python caches are left out,
so the data of the published site are never overwritten.
"""
import sys
import zipfile
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
ZIP_PATH = CODE_DIR.parent / "CLID-codice.zip"
EXCLUDED_DIRS = {"instance", "__pycache__", ".pytest_cache"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}


def code_files(code_dir):
    """The files to publish, as paths relative to code_dir, in a stable order."""
    files = []
    for path in sorted(code_dir.rglob("*")):
        relative = path.relative_to(code_dir)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if path.is_file() and path.suffix not in EXCLUDED_SUFFIXES:
            files.append(relative)
    return files


def build_zip(code_dir, zip_path):
    """Writes the zip (entries start with codice/ and use '/', as unzip on Linux expects)."""
    files = code_files(code_dir)
    temporary = zip_path.with_name(zip_path.name + ".tmp")
    with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as archive:
        for relative in files:
            archive.write(code_dir / relative, "codice/" + relative.as_posix())
    temporary.replace(zip_path)  # an old zip is replaced only when the new one is complete
    return len(files)


def main():
    count = build_zip(CODE_DIR, ZIP_PATH)
    size_kb = round(ZIP_PATH.stat().st_size / 1024)
    print(f"Creato {ZIP_PATH}")
    print(f"Contiene {count} file ({size_kb} KB), senza il database.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

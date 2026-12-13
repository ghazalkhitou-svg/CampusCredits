"""Accés a la base de dades SQLite de CampusCredits."""

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_BD_PER_DEFECTE = BASE_DIR / "data" / "campuscredits.db"

ESQUEMA_ACTIVITATS = """
CREATE TABLE IF NOT EXISTS activitats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    categoria TEXT NOT NULL,
    data DATE NOT NULL,
    credits INTEGER NOT NULL,
    estat TEXT NOT NULL
)
"""


def obtenir_connexio(ruta_bd=None):
    """Retorna una connexió SQLite, creant el directori si cal."""
    ruta = Path(ruta_bd) if ruta_bd is not None else RUTA_BD_PER_DEFECTE
    ruta.parent.mkdir(parents=True, exist_ok=True)
    connexio = sqlite3.connect(ruta)
    connexio.row_factory = sqlite3.Row
    return connexio


def inicialitzar_bd(ruta_bd=None):
    """Crea la base de dades i la taula d'activitats si no existeixen."""
    with obtenir_connexio(ruta_bd) as connexio:
        connexio.execute(ESQUEMA_ACTIVITATS)


if __name__ == "__main__":
    inicialitzar_bd()
    print(f"Base de dades inicialitzada a {RUTA_BD_PER_DEFECTE}")

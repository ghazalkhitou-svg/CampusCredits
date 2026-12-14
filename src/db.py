"""Accés a la base de dades SQLite de CampusCredits."""

import sqlite3
from contextlib import closing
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

ESQUEMA_OBJECTIU = """
CREATE TABLE IF NOT EXISTS objectiu (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    creditsObjectiu INTEGER NOT NULL DEFAULT 0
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
    """Crea la base de dades i les taules necessàries si no existeixen."""
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        connexio.execute(ESQUEMA_ACTIVITATS)
        connexio.execute(ESQUEMA_OBJECTIU)
        connexio.execute(
            "INSERT OR IGNORE INTO objectiu (id, creditsObjectiu) VALUES (1, 0)"
        )
        connexio.commit()


def obtenir_objectiu(ruta_bd=None):
    """Retorna l'objectiu de crèdits (0 si no n'hi ha registre)."""
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        fila = connexio.execute(
            "SELECT creditsObjectiu FROM objectiu WHERE id = 1"
        ).fetchone()
        if fila is None:
            return 0
        return fila["creditsObjectiu"]


def desar_objectiu(credits_objectiu, ruta_bd=None):
    """Desa l'objectiu de crèdits. Rebutja valors negatius."""
    if int(credits_objectiu) < 0:
        raise ValueError("Els crèdits de l'objectiu han de ser positius o zero")

    with closing(obtenir_connexio(ruta_bd)) as connexio:
        connexio.execute(
            "INSERT INTO objectiu (id, creditsObjectiu) VALUES (1, ?) "
            "ON CONFLICT(id) DO UPDATE SET creditsObjectiu = excluded.creditsObjectiu",
            (int(credits_objectiu),),
        )
        connexio.commit()


def calcular_credits_reconeguts(ruta_bd=None):
    """Retorna la suma de crèdits de les activitats reconegudes."""
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        fila = connexio.execute(
            "SELECT COALESCE(SUM(credits), 0) AS total "
            "FROM activitats WHERE estat = 'reconegut'"
        ).fetchone()
        return fila["total"]


def calcular_credits_pendents(ruta_bd=None):
    """Retorna la suma de crèdits de les activitats pendents."""
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        fila = connexio.execute(
            "SELECT COALESCE(SUM(credits), 0) AS total "
            "FROM activitats WHERE estat = 'pendent'"
        ).fetchone()
        return fila["total"]


def calcular_credits_falten(ruta_bd=None):
    """Retorna els crèdits que falten per assolir l'objectiu (mínim 0)."""
    objectiu = obtenir_objectiu(ruta_bd)
    reconeguts = calcular_credits_reconeguts(ruta_bd)
    falten = objectiu - reconeguts
    if falten < 0:
        return 0
    return falten


def calcular_percentatge_objectiu(ruta_bd=None):
    """Retorna el percentatge de crèdits reconeguts respecte l'objectiu."""
    objectiu = obtenir_objectiu(ruta_bd)
    if objectiu == 0:
        return 100.0

    reconeguts = calcular_credits_reconeguts(ruta_bd)
    percentatge = (reconeguts / objectiu) * 100
    if percentatge > 100:
        return 100.0
    return round(percentatge, 1)


def obtenir_activitat(id_activitat, ruta_bd=None):
    """Retorna l'activitat amb l'id indicat o None si no existeix."""
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        return connexio.execute(
            "SELECT id, nom, categoria, data, credits, estat "
            "FROM activitats WHERE id = ?",
            (id_activitat,),
        ).fetchone()


def obtenir_activitats(ruta_bd=None):
    """Retorna totes les activitats ordenades per id."""
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        return connexio.execute(
            "SELECT id, nom, categoria, data, credits, estat "
            "FROM activitats ORDER BY id"
        ).fetchall()


def eliminar_activitat(id_activitat, ruta_bd=None):
    """Elimina l'activitat amb l'id indicat.

    Retorna True si s'ha eliminat alguna fila i False si l'id no existeix.
    """
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        cursor = connexio.execute(
            "DELETE FROM activitats WHERE id = ?", (id_activitat,)
        )
        connexio.commit()
        return cursor.rowcount > 0


def actualitzar_activitat(
    id_activitat, nom, categoria, data, credits, estat, ruta_bd=None
):
    """Actualitza una activitat sense modificar-ne l'id.

    Retorna True si s'ha actualitzat alguna fila i False si l'id no existeix.
    """
    with closing(obtenir_connexio(ruta_bd)) as connexio:
        cursor = connexio.execute(
            "UPDATE activitats "
            "SET nom = ?, categoria = ?, data = ?, credits = ?, estat = ? "
            "WHERE id = ?",
            (nom, categoria, data, credits, estat, id_activitat),
        )
        connexio.commit()
        return cursor.rowcount > 0


if __name__ == "__main__":
    inicialitzar_bd()
    print(f"Base de dades inicialitzada a {RUTA_BD_PER_DEFECTE}")

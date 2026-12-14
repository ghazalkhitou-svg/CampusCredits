"""Tests de l'objectiu de crèdits."""

from src import db
from src.app import crear_app


def test_gs15_objectiu_per_defecte(tmp_path):
    """GS-15: si no s'ha fixat objectiu, l'objectiu és 0 crèdits."""
    ruta_bd = tmp_path / "campuscredits.db"
    crear_app(ruta_bd)

    assert db.obtenir_objectiu(ruta_bd) == 0

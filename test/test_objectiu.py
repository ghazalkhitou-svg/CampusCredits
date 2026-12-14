"""Tests de l'objectiu de crèdits."""

import pytest

from src import db
from src.app import crear_app


def test_gs15_objectiu_per_defecte(tmp_path):
    """GS-15: si no s'ha fixat objectiu, l'objectiu és 0 crèdits."""
    ruta_bd = tmp_path / "campuscredits.db"
    crear_app(ruta_bd)

    assert db.obtenir_objectiu(ruta_bd) == 0


def test_gs09_objectiu_negatiu(tmp_path):
    """GS-09: un objectiu negatiu no es desa i manté l'objectiu actual."""
    ruta_bd = tmp_path / "campuscredits.db"
    crear_app(ruta_bd)
    db.desar_objectiu(10, ruta_bd)

    with pytest.raises(ValueError) as exc:
        db.desar_objectiu(-5, ruta_bd)

    assert str(exc.value) == "Els crèdits de l'objectiu han de ser positius o zero"
    assert db.obtenir_objectiu(ruta_bd) == 10

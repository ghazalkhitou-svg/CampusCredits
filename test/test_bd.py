"""Tests de la creació de la base de dades i la taula d'activitats."""

from src import db


def test_inicialitzar_bd_crea_taula_activitats(tmp_path):
    """RF-01 i RF-02: es crea la BD amb la taula d'activitats buida."""
    ruta_bd = tmp_path / "campuscredits.db"

    db.inicialitzar_bd(ruta_bd)

    assert ruta_bd.exists()
    with db.obtenir_connexio(ruta_bd) as connexio:
        taules = connexio.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()
        noms_taules = [taula["name"] for taula in taules]
        nombre_activitats = connexio.execute(
            "SELECT COUNT(*) AS total FROM activitats"
        ).fetchone()["total"]

    assert "activitats" in noms_taules
    assert nombre_activitats == 0


def test_inicialitzar_bd_es_idempotent(tmp_path):
    """RF-02: inicialitzar diverses vegades no falla ni duplica la taula."""
    ruta_bd = tmp_path / "campuscredits.db"

    db.inicialitzar_bd(ruta_bd)
    db.inicialitzar_bd(ruta_bd)

    with db.obtenir_connexio(ruta_bd) as connexio:
        taules = connexio.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'activitats'"
        ).fetchall()

    assert len(taules) == 1



def test_inicialitzar_bd_crea_taula_objectiu_amb_valor_per_defecte(tmp_path):
    """Crea la taula objectiu amb valor per defecte 0."""
    ruta_bd = tmp_path / "campuscredits.db"

    db.inicialitzar_bd(ruta_bd)

    with db.obtenir_connexio(ruta_bd) as connexio:
        taules = connexio.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'objectiu'"
        ).fetchall()
        fila = connexio.execute(
            "SELECT id, creditsObjectiu FROM objectiu WHERE id = 1"
        ).fetchone()

    assert len(taules) == 1
    assert fila["id"] == 1
    assert fila["creditsObjectiu"] == 0


def test_inicialitzar_bd_objectiu_es_idempotent(tmp_path):
    """Inicialitzar diverses vegades no duplica ni canvia l'objectiu per defecte."""
    ruta_bd = tmp_path / "campuscredits.db"

    db.inicialitzar_bd(ruta_bd)
    db.inicialitzar_bd(ruta_bd)

    with db.obtenir_connexio(ruta_bd) as connexio:
        files = connexio.execute(
            "SELECT id, creditsObjectiu FROM objectiu"
        ).fetchall()

    assert len(files) == 1
    assert files[0]["id"] == 1
    assert files[0]["creditsObjectiu"] == 0

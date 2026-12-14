"""Tests de l'escenari d'eliminació d'activitats (GS-06)."""

from src import db
from src.app import crear_app

ACTIVITATS_GS06 = [
    (1, "Taller de programació", "Formació", "2026-10-01", 3, "reconegut"),
    (2, "Voluntariat banc d'aliments", "Voluntariat", "2026-11-15", 2, "reconegut"),
    (3, "Curs d'anglès B2", "Idiomes", "2027-01-10", 4, "pendent"),
    (4, "Torneig de bàsquet UAB", "Esport", "2027-03-20", 1, "pendent"),
    (5, "Jornada de ciberseguretat", "Formació", "2027-05-05", 2, "reconegut"),
]


def _crear_client_amb_activitats(tmp_path, activitats):
    """Crea una app amb una BD temporal i hi insereix les activitats."""
    ruta_bd = tmp_path / "campuscredits.db"
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True

    with db.obtenir_connexio(ruta_bd) as connexio:
        for activitat in activitats:
            connexio.execute(
                "INSERT INTO activitats "
                "(id, nom, categoria, data, credits, estat) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                activitat,
            )
        connexio.commit()

    return app.test_client(), ruta_bd


def test_gs06_eliminacio_activitat(tmp_path):
    """GS-06: eliminar l'activitat 3 l'esborra i manté la resta sense canvis."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS06)

    resposta = client.post("/activitat/3/eliminar")

    activitats = db.obtenir_activitats(ruta_bd)
    ids = [activitat["id"] for activitat in activitats]
    assert resposta.status_code == 302
    assert ids == [1, 2, 4, 5]
    assert db.obtenir_activitat(3, ruta_bd) is None

    for activitat in activitats:
        original = next(a for a in ACTIVITATS_GS06 if a[0] == activitat["id"])
        assert activitat["nom"] == original[1]
        assert activitat["categoria"] == original[2]
        assert activitat["data"] == original[3]
        assert activitat["credits"] == original[4]
        assert activitat["estat"] == original[5]


def test_gs07_cancelacio_eliminacio(tmp_path):
    """GS-07: si es cancel·la la confirmació, l'activitat no s'esborra."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS06)

    resposta = client.get("/activitat/1/eliminar")
    html = resposta.get_data(as_text=True)
    assert resposta.status_code == 200
    assert "Taller de programació" in html
    assert "Cancel·lar" in html

    client.get("/")

    activitat = db.obtenir_activitat(1, ruta_bd)
    assert activitat is not None
    assert activitat["nom"] == "Taller de programació"
    assert activitat["categoria"] == "Formació"
    assert activitat["data"] == "2026-10-01"
    assert activitat["credits"] == 3
    assert activitat["estat"] == "reconegut"
    assert len(db.obtenir_activitats(ruta_bd)) == 5

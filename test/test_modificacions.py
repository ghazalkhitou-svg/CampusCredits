"""Tests dels escenaris de modificació d'activitats (GS-01 i GS-05)."""

from src import db
from src.app import crear_app
from src.models import data_a_mostrar

ACTIVITATS_GS01 = [
    (1, "Taller de programació", "Formació", "2026-10-01", 3, "reconegut"),
    (2, "Voluntariat banc d'aliments", "Voluntariat", "2026-11-15", 2, "reconegut"),
    (3, "Curs d'anglès B2", "Idiomes", "2027-01-10", 4, "pendent"),
    (4, "Torneig de bàsquet UAB", "Esport", "2027-03-20", 1, "pendent"),
    (5, "Jornada de ciberseguretat", "Formació", "2027-05-05", 2, "reconegut"),
]

ACTIVITATS_GS05 = [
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


def _dades_formulari(activitat):
    """Construeix les dades del formulari a partir d'una activitat de la BD."""
    return {
        "nom": activitat["nom"],
        "categoria": activitat["categoria"],
        "data": data_a_mostrar(activitat["data"]),
        "credits": str(activitat["credits"]),
        "estat": activitat["estat"],
    }


def test_gs01_modificacio_correcta(tmp_path):
    """GS-01: el formulari mostra els valors actuals i desa els crèdits nous."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS01)

    resposta = client.get("/activitat/1/modificar")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert 'value="Taller de programació"' in html
    assert 'value="Formació"' in html
    assert 'value="01/10/2026"' in html
    assert 'value="3"' in html
    assert 'value="reconegut" selected' in html

    activitat = db.obtenir_activitat(1, ruta_bd)
    dades = _dades_formulari(activitat)
    dades["credits"] = "4"
    resposta = client.post("/activitat/1/modificar", data=dades)

    activitat = db.obtenir_activitat(1, ruta_bd)
    assert resposta.status_code == 302
    assert activitat["id"] == 1
    assert activitat["credits"] == 4
    assert activitat["nom"] == "Taller de programació"
    assert activitat["categoria"] == "Formació"
    assert activitat["data"] == "2026-10-01"
    assert activitat["estat"] == "reconegut"


def test_gs02_modificacio_camp_buit(tmp_path):
    """GS-02: si un camp és buit no es desa i es mostra el missatge d'error."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS01)

    activitat = db.obtenir_activitat(1, ruta_bd)
    dades = _dades_formulari(activitat)
    dades["nom"] = ""
    resposta = client.post("/activitat/1/modificar", data=dades)

    html = resposta.get_data(as_text=True)
    activitat = db.obtenir_activitat(1, ruta_bd)
    assert resposta.status_code == 200
    assert "Cap camp pot estar buit" in html
    assert activitat["nom"] == "Taller de programació"
    assert activitat["categoria"] == "Formació"
    assert activitat["data"] == "2026-10-01"
    assert activitat["credits"] == 3
    assert activitat["estat"] == "reconegut"


def test_gs05_canvi_estat_reconeixement(tmp_path):
    """GS-05: canviar l'estat d'una activitat a reconegut es desa."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS05)

    activitat = db.obtenir_activitat(3, ruta_bd)
    dades = _dades_formulari(activitat)
    dades["estat"] = "reconegut"
    resposta = client.post("/activitat/3/modificar", data=dades)

    activitat = db.obtenir_activitat(3, ruta_bd)
    assert resposta.status_code == 302
    assert activitat["id"] == 3
    assert activitat["estat"] == "reconegut"
    assert activitat["nom"] == "Curs d'anglès B2"
    assert activitat["categoria"] == "Idiomes"
    assert activitat["data"] == "2027-01-10"
    assert activitat["credits"] == 4


def test_gs03_modificacio_credits_zero(tmp_path):
    """GS-03: si els crèdits són 0 no es desa i es mostra el missatge d'error."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS01)

    activitat = db.obtenir_activitat(1, ruta_bd)
    dades = _dades_formulari(activitat)
    dades["credits"] = "0"
    resposta = client.post("/activitat/1/modificar", data=dades)

    html = resposta.get_data(as_text=True)
    activitat = db.obtenir_activitat(1, ruta_bd)
    assert resposta.status_code == 200
    assert "Els crèdits han de ser positius" in html
    assert activitat["credits"] == 3


def test_gs04_modificacio_credits_negatius(tmp_path):
    """GS-04: si els crèdits són negatius no es desa i es mostra el missatge."""
    client, ruta_bd = _crear_client_amb_activitats(tmp_path, ACTIVITATS_GS01)

    activitat = db.obtenir_activitat(1, ruta_bd)
    dades = _dades_formulari(activitat)
    dades["credits"] = "-2"
    resposta = client.post("/activitat/1/modificar", data=dades)

    html = resposta.get_data(as_text=True)
    activitat = db.obtenir_activitat(1, ruta_bd)
    assert resposta.status_code == 200
    assert "Els crèdits han de ser positius" in html
    assert activitat["credits"] == 3

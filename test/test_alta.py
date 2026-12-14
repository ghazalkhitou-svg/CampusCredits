"""Tests dels escenaris d'alta d'activitats (GS-08, GS-09, GS-10, GS-13)."""

from src import db
from src.app import crear_app


def _crear_client(tmp_path):
    """Crea una app amb una BD temporal buida."""
    ruta_bd = tmp_path / "campuscredits.db"
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True
    return app.test_client(), ruta_bd


def _dades_valides():
    """Retorna dades vàlides per al formulari d'alta."""
    return {
        "nom": "Curs de Python",
        "categoria": "Formació",
        "data": "14/12/2026",
        "credits": "2",
        "estat": "pendent",
    }


def test_gs08_alta_correcta(tmp_path):
    """GS-08: una alta vàlida es desa i es mostra al llistat."""
    client, ruta_bd = _crear_client(tmp_path)

    resposta = client.post("/activitat/nova", data=_dades_valides())

    activitats = db.obtenir_activitats(ruta_bd)
    assert resposta.status_code == 302
    assert len(activitats) == 1
    activitat = activitats[0]
    assert activitat["id"] == 1
    assert activitat["nom"] == "Curs de Python"
    assert activitat["categoria"] == "Formació"
    assert activitat["data"] == "2026-12-14"
    assert activitat["credits"] == 2
    assert activitat["estat"] == "pendent"

    resposta_llistat = client.get("/")
    html = resposta_llistat.get_data(as_text=True)
    assert "Curs de Python" in html
    assert "Formació" in html
    assert "14/12/2026" in html
    assert "pendent" in html


def test_gs09_alta_camp_buit(tmp_path):
    """GS-09: si un camp obligatori és buit no es registra cap activitat."""
    client, ruta_bd = _crear_client(tmp_path)

    dades = _dades_valides()
    dades["nom"] = ""
    resposta = client.post("/activitat/nova", data=dades)

    html = resposta.get_data(as_text=True)
    activitats = db.obtenir_activitats(ruta_bd)
    assert resposta.status_code == 200
    assert "Cap camp pot estar buit" in html
    assert len(activitats) == 0


def test_gs10_alta_credits_incorrectes(tmp_path):
    """GS-10: crèdits no enters positius rebutgen l'alta."""
    client, ruta_bd = _crear_client(tmp_path)

    for credits in ("0", "-2", "1.5", "abc"):
        dades = _dades_valides()
        dades["credits"] = credits
        resposta = client.post("/activitat/nova", data=dades)

        html = resposta.get_data(as_text=True)
        activitats = db.obtenir_activitats(ruta_bd)
        assert resposta.status_code == 200
        assert "Els crèdits han de ser un nombre enter positiu" in html
        assert len(activitats) == 0


def test_gs13_alta_data_o_estat_incorrectes(tmp_path):
    """GS-13: data o estat incorrectes no registren l'activitat."""
    client, ruta_bd = _crear_client(tmp_path)

    dades_data = _dades_valides()
    dades_data["data"] = "30/02/2026"
    resposta_data = client.post("/activitat/nova", data=dades_data)

    html_data = resposta_data.get_data(as_text=True)
    assert resposta_data.status_code == 200
    assert "La data ha de ser vàlida en format dd/mm/aaaa" in html_data
    assert len(db.obtenir_activitats(ruta_bd)) == 0

    dades_estat = _dades_valides()
    dades_estat["estat"] = "desconegut"
    resposta_estat = client.post("/activitat/nova", data=dades_estat)

    html_estat = resposta_estat.get_data(as_text=True)
    assert resposta_estat.status_code == 200
    assert "Estat no vàlid" in html_estat
    assert len(db.obtenir_activitats(ruta_bd)) == 0

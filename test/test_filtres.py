"""Tests dels filtres d'activitats (GS-18 a GS-23)."""

from src import db
from src.app import crear_app


ACTIVITATS = [
    ("Taller de programació", "Formació", "2026-10-01", 3, "reconegut"),
    ("Voluntariat banc aliments", "Voluntariat", "2026-11-15", 2, "reconegut"),
    ("Curs angles B2", "Idiomes", "2027-01-10", 4, "pendent"),
    ("Torneig de basquet UAB", "Esport", "2027-03-20", 1, "pendent"),
    ("Jornada de ciberseguretat", "Formació", "2027-05-05", 2, "pendent"),
]


def _crear_client(tmp_path):
    """Crea una app amb una BD temporal i dades de prova."""
    ruta_bd = tmp_path / "campuscredits.db"
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True
    for activitat in ACTIVITATS:
        db.inserir_activitat(*activitat, ruta_bd=ruta_bd)
    return app.test_client(), ruta_bd


def test_gs18_filtre_per_categoria(tmp_path):
    """GS-18: filtrar per categoria mostra només activitats d'aquesta categoria."""
    client, _ = _crear_client(tmp_path)

    resposta = client.get("/?categoria=Formació")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Taller de programació" in html
    assert "Jornada de ciberseguretat" in html
    assert "Voluntariat banc d'aliments" not in html
    assert "Curs d'anglès B2" not in html
    assert "Torneig de bàsquet UAB" not in html


def test_gs19_filtre_per_estat(tmp_path):
    """GS-19: filtrar per estat mostra només activitats amb aquest estat."""
    client, _ = _crear_client(tmp_path)

    resposta = client.get("/?estat=pendent")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Curs angles B2" in html
    assert "Torneig de basquet UAB" in html
    assert "Jornada de ciberseguretat" in html
    assert "Taller de programació" not in html
    assert "Voluntariat banc aliments" not in html


def test_gs20_filtre_combinat(tmp_path):
    """GS-20: combinar categoria i estat mostra només coincidències."""
    client, _ = _crear_client(tmp_path)

    resposta = client.get("/?categoria=Formació&estat=pendent")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Jornada de ciberseguretat" in html
    assert "Taller de programació" not in html
    assert "Voluntariat banc aliments" not in html
    assert "Curs angles B2" not in html
    assert "Torneig de basquet UAB" not in html


def test_gs21_restabliment_filtres(tmp_path):
    """GS-21: netejar filtres mostra totes les activitats."""
    client, _ = _crear_client(tmp_path)

    resposta_filtrada = client.get("/?categoria=Formació&estat=pendent")
    html_filtrat = resposta_filtrada.get_data(as_text=True)
    assert "Taller de programació" not in html_filtrat

    resposta = client.get("/")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Taller de programació" in html
    assert "Voluntariat banc aliments" in html
    assert "Curs angles B2" in html
    assert "Torneig de basquet UAB" in html
    assert "Jornada de ciberseguretat" in html


def test_gs22_filtre_sense_resultats(tmp_path):
    """GS-22: filtres sense coincidències mostren missatge informatiu."""
    client, _ = _crear_client(tmp_path)

    resposta = client.get("/?categoria=Esport&estat=reconegut")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "No s'han trobat activitats amb aquests filtres" in html
    assert "Taller de programació" not in html


def test_gs23_resum_global_independent_dels_filtres(tmp_path):
    """GS-23: el resum global no canvia quan s'aplica un filtre."""
    client, _ = _crear_client(tmp_path)

    resposta = client.get("/?estat=pendent")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Curs angles B2" in html
    assert "Taller de programació" not in html
    assert "<p class=\"valor-estadistica valor-reconegut\">5 ECTS</p>" in html
    assert "<p class=\"valor-estadistica valor-pendent\">7 ECTS</p>" in html

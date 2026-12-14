"""Proves del resum de crèdits (GS-14, GS-15, GS-16, GS-17, GS-24, GS-25)."""

from src import db
from src.app import crear_app


def _inserir(activitats, ruta_bd):
    """Insereix activitats de prova a la base de dades temporal."""
    for activitat in activitats:
        db.inserir_activitat(*activitat, ruta_bd=ruta_bd)


def test_gs14_resum_credits_reconeguts_i_pendents(tmp_path):
    """GS-14: suma global de crèdits reconeguts i pendents."""
    ruta_bd = tmp_path / "campuscredits.db"
    db.inicialitzar_bd(ruta_bd)
    _inserir(
        [
            ("Activitat 1", "Formació", "2026-01-01", 3, "reconegut"),
            ("Activitat 2", "Formació", "2026-01-02", 5, "reconegut"),
            ("Activitat 3", "Formació", "2026-01-03", 2, "pendent"),
            ("Activitat 4", "Formació", "2026-01-04", 2, "pendent"),
        ],
        ruta_bd,
    )

    resum = db.obtenir_resum_credits(ruta_bd)

    assert resum == {"reconeguts": 8, "pendents": 4}


def test_gs15_resum_sense_activitats(tmp_path):
    """GS-15: sense activitats el resum retorna zeros."""
    ruta_bd = tmp_path / "campuscredits.db"
    db.inicialitzar_bd(ruta_bd)

    resum = db.obtenir_resum_credits(ruta_bd)

    assert resum == {"reconeguts": 0, "pendents": 0}


def test_gs16_resum_sense_activitats_d_un_estat(tmp_path):
    """GS-16: si falta un estat, el seu total és zero."""
    ruta_bd = tmp_path / "campuscredits.db"
    db.inicialitzar_bd(ruta_bd)
    _inserir(
        [("Activitat 1", "Formació", "2026-01-01", 3, "reconegut")],
        ruta_bd,
    )

    resum = db.obtenir_resum_credits(ruta_bd)

    assert resum == {"reconeguts": 3, "pendents": 0}


def _crear_client(tmp_path):
    """Crea una app amb una BD temporal buida."""
    ruta_bd = tmp_path / "campuscredits.db"
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True
    return app.test_client(), ruta_bd


def _inserir_fixtures_resum(ruta_bd):
    """Insereix activitats amb total 8 reconeguts i 4 pendents."""
    _inserir(
        [
            ("Activitat 1", "Formació", "2026-01-01", 3, "reconegut"),
            ("Activitat 2", "Voluntariat", "2026-01-02", 5, "reconegut"),
            ("Activitat 3", "Esport", "2026-01-03", 2, "pendent"),
            ("Activitat 4", "Idiomes", "2026-01-04", 2, "pendent"),
        ],
        ruta_bd,
    )


def _assert_resum_a_pagina(html, reconeguts, pendents):
    """Comprova que la pàgina mostra els totals del resum."""
    assert f"<p class=\"valor-estadistica valor-reconegut\">{reconeguts} ECTS</p>" in html
    assert f"<p class=\"valor-estadistica valor-pendent\">{pendents} ECTS</p>" in html


def test_gs14_gs15_gs16_resum_visible_a_pagina_principal(tmp_path):
    """GS-14/15/16: el resum global es mostra a la pàgina principal."""
    client, ruta_bd = _crear_client(tmp_path)

    html_buit = client.get("/").get_data(as_text=True)
    _assert_resum_a_pagina(html_buit, 0, 0)

    _inserir_fixtures_resum(ruta_bd)
    html_mix = client.get("/").get_data(as_text=True)
    _assert_resum_a_pagina(html_mix, 8, 4)

    ruta_bd_un_estat = tmp_path / "un_estat.db"
    app = crear_app(ruta_bd_un_estat)
    app.config["TESTING"] = True
    _inserir(
        [("Activitat 1", "Formació", "2026-01-01", 3, "reconegut")],
        ruta_bd_un_estat,
    )
    html_un_estat = app.test_client().get("/").get_data(as_text=True)
    _assert_resum_a_pagina(html_un_estat, 3, 0)


def test_gs17_actualitzacio_resum_despres_modificacio(tmp_path):
    """GS-17: modificar una activitat pendent a reconegut actualitza el resum."""
    client, ruta_bd = _crear_client(tmp_path)
    _inserir_fixtures_resum(ruta_bd)

    resposta = client.post(
        "/activitat/3/modificar",
        data={
            "nom": "Activitat 3",
            "categoria": "Esport",
            "data": "03/01/2026",
            "credits": "2",
            "estat": "reconegut",
        },
        follow_redirects=True,
    )

    html = resposta.get_data(as_text=True)
    assert resposta.status_code == 200
    _assert_resum_a_pagina(html, 10, 2)


def test_gs24_actualitzacio_resum_despres_alta(tmp_path):
    """GS-24: una alta pendent actualitza el resum global."""
    client, ruta_bd = _crear_client(tmp_path)
    _inserir_fixtures_resum(ruta_bd)

    resposta = client.post(
        "/activitat/nova",
        data={
            "nom": "Activitat nova",
            "categoria": "Formació",
            "data": "05/01/2026",
            "credits": "3",
            "estat": "pendent",
        },
        follow_redirects=True,
    )

    html = resposta.get_data(as_text=True)
    assert resposta.status_code == 200
    _assert_resum_a_pagina(html, 8, 7)


def test_gs25_actualitzacio_resum_despres_eliminacio(tmp_path):
    """GS-25: eliminar una activitat reconeguda actualitza el resum global."""
    client, ruta_bd = _crear_client(tmp_path)
    _inserir_fixtures_resum(ruta_bd)

    resposta = client.post("/activitat/1/eliminar", follow_redirects=True)

    html = resposta.get_data(as_text=True)
    assert resposta.status_code == 200
    _assert_resum_a_pagina(html, 5, 4)

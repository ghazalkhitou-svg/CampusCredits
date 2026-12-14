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


ACTIVITATS_GS11_13 = [
    (1, "Taller de programació", "Formació", "2026-10-01", 3, "reconegut"),
    (2, "Voluntariat banc d'aliments", "Voluntariat", "2026-11-15", 2, "reconegut"),
    (3, "Curs d'anglès B2", "Idiomes", "2027-01-10", 4, "pendent"),
    (4, "Torneig de bàsquet UAB", "Esport", "2027-03-20", 1, "pendent"),
    (5, "Jornada de ciberseguretat", "Formació", "2027-05-05", 2, "reconegut"),
]


def _crear_bd_amb_activitats(tmp_path, activitats):
    ruta_bd = tmp_path / "campuscredits.db"
    crear_app(ruta_bd)
    with db.obtenir_connexio(ruta_bd) as connexio:
        for activitat in activitats:
            connexio.execute(
                "INSERT INTO activitats (id, nom, categoria, data, credits, estat) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                activitat,
            )
        connexio.commit()
    return ruta_bd


def test_gs11_calculs_inferior_objectiu(tmp_path):
    """GS-11: reconeguts 7, pendents 5, falten 13 quan objectiu és 20."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(20, ruta_bd)

    assert db.calcular_credits_reconeguts(ruta_bd) == 7
    assert db.calcular_credits_pendents(ruta_bd) == 5
    assert db.calcular_credits_falten(ruta_bd) == 13


def test_gs12_calculs_igual_objectiu(tmp_path):
    """GS-12: reconeguts 7, pendents 5, falten 0 quan objectiu és 7."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(7, ruta_bd)

    assert db.calcular_credits_reconeguts(ruta_bd) == 7
    assert db.calcular_credits_pendents(ruta_bd) == 5
    assert db.calcular_credits_falten(ruta_bd) == 0


def test_gs13_calculs_superior_objectiu(tmp_path):
    """GS-13: reconeguts 7, pendents 5, falten 0 quan objectiu és 5."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(5, ruta_bd)

    assert db.calcular_credits_reconeguts(ruta_bd) == 7
    assert db.calcular_credits_pendents(ruta_bd) == 5
    assert db.calcular_credits_falten(ruta_bd) == 0


def test_gs14_calculs_sense_reconeguts(tmp_path):
    """GS-14: reconeguts 0, pendents 4, falten 10 quan no hi ha reconeguts."""
    ruta_bd = _crear_bd_amb_activitats(
        tmp_path,
        [(3, "Curs d'anglès B2", "Idiomes", "2027-01-10", 4, "pendent")],
    )
    db.desar_objectiu(10, ruta_bd)

    assert db.calcular_credits_reconeguts(ruta_bd) == 0
    assert db.calcular_credits_pendents(ruta_bd) == 4
    assert db.calcular_credits_falten(ruta_bd) == 10


def test_gs10_percentatge_objectiu_zero(tmp_path):
    """GS-10: amb objectiu 0 el percentatge és 100,0%."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(0, ruta_bd)

    assert db.calcular_percentatge_objectiu(ruta_bd) == 100.0


def test_gs12_percentatge_igual_objectiu(tmp_path):
    """GS-12: amb objectiu 7 i 7 reconeguts el percentatge és 100,0%."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(7, ruta_bd)

    assert db.calcular_percentatge_objectiu(ruta_bd) == 100.0


def test_gs13_percentatge_superior_objectiu(tmp_path):
    """GS-13: si els reconeguts superen l'objectiu el percentatge és 100,0%."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(5, ruta_bd)

    assert db.calcular_percentatge_objectiu(ruta_bd) == 100.0


def test_gs08_fixacio_objectiu_pantalla(tmp_path):
    """GS-08: fixar objectiu a 10 el desa i mostra estadístiques."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True
    client = app.test_client()

    resposta = client.post(
        "/objectiu", data={"credits_objectiu": "10"}, follow_redirects=True
    )
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert db.obtenir_objectiu(ruta_bd) == 10
    assert "7 ECTS" in html
    assert "5 ECTS" in html
    assert "3 ECTS" in html
    assert "70,0%" in html


def test_gs11_estadistiques_pantalla(tmp_path):
    """GS-11: amb objectiu 20 la pantalla mostra estadístiques i 35,0%."""
    ruta_bd = _crear_bd_amb_activitats(tmp_path, ACTIVITATS_GS11_13)
    db.desar_objectiu(20, ruta_bd)
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True
    client = app.test_client()

    resposta = client.get("/")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "7 ECTS" in html
    assert "5 ECTS" in html
    assert "13 ECTS" in html
    assert "35,0%" in html

"""Tests dels escenaris de consulta del llistat (GS-11 i GS-12)."""

from src import db
from src.app import crear_app


def _crear_client(tmp_path):
    """Crea una app amb una BD temporal buida."""
    ruta_bd = tmp_path / "campuscredits.db"
    app = crear_app(ruta_bd)
    app.config["TESTING"] = True
    return app.test_client(), ruta_bd


def test_gs11_consulta_activitats_registrades(tmp_path):
    """GS-11: el llistat mostra totes les activitats amb les seves dades."""
    client, ruta_bd = _crear_client(tmp_path)

    with db.obtenir_connexio(ruta_bd) as connexio:
        connexio.executemany(
            "INSERT INTO activitats (nom, categoria, data, credits, estat) "
            "VALUES (?, ?, ?, ?, ?)",
            [
                ("Curs de Python", "Formació", "2026-12-14", 2, "pendent"),
                ("Voluntariat", "Voluntariat", "2026-12-10", 3, "reconegut"),
            ],
        )
        connexio.commit()

    resposta = client.get("/")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Curs de Python" in html
    assert "Formació" in html
    assert "14/12/2026" in html
    assert ">2<" in html
    assert "pendent" in html
    assert "Voluntariat" in html
    assert "10/12/2026" in html
    assert ">3<" in html
    assert "reconegut" in html


def test_gs12_consulta_registre_buit(tmp_path):
    """GS-12: si no hi ha activitats es mostra el missatge corresponent."""
    client, _ = _crear_client(tmp_path)

    resposta = client.get("/")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "No hi ha activitats registrades" in html

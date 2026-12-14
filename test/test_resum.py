"""Proves unitàries de la funció obtenir_resum_credits (GS-14, GS-15, GS-16)."""

from src import db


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

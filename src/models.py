"""Funcions auxiliars del model de dades de CampusCredits."""

from datetime import datetime

FORMAT_MOSTRAR = "%d/%m/%Y"
FORMAT_BD = "%Y-%m-%d"


def data_a_mostrar(valor):
    """Converteix una data de la BD (YYYY-MM-DD) al format dd/mm/aaaa."""
    try:
        return datetime.strptime(valor, FORMAT_BD).strftime(FORMAT_MOSTRAR)
    except (TypeError, ValueError):
        return valor


def data_a_bd(valor):
    """Converteix una data dd/mm/aaaa al format de la BD (YYYY-MM-DD)."""
    try:
        return datetime.strptime(valor, FORMAT_MOSTRAR).strftime(FORMAT_BD)
    except (TypeError, ValueError):
        return valor

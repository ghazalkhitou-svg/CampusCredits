"""Aplicació web CampusCredits."""

from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

try:
    from src import db
    from src.models import data_a_bd, data_a_mostrar
except ModuleNotFoundError:
    import db
    from models import data_a_bd, data_a_mostrar

BASE_DIR = Path(__file__).resolve().parent.parent
PLANTILLES = BASE_DIR / "templates"
ESTATICS = BASE_DIR / "static"


def crear_app(ruta_bd=None):
    """Crea i configura l'aplicació Flask."""
    app = Flask(
        __name__,
        template_folder=str(PLANTILLES),
        static_folder=str(ESTATICS),
    )
    app.config["RUTA_BD"] = ruta_bd
    db.inicialitzar_bd(ruta_bd)

    @app.route("/activitat/<int:id_activitat>/modificar", methods=["GET", "POST"])
    def modificar_activitat(id_activitat):
        """Mostra i desa el formulari de modificació d'una activitat."""
        ruta_bd_actual = app.config["RUTA_BD"]
        activitat = db.obtenir_activitat(id_activitat, ruta_bd_actual)
        if activitat is None:
            abort(404)

        if request.method == "POST":
            db.actualitzar_activitat(
                id_activitat,
                request.form["nom"],
                request.form["categoria"],
                data_a_bd(request.form["data"]),
                int(request.form["credits"]),
                request.form["estat"],
                ruta_bd_actual,
            )
            return redirect(
                url_for("modificar_activitat", id_activitat=id_activitat)
            )

        return render_template(
            "modificacio.html",
            activitat=activitat,
            data_mostrar=data_a_mostrar(activitat["data"]),
        )

    return app


if __name__ == "__main__":
    crear_app().run(debug=True)

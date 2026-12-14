"""Aplicació web CampusCredits."""

from datetime import datetime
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

    @app.route("/")
    def inici():
        """Mostra la llista d'activitats."""
        ruta_bd_actual = app.config["RUTA_BD"]
        categoria = request.args.get("categoria", "").strip() or None
        estat = request.args.get("estat", "").strip() or None
        activitats = [
            {**dict(activitat), "data_mostrar": data_a_mostrar(activitat["data"])}
            for activitat in db.obtenir_activitats(
                ruta_bd_actual, categoria=categoria, estat=estat
            )
        ]
        estadistiques = db.obtenir_estadistiques(ruta_bd_actual)
        categories = db.obtenir_categories(ruta_bd_actual)
        missatge = (
            "Canvis desats correctament" if request.args.get("desat") else None
        )
        return render_template(
            "activitats.html",
            activitats=activitats,
            estadistiques=estadistiques,
            missatge=missatge,
            categories=categories,
            categoria_seleccionada=categoria or "",
            estat_seleccionat=estat or "",
        )

    @app.route("/activitat/nova", methods=["GET", "POST"])
    def afegir_activitat():
        """Mostra i desa el formulari d'alta d'una activitat."""
        ruta_bd_actual = app.config["RUTA_BD"]
        camps_buits = {
            "nom": "",
            "categoria": "",
            "data": "",
            "credits": "",
            "estat": "",
        }

        if request.method == "POST":
            camps = {
                "nom": request.form.get("nom", ""),
                "categoria": request.form.get("categoria", ""),
                "data": request.form.get("data", ""),
                "credits": request.form.get("credits", ""),
                "estat": request.form.get("estat", ""),
            }
            if any(not valor.strip() for valor in camps.values()):
                return render_template(
                    "afegir_activitat.html",
                    activitat=camps,
                    error="Cap camp pot estar buit",
                )

            if not camps["credits"].strip().isdigit():
                return render_template(
                    "afegir_activitat.html",
                    activitat=camps,
                    error="Els crèdits han de ser un nombre enter positiu",
                )
            credits = int(camps["credits"])
            if credits <= 0:
                return render_template(
                    "afegir_activitat.html",
                    activitat=camps,
                    error="Els crèdits han de ser un nombre enter positiu",
                )

            try:
                data = datetime.strptime(camps["data"].strip(), "%d/%m/%Y")
            except ValueError:
                return render_template(
                    "afegir_activitat.html",
                    activitat=camps,
                    error="La data ha de ser vàlida en format dd/mm/aaaa",
                )
            if camps["estat"] not in ("pendent", "reconegut"):
                return render_template(
                    "afegir_activitat.html",
                    activitat=camps,
                    error="Estat no vàlid: cal indicar pendent o reconegut",
                )

            db.inserir_activitat(
                camps["nom"].strip(),
                camps["categoria"].strip(),
                data.strftime("%Y-%m-%d"),
                credits,
                camps["estat"],
                ruta_bd_actual,
            )
            return redirect(url_for("inici"))

        return render_template("afegir_activitat.html", activitat=camps_buits)

    @app.route("/activitat/<int:id_activitat>/eliminar", methods=["GET", "POST"])
    def eliminar_activitat(id_activitat):
        """Demana confirmació i, si es confirma, elimina l'activitat."""
        ruta_bd_actual = app.config["RUTA_BD"]
        activitat = db.obtenir_activitat(id_activitat, ruta_bd_actual)
        if activitat is None:
            abort(404)

        if request.method == "POST":
            db.eliminar_activitat(id_activitat, ruta_bd_actual)
            return redirect(url_for("inici"))

        return render_template(
            "confirmar_eliminacio.html",
            activitat=activitat,
            data_mostrar=data_a_mostrar(activitat["data"]),
        )

    @app.route("/activitat/<int:id_activitat>/modificar", methods=["GET", "POST"])
    def modificar_activitat(id_activitat):
        """Mostra i desa el formulari de modificació d'una activitat."""
        ruta_bd_actual = app.config["RUTA_BD"]
        activitat = db.obtenir_activitat(id_activitat, ruta_bd_actual)
        if activitat is None:
            abort(404)

        if request.method == "POST":
            camps = {
                "nom": request.form.get("nom", ""),
                "categoria": request.form.get("categoria", ""),
                "data": request.form.get("data", ""),
                "credits": request.form.get("credits", ""),
                "estat": request.form.get("estat", ""),
            }
            if any(not valor.strip() for valor in camps.values()):
                return render_template(
                    "modificacio.html",
                    activitat={"id": id_activitat, **camps},
                    data_mostrar=camps["data"],
                    error="Cap camp pot estar buit",
                )

            valor_credits = camps["credits"].strip()
            if not valor_credits.lstrip("-").isdigit():
                return render_template(
                    "modificacio.html",
                    activitat={"id": id_activitat, **camps},
                    data_mostrar=camps["data"],
                    error="Els crèdits han de ser un nombre enter",
                )
            credits = int(valor_credits)
            if credits <= 0:
                return render_template(
                    "modificacio.html",
                    activitat={"id": id_activitat, **camps},
                    data_mostrar=camps["data"],
                    error="Els crèdits han de ser positius",
                )

            try:
                data = datetime.strptime(camps["data"].strip(), "%d/%m/%Y")
            except ValueError:
                return render_template(
                    "modificacio.html",
                    activitat={"id": id_activitat, **camps},
                    data_mostrar=camps["data"],
                    error="La data ha de tenir el format dd/mm/aaaa",
                )

            db.actualitzar_activitat(
                id_activitat,
                camps["nom"],
                camps["categoria"],
                data.strftime("%Y-%m-%d"),
                credits,
                camps["estat"],
                ruta_bd_actual,
            )
            return redirect(url_for("inici", desat="1"))

        return render_template(
            "modificacio.html",
            activitat=activitat,
            data_mostrar=data_a_mostrar(activitat["data"]),
        )

    @app.route("/objectiu", methods=["GET", "POST"])
    def modificar_objectiu():
        """Mostra i desa el formulari de l'objectiu de crèdits."""
        ruta_bd_actual = app.config["RUTA_BD"]
        if request.method == "POST":
            valor = request.form.get("credits_objectiu", "").strip()
            try:
                credits = int(valor)
            except ValueError:
                return render_template(
                    "objectiu.html",
                    objectiu=valor,
                    error="Els crèdits de l'objectiu han de ser positius o zero",
                )
            try:
                db.desar_objectiu(credits, ruta_bd_actual)
            except ValueError as exc:
                return render_template("objectiu.html", objectiu=valor, error=str(exc))
            return redirect(url_for("inici"))

        return render_template(
            "objectiu.html", objectiu=db.obtenir_objectiu(ruta_bd_actual)
        )

    return app


if __name__ == "__main__":
    crear_app().run(debug=True)

# TASKS.md - CampusCredits

## Increment 1: MVP - Gestió d'activitats

Objectiu: Tenir una versió web funcional per modificar i eliminar activitats, amb validacions i aspecte visual consistent.

### Tasques d'Execució (en ordre de dependències)

- [x] Tasca 1.1: Crear la base de dades SQLite buida amb la taula d'activitats. (RF: RF-01, RF-02 | dependència: cap)

- [x] Tasca 1.2: Implementar a `src/db.py` les funcions per obtenir una activitat per id i per actualitzar-la. (RF: RF-03, RF-07, RF-08 | dependència: 1.1)

- [x] Tasca 1.3: Implementar la pantalla de modificació, que mostra el formulari omplert amb les dades actuals i desa els canvis vàlids sense modificar l'id. (RF: RF-03, RF-04, RF-07, RF-08 | GS: GS-01, GS-05 | dependència: 1.2)

- [x] Tasca 1.4: Crear a `test/test_modificacions.py` els tests dels escenaris GS-01 i GS-05. (RF: RF-04, RF-07, RF-08 | GS: GS-01, GS-05 | dependència: 1.3)

- [x] Tasca 1.5: Implementar la validació de camps buits en modificar. (RF: RF-05 | GS: GS-02 | dependència: 1.4)

- [x] Tasca 1.6: Afegir a `test/test_modificacions.py` el test de l'escenari GS-02. (RF: RF-05 | GS: GS-02 | dependència: 1.5)

- [x] Tasca 1.7: Implementar la validació de crèdits no positius (zero i negatius) en modificar. (RF: RF-06 | GS: GS-03, GS-04 | dependència: 1.6)

- [x] Tasca 1.8: Afegir a `test/test_modificacions.py` els tests dels escenaris GS-03 i GS-04. (RF: RF-06 | GS: GS-03, GS-04 | dependència: 1.7)

- [x] Tasca 1.9: Implementar a `src/db.py` l'eliminació d'una activitat i la pantalla que la dispara. (RF: RF-09, RF-11 | GS: GS-06 | dependència: 1.8)

- [x] Tasca 1.10: Crear a `test/test_eliminacio.py` el test de l'escenari GS-06. (RF: RF-09, RF-11 | GS: GS-06 | dependència: 1.9)

- [x] Tasca 1.11: Afegir la confirmació abans d'eliminar. (RF: RF-10 | GS: GS-07 | dependència: 1.10)

- [x] Tasca 1.12: Afegir a `test/test_eliminacio.py` el test de l'escenari GS-07. (RF: RF-10 | GS: GS-07 | dependència: 1.11)

- [x] Tasca 1.13: Crear `templates/base.html` i `static/style.css` amb el layout comú, el fons i les taules. (RNF: RNF-05, RNF-06 | dependència: 1.12)

- [x] Tasca 1.14: Aplicar colors per estat, botons Modificar i Eliminar i missatges d'error en vermell com a finestra emergent. (RNF: RNF-01, RNF-02, RNF-03 | dependència: 1.13)

- [x] Tasca 1.15: Aplicar el mateix format pels botons de cancelar o confirmar a la pantalla de la confirmació d'eliminar, al de desar de la pantalla de modificacions i al de tancar als missatges d'error. (RNF: RNF-02 | dependència: 1.14)

- [x] Tasca 1.16: Quan es desi una modificació, fer que es mostri una confirmació en verd i es torni a la pagina del llistat d'activitats.

\## Increment 2:



\### Tasques d'Execució:

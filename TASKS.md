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


- [x] Tasca 1.17: Implementar la funció d'inserció d'activitats a `src/db.py` amb generació automàtica de l'identificador. (RF-01, RF-12, RF-15 | dependència: 1.1)

- [x] Tasca 1.18: Implementar la ruta Flask i el formulari HTML d'alta d'activitats, incloent-hi les validacions de camps obligatoris, crèdits, data i estat. (RF-12, RF-13, RF-14, RF-15, RF-18 | GS-08, GS-09, GS-10, GS-13 | dependència: 1.17)

- [x] Tasca 1.19: Crear `test/test_alta.py` amb els tests dels escenaris GS-08, GS-09, GS-10 i GS-13, utilitzant una base de dades temporal. (dependència: 1.18)

- [x] Tasca 1.20: Completar el llistat existent, incorporar el botó "Afegir activitat" i mostrar un missatge quan el registre sigui buit. (RF-12, RF-16, RF-17 | GS-11, GS-12 | dependència: 1.18)

- [x] Tasca 1.21: Crear `test/test_llistat.py` amb els tests dels escenaris GS-11 i GS-12. (RF-16, RF-17 | dependència: 1.20)

- [x] Tasca 1.22: Validar el MVP complet executant tots els tests de la primera iteració i comprovant les funcionalitats d'alta, consulta, modificació i eliminació. (RF-01–RF-18 | GS-01–GS-13 | dependències: 1.16, 1.19, 1.21)



## Iteració 2

### Resum de crèdits

- [x] Tasca 2.1: Implementar la funció obtenir_resum_credits() a src/db.py per calcular els totals de crèdits reconeguts i pendents, retornant zero quan no hi hagi activitats del corresponent estat.
  (RF-19, RF-20, RF-22 | Dependència: 1.22)

- [x] Tasca 2.2: Crear proves unitàries de la funció obtenir_resum_credits() utilitzant una base de dades temporal.
  (RF-19, RF-20, RF-22 | GS-14, GS-15, GS-16 | Dependència: 2.1)

- [x] Tasca 2.3: Integrar la funció obtenir_resum_credits() a la ruta principal de Flask i passar els totals globals a la plantilla HTML.
  (RF-21, RF-29 | Dependència: 2.2)

- [x] Tasca 2.4: Incorporar a templates/activitats.html els indicadors visuals de crèdits reconeguts i pendents.
  (RF-21, RF-22 | Dependència: 2.3)

- [x] Tasca 2.5: Crear tests d'integració del resum de crèdits a test/test_resum.py, comprovant la visualització dels totals i la seva actualització després d'una alta, modificació o eliminació.
  (RF-19, RF-20, RF-21, RF-22, RF-29 | GS-14, GS-15, GS-16, GS-17, GS-24, GS-25 | Dependència: 2.4)

### Filtratge d'activitats

- [x] Tasca 2.6: Ampliar les consultes de src/db.py per permetre el filtratge d'activitats per categoria, estat o ambdós criteris mitjançant consultes SQL parametritzades.
  (RF-23, RF-24, RF-25 | Dependència: 2.5)

- [x] Tasca 2.7: Adaptar la ruta principal de Flask per rebre els filtres mitjançant paràmetres GET, mantenint el resum global de crèdits independent dels filtres.
  (RF-23, RF-24, RF-25, RF-28 | Dependència: 2.6)

- [x] Tasca 2.8: Incorporar els selectors de categoria i estat, el botó "Netejar filtres" i el missatge informatiu quan no hi hagi resultats a la plantilla del llistat.
  (RF-23, RF-24, RF-25, RF-26, RF-27 | Dependència: 2.7)

- [x] Tasca 2.9: Crear test/test_filtres.py amb proves dels filtres individuals, combinats, restabliment, absència de resultats i independència del resum global.
  (RF-23 a RF-28 | GS-18 a GS-23 | Dependència: 2.8)

### Validació

- [x] Tasca 2.10: Executar totes les proves automatitzades, verificar manualment les noves funcionalitats, comprovar que el CRUD continua funcionant i revisar la coherència amb el diagrama de seqüència.
  (RF-01 a RF-29 | GS-01 a GS-25 | Dependències: 2.5, 2.9)

### Objectiu i progrés

- [x] Tasca 2.11: Crear a `src/db.py` la taula de l'objectiu a SQLite, amb valor per defecte 0 crèdits, i la funció per obtenir-lo. (RF: RF-30, RF-31 | GS: GS-33 | dependència: 1.22)

- [x] Tasca 2.12: Afegir a `test/test_objectiu.py` el test de l'escenari GS-33. (RF: RF-31 | GS: GS-33 | dependència: 2.11)

- [x] Tasca 2.13: Implementar a `src/db.py` la funció per desar l'objectiu, rebutjant valors negatius amb el missatge d'error corresponent. (RF: RF-30, RF-32, RF-33 | GS: GS-27 | dependència: 2.12)

- [x] Tasca 2.14: Afegir a `test/test_objectiu.py` el test de l'escenari GS-27. (RF: RF-33 | GS: GS-27 | dependència: 2.13)

- [x] Tasca 2.15: Integrar el càlcul dels crèdits reconeguts i pendents amb obtenir_resum_credits() i calcular els crèdits que falten. (RF: RF-19, RF-20, RF-34 | GS: GS-29, GS-30, GS-31, GS-32 | dependències: 2.14, 2.1, 2.2)

- [x] Tasca 2.16: Afegir a `test/test_objectiu.py` els tests de càlcul dels escenaris GS-29, GS-30, GS-31 i GS-32. (RF: RF-19, RF-20, RF-34 | GS: GS-29, GS-30, GS-31, GS-32 | dependència: 2.15)

- [x] Tasca 2.17: Implementar la funció que calcula el percentatge amb un decimal, limitat a 100% i amb 100% si l'objectiu és 0. (RF: RF-37, RF-38, RF-39 | GS: GS-28, GS-30, GS-31 | dependència: 2.16)

- [x] Tasca 2.18: Afegir a `test/test_objectiu.py` els tests dels escenaris GS-28, GS-30 i GS-31 sobre el percentatge. (RF: RF-37, RF-38, RF-39 | GS: GS-28, GS-30, GS-31 | dependència: 2.17)

- [x] Tasca 2.19: Mostrar a sobre del llistat les estadístiques i la barra de progrés amb el percentatge. (RF: RF-21, RF-35, RF-36, RF-37 | GS: GS-26, GS-29 | dependència: 2.18)

- [x] Tasca 2.20: Implementar la pantalla per establir o modificar l'objectiu (botó llapis). (RF: RF-32 | GS: GS-26 | dependència: 2.19)

- [x] Tasca 2.21: Afegir a `test/test_objectiu.py` els tests d'integració dels escenaris GS-26 i GS-29 sobre la pantalla. (RF: RF-21, RF-32, RF-35, RF-36 | GS: GS-26, GS-29 | dependència: 2.20)

- [x] Tasca 2.22: Aplicar a `static/style.css` l'estil de les estadístiques, la barra, el llapis i el percentatge. (RNF: RNF-08, RNF-09, RNF-10, RNF-11, RNF-12, RNF-13, RNF-14, RNF-15 | dependència: 2.21)

### Integració final

- [ ] Tasca 2.23: Verificar conjuntament l'alta, consulta, modificació, eliminació, filtres, resum global i objectiu amb la barra de progrés. Executar tots els tests i revisar la traçabilitat i els models. (RF-01 a RF-39 | RNF-01 a RNF-15 | GS-01 a GS-33 | dependències: 2.10, 2.22)

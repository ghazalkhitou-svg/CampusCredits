# SPECIFICATIONS.md — Sistema CampusCredits (v1.0)

## 1. Visió General
CampusCredits és una aplicació web adreçada a estudiants universitaris que volen fer un
seguiment dels crèdits vinculats a activitats extracurriculars, com ara cursos, voluntariats,
tallers i activitats esportives. Cada activitat tindrà un nom, una categoria, una data, un
nombre de crèdits i un estat de reconeixement.
En la primera iteració (MVP), l’estudiant podrà afegir, consultar, modificar i eliminar
activitats. Les dades es desaran en una base de dades SQLite i es validaran els camps
obligatoris i els crèdits positius.
En la segona iteració, s’hi afegiran filtres per categoria i estat, un resum dels crèdits
reconeguts i pendents, i el seguiment d’un objectiu personal configurable mitjançant una
barra de progrés. Els crèdits pendents no comptaran com a reconeguts. 

## 2. User Stories (Històries d'Usuari)

### Iteració 1
- US-01: Com a estudiant, vull corregir les dades d'una activitat (nom, categoria, data o crèdits) per tal de rectificar els errors comesos en registrar-la.
- US-02: Com a estudiant, vull canviar l'estat de reconeixement d'una activitat per tal que els meus crèdits reconeguts reflecteixin la meva situació real.
- US-03: Com a estudiant, vull eliminar una activitat per tal de mantenir el meu registre net quan ja no la faig.
- US-04: Com a estudiant, vull registrar les meves activitats extracurriculars per tal de fer un seguiment dels crèdits universitaris que puc obtenir.
- US-05: Com a estudiant, vull consultar les activitats registrades per tal de conèixer les activitats realitzades i el seu estat de reconeixement.

### Iteració 2
**US-06 — Resum de crèdits**:Com a estudiant, vull consultar el total de crèdits
reconeguts i pendents per conèixer la meva situació
acadèmica respecte als crèdits extracurriculars.

**US-07 — Filtratge d'activitats**:Com a estudiant, vull filtrar les activitats per
categoria i estat de reconeixement per trobar
fàcilment les activitats que m'interessen.

- US-08: Com a estudiant, vull poder fixar un objectiu de nombre de crèdits per tal de tenir una meta clara de quant crèdits assolir.
- US-09: Com a estudiant, vull poder visualitzar una barra que mostri el progrés del meu objectiu per tal de mantenir seguiment del meu progrès de manera ràpida.
- US-10: Com a estudiant, vull poder modificar el meu objectiu per tal de que reflecteixi la meva situació actual en cas de que canviï.

## 3. Models(Mermaid)
```mermaid
classDiagram
    class Activitat {
        +int id
        +string nom
        +string categoria
        +date data
        +int credits
        +string estat
    }
    class Objectiu {
        +int id
        +int creditsObjectiu
    }
    Objectiu ..> Activitat : calcula progrés amb
```


### Diagrama de seqüència — Iteració 2

Consulta del resum global de crèdits, objectiu, progrés i filtratge d'activitats.
(US-06 a US-10; RF-21 a RF-30, RF-32 a RF-41).

```mermaid
sequenceDiagram
    actor E as Estudiant
    participant N as Navegador
    participant F as Flask (app.py)
    participant D as Accés a dades (db.py)
    participant BD as SQLite

    E->>N: Accedir a CampusCredits
    N->>F: GET /

    F->>D: obtenir_activitats(sense filtres)
    D->>BD: SELECT activitats
    BD-->>D: Activitats registrades
    D-->>F: Llistat d'activitats
    F->>D: obtenir_estadistiques()
    D->>BD: Consultar totals globals i objectiu
    BD-->>D: Totals per estat i objectiu
    D-->>F: Totals, objectiu, restants i percentatge
    F->>D: obtenir_categories()
    D->>BD: SELECT DISTINCT categoria
    BD-->>D: Categories
    D-->>F: Categories disponibles

    F-->>N: HTTP 200 - Resum i llistat HTML
    N-->>E: Mostrar pàgina principal

    E->>N: Seleccionar categoria i/o estat
    N->>F: GET /?categoria=...&estat=...

    F->>D: obtenir_activitats(categoria, estat)
    D->>BD: SELECT activitats amb WHERE
    BD-->>D: Resultats de la consulta
    D-->>F: Activitats filtrades
    F->>D: obtenir_estadistiques()
    D->>BD: Consultar totals globals i objectiu sense filtres
    BD-->>D: Totals i objectiu
    D-->>F: Estadístiques globals
    F->>D: obtenir_categories()
    D->>BD: SELECT DISTINCT categoria
    BD-->>D: Categories
    D-->>F: Categories disponibles

    alt Hi ha activitats coincidents
        F-->>N: HTTP 200 - Resum i llistat filtrat
        N-->>E: Mostrar resultats
    else No hi ha activitats coincidents
        F-->>N: HTTP 200 - Resum i missatge informatiu
        N-->>E: No s'han trobat activitats amb aquests filtres
    end

    E->>N: Prémer Netejar filtres
    N->>F: GET /
    Note over F,BD: Es repeteix la consulta inicial sense filtres
    F-->>N: HTTP 200 - Resum i llistat complet
    N-->>E: Mostrar totes les activitats
```


## 4. Requisits

### Iteració 1
- RF-01: El sistema CampusCredits ha de guardar les activitats en una base de dades SQLite local.
- RF-02: Si la base de dades no existeix, el sistema CampusCredits ha de crear-la amb la taula d'activitats buida.
- RF-03: El sistema CampusCredits ha de proveir a l'estudiant la capacitat de modificar el nom, la categoria, la data, els crèdits i l'estat d'una activitat existent.
- RF-04: Quan l'estudiant demana modificar una activitat, el sistema CampusCredits ha de mostrar un nou formulari amb els camps de nom, categoria, data, crèdits i estat, omplerts per defecte amb els valors antics.
- RF-05: Si algun dels camps modificats és buit, el sistema CampusCredits no ha de desar els canvis i ha de mostrar el missatge d'error "Cap camp pot estar buit".
- RF-06: Si el nou valor dels crèdits és negatiu o zero, el sistema CampusCredits no ha de desar els canvis i ha de mostrar el missatge d'error "Els crèdits han de ser positius".
- RF-07: Quan es modifica una activitat, el sistema CampusCredits no ha de modificar el seu id.
- RF-08: Quan l'estudiant modifica l'activitat amb camps vàlids, el sistema CampusCredits ha de guardar els canvis a la base de dades.
- RF-09: El sistema CampusCredits ha de proveir a l'estudiant la capacitat d'eliminar una activitat existent.
- RF-10: Abans d'eliminar una activitat, el sistema CampusCredits ha de demanar una confirmació a l'estudiant.
- RF-11: Quan l'estudiant elimina una activitat, el sistema CampusCredits ha d'eliminar-la de la base de dades.
- RF-12 (US-04): El sistema CampusCredits ha de proveir a l'estudiant la capacitat d'afegir una activitat indicant-ne el nom, la categoria, la data, els crèdits i l'estat de reconeixement.
- RF-13 (US-04): Si algun dels camps obligatoris d'una nova activitat és buit, el sistema CampusCredits ha de rebutjar el registre i mostrar el missatge "Cap camp pot estar buit".
- RF-14 (US-04): Si els crèdits introduïts no són un nombre enter positiu, el sistema CampusCredits ha de rebutjar el registre i mostrar el missatge "Els crèdits han de ser un nombre enter positiu".
- RF-15 (US-04): Quan l'estudiant desa una activitat amb totes les dades vàlides, el sistema CampusCredits ha de registrar-la a la base de dades SQLite amb un identificador únic generat automàticament.
- RF-16 (US-05): El sistema CampusCredits ha de proveir a l'estudiant la capacitat de consultar totes les activitats registrades, mostrant-ne el nom, la categoria, la data, els crèdits i l'estat de reconeixement.
- RF-17 (US-05): Si no hi ha activitats registrades, el sistema CampusCredits ha de mostrar el missatge "No hi ha activitats registrades".
- RF-18 (US-04): Si la data introduïda no correspon a una data vàlida en format dd/mm/aaaa o l'estat no és "pendent" ni "reconegut", el sistema CampusCredits ha de rebutjar el registre i informar de l'error sense modificar la base de dades.
- RF-19: Si la data modificada no és una data vàlida en format dd/mm/aaaa, el sistema CampusCredits no ha de desar els canvis i ha de mostrar el missatge d'error "La data ha de tenir el format dd/mm/aaaa".
- RF-20: Si els crèdits modificats no són un nombre enter, el sistema CampusCredits no ha de desar els canvis i ha de mostrar el missatge d'error "Els crèdits han de ser un nombre enter".

- RNF-01: El sistema CampusCredits ha de mostrar els estats "reconegut" en blau i "pendent" en taronja.
- RNF-02: El sistema CampusCredits ha de mostrar botons amb el text "Modificar" i "Eliminar" en blanc amb fons blau a la part dreta de cada activitat.
- RNF-03: El sistema CampusCredits ha de mostrar els missatges d'error amb el text en vermell, com a finestra emergent.
- RNF-04: El sistema CampusCredits ha de mostrar els missatges de confirmació amb el text en verd de manera discreta a sota del botó i sense finestres emergents ni rediriments.
- RNF-05: El sistema CampusCredits ha de funcionar sense connexió a internet ni dependre d'API externes.
- RNF-06: El sistema CampusCredits ha de posar el fons de color blau molt clar.
- RNF-07: El sistema CampusCredits ha de posar les taules sense línies verticals, els seus títols en negreta.

### Iteració 2
- RF-21: El sistema ha de calcular la suma dels crèdits de totes les activitats amb estat reconegut.

- RF-22: El sistema ha de calcular la suma dels
  crèdits de totes les activitats amb estat pendent.

- RF-23: El sistema ha de mostrar els totals de
  crèdits reconeguts i pendents a la pàgina principal.

- RF-24: Quan no hi hagi activitats d'un determinat
  estat, el sistema ha de mostrar zero crèdits
  per a aquell estat.

- RF-25: El sistema ha de permetre a l'estudiant
  filtrar les activitats per categoria.

- RF-26: El sistema ha de permetre a l'estudiant
  filtrar les activitats per estat de reconeixement.

- RF-27: Quan l'estudiant seleccioni una categoria
  i un estat, el sistema ha de mostrar únicament
  les activitats que compleixin ambdós criteris.

- RF-28: El sistema ha de permetre restablir els
  filtres i mostrar totes les activitats.

- RF-29: Quan cap activitat compleixi els criteris
  seleccionats, el sistema ha de mostrar el missatge
  "No s'han trobat activitats amb aquests filtres".

- RF-30: El sistema ha de mantenir els totals
  globals de crèdits independentment dels filtres
  aplicats al llistat.

- RF-31: El sistema ha d'actualitzar els totals
  mostrats després de cada alta, modificació
  o eliminació correcta d'una activitat.

- RF-32: El sistema CampusCredits ha de guardar l'objectiu de crèdits de l'estudiant a la base de dades.
- RF-33: Si l'estudiant no ha fixat cap objectiu, el sistema CampusCredits ha de considerar l'objectiu com a 0 crèdits.
- RF-34: El sistema CampusCredits ha de proveir a l'estudiant la capacitat d'establir i modificar el seu objectiu de crèdits.
- RF-35: Si l'objectiu introduït és negatiu, el sistema CampusCredits no ha de desar-lo i ha de mostrar el missatge d'error "Els crèdits de l'objectiu han de ser positius o zero".
- RF-36: El sistema CampusCredits ha de calcular els crèdits que falten com la resta entre l'objectiu i els crèdits reconeguts, o zero si els crèdits reconeguts igualen o superen l'objectiu.
- RF-37: El sistema CampusCredits ha de mostrar una barra de progrés amb els crèdits reconeguts respecte de l'objectiu.
- RF-38: El sistema CampusCredits ha de mostrar l'objectiu i els crèdits que falten, juntament amb els totals definits a RF-23.
- RF-39: El sistema CampusCredits ha de mostrar el percentatge que representen els crèdits reconeguts respecte de l'objectiu.
- RF-40: Si els crèdits reconeguts superen l'objectiu, el sistema CampusCredits ha de mostrar el percentatge com a 100%.
- RF-41: Si l'objectiu és igual a zero, el sistema CampusCredits ha de mostrar el percentatge com a 100%.

- RNF-08: El sistema CampusCredits ha de mostrar el botó per modificar l'objectiu com un llapis blau petit al costat de l'objectiu.
- RNF-09: El sistema CampusCredits ha de mostrar les estadístiques dels crèdits a sobre de la barra de progrés.
- RNF-10: El sistema CampusCredits ha de mostrar el percentatge a la dreta de la barra de progrés.
- RNF-11: El sistema CampusCredits ha de mostrar els títols de les estadístiques ("Crèdits reconeguts", "Crèdits pendents" i "Falten per a l'objectiu") en negreta, de color blau molt fosc i amb la primera lletra en majúscula.
- RNF-12: El sistema ha de situar el nombre de crèdits de cada estadística just a sota del seu títol.
- RNF-13: El sistema CampusCredits ha de mostrar els crèdits reconeguts del mateix color blau que l'estat "reconegut" del llistat i els crèdits pendents del mateix color taronja que l'estat "pendent".
- RNF-14: El sistema CampusCredits ha de mostrar els crèdits de les estadístiques amb el format "x ECTS", on x és el nombre de crèdits.
- RNF-15: El sistema CampusCredits ha de mostrar el percentatge de la barra de progrés amb un decimal.

## 5. Criteris d’acceptació i proves (Gherkin scenarios)

### Iteració 1
- GS-01: Modificació correcta d'una activitat.
Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 |  3      | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana modificar l'activitat amb id 1, aleshores el formulari mostra els valors actuals de l'activitat (nom "Taller de programació", categoria "Formació", data "01/10/2026", crèdits 3 i estat "reconegut"), i quan canvia els crèdits a 4, aleshores l'activitat passa a ser de 4 crèdits i la resta de camps no canvien.

- GS-02: Modificació d'una activitat amb algun camp buit.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria | data       | credits | estat     |
  | 1  | Taller de programació       | Formació  | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana modificar l'activitat amb id 1 i deixa el camp nom buit,
  aleshores el sistema no desa els canvis i mostra el missatge d'error "Cap camp pot estar buit"
  i l'activitat amb id 1 conserva el nom "Taller de programació".

- GS-03: Modificació d'una activitat amb crèdits iguals a 0.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria | data       | credits | estat     |
  | 1  | Taller de programació       | Formació  | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana modificar l'activitat amb id 1 i canvia els crèdits a 0,
  aleshores el sistema no desa els canvis
  i mostra el missatge d'error "Els crèdits han de ser positius"
  i l'activitat amb id 1 conserva els 3 crèdits.

- GS-04: Modificació d'una activitat amb crèdits negatius.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria | data       | credits | estat     |
  | 1  | Taller de programació       | Formació  | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana modificar l'activitat amb id 1 i canvia els crèdits a -2,
  aleshores el sistema no desa els canvis i mostra el missatge d'error "Els crèdits han de ser positius"
  i l'activitat amb id 1 conserva els 3 crèdits.

- GS-05: Canvi de l'estat de reconeixement d'una activitat.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom              | categoria | data       | credits | estat   |
  | 3  | Curs d'anglès B2 | Idiomes   | 10/01/2027 | 4       | pendent |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana modificar l'activitat amb id 3 i canvia l'estat a "reconegut",
  aleshores el sistema desa el canvi
  i l'activitat amb id 3 passa a tenir l'estat "reconegut".

- GS-06: Eliminació d'una activitat.
Atès que la base de dades SQLite conté la següent activitat:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana eliminar l'activitat amb id 3 i confirma l'eliminació,
  aleshores el sistema esborra l'activitat amb id 3 de la base de dades i la resta d'activitats es mantenen sense canvis.

- GS-07: Cancel·lació de l'eliminació d'una activitat.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant demana eliminar l'activitat amb id 1 i cancel·la la confirmació,
  aleshores el sistema no esborra l'activitat i l'activitat amb id 1 continua a la base de dades. 

  - GS-08: Alta correcta d'una activitat (RF-12, RF-15).
  Atès que la base de dades no conté activitats,
  quan l'estudiant registra una activitat amb nom "Curs de Python", categoria "Formació", data "14/12/2026", crèdits 2 i estat "pendent",
  aleshores el sistema desa l'activitat amb un identificador únic
  i la mostra al llistat amb totes les dades introduïdes.

- GS-09: Alta amb camps obligatoris buits (RF-13).
  Atès que l'estudiant es troba al formulari d'alta,
  quan intenta desar una activitat deixant el nom buit,
  aleshores el sistema mostra "Cap camp pot estar buit"
  i no registra cap activitat nova.

- GS-10: Alta amb crèdits incorrectes (RF-14).
  Atès que l'estudiant es troba al formulari d'alta amb la resta de camps vàlids,
  quan intenta registrar una activitat amb 0, -2, 1.5 o un valor no numèric com a crèdits,
  aleshores el sistema mostra "Els crèdits han de ser un nombre enter positiu"
  i no modifica la base de dades.

- GS-11: Consulta d'activitats registrades (RF-16).
  Atès que la base de dades conté les activitats següents:

  | nom | categoria | data | credits | estat |
  |---|---|---|---|---|
  | Curs de Python | Formació | 14/12/2026 | 2 | pendent |
  | Voluntariat | Voluntariat | 10/12/2026 | 3 | reconegut |

  quan l'estudiant accedeix al llistat d'activitats,
  aleshores el sistema mostra les dues activitats amb totes les seves dades.

- GS-12: Consulta del registre buit (RF-17).
  Atès que la base de dades no conté activitats,
  quan l'estudiant accedeix al llistat,
  aleshores el sistema mostra "No hi ha activitats registrades".

- GS-13: Alta amb data o estat incorrectes (RF-18).
  Atès que l'estudiant es troba al formulari d'alta amb la resta de camps vàlids,
  quan intenta desar una activitat amb la data "30/02/2026" o amb l'estat "desconegut",
  aleshores el sistema informa de l'error
  i no registra l'activitat.


### Iteració 2

### Escenaris Gherkin

- GS-14: Càlcul del resum de crèdits (RF-21, RF-22, RF-23).
  Atès que l'estudiant té dues activitats reconegudes de 3 i 5 crèdits
  i dues activitats pendents de 2 crèdits cadascuna,
  quan accedeix a la pàgina principal,
  aleshores el sistema mostra 8 crèdits reconeguts
  i 4 crèdits pendents.

- GS-15: Resum sense activitats (RF-24).
  Atès que l'estudiant no té cap activitat registrada,
  quan accedeix a la pàgina principal,
  aleshores el sistema mostra 0 crèdits reconeguts
  i 0 crèdits pendents.

- GS-16: Resum sense activitats d'un estat (RF-21, RF-22, RF-24).
  Atès que l'estudiant té una activitat reconeguda de 3 crèdits
  i no té cap activitat pendent,
  quan accedeix a la pàgina principal,
  aleshores el sistema mostra 3 crèdits reconeguts
  i 0 crèdits pendents.

- GS-17: Actualització del resum després d'una modificació (RF-31).
  Atès que l'estudiant té 8 crèdits reconeguts i 4 crèdits pendents,
  quan modifica una activitat pendent de 2 crèdits
  i canvia el seu estat a "reconegut",
  aleshores el sistema mostra 10 crèdits reconeguts
  i 2 crèdits pendents.

- GS-18: Filtratge per categoria (RF-25).
  Atès que l'estudiant té activitats de diferents categories,
  quan selecciona la categoria "Formació",
  aleshores el sistema mostra únicament les activitats
  que pertanyen a aquesta categoria.

- GS-19: Filtratge per estat (RF-26).
  Atès que l'estudiant té activitats reconegudes i pendents,
  quan selecciona l'estat "pendent",
  aleshores el sistema mostra únicament les activitats
  amb aquest estat.

- GS-20: Combinació de filtres (RF-27).
  Atès que l'estudiant té activitats de diferents categories i estats,
  quan selecciona la categoria "Formació"
  i l'estat "pendent",
  aleshores el sistema mostra únicament les activitats
  que compleixen ambdós criteris.

- GS-21: Restabliment dels filtres (RF-28).
  Atès que l'estudiant ha aplicat un o més filtres al llistat,
  quan prem el botó "Netejar filtres",
  aleshores el sistema elimina els filtres aplicats
  i mostra totes les activitats registrades.

- GS-22: Filtratge sense resultats (RF-29).
  Atès que l'estudiant té activitats registrades,
  quan aplica uns filtres que no coincideixen amb cap activitat,
  aleshores el sistema mostra el missatge
  "No s'han trobat activitats amb aquests filtres".

- GS-23: Independència del resum respecte als filtres (RF-30).
  Atès que l'estudiant té 8 crèdits reconeguts i 4 crèdits pendents,
  quan selecciona el filtre d'estat "pendent",
  aleshores el sistema mostra únicament les activitats pendents al llistat
  i manté el resum global de 8 crèdits reconeguts
  i 4 crèdits pendents.

- GS-24: Actualització del resum després d'una alta (RF-31).
  Atès que l'estudiant té 8 crèdits reconeguts i 4 crèdits pendents,
  quan registra correctament una nova activitat pendent de 3 crèdits,
  aleshores el sistema mostra 8 crèdits reconeguts
  i 7 crèdits pendents.

- GS-25: Actualització del resum després d'una eliminació (RF-31).
  Atès que l'estudiant té 8 crèdits reconeguts i 4 crèdits pendents,
  quan elimina correctament una activitat reconeguda de 3 crèdits,
  aleshores el sistema mostra 5 crèdits reconeguts
  i 4 crèdits pendents.

- GS-26: Fixació correcta d'un objectiu (RF-32, RF-34, RF-21, RF-22, RF-36, RF-37, RF-38, RF-39).
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |

  quan l'estudiant fixa l'objectiu a 10 crèdits, aleshores el sistema desa l'objectiu a la base de dades
  i mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "3 ECTS" per a l'objectiu
  i mostra el percentatge "70,0%".

- GS-27: Fixació d'un objectiu negatiu (RF-35).
  Atès que l'objectiu fixat actualment és de 10 crèdits, quan l'estudiant fixa l'objectiu a -5 crèdits,
  aleshores el sistema no desa el canvi i mostra el missatge d'error "Els crèdits de l'objectiu han de ser positius o zero" i l'objectiu continua sent de 10 crèdits.

- GS-28: Mostrar estadístiques quan l'objectiu és igual a 0 (RF-41).
  Atès que la base de dades SQLite conté les mateixes activitats que a GS-26
  i l'objectiu fixat és de 0 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "0 ECTS" per a l'objectiu i mostra el percentatge "100,0%".

- GS-29: Mostrar estadístiques quan el nombre de crèdits reconeguts és inferior a l'objectiu (RF-21, RF-22, RF-36, RF-39).
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |
  i l'objectiu fixat és de 20 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "13 ECTS" per a l'objectiu i mostra el percentatge "35,0%".

- GS-30: Mostrar estadístiques quan el nombre de crèdits reconeguts és igual a l'objectiu (RF-36, RF-39).
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |
  i l'objectiu fixat és de 7 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "0 ECTS" per a l'objectiu i mostra el percentatge "100,0%".

- GS-31: Mostrar estadístiques quan el nombre de crèdits reconeguts és superior a l'objectiu (RF-36, RF-40).
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |
  i l'objectiu fixat és de 5 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "0 ECTS" per a l'objectiu i mostra el percentatge "100,0%".

- GS-32: Mostrar estadístiques quan no hi ha cap crèdit reconegut (RF-21, RF-22, RF-36, RF-39).
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                    | categoria | data       | credits | estat   |
  | 3  | Curs d'anglès B2       | Idiomes   | 10/01/2027 | 4       | pendent |
  i l'objectiu fixat és de 10 crèdits,
  quan l'estudiant consulta les estadístiques, aleshores el sistema mostra "0 ECTS" de crèdits reconeguts, "4 ECTS" de crèdits pendents i "10 ECTS" per a l'objectiu i mostra el percentatge "0,0%".

- GS-33: Objectiu per defecte quan l'estudiant no n'ha fixat cap (RF-33).
  Atès que l'estudiant no ha fixat cap objectiu,
  quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "0 ECTS" per a l'objectiu.
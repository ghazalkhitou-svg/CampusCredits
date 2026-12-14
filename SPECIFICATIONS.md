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
- US-06: Com a estudiant, vull poder fixar un objectiu de nombre de crèdits per tal de tenir una meta clara de quant crèdits assolir.
- US-07: Com a estudiant, vull poder visualitzar una barra que mostri el progrés del meu objectiu per tal de mantenir seguiment del meu progrès de manera ràpida.
- US-08: Com a estudiant, vull poder modificar el meu objectiu per tal de que reflecteixi la meva situació actual en cas de que canviï.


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

- RNF-01: El sistema CampusCredits ha de mostrar els estats "reconegut" en blau i "pendent" en taronja.
- RNF-02: El sistema CampusCredits ha de mostrar botons amb el text "Modificar" i "Eliminar" en blanc amb fons blau a la part dreta de cada activitat.
- RNF-03: El sistema CampusCredits ha de mostrar els missatges d'error amb el text en vermell, com a finestra emergent.
- RNF-04: El sistema CampusCredits ha de mostrar els missatges de confirmació amb el text en verd de manera discreta a sota del botó i sense finestres emergents ni rediriments.
- RNF-05: El sistema CampusCredits ha de funcionar sense connexió a internet ni dependre d'API externes.
- RNF-06: El sistema CampusCredits ha de posar el fons de color blau molt clar.
- RNF-07: El sistema CampusCredits ha de posar ha de posar les taules sense línies verticals, els seus títols en negreta.

## Iteració 2
- RF-12: El sistema CampusCredits ha de guardar l'objectiu de crèdits de l'estudiant a la base de dades.
- RF-13: Si l'estudiant no ha fixat cap objectiu, el sistema CampusCredits ha de considerar l'objectiu com a 0 crèdits.
- RF-14: El sistema CampusCredits ha de proveir a l'estudiant la capacitat d'establir i modificar el seu objectiu de crèdits.
- RF-15: Si l'objectiu introduït és negatiu, el sistema CampusCredits no ha de desar-lo i ha de mostrar el missatge d'error "Els crèdits de l'objectiu han de ser positius o zero".
- RF-16: El sistema CampusCredits ha de calcular els crèdits reconeguts com la suma dels crèdits de totes les activitats en estat "reconegut".
- RF-17: El sistema CampusCredits ha de calcular els crèdits pendents com la suma dels crèdits de totes les activitats en estat "pendent".
- RF-18: El sistema CampusCredits ha de calcular els crèdits que falten com la resta entre l'objectiu i els crèdits reconeguts, o zero si els crèdits reconeguts igualen o superen l'objectiu.
- RF-19: El sistema CampusCredits ha de mostrar una barra de progrés amb els crèdits reconeguts respecte de l'objectiu.
- RF-20: El sistema CampusCredits ha de mostrar les estadístiques "crèdits reconeguts", "crèdits pendents", "falten per a l'objectiu" i l'objectiu.
- RF-21: El sistema CampusCredits ha de mostrar el percentatge que representen els crèdits reconeguts respecte de l'objectiu.
- RF-22: Si els crèdits reconeguts superen l'objectiu, el sistema CampusCredits ha de mostrar el percentatge com a 100%.
- RF-23: Si l'objectiu és igual a zero, el sistema CampusCredits ha de mostrar el percentatge com a 100%.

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

### Iteració 2
- GS-08: Fixació correcta d'un objectiu.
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

- GS-09: Fixació d'un objectiu negatiu.
  Atès que l'objectiu fixat actualment és de 10 crèdits, quan l'estudiant fixa l'objectiu a -5 crèdits,
  aleshores el sistema no desa el canvi i mostra el missatge d'error "Els crèdits de l'objectiu han de ser positius o zero" i l'objectiu continua sent de 10 crèdits.

- GS-10: Mostrar estadístiques quan l'objectiu és igual a 0.
  Atès que la base de dades SQLite conté les mateixes activitats que a GS-08
  i l'objectiu fixat és de 0 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "0 ECTS" per a l'objectiu i mostra el percentatge "100,0%".

- GS-11: Mostrar estadístiques quan el nombre de crèdits reconeguts és inferior a l'objectiu.
  Atès que la base de dades SQLite conté les següents axtivitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |
  i l'objectiu fixat és de 20 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "13 ECTS" per a l'objectiu i mostra el percentatge "35,0%".

- GS-12: Mostrar estadístiques quan el nombre de crèdits reconeguts és igual a l'objectiu.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |
  i l'objectiu fixat és de 7 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "0 ECTS" per a l'objectiu i mostra el percentatge "100,0%".

- GS-13: Mostrar estadístiques quan el nombre de crèdits reconeguts és superior a l'objectiu.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                         | categoria   | data       | credits | estat     |
  | 1  | Taller de programació       | Formació    | 01/10/2026 | 3       | reconegut |
  | 2  | Voluntariat banc d'aliments | Voluntariat | 15/11/2026 | 2       | reconegut |
  | 3  | Curs d'anglès B2            | Idiomes     | 10/01/2027 | 4       | pendent   |
  | 4  | Torneig de bàsquet UAB      | Esport      | 20/03/2027 | 1       | pendent   |
  | 5  | Jornada de ciberseguretat   | Formació    | 05/05/2027 | 2       | reconegut |
  i l'objectiu fixat és de 5 crèdits, quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "7 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "0 ECTS" per a l'objectiu i mostra el percentatge "100,0%".

- GS-14: Mostrar estadístiques quan no hi ha cap crèdit reconegut.
  Atès que la base de dades SQLite conté les següents activitats:
  | id | nom                    | categoria | data       | credits | estat   |
  | 3  | Curs d'anglès B2       | Idiomes   | 10/01/2027 | 4       | pendent |
  i l'objectiu fixat és de 10 crèdits,
  quan l'estudiant consulta les estadístiques, aleshores el sistema mostra "0 ECTS" de crèdits reconeguts, "5 ECTS" de crèdits pendents i "10 ECTS" per a l'objectiu i mostra el percentatge "0,0%".

  - GS-15: Objectiu per defecte quan l'estudiant no n'ha fixat cap.
  Atès que l'estudiant no ha fixat cap objectiu,
  quan l'estudiant consulta les estadístiques,
  aleshores el sistema mostra "0 ECTS" per a l'objectiu.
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

### Iteracio 1
- US-01: Com a estudiant, vull corregir les dades d'una activitat (nom, categoria, data o crèdits) per tal de rectificar els errors comesos en registrar-la.
- US-02: Com a estudiant, vull canviar l'estat de reconeixement d'una activitat per tal que els meus crèdits reconeguts reflecteixin la meva situació real.
- US-03: Com a estudiant, vull eliminar una activitat per tal de mantenir el meu registre net quan ja no la faig.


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

### Iteracio 1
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

- RNF-01: El sistema CampusCredits ha de mostrar els estats "reconegut" en blau i "pendent" en taronja.
- RNF-02: El sistema CampusCredits ha de mostrar botons amb el text "Modificar" i "Eliminar" en blanc amb fons blau a la part dreta de cada activitat.
- RNF-03: El sistema CampusCredits ha de mostrar els missatges d'error amb el text en vermell, com a finestra emergent.
- RNF-04: El sistema CampusCredits ha de mostrar els missatges de confirmació amb el text en verd de manera discreta a sota del botó i sense finestres emergents ni rediriments.
- RNF-05: El sistema CampusCredits ha de funcionar sense connexió a internet ni dependre d'API externes.
- RNF-06: El sistema CampusCredits ha de posar el fons de color blau molt clar.
- RNF-07: El sistema CampusCredits ha de posar ha de posar les taules sense línies verticals, els seus títols en negreta.

## 5. Criteris d’acceptació i proves (Gherkin scenarios)

### Iteracio 1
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

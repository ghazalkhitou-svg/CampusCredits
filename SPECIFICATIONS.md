# SPECIFICATIONS.md — Sistema Tasks_app (v1.0)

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

## 5. Criteris d’acceptació i proves (Gherkin scenarios)


# AGENTS.md — Directives per a OpenCode

## Entorn i Stack Tècnic
- Backend Web: Flask (Python)
- Frontend: HTML5, CSS3 i plantilles Jinja2. Persistència: SQLite3 (opció 1).
- Entorn de Test i IA: pytest + OpenCode (BigPickle)
Entorn de desenvolupament i control de versions: Docker, Git i GitHub. L’aplicació no dependrà d’API externes.

## Comandes de Desenvolupament
- Executar aplicació: `python3 src/app.py`
- Executar tots els tests: `python3 -m pytest test`

## Regles de Gestió de Tasques (`TASKS.md`)
1. Llegeix `TASKS.md` i identifica la següent tasca amb estat `[ ]`.
2. Canvia l'estat de la tasca actual a `[/]` abans d'iniciar la codificació.
3. Executa ÚNICAMENT una sola tasca per torn.
4. Verifica que el codi compleixi els requisits i escenaris Gherkin de `SPECIFICATIONS.md`.
5. Quan estigui completada i verificada (tests passen), canvia l'estat a `[x]`.
6. Atura't i demana confirmació a l'usuari abans de passar a la següent tasca.
7. Si les proves fallen després de 3 intents de depuració, atura't i espera instruccions.

## Convencions de Codi
- Estil: PEP8.
- Idioma del codi i comentaris: català
- Noms de fitxers de codi en minúscules i snake_case
- Les rutes Flask només gestionen peticions; la lògica de dades va a `db.py`/`models.py`.
- Plantilles Jinja2 a `templates/` i CSS a `static/`.
- Cada escenari Gherkin de `SPECIFICATIONS.md` ha de tenir almenys un test a `test/`

## Restriccions de Desenvolupament
- Crea ÚNICAMENT els tests que indiqui la tasca actual de `TASKS.md`. No creïs fitxers de test ni tests addicionals que no es demanin
- El model de dades (taules, camps i tipus) ha de seguir exactament el diagrama de classes Mermaid de `SPECIFICATIONS.md`. No afegeixis, eliminis ni reanomenis entitats o atributs sense autorització explícita de l'usuari.
- Només pots crear o modificar fitxers a `src/`, `templates/`, `static/`, `test/` i `data/`.
- No instal·lis llibreries externes no autoritzades (només Flask i pytest).
- Mantén la compatibilitat amb els requisits i escenaris entre els diferents increments.
- Valida totes les dades abans de desar-les (camps obligatoris, crèdits positius). No canviïs l'ID d'una activitat.
- Executa els tests amb una base de dades SQLite temporal independent (`tmp_path`) i dates controlades o relatives. No modifiquis la BD real del projecte durant els tests.
- Excepció: pots actualitzar l'estat de la tasca a `TASKS.md` quan sigui imprescindible. No modifiquis `SPECIFICATIONS.md`, `AGENTS.md` ni la configuració sense autorització explícita de l'usuari.
- En acabar cada tasca, mostra els fitxers modificats, les comprovacions i el resultat dels tests. Atura't perquè l'usuari revisi els canvis i faci el commit. No facis commits ni push automàticament.

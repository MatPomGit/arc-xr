# MSC-AR-P22 — Neuroadaptive Social XR z odrębną personalizacją uczestników współpracy

**Program:** `arc-xr` · **obszar:** `collaborative-xr` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Neuroadaptive Social XR z odrębną personalizacją uczestników współpracy.

- **Proponowany wynik główny:** Różnica liczby błędów koordynacji na przydzielony wspólny cel, w tym nieukończony..
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** AB/BA na poziomie dyad; stały skład, role i czas, równoważne zestawy przydzielonych celów, indywidualna vs grupowa polityka. Sparowane różnice po dyadach, bootstrap dyad; SESOI 0,10 błędu na cel. Pilotaż 20 osób = 10 dyad; główne N osób wielokrotność 20, sekwencje zrównoważone po dyadach. Nie traktować członków jako niezależnych replikacji. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** nie wskazano jawnej relacji.

## Stanowisko badawcze

**`ST-03`**: status `PROPOSED_BY_SCOPE`, kwalifikacja aparatury `NOT_VERIFIED`. Jest to mapa planistyczna, nie raport uruchomionego stanowiska.

## Aplikacje

- **`app-xr`** (`APP-ARC-07`): rola `OPTIONAL`, bramka `RESEARCH_GO`, status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-audio`**: `SCOPE_CONSOLIDATED_PLAN`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-events`**: `PLANNED_NOT_CREATED`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-track`**: `NEW_SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-unity`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-vis`**: `RENAMED_ARCHITECTURE_ONLY`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-vlm`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`OptiCore`**: `PRIVATE_REPOSITORY_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.

## Proweniencja i bramki

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-16`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

## Rozwinięcie projektowe 0.5.0

Proponowana definicja jednego błędu na cel: nieosiągnięcie poprawnego wspólnego stanu w ustalonym limicie, z zachowaniem każdego przydzielonego celu. Korekty i wyniki ról osobno. Proponowane 20 celów na blok, równoważne zestawy, identyczny budżet informacji. Dokładna analiza 225 hipotetycznych zestawów marginesów wykazuje możliwość pogorszenia błędu zespołu mimo poprawy obu ról; [wynik](results/coupling.json). Zatwierdzenie operacjonalizacji, kwalifikacja stanowiska i plan mocy pozostają otwarte. H1–H3, N i statusy bez zmian.

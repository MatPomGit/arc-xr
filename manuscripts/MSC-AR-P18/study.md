# MSC-AR-P18 — Wyjaśnialna neuroadaptacja XR a zaufanie i immersja

**Program:** `arc-xr` · **obszar:** `explainable-xr` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Wyjaśnialna neuroadaptacja XR a zaufanie i immersja.

- **Proponowany wynik główny:** Różnica między warunkami w różnicy prawdopodobieństw przyjęcia poprawnej i błędnej rekomendacji.
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** AB/BA, identyczne rekomendacje, zadanie i czas; wierne wyjaśnienie vs brak wyjaśnienia; zrównoważona poprawność rekomendacji i jawna omylność systemu. Sparowany kontrast per osoba, bootstrap osób, SESOI 0,10. Samoopis zaufania oraz immersja pomocniczo; bez wniosku o równoważności immersji. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** `MSC-AR-P06`.

## Rozwinięty projekt 0.5.0 (23.12.2026)

Dwa bloki po 24 próby (12 poprawnych i 12 błędnych wskazówek), AB/BA, dwie równoważone formy I/II, decyzja przed i po wskazówce. Kontrolowany algorytm stosuje jedną cechę, referencja dwie. Wierność objaśnienia wiąże go z rzeczywistą regułą, również przy błędnej rekomendacji. Nie mierzy się sygnałów fizjologicznych w wariancie minimalnym. Główny estymand i SESOI 0,10 pozostają bez zmian.

[Symulacja planistyczna](analysis/planning.py) i [wynik JSON](results/planning.json): 24 scenariusze × 1000 syntetycznych badań, 399 replik bootstrapu osób z równoważeniem sekwencji. Studentyzowany przedział w scenariuszu zerowym: 0,043–0,061 odrzuceń (percentylowy 0,055–0,099). Przy hipotetycznym efekcie 0,10 i 80 rekrutowanych osobach: 83,3–85,9% dodatniego wykrycia. NumPy 2.3.5, Python 3.12.16; ziarno 181223. Odtworzenie: `python manuscripts/MSC-AR-P18/analysis/planning.py`. Wyłącznie planistyczny generator, bez danych osób. 80 jest kandydatem, nie zamrożoną liczebnością. Następnie osobny pilotaż n=20 po uzyskaniu wymaganych zgód; ocena zależności prób, braków, czasu i stabilności miary, ponowna kalibracja przy utrzymaniu SESOI.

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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-12`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

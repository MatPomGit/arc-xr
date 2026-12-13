# MSC-AR-P07 — Wyprzedzająca predykcja przeciążenia poznawczego przed błędem w zadaniu AR

**Program:** `arc-xr` · **obszar:** `adaptive-cognitive-load` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Wyprzedzająca predykcja przeciążenia poznawczego przed błędem w zadaniu AR.

- **Proponowany wynik główny:** Różnica średniego użytecznego czasu wyprzedzenia po wszystkich błędach, w sekundach, z zerem dla niewykrytych..
- **Odrębność i ograniczenia:** Predykcja przed zdarzeniem vs reaktywny adaptacyjny HUD z XR P01. Dodatkowa niezależność wymaga testu foresight bez przecieku etykiet.
- **Plan metodologii:** Pasywna regresja logistyczna z historią telemetrii vs reguła reaktywna. Horyzont 2 s, budżet 2 fałszywe alarmy/h ustalany na walidacji. Cechy dostępne przed rzeczywistą chwilą alarmu; jednoznaczne dopasowanie alarmu do błędu. Bootstrap po osobach, sesje i błędy zagnieżdżone; zewnętrzny podział po osobach. Raport czułości, alarmów/h, przekroczeń budżetu i opóźnień end-to-end. SESOI 0,25 s. Bez niezależnej etykiety obciążenia wnioskować o błędzie, nie przeciążeniu. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** `MSC-AR-P01`, `MSC-AR-P27`.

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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-01`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

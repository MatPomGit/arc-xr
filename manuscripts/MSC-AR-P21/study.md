# MSC-AR-P21 — Agent XR uczący się preferencji użytkownika w czasie

**Program:** `arc-xr` · **obszar:** `longitudinal-personalization` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Agent XR uczący się preferencji użytkownika w czasie.

- **Proponowany wynik główny:** Różnica liczby korekt na 20 przydzielonych wyborów, pamięć minus reguła stała..
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** AB/BA, stała reguła vs pamięć najczęściej wybieranej preferencji z wcześniejszych prób, bez RL. Dwadzieścia przydzielonych wyborów w każdej sesji, oddzielna historia warunków. Sparowana różnica per osoba i bootstrap osób; SESOI 2 korekty. Raport odmów i braków; nie usuwać ich z mianownika. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-15`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

## Doprecyzowanie modelowe 2026-12-23 (propozycja do T02)

Dwie równoważne formy prezentacji; 20 okazji historii i 20 odroczonych okazji oceny na warunek, oddzielne historie, aktualizacja po jawnej decyzji; remis i brak historii oznaczają wariant bazowy 0. Warianty, odstęp sesji i komparator wymagają zatwierdzenia. W analizie wrażliwości liczba nieznanych okazji ogranicza różnicę korekt przez ostre granice opisane w manuskrypcie. SESOI i pilotaż bez zmian.

[Dokładny model](analysis/preference.py), [raport](results/preference.json): dziewięć warunków syntetycznych, bez danych uczestników; porównanie prekursora Findlater i McGrenere (2004), abstrakt i metody oraz Gajos i Weld (2004), sekcje 1 i 2.3. Oficjalne abstrakty Li i wsp. (v2, 2026) i Lee i wsp. (2025) potwierdzają zakres pozostałych źródeł, nie pełne wyniki. T01/T02 pozostają niezaliczone.

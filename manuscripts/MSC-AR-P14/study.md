# MSC-AR-P14 — Empatyczny awatar AI adaptujący komunikację do pobudzenia użytkownika

**Program:** `arc-xr` · **obszar:** `social-agents` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Empatyczny awatar AI adaptujący komunikację do pobudzenia użytkownika.

- **Proponowany wynik główny:** Różnica odsetka poprawnie wykonanych rozpoczętych instrukcji, adaptacja minus styl stały..
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** AB/BA, skryptowane komunikaty adaptowane prostą regułą vs stałe, identyczna semantyka, liczba i długość komunikatów. Stan pobudzenia wymaga niezależnej kwalifikacji. Średnia sparowanych różnic per osoba i bootstrap osób; SESOI 5 p.p. Nie interpretować reguły jako detekcji emocji bez walidacji. Raport braków i opóźnień. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** `MSC-AR-P06`.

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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-08`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

## Doprecyzowanie T02 (propozycja 2026-12-23)
Wynik główny pozostaje efektem całej polityki. [Model](main.tex) rozdziela efekt zmiany udziału stylu i dopasowania go do stanu; komparator yoked wyłącznie jako możliwe późniejsze rozszerzenie. Równoważność semantyczna, rejestr rzeczywiście odtworzonego przekazu, niezależna ocena wykonania, jawny timeout i skrajne granice braków. Konfirmacyjny H1, SESOI 5 p.p., AB/BA, pilotaż 20 i główne N niezablokowane. [Dokładny test algebraiczny](analysis/policy.py) nie stanowi pomiaru uczestników. T02 nadal NOT_VERIFIED.

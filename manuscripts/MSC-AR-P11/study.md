# MSC-AR-P11 — Metapoznanie w XR: informacja zwrotna o szacowanym obciążeniu

**Program:** `arc-xr` · **obszar:** `metacognition` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Metapoznanie w XR: informacja zwrotna o szacowanym obciążeniu.

- **Proponowany wynik główny:** Różnica ECE między warunkami, pięć z góry ustalonych równych przedziałów pewności, ważenie częstościami prób w danym warunku..
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** AB/BA, oszacowanie obciążenia ze zweryfikowanego i zamrożonego estymatora vs neutralny HUD; identyczne zadania. Pewność 0--100 przed informacją o poprawności. Bootstrap po osobach, ECE obliczane ponownie w każdej replice; SESOI 0,05. Brier pomocniczo jako trafność probabilistyczna, nie czysta kalibracja. Raport liczności przedziałów i braków; wrażliwość na rozkład pewności. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-05`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

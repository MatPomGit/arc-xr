# MSC-AR-P09 — Wykrywanie błądzenia myślami i odzyskiwanie uwagi z EEG i okulografii

**Program:** `arc-xr` · **obszar:** `attention-adaptation` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Wykrywanie błądzenia myślami i odzyskiwanie uwagi z EEG i okulografii.

- **Proponowany wynik główny:** Różnica average precision (AP) fuzji i silniejszej pojedynczej modalności wybranej w walidacji wewnętrznej..
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** Stanowisko ekranowe EEG i Tobii; losowe sondy uwagi co 30--60 s, odpowiedź o stanie tuż przed sondą, cechy z 5 s poprzedzających sondę. Regresja logistyczna z tym samym przetwarzaniem cech. Zewnętrzny podział po osobach, bootstrap po osobach; raport częstości klas i braków modalności. SESOI AP 0,05. Samoopis jako referencja, nie EEG ani obiektywna prawda o myślach. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** `MSC-AR-P01`.

## Stanowisko badawcze

**`ST-03`**: status `PROPOSED_BY_SCOPE`, kwalifikacja aparatury `NOT_VERIFIED`. Jest to mapa planistyczna, nie raport uruchomionego stanowiska.

## Aplikacje

- **`app-eeg-neurolyze`** (`APP-ARC-03`): rola `OPTIONAL`, bramka `RESEARCH_GO`, status repozytorium `ALTERNATE_EXISTING_APP`, istniejący odpowiednik `eeg-neurolyze`.
- **`app-eye-desktop`** (`APP-ARC-05`): rola `SIGNAL_SOURCE`, bramka `DEVICE_RIGHTS`, status repozytorium `PLANNED_NOT_CREATED`.
- **`app-xr`** (`APP-ARC-07`): rola `OPTIONAL`, bramka `RESEARCH_GO`, status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-audio`**: `SCOPE_CONSOLIDATED_PLAN`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-events`**: `PLANNED_NOT_CREATED`, powiązanie planowane przez `app-eeg-neurolyze`, `app-eye-desktop`, `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-eye`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-eye-desktop`; wykonanie integracji niezweryfikowane.
- **`lib-sig`**: `RENAMED_PARTIAL_CORE`, powiązanie planowane przez `app-eeg-neurolyze`; wykonanie integracji niezweryfikowane.
- **`lib-sim`**: `PLANNED_NOT_CREATED`, powiązanie planowane przez `app-eeg-neurolyze`; wykonanie integracji niezweryfikowane.
- **`lib-track`**: `NEW_SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-unity`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-vis`**: `RENAMED_ARCHITECTURE_ONLY`, powiązanie planowane przez `app-eye-desktop`, `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-vlm`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`OptiCore`**: `PRIVATE_REPOSITORY_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.

## Proweniencja i bramki

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-03`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

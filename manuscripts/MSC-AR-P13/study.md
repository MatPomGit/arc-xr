# MSC-AR-P13 — Generatywna sztuka interaktywna XR a zadaniowe poczucie sprawczości

**Program:** `arc-xr` · **obszar:** `affective-xr` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Generatywna sztuka interaktywna XR a zadaniowe poczucie sprawczości.

- **Proponowany wynik główny:** Różnica zadaniowej oceny sprawczości 0--100 po bloku, reakcja minus odtwarzanie.
- **Odrębność i ograniczenia:** Przed zatwierdzeniem wymagany przegląd źródłowego protokołu i pokrewnych publikacji.
- **Plan metodologii:** AB/BA, generator reagujący na sygnał vs odtwarzanie dopasowanej wcześniejszej sekwencji niezależnie od uczestnika; identyczna estetyka i czas. Sparowana średnia różnic, bootstrap osób, SESOI 10 punktów. Ocena pojedynczego zadania nie jest zwalidowaną skalą cechy ani miarą skuteczności terapii. Komfort i zaangażowanie dodatkowo. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-07`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

## Dopracowanie T02 (projekt do odbioru)

Kandydat na blok: 12 równych okien działania (dwa znaki, po 6 każdego), identyczny renderer w obu warunkach. B używa niezależnego losowania znaków, nie sekwencji dopasowanej do aktualnego ruchu. Techniczny wskaźnik zgodności nie zastępuje odpowiedzi 0–100. Dokładna enumeracja `analysis/contingency.py` pokazuje przypadkową zgodność ≥75% w 37/924 zbilansowanych sekwencji B dla 12 zdarzeń. Estymator: równoważona po kolejności średnia różnic, bootstrap osób stratyfikowany według kolejności; analiza przedziałów możliwości przy brakach bez MAR. Bez ustalenia N i bez zmiany SESOI; pilotaż nadal warunkowy. Odróżnić brak wejścia od niezgodności, zachować mianownik wszystkich zaplanowanych okien. Zob. main.tex i `results/contingency.json`.

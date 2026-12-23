# MSC-AR-P25 — Behawioralny koszt wstrzymania adaptacji XR wobec adaptacji statycznej i reaktywnej

**Program:** `arc-xr` · **obszar:** `uncertainty-aware-adaptation` · **rodzaj:** `IDEA` · **etap źródłowy:** `DETAILED_CONCEPT`.

## Projekt badania

**Przedmiot:** Behawioralny koszt wstrzymania adaptacji XR wobec adaptacji statycznej i reaktywnej.

- **Proponowany wynik główny:** Różnica odsetka błędów na przydzielony krok, abstencja minus reaktywna reguła..
- **Odrębność i ograniczenia:** Weryfikacja skutku polityki odmowy w badaniu użytkowników; osobne pytanie wobec kalibracji predykatora XR-IDEA-11.
- **Plan metodologii:** AB/BA, abstencja zależna od niepewności vs stała reguła reaktywna, identyczna liczba okazji do pomocy; kontrola statyczna jedynie opisowa, poza głównym kontrastem. Sparowana różnica per osoba, bootstrap osób, SESOI 5 p.p. Nie warunkować efektu na faktycznie dostarczonej pomocy. Próg ustalić na niezależnej walidacji. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** `MSC-AR-P17`, `MSC-AR-P01`.

## Stanowisko badawcze

**`ST-03`**: status `PROPOSED_BY_SCOPE`, kwalifikacja aparatury `NOT_VERIFIED`. Jest to mapa planistyczna, nie raport uruchomionego stanowiska.

## Aplikacje

- **`app-2d-desktop`** (`APP-ARC-01D`): rola `OPTIONAL`, bramka `RESEARCH_GO`, status repozytorium `PLANNED_NOT_CREATED`.
- **`app-xr`** (`APP-ARC-07`): rola `OPTIONAL`, bramka `RESEARCH_GO`, status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-audio`**: `SCOPE_CONSOLIDATED_PLAN`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-events`**: `PLANNED_NOT_CREATED`, powiązanie planowane przez `app-2d-desktop`, `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-eye`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-2d-desktop`; wykonanie integracji niezweryfikowane.
- **`lib-study`**: `PLANNED_NOT_CREATED`, powiązanie planowane przez `app-2d-desktop`; wykonanie integracji niezweryfikowane.
- **`lib-track`**: `NEW_SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-unity`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-vis`**: `RENAMED_ARCHITECTURE_ONLY`, powiązanie planowane przez `app-2d-desktop`, `app-xr`; wykonanie integracji niezweryfikowane.
- **`lib-vlm`**: `SCAFFOLD_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.
- **`OptiCore`**: `PRIVATE_REPOSITORY_EXISTS`, powiązanie planowane przez `app-xr`; wykonanie integracji niezweryfikowane.

## Proweniencja i bramki

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-19`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

## Dopracowanie propozycji T02 (2026-12-23)

Model p, r1, r0, b, h i dokładna analiza 108 hipotetycznych kombinacji są w main.tex oraz analysis/. Weryfikacja rachunkowa nie jest badaniem uczestników. Propozycja po 24 okazje w każdym bloku AB/BA, nowe zrównoważone zestawy, identyczne wejście i generator wskazówek. Próg na niezależnej walidacji. Etykieta błędu niezależna od podanej wskazówki; bootstrap całych par osób i granice braków e/K do (e+m)/K. H1 jedyny kontrast potwierdzający; H2/H3 eksploracyjne. Pilotaż 20 po zgodach, główna liczebność pozostaje nieustalona. Tor statyczny opisowy.

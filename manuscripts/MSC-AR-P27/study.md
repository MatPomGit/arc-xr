# MSC-AR-P27 — Odporność adaptacyjnego HUD na błędy estymacji obciążenia poznawczego

**Program:** `arc-xr` · **obszar:** `adaptive-cognitive-load` · **rodzaj:** `IDEA` · **etap źródłowy:** `PROTOCOL_IDEA`.

## Projekt badania

**Przedmiot:** Odporność adaptacyjnego HUD na błędy estymacji obciążenia poznawczego.

- **Proponowany wynik główny:** Różnica odsetka kroków replay z błędnym stanem HUD, watchdog minus brak ochrony.
- **Odrębność i ograniczenia:** Robustness adaptacji na błędnych sygnałach, zamiast zwykłej skuteczności statycznego vs adaptacyjnego HUD w MSC-AR-P01.
- **Plan metodologii:** Deterministyczny replay ze znanym referencyjnym stanem HUD; zachowanie ostatniego bezpiecznego stanu i powrót do statycznego HUD po timeout vs brak ochrony. Zamrozić profile opóźnień i dropout przed testem. Sparowane różnice po niezależnych scenariuszach; bootstrap scenariuszy, liczba zbędnych przełączeń dodatkowo. N scenariuszy według precyzji. To benchmark techniczny, nie pomiar błędów poznawczych. Empiryczny eksperyment odrębny, po zgodach. [ROADMAP](ROADMAP.md), [plan liczebności](../mvp_plan.md).
- **Powiązane MSC:** `MSC-AR-P01`, `MSC-AR-P07`.

## Wykonany benchmark rozwojowy (23.12.2026)

Wersja 0.5.0 opisuje prosty binarny informacyjny HUD (wyłącznie dodatkowe objaśnienie; podstawowa instrukcja pozostaje widoczna). [Kod replay](analysis/replay.py) i [wynik JSON](results/replay.json) obejmują 40 odrębnie generowanych scenariuszy, po 10 dla czterech rodzin, po 1200 kroków przy 10 Hz. Pięć profili testuje brak zakłócenia, opóźnienie 0–20 kroków, okresowy zanik 25/100 kroków, ich połączenie oraz przekłamanie 10% świeżych wartości. Watchdog ma limit wieku 10 kroków i odrzuca spóźnione znaczniki. Regulator referencyjny zachowuje ostatnią dostarczoną wartość. Parametry i wyniki nie są kalibracją urządzeń.

Średni kontrast po trzech profilach transportowych: −4,00 p.p. (bootstrap warstwowy po scenariuszach 95%: −4,46 do −3,58 p.p.); 38/40 scenariuszy z poprawą. Sam zanik: +1,54 p.p. błędu i więcej braków wymaganej pomocy. Kontrola bez zakłóceń: 0 błędów; kontrola przekłamania świeżej wiadomości: identyczne wyniki. Jest to eksploracyjny benchmark rozwojowy, nie zamrożony test H1 ani dowód empiryczny.

Odtworzenie (Python 3.12.16, biblioteka standardowa): z katalogu repozytorium `python manuscripts/MSC-AR-P27/analysis/replay.py`; test `python -m unittest discover -s tests -p test_hud_replay.py -v`. Weryfikacja obejmuje pełny raport i osobne testy kontraktu granicy wieku, porządku komunikatów i metryk. Wersja końcowa wymaga odrębnych scenariuszy, zamrożenia wag/progu i weryfikacji niestandardowych kosztów błędów. Bez rekrutacji w benchmarku programu.

## Stanowisko badawcze

**`ST-03`**: status `PROPOSED_BY_SCOPE`, kwalifikacja aparatury `NOT_VERIFIED`. Jest to mapa planistyczna, nie raport uruchomionego stanowiska.

## Aplikacje

- **`app-2d-desktop`** (`APP-ARC-01D`): rola `COMPARATOR`, bramka `RESEARCH_GO`, status repozytorium `PLANNED_NOT_CREATED`.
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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `PROTO-AR-01`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

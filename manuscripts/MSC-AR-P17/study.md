# MSC-AR-P17 — Kalibracja niepewności rozpoznania stanu użytkownika a selektywna abstencja adaptatora XR

**Program:** `arc-xr` · **obszar:** `uncertainty-aware-adaptation` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

## Projekt badania

**Przedmiot:** Kalibracja niepewności rozpoznania stanu użytkownika a selektywna abstencja adaptatora XR.

- **Proponowany wynik główny:** różnica ryzyka błędu selekcji według niepewności względem losowej selekcji przy docelowym pokryciu 80%, z bootstrapem po osobach. Na niezależnym zbiorze testowym z co najmniej dwiema kwalifikującymi się decyzjami (n >= 2) wybierać k = floor(0,8*n) decyzji o najmniejszej niepewności; faktyczne pokrycie k/n może być niższe niż 0,8. Każda kwalifikująca się decyzja ma jednakową wagę, więc osoby z większą liczbą decyzji wnoszą większą wagę; jest to estymand decyzjowy, nie średnia ryzyk po osobach. Ryzyko selekcji to liczba błędów wśród k wybranych podzielona przez k. Oczekiwane ryzyko losowej selekcji bez zwracania wynosi liczba błędów wśród n podzielona przez n. Kontrast to pierwsze ryzyko minus drugie; ujemna wartość oznacza przewagę. Remisy rozstrzygać deterministycznie identyfikatorem niezależnym od etykiety, unikalnym w obrębie testu. Bootstrap losuje osoby ze zwracaniem i zachowuje wszystkie ich decyzje; powtórzona osoba otrzymuje numer kopii, a klucz remisu składa się z identyfikatora oryginalnej decyzji i numeru kopii. W każdej replice ponownie obliczyć n, k, selekcję i kontrast; raportować odrębnie faktyczne pokrycie progu zamrożonego na walidacji. Koszty abstencji i interwencji wymagają dodatkowych założeń i nie stanowią głównego wyniku.
- **Odrębność i ograniczenia:** Metoda selekcji / ocena prawdopodobieństwa abstencji; nie efekt behawioralny odrzucenia adaptacji.
- **Plan metodologii:** [ROADMAP.md](ROADMAP.md), [main.tex](main.tex); ściśle rosnąca kalibracja nie zmienia AURC. Próg wdrożeniowy ustalany na walidacji, faktyczne pokrycie raportowane odrębnie.
- **Powiązane MSC:** `MSC-AR-P01`, `MSC-AR-P25`.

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

Źródło opisuje publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); pierwotny identyfikator `XR-IDEA-11`.

Weryfikacja badania wymaga oceny praw do danych, niezależności wyniku, sposobu doboru próby, etyki i bezpieczeństwa stanowiska, o ile dotyczą tematu. Wszystkie zależności oprogramowania są **kandydaturami**, nie zatwierdzonymi wdrożeniami. Nie przedstawiono nieistniejących pomiarów ani statystyk.

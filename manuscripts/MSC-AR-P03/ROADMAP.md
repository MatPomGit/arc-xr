# ROADMAP — MSC-AR-P03 — Okluzja i asynchronia renderowania AR a zmęczenie

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P03, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać renderowanie referencyjne z jednym kontrolowanym poziomem opóźnienia; główny wynik: zmiana wcześniej wybranej skali dyskomfortu wzrokowego. Pełny układ okluzja × opóźnienie pozostaje rozszerzeniem. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować scenę Unity z kontrolowanym opóźnieniem; zmierzyć rzeczywistą latencję, ustalić limit ekspozycji i reguły przerwania. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Technicznie zweryfikować latencję, potem po zgodach ocenić wykonalność dwóch warunków; pilotaż nie jest testem potwierdzającym. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować zmianę dyskomfortu względem warunku referencyjnego, raportować faktyczną latencję i przerwania. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalne renderowanie referencyjne vs jeden kontrolowany poziom opóźnienia; kandydat: zmiana wcześniej wybranej skali dyskomfortu wzrokowego. Mierzyć rzeczywistą latencję, kontrolować czas i oświetlenie, zachować kryteria przerwania. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Ustalenia wstępne T01 (2026-12-01)

Wstępny kierunek T01: instrumentalny pomiar rzeczywistej latencji, rozdzielenie składowych opóźnienia i charakterystyka jitteru, zamiast wnioskowania wyłącznie z nominalnego ustawienia renderera. Częściowa macierz źródeł nie wystarcza do potwierdzenia nowości; kierunek warunkowy.

Rekonstrukcja z zachowanej treści odpowiedzi z 1 grudnia 2026 r. (rewizja bazowa `62f538f507417597ea8a793fdb7198091794aab6`), nie odzysk oryginalnego blobu ani pełnego przeglądu literatury. Brak potwierdzonego zapisu pierwotnego etapu. Statusy tabeli, zgody i bramki pozostają bez zmian.

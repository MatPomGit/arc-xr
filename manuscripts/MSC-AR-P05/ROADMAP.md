# ROADMAP — MSC-AR-P05 — Weryfikacja poprawności sekwencji manualnej w AR na podstawie dowodów wizualnych

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P05, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać wykrywanie kroków bez pamięci z prostą sekwencją stanów; główny wynik: czułość pominięć przy ustalonym limicie fałszywych alarmów. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować offline Python/VLM benchmark jednej bezpiecznej procedury z etykietami kroków i pominięć; rozbudowane grafy odłożyć. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić zgodność etykiet i podział niezależnych procedur; bez autonomicznych interwencji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzony benchmark techniczny na legalnie dostępnych danych; udział ludzi tylko po odrębnej decyzji i zgodach. | Manifest scen/sekwencji, wersje, logi i odchylenia | T04 GO i wymagane uprawnienia | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować czułość pominięć przy ustalonym limicie fałszywych alarmów i niepewność. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast VLM bez pamięci vs VLM z sekwencją kroków; czułość pominięć przy ustalonym limicie fałszywych alarmów. Jedna bezpieczna procedura, offline, bez autonomicznych interwencji. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Ustalenia wstępne T01 (2026-12-01)

Kwalifikacja E0 wskazała niezweryfikowaną bibliografię i niespójności protokołu oraz brak ustalonych progów i liczebności. Nie odnotowano ukończonego audytu T01 ani nowego projektu analizy. Przed przejściem do T02 zweryfikować te braki; nie traktować kwalifikacji jako wykonania badania.

Rekonstrukcja z zachowanej treści odpowiedzi z 1 grudnia 2026 r. (rewizja bazowa `62f538f507417597ea8a793fdb7198091794aab6`), nie odzysk oryginalnego blobu ani pełnego przeglądu literatury. Brak potwierdzonego zapisu pierwotnego etapu. Statusy tabeli, zgody i bramki pozostają bez zmian.

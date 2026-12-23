# ROADMAP — MSC-AR-P06 — Współdzielenie uwagi i komunikacja człowiek-agent w AR

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P06, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać prosty kursor przestrzenny z prostym awatarem przy identycznych komunikatach i opóźnieniu; główny wynik: czas poprawnego ustanowienia wspólnego obiektu. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować dwie równoważne sceny Unity, logować poprawność, czas i opóźnienie; pełnego agenta i dodatkowe modalności odłożyć. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić równoważność komunikatów i scen, po zgodach pilotaż wykonalności. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować kontrast czasu poprawnego wskazania z jawną obsługą niepowodzeń. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast kursor przestrzenny vs prosty awatar; identyczne komunikaty i opóźnienie. Kandydat: czas poprawnego ustanowienia wspólnego obiektu, bez pełnego agenta konwersacyjnego. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Decyzja projektowa T02 (2026-12-13)

Dwa warunki AB/BA: kursor i prosty awatar o tej samej informacji, chwili prezentacji, skali celu i limicie czasu. Zegar od faktycznej prezentacji do pierwszego poprawnego wyboru; niepowodzenie do limitu traktowane jako cenzurowane. Mediana czasu i 95% CI po uczestnikach; gdy mediana nieidentyfikowalna, jawnie raportować brak estymacji, ograniczony średni czas do zdarzenia jako analiza pomocnicza. Pilotaż 20, próg praktyczny 10% czasu referencyjnego (założenie projektowe). Przed T02 zakończyć T01; bez okulometrii HMD. Plan prospektywny; szczegóły pilotażu i bramki w [planie minimalnym](../mvp_plan.md). Nie zmienia statusu T01/T02 ani zgód.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; czas poprawnego wskazania z jawną obsługą niepowodzeń. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

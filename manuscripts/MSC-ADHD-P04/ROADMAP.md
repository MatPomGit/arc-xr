# ROADMAP — MSC-ADHD-P04 — Transfer regulacji do ucieleśnionej interakcji i AR

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-ADHD-P04, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Uzgodnić ze źródłowym protokołem trzy warunki crossover: stacjonarny, ucieleśniony bez AR i ucieleśniony AR; osobno zaplanować randomizowane badanie transferu kontekstu. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować równoważne zadania i wspólną telemetrię recovery; sprawdzić dostępność urządzeń i zgodność zegarów. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Zweryfikować równoważność zadań, konfuzje urządzenia i kolejności oraz akceptację; po zgodach osobny pilotaż. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować kontrasty crossover i odrębny efekt transferu, bez łączenia tych estymandów. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Zachować równoważne zadania embodied/non-AR/AR, oddzielne miary transferu, kontrolę zakłóceń i akceptację urządzeń. Badanie empiryczne wymaga osobnej zgody.

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

### Decyzja projektowa T02 (2026-12-13)

Lokalny companion źródła zewnętrznego: nie zmieniać kanonicznego protokołu bez weryfikacji właściciela i źródła. Zachować trzy warunki S/E/A (kontrasty E−S i A−E rozdzielają ucieleśnienie i AR) oraz odrębny randomizowany transfer. Dla dokładnie równych sześciu sekwencji przy wymaganiu wielokrotności 20 używać wielokrotności 60; pilotaż 20 może być rozłożony 3–4 osoby na sekwencję i nie służy testowaniu hipotez. Ostateczne N z wariancji właściwego kontrastu, nie z liczby obserwacji. Statusy bez zmian; najpierw ustalić kanoniczne źródło (#33).

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; kontrasty crossover i odrębny efekt transferu, nie łączyć estymandów. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

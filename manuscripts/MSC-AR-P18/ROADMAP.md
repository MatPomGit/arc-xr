# ROADMAP — MSC-AR-P18 — Wyjaśnialna neuroadaptacja XR a zaufanie i immersja

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P18, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać wyjaśnienia adaptacji z kontrolą o identycznej funkcjonalności; rozdzielić zaufanie, kalibrację polegania i immersję. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Przygotować identyczne funkcjonalnie warianty wyjaśnień i logi polegania na systemie. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić zrozumiałość, równoważność funkcji i kontrolę błędów. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Rozdzielić deklarowane zaufanie, kalibrację polegania i immersję. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

### Decyzja projektowa T02 (2026-12-13)

Projekt dwóch warunków AB/BA: wierne wyjaśnienie vs brak wyjaśnienia, identyczna rekomendacja, czas i zadanie; jawna omylność systemu. Adekwatne zaufanie operacjonalizować jako różnicę prawdopodobieństwa przyjęcia poprawnej i niepoprawnej rekomendacji przy zbalansowanej poprawności; główny efekt to różnica tej miary między warunkami, bootstrap uczestników. Samoopis zaufania i immersja pomocniczo; nie wnioskować o równoważności immersji bez mocy. Pilotaż 20 osób po zgodach, planistyczny SESOI 0,10 dla efektu różnicy różnic.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Dowody rozwojowe T01/T02 (23.12.2026)

| Źródło i zakres zweryfikowany | Granica wniosku |
| --- | --- |
| [Batool i in. 2025, pełny tekst](https://www.gadgad.me/assets/publications/EXAD_Framework_for_Designing_Explanations_in_Adaptive_User_Interfaces.pdf), sekcje III–IV | Ramy EXAD, zależność wyjaśnienia od rodzaju adaptacji; nie jest testem P18 |
| [Buçinca i in. 2021, pełny tekst](https://scholar.harvard.edu/files/zbucinca/files/bucinca2021trust.pdf), wprowadzenie i dyskusja, art. 188 | Wymuszanie namysłu a nadmierne poleganie i oceny subiektywne; nie sama wierność wyjaśnienia |
| [Schemmer i in. 2023, pełny tekst](https://www.cs.ubc.ca/~conati/522/532b-2024/papers/NewSping2024/IUI2023BestPaperExplanationsAndRelianceOnAI.pdf), sekcja 3, s. 413–414 | RAIR/RSR uwzględniają początkową decyzję; główne D P18 pozostaje inną miarą |
| [Rejc i in. 2026, opis instytucjonalny](https://tugraz.elsevierpure.com/en/publications/an-investigation-of-trust-and-overreliance-on-conversational-inst/) | Manipulacja błędami w AR i rozróżnienie zaufania oraz polegania; pełny tekst niedostępny, brak szczegółowego wnioskowania |

[Manuskrypt 0.5.0](main.tex), [kod planistyczny](analysis/planning.py) i [raport](results/planning.json) rozwijają projekt bez wykonania pomiaru osób. T01 nadal NOT_VERIFIED (przegląd selektywny), T02–T07 BLOCKED. Kandydat 80 osób po pilotażu 20, warunkowo przy SESOI 0,10; bez zamrożenia. Dalsze kryterium: uzgodnić materiał prób, zatwierdzić i zamrozić protokół, przeprowadzić dopuszczony pilotaż.

## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; oddzielić deklarowane zaufanie, kalibrację polegania i immersję. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

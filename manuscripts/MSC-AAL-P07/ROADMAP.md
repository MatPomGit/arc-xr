# ROADMAP — MSC-AAL-P07 — Pomoc przestrzenna AR wobec interfejsu 2D w wykonywaniu bezpiecznych czynności domowych

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AAL-P07, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać przestrzenne instrukcje AR i 2D na równoważnych bezpiecznych czynnościach; mierzyć błędy i czas. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Przygotować sparowane instrukcje AR i 2D, logowanie błędów i czasu dla bezpiecznych czynności. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić równoważność instrukcji i scenariuszy, reguły przerwania i dostępność urządzenia. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować kontrast błędów oraz czasu z kontrolą trudności czynności. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Ustalenia wstępne T01 (2026-12-01)

Wstępny audyt T01 wskazał NO-GO dla twierdzenia o nowości samego porównania AR z 2D; warunkowy kierunek dalszej pracy to interakcja formy instrukcji z charakterem kroku (przestrzenny vs sekwencyjny), przy kontroli równoważności treści i trudności oraz wspólnej interpretacji poprawności i czasu. Quest 3, monitor i Python to kandydaci do weryfikacji technicznej, nie potwierdzona konfiguracja. Macierz sześciu źródeł wymaga ponownego odtworzenia i weryfikacji.

Rekonstrukcja z zachowanej treści odpowiedzi z 1 grudnia 2026 r. (rewizja bazowa `62f538f507417597ea8a793fdb7198091794aab6`), nie odzysk oryginalnego blobu ani pełnego przeglądu literatury. Brak potwierdzonego zapisu pierwotnego etapu. Statusy tabeli, zgody i bramki pozostają bez zmian.

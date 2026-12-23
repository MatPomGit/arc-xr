# ROADMAP — MSC-AR-P27 — Odporność adaptacyjnego HUD na błędy estymacji obciążenia poznawczego

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P27, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać watchdog z regulatorem reaktywnym bez ochrony w deterministycznym replay kontrolowanych zakłóceń; wynik: odsetek błędnych stanów HUD. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować replay wspólnych trajektorii i zakłóceń, watchdog z bezpiecznym stanem i powrotem do statycznego HUD oraz regulator bez ochrony. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Testować degradację, tryb awaryjny i koszt błędnych adaptacji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzony benchmark techniczny na niezależnych scenariuszach; eksperyment z ludźmi poza zakresem. | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować sparowaną różnicę błędnych stanów HUD po scenariuszach, z bootstrapem scenariuszy; nie interpretować jako błędów użytkownika. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

### Decyzja projektowa T02 (2026-12-13)

Najpierw deterministyczny replay HUD ze znanym stanem referencyjnym: prosta ochrona (utrzymaj ostatni bezpieczny stan, po przekroczeniu timeout wróć do statycznego HUD) vs brak ochrony. Zamrozić profile opóźnień i dropout przed testem; mierzyć błędne stany HUD i liczbę zbędnych przełączeń. Test jest techniczny, nie generuje ludzkich błędów poznawczych. Empiryczny estymand dodatkowych błędów zadania pozostaje odrębny, wymaga zgód i walidacji. N uczestników nie dotyczy replay; wielokrotności 20 dla ewentualnego badania z ludźmi.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Dowody rozwojowe T01–T03 (23.12.2026)

| Źródło pełnotekstowe | Zakres potwierdzony | Różnica względem P27 |
| --- | --- | --- |
| [Chiossi i in. 2022](https://doi.org/10.3390/bdcc6020055), sekcje 3–5 | Adaptacja złożoności bodźców VR przez EDA, filtracja, oddzielne miary użytkowe | Brak porównania zdefiniowanych w P27 polityk starzenia wiadomości |
| [Sun i Liao 2025](https://doi.org/10.1017/dsj.2025.10040), sekcje 3–4.2, 6 | Adaptacyjne przerwy w AR i wyniki zastępczej miary, bez rozstrzygnięcia przewagi zadaniowej | P27 mierzy błędne wyjścia programu |
| [Gajos i in. 2008](https://www.eecs.harvard.edu/~kgajos/papers/2008/kgajos-chi08-predictability.pdf), s. 1271–1274 | Kontrolowana manipulacja trafnością i przewidywalnością menu adaptacyjnego | Odmienny interfejs i manipulacja, bez błędów transportu |
| [Nasri 2025](https://arxiv.org/html/2504.06461v1), sekcje 3–4 (wersja autorska) | Plan adaptacji VR na podstawie okulometrii i HRV, wcześniejsze dane klasyfikacji | Nie stanowi zakończonego porównania odporności polityk |

Wstępny wkład: dekompozycja błędu stanu i porównanie timeout z prostym regulatorem na sparowanych scenariuszach. T01 nadal NOT_VERIFIED: przegląd selektywny, nie przeszukanie pełnego stanu techniki. Zrealizowano odtwarzalny [benchmark rozwojowy](analysis/replay.py) z [raportem](results/replay.json), opisano go w [manuskrypcie 0.5.0](main.tex). Nie zmienia to T02–T07 na PASS. Kolejny krok: doprecyzowanie i zamrożenie formalnego T02, następnie nowa pula niewidzianych scenariuszy. Nie ma wyników pomiaru człowieka ani walidacji urządzenia.

## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; benchmark niezależnych scenariuszy i błędne stany HUD, bez twierdzeń o błędach ludzi, eksperyment z ludźmi poza zakresem. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

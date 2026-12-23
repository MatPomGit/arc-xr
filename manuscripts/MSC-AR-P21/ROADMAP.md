# ROADMAP — MSC-AR-P21 — Agent XR uczący się preferencji użytkownika w czasie

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P21, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Operacjonalizować preferencje i ich zmianę; porównać uczenie online z polityką stałą w kolejnych sesjach, bez przecieku przyszłych danych. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować replay kolejnych sesji i politykę stałą; zamrozić kolejność aktualizacji. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić zmianę preferencji, cold start i przeciek przyszłych danych. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Ocenić użyteczność na przyszłych sesjach i stabilność aktualizacji. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

### Decyzja projektowa T02 (2026-12-13)

Dwa warunki AB/BA: stała reguła vs pamięć najczęściej wybieranej preferencji z poprzednich prób, bez RL. Stała liczba 20 przydzielonych wyborów na sesję; odmowy i korekty rejestrować, nie usuwać. Główny wynik liczba korekt na 20 okazji, sparowana różnica po osobie; projektowy SESOI 2 korekty. Pilotaż 20 osób, przed badaniem głównym oszacowanie wariancji różnic.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; użyteczność w przyszłych sesjach, stabilność aktualizacji i brak przecieku. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

### Analiza koncepcyjna T01, 2026-12-23

Przygotowano wstępną analizę odrębności i [exact-model](analysis/preference.py) ([raport](results/preference.json), 9 warunków) dla stabilnych i zmiennych preferencji. Model nie jest eksperymentem XR ani zamrożonym protokołem; T01 NOT_VERIFIED, T02 BLOCKED do decyzji GO. Wcześniejsze kryteria pozostają aktualne.

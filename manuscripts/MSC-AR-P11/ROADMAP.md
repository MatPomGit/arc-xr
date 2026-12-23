# ROADMAP — MSC-AR-P11 — Metapoznanie w XR: informacja zwrotna o szacowanym obciążeniu

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P11, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać informację zwrotną o obciążeniu z kontrolą; mierzyć kalibrację osądu i zachowanie zadaniowe. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | Projekt T02 dopuszczalny; zamrożenie wymaga decyzji właściciela |
| T03 | Przygotować warunki feedbacku i niezależny klucz poprawności osądu. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić zrozumiałość informacji zwrotnej i kalibrację pomiaru. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować kalibrację osądu i zachowanie zadaniowe oddzielnie. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, projekt estymandu i planu mocy; zamrożenie po akceptacji właściciela. Publikacja i pomiary wymagają odrębnych zgód.

## T01: wartość naukowa i wykonalność (2026-12-10)

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`; odczyt gałęzi roboczej: `ef07bcc5b2b38225777f968229d0b8c860df2d8d`. Przegląd ukierunkowany (nie systematyczny): cognitive load feedback AR/VR, metacognitive confidence calibration, perceptual decision feedback.

| Źródło | Dowód i pokrycie | Znaczenie dla P11 |
| --- | --- | --- |
| [Sun i Liao (2025)](https://doi.org/10.1017/dsj.2025.10040) | Fizjologicznie sterowane przerwy w zadaniu AR; spadek CSCR bez poprawy czasu wykonania | Precedens adaptacji obciążenia; P11 izoluje prezentację informacji, bez automatycznych przerw |
| [EXAD (2025)](https://doi.org/10.1109/ICHORA65333.2025.11017085) | Abstrakt wydawcy: ramy projektowania wyjaśnień adaptacji, czas i cechy użytkownika | Uzasadnia kontrolę formy i czasu wskazówki; sam opis interfejsu nie dowodzi kalibracji |
| [Haddara i Rahnev (2022)](https://doi.org/10.1177/09567976211032887) | Dwa randomizowane eksperymenty, łącznie 518 uczestników przed wykluczeniami; feedback poprawności ograniczał bias i poprawiał kalibrację bez poprawy czułości metapoznawczej | Bezpośredni precedens psychologiczny, lecz feedback poprawności po ocenie pewności, a nie oszacowanie obciążenia przed oceną pewności; wyników nie przenosić liczbowo do P11 |
| [Fleming i Lau (2014)](https://doi.org/10.3389/fnhum.2014.00443) | Przegląd rozróżnia bias, czułość i efektywność metapoznawczą | Oddzielić kalibrację probabilistyczną od rozróżniania poprawnych i błędnych decyzji oraz wykonania zadania |
| [Calibration Feedback With the Practical Scoring Rule Does Not Improve Calibration of Confidence](https://doi.org/10.1002/ffo2.199) | Abstrakt wydawcy: dwa eksperymenty (N=610 i 871), brak poprawy kalibracji po treningu z praktyczną regułą punktacji | Wynik zerowy jest informacyjny; nie zakładać korzyści ze wskazówki |
| [Examining sensory interference and adaptive feedback in VR-based learning for cognitive load management (2026)](https://www.sciencedirect.com/science/article/pii/S2451958826000199) | Indeksowany opis wydawcy: feedback w czasie rzeczywistym, CSCR i quiz; pełny tekst UNAVAILABLE | Bliski precedens VR; nie deklarować pierwszeństwa ani wykorzystywać efektów do mocy bez pełnego tekstu |

**GO dla przygotowania T02.** Wkład: rozszerzenie badań nad feedbackiem metapoznawczym na wskazówkę o szacowanym obciążeniu w XR oraz oszacowanie jej wpływu na zgodność pewności z poprawnością decyzji. Efekt zerowy lub pogorszenie kalibracji stanowią wartościowy rezultat przy odpowiedniej precyzji. P01 dotyczy adaptacji interfejsu do obciążenia, P07 predykcji błędu, P09 odzyskiwania uwagi, P10 retencji. P11 izoluje efekt udostępnienia informacji; nie zmienia trudności ani interfejsu poza wskazówką. Przy współdzielonych próbach ujawnić zależności. Nie deklarować bezwzględnej nowości.

Propozycja minimalna do T02 (nie zamrożony protokół): randomizacja uczestników do informacyjnego HUD albo neutralnego HUD o zbliżonej widoczności; jednakowe zadania z jednoznacznym kluczem odpowiedzi. Po decyzji, przed oceną pewności, wyświetlić wskaźnik oparty na wyłącznie dostępnych wcześniej cechach (np. trudność i czas odpowiedzi). Wskaźnik jest proxy obciążenia, wymaga niezależnej walidacji względem z góry ustalonego pomiaru obciążenia, nie względem poprawności ocenianej decyzji. W razie braku walidacji nie nazywać go oszacowaniem obciążenia. Pewność jako prawdopodobieństwo poprawności p, wynik y=0/1 z niezależnego klucza. Rozważyć uprzednio ustalony błąd kalibracji na poziomie uczestnika (np. ważona różnica kwadratowa pewności i częstości poprawności w stałych przedziałach, z oceną obciążenia estymatora w małych próbach); Brier jest właściwą regułą punktacji ogólnej, ale miesza kalibrację z rozdzielczością i nie jest czystą miarą kalibracji. Raportować trafność, czas, Brier i kierunek biasu osobno; przedziały niepewności na poziomie uczestnika. Neutralna kontrola identyfikuje efekt udostępnienia wskazówki, nie efekt jej trafności względem sugestii; trzecia kontrola nieinformatywna tylko po zatwierdzeniu etycznym i jeśli niezbędna dla H2. W T02 uzgodnić niespójność dwóch/trzech warunków szkicu i zakres H2/H3, margines oraz moc, bez modyfikacji hipotez bez zgody.

ST-03 NOT_VERIFIED, protokół README UNAVAILABLE (404), aplikacja opcjonalna i planowana według study.md. Prosty scenariusz XR, telemetria odpowiedzi i wspólny HUD wystarczą do przygotowania technicznego; EEG, okulometria i LLM zbędne w MVP. Kwalifikacja urządzenia i proxy przed pomiarami, etyka i zgody przed udziałem ludzi. Status concept/planned pozostaje bez zmian. T01 PASS wyłącznie dokumentacyjny: sprawdzono źródła, odrębność i koncepcyjną wykonalność; testy repozytorium i pomiary NOT_RUN. R1: zapis oceny i decyzji o przygotowaniu projektu, bez zamrożenia protokołu, zmiany statusu naukowego, kosztów, wdrożenia lub merge. Rollback: revert commitu.

## Decyzja projektowa T02 (2026-12-13)

Dwa warunki AB/BA: prawdziwa informacja o obciążeniu vs neutralny HUD; informacja nieinformatywna tylko rozszerzenie. Pewność 0–100 przed informacją o wyniku poprawności; główna miara ECE w 5 z góry ustalonych równych przedziałach, wspólny sposób ważenia, bootstrap po osobach; Brier jako dodatkowa miara trafności probabilistycznej, nie czystej kalibracji (https://doi.org/10.1093/jamia/ocz228). Pilotaż 20, SESOI ΔECE=0,05; symulacja uwzględniająca liczby prób w przedziałach. Estymator obciążenia zamrozić przed badaniem, bez sugerowania prawdy neuronalnej. Reguła liczebności i hierarchii w [planie minimalnym](../mvp_plan.md). Projekt nie zmienia statusu naukowego, uprawnień, T01 ani formalnego zamrożenia T02.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; kalibracja osądu i zachowanie zadaniowe oddzielnie. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

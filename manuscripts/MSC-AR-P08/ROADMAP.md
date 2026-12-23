# ROADMAP — MSC-AR-P08 — Adaptacja poziomu wyzwania XR a transfer poprawnego wykonania zadań

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P08, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać adaptację wyzwania z polityką stałą i ocenić transfer na odrębnych zadaniach bez adaptacji. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | Projekt T02 dopuszczalny; zamrożenie wymaga decyzji właściciela |
| T03 | Przygotować identyczne zadania treningowe i odrębny test bez adaptacji. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić równoważność ekspozycji, poziomy wyzwania i efekt praktyki. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować efekt transferu oddzielnie od wyniku treningowego. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, przygotowanie projektu estymandu i planu mocy; zamrożenie po akceptacji właściciela. Publikacja i pomiary wymagają odrębnych zgód.

## T01: wartość naukowa i wykonalność (2026-12-10)

Podstawa: main `0fafb5785c4743f080087efb878946dcad1b5887`, study.md, main.tex, AGENTS.md (aktualizacja wkładu 2026-12-10). Ukierunkowany przegląd, nie systematyczny. Wyszukiwanie: XR/VR adaptive vs fixed difficulty, motor learning, delayed retention, transfer. Zweryfikowano następujące źródła i rozróżnienia:

| Źródło | Dowód i pokrycie | Znaczenie dla P08 |
| --- | --- | --- |
| [Guadagnoli i Lee (2004)](https://doi.org/10.3200/JMBR.36.2.212-224) | Challenge Point Framework: zależność trudności funkcjonalnej od umiejętności | Uzasadnienie teoretyczne, bez gwarancji przewagi adaptacji w XR |
| [The efficacy of adaptive training in immersive virtual reality for a fine motor skill task (2025)](https://doi.org/10.1007/s10055-024-01083-z) | Prerejestrowana randomizacja, N=130; adaptacja ciągła vs ustalony wcześniej spersonalizowany trening z progresją. Transfer na fizyczny odpowiednik zadania: d=0,05 (kontakt), d=0,00 (czas); brak istotnej przewagi | Bezpośredni precedens i ważny wynik zerowy; P08 bada odroczony transfer do nowej sekwencji przy równym czasie treningu |
| [Investigation of algorithmic facilitation vs. self-led learning in complex skill development for operational training (2026)](https://doi.org/10.3389/frvir.2026.1892103) | Trzy randomizowane warunki, 30 prób w jednej sesji VR; autorzy jawnie wskazują brak oceny długoterminowej retencji i transferu do nowych zadań | Bezpośrednia przesłanka do odroczonego, niezależnego pomiaru |
| [Increased cognitive load in immersive virtual reality during visuomotor adaptation is associated with decreased long-term retention and context transfer (2022)](https://doi.org/10.1186/s12984-022-01084-6) | Porównanie HMD-VR i ekranu, pomiar po 24 h; słabsza retencja HMD, dowód transferu mniej jednoznaczny | Odroczenie i obciążenie mają znaczenie, lecz badano środowisko a nie politykę wyzwania |
| [Variable practice is superior to self-directed training for laparoscopic simulator training (2024)](https://doi.org/10.1007/s00464-024-10688-z) | RCT N=36, zmienny vs samodzielny trening i transfer do procedury salpingektomii (abstrakt wydawcy) | Transfer proceduralny jest mierzalny; zmienność treningu i adaptacja zależna od osiągnięć to odmienne interwencje |
| [Bateman i in., Optimising extended reality training (2025)](https://doi.org/10.1007/s10055-025-01217-x) | Model sieci bayesowskiej oparty na 41 badaniach XR, rozróżnienie uczenia i transferu | Synteza wspiera pytanie, lecz nie zastępuje randomizowanego kontrastu P08 |

**GO dla przygotowania T02.** Wkład: replikacja koncepcyjna i rozszerzenie do odroczonego transferu proceduralnego, mierzonego poprawnością nowego scenariusza przy jednakowej ekspozycji czasowej, bez adaptatora podczas testu. Wynik zerowy ma wartość informacyjną przy adekwatnej precyzji. Nie deklaruje się pierwszeństwa ani efektu dodatniego. Projekt minimalny: dwa równoległe losowane warunki, wspólne zadania i informacja zwrotna; różnicować wyłącznie politykę trudności (stały poziom vs prosta reguła na podstawie poprawności). Rozważyć wspólną kalibrację bazową i jedno odroczenie 24 h jako propozycję do T02, nie zamrożony protokół. Liczbę prób i rzeczywisty czas rejestrować; nie warunkować głównego efektu przyczynowego na zmiennych powstałych po randomizacji. Kontrast ocenia całkowity efekt polityki, nie izoluje zmienności trudności od adaptacji; warunek yoked byłby opcjonalnym rozszerzeniem.

Odrębność: P01 dotyczy bieżącej adaptacji interfejsu do obciążenia, P23 subiektywnego flow. P08 dotyczy poprawności odroczonego transferu; przy wspólnych danych jawnie ujawnić nakładanie próbek i uzasadnić niezależną hipotezę. Nie wymaga VLM, okulometrii ani dodatkowych czujników. ST-03 NOT_VERIFIED; aplikacja opcjonalna i planowana według study.md, brak dowodu uruchomienia. Protokół README UNAVAILABLE (404). Wykonalność koncepcyjna, kwalifikacja stanowiska i oprogramowania przed pomiarami; etyka, zgody, autoryzacja zmiany protokołu, rekrutacji i merge pozostają wymagane. Status concept/planned bez zmian. T01 PASS wyłącznie dokumentacyjny; pomiary i testy repozytorium NOT_RUN. Walidacja: sprawdzono kontrasty, wyniki i ograniczenia źródeł oraz zgodność z AGENTS.md, study.md i roadmapą. Cofnięcie: revert tego commitu.

## Decyzja projektowa T02 (2026-12-13)

Randomizowany układ równoległy 1:1, adaptacja trudności na podstawie ostatnich prób vs stały poziom, wyrównany czas i zasób ćwiczeń. Główny wynik: poprawność w nowym zadaniu motorycznym po 24 h bez adaptacji; różnica ryzyka per osoba, bootstrap po uczestnikach; wynik bazowy jako ustalona współzmienna. SESOI projektowy 5 p.p., pilotaż 20; liczebność z symulacji rozkładu poprawności i braków odroczonych. Bez wnioskowania o retencji treści (P10) i flow (P23). Reguła liczebności i hierarchii w [planie minimalnym](../mvp_plan.md). Projekt nie zmienia statusu naukowego, uprawnień, T01 ani formalnego zamrożenia T02.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; transfer oddzielnie od wyniku treningowego. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

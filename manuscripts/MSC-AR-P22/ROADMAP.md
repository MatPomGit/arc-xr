# ROADMAP — MSC-AR-P22 — Neuroadaptive Social XR z odrębną personalizacją uczestników współpracy

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P22, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Sekcja T01 poniżej: macierz 8 źródeł, GO warunkowe dla projektu T02 |
| T02 | Rozdzielić personalizację uczestników od wspólnej polityki; analizować wyniki z uwzględnieniem zależności w parach. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Przygotować zadania współpracy i logi osobne dla każdej osoby oraz pary. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić interferencję, równoważność warunków i kompletność obserwacji par. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować efekt z uwzględnieniem zależności diadycznych. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: opracować T02; zamrożenie protokołu wymaga autoryzacji właściciela. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.


## T01. Ocena wkładu i wykonalności (2026-12-10)

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`; dokumentacyjna ocena R1, bez zmiany protokołu, statusu IDEA, pomiarów ani publikacji. Ukierunkowane wyszukiwanie źródeł: collaborative virtual reality, personalized adaptive interface, dyadic physiological synchrony, adaptive scaffolding, team performance; odczyt stron publikacji i abstraktów, bez deklaracji kompletnego przeglądu systematycznego.

| Źródło (rok) | Ustalony zakres / podobieństwo | Kontrast P22 |
| --- | --- | --- |
| [Mini-Me: An Adaptive Avatar for Mixed Reality Remote Collaboration (2018)](https://doi.org/10.1145/3173574.3173620) | Adaptacja reprezentacji awatara w zdalnej współpracy AR/VR. | Porównanie indywidualnych polityk z polityką wspólną, a nie adaptacja reprezentacji partnera. |
| [A Systematic Review of Personalized Collaborative Systems (2020)](https://doi.org/10.3389/fcomp.2020.562679) | Personalizacja systemów współpracy ma precedensy, w tym adaptacja interakcji. | Kontrolowany test konkretnego kontrastu w diadach XR, z analizą asymetrii korzyści. |
| [Creating a social virtual reality application for psychological research: A tutorial (2025)](https://doi.org/10.3758/s13428-025-02693-4) | Metodologiczny precedens wieloosobowego VR, współdzielonego środowiska i rejestracji zachowania. | Wpływ polityki adaptacji na błędy współpracy; tutorial jest podstawą wykonalności, nie dowodem skuteczności. |
| [Physiologically informed predictability of a teammate’s future actions forecasts team performance (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12127580/) | Zadanie kooperacyjne w triadach VR i predykcja wykonania z sygnałów fizjologicznych. | Randomizowany kontrast polityk w diadach zamiast związku predyktora z wynikiem zespołu. |
| [From Adaptation to Intelligence: A Systematic Review of Data, Strategies, and Impact in Personalized VR (2025/2026, preprint v2)](https://arxiv.org/abs/2510.13123v2) | Przegląd personalizacji VR; aktualny tytuł różni się od tytułu w szkicu. | Jednoczesna personalizacja dwóch współpracujących osób oraz wynik wspólny i koszt indywidualny. |
| [Remote collaboration in virtual reality induces physiological synchrony comparable to face-to-face interaction (2026)](https://doi.org/10.1038/s41598-026-35955-y) | Porównanie modalności komunikacji w triadach, synchronia HRV i wynik kreatywności. | Stała modalność XR i porównanie dwóch polityk; synchronia nie jest miarą przyczynowego efektu adaptacji. |
| [Exploring Scaffolding Mechanisms for Learning Regulation in Immersive Collaborative VR Environments (2026)](https://doi.org/10.1007/s10758-026-09959-6) | Regulacja indywidualna i wspólna, narzędzia świadomości grupowej, eksploracyjne badanie pre-post. | Kontrolowany kontrast indywidualnej i wspólnej polityki o tej samej funkcjonalności, z wynikiem koordynacji. |
| [Interpersonal Physiological Synchrony in Mixed Reality Manufacturing Environments: Evaluating Shared Mental Models in Dyadic and Triadic Teams (2026)](https://pubmed.ncbi.nlm.nih.gov/41891848/) | Fizjologiczna synchronia i wspólne modele mentalne w diadach/triadach MR. | Test interwencji adaptacyjnej, nie sama obserwacja synchronii. |

**Wkład:** porównawcza walidacja wpływu przydziału indywidualnej zamiast wspólnej polityki adaptacyjnej na wykonanie pary, z kontrolą asymetrii obciążenia i interferencji. W zbadanych źródłach nie potwierdzono identycznego kontrastu; nie jest to dowód pierwszeństwa. P06 dotyczy współdzielenia uwagi człowiek–agent, P21 uczenia preferencji w czasie, P01 obciążenia poznawczego i adaptacji interfejsu; P22 koncentruje się na przyczynowym efekcie polityki współpracy człowiek–człowiek. Wspólne dane lub aparatura wymagają ujawnienia.

**Najmniejszy kandydat T02 (do zatwierdzenia):** dwie polityki, identyczne sygnały wejściowe, reguła adaptacji, dostępność informacji i budżet podpowiedzi; różni się wyłącznie agregacja sygnałów (indywidualna vs wspólna). Losowanie kolejności na poziomie pary, zadania równoważne, stałe role i jawny limit czasu. Jedna główna miara błędów koordynacji z mianownikiem niezależnym od ukończenia celu (np. z góry ustalone okazje do koordynacji); nieukończenie należy zachować w analizie. Czas i obciążenie słabszego członka jako pomocnicze wyniki; próba i moc na poziomie par, nie osób/klatek. To propozycja do T02, nie zamrożony estymand. Sygnały behawioralne same w sobie uzasadniają adaptację behawioralną; określenie neuroadaptive wymaga odrębnego uzasadnienia sygnału i walidacji.

**Wykonalność:** GO warunkowe dla opracowania T02. ST-03 NOT_VERIFIED; potwierdzić dwa równoczesne kompatybilne stanowiska XR, synchronizację, niezależne logi i dostępność adekwatnych sygnałów bez zakupów. Protokół README UNAVAILABLE (404). Dane, pomiary, integracja sprzętu, zgody i testy repozytorium NOT_RUN. Brak zgody na zamrożenie protokołu i rekrutację; decyzja GO dotyczy wyłącznie dalszego projektowania, nie rozpoczęcia badania. Walidacja T01: PASS dokumentacyjny (8 identyfikowalnych źródeł, odrębność, decyzja i ograniczenia). Korekta tytułu preprintu w manuskrypcie podczas redakcji, bez osobnej zmiany zakresu.

### Decyzja projektowa T02 (2026-12-13)

Jednostka niezależna: dyada, nie członek dyady. AB/BA z równoważnymi zestawami celów, identyczny czas i liczba przydzielonych celów. Błędy koordynacji na przydzielony cel (również nieukończony), analiza różnic po dyadzie. Pilotaż 20 osób = 10 dyad, rekrutacja główna w wielokrotnościach 20 osób i wyważenie sekwencji na poziomie dyad; SESOI 0,10 błędu/cel projektowo. Bez traktowania dwóch osób jako niezależnych replikacji.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; odrębna personalizacja uczestników i uwzględnienie zależności diadycznych. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## T02 — doprecyzowanie projektowe (2026-12-23)

Model ostrych granic błędu wspólnego przy poprawie dwóch marginesów oraz 225 dokładnych konfiguracji w [kodzie](analysis/coupling.py) i [wyniku](results/coupling.json): 50 dopuszcza pogorszenie, 120 gwarantuje poprawę, 55 dopuszcza remis bez pogorszenia. Odtworzenie bajtowo identyczne; wyłącznie analiza algebraiczna. Szczegółowa propozycja zadania, braków, estymandu i logów w main.tex; przed zamrożeniem wymagane zatwierdzenie definicji zdarzenia i planu mocy. T02 NOT_RUN i pozostałe bramki bez zmian; brak pomiarów ludzi.

# ROADMAP — MSC-AR-P23 — Adaptacja poziomu wyzwania XR a dynamika subiektywnego doświadczenia flow

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P23, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Sekcja T01 poniżej: macierz 8 źródeł, decyzja GO dla projektu T02; kwalifikacja ST-03 NOT_VERIFIED |
| T02 | Manipulować wyzwaniem przy kontrolowanym poziomie umiejętności; mierzyć dynamikę flow z powtarzanych pomiarów. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować kontrolowane poziomy trudności i harmonogram pomiarów flow. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić kalibrację umiejętności, obciążenie i efekt kolejności. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować dynamikę flow z powtarzanych pomiarów. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: przygotować T02 do zatwierdzenia przez właściciela; zamrożenie protokołu wymaga autoryzacji. T02 pozostaje BLOCKED na zatwierdzenie, pomiary i publikacja wymagają odrębnych zgód.

## T01: ocena wkładu i wykonalności (2026-12-11)

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Zakres: celowany przegląd źródeł pierwotnych i dokumentacji narzędzia; nie przegląd systematyczny. Baza main: 0fafb5785c4743f080087efb878946dcad1b5887. Protokół szczegółowy UNAVAILABLE (odczyt protocol/README.md zwrócił 404); study.md oraz main.tex są prospektywne.

| Źródło (odczyt 2026-12-11) | Dowód i ograniczenie | Konsekwencja dla P23 |
| --- | --- | --- |
| [Cowley i in. (2019), Flow Experiences During Visuomotor Skill Acquisition](https://doi.org/10.3389/fpsyg.2019.01126) | 40 prób w 8 sesjach, FSS po każdej próbie; dynamika flow w uczeniu wzrokowo-ruchowym | Powtarzany pomiar flow ma precedens; P23 testuje randomizowaną politykę adaptacji XR. |
| [Robb i Zhang (2022), Performance-Based Dynamic Difficulty Adjustment and Player Experience in a 2D Digital Game](https://actaludologica.com/performance-based-dynamic-difficulty-adjustment-and-player-experience-in-a-2d-digital-game-a-controlled-experiment/) | N=221, trzy warunki; poprawa wykonania przy DDA, brak istotnej różnicy flow | Nie zakładać wzrostu flow na podstawie poprawności. Replikacja w XR i analiza przebiegu blokowego. |
| [Lemmens i Freiherr von Münchhausen (2023), Let the beat flow](https://doi.org/10.1016/j.actpsy.2022.103812) | N=201, Beat Saber, dopasowanie trudności do umiejętności; dopasowanie sprzyjało flow, zbyt wysoka trudność wiązała się z frustracją | Bezpośredni precedens XR; odrębny kontrast dotyczy adaptacji między blokami względem skalibrowanego warunku stałego. |
| [Rheinberg, Vollmeyer i Engeser (2019), FKS](https://doi.org/10.23668/psycharchives.2667) | Dokumentacja niemieckiej skali, alfa .90, licencja CC BY-SA 4.0; 10 pozycji rdzenia flow według zastosowania Cowley i in. | Kandydat na miarę; wersja językowa, instrukcja, zasady punktacji i trafność w XR wymagają rozstrzygnięcia T02. |
| [Lima i in. (2026), Flow Optimizer Framework](https://doi.org/10.1177/2161783X251414444) | Abstrakt wydawcy: techniczna walidacja Unity, trzy paradygmaty DDA i badanie użyteczności; pełny tekst ograniczony | Adaptator sam w sobie nie jest nowością; nie utożsamiać przyjemności i dopasowania z wynikiem FSS. |
| [Dynamic Difficulty Adjustment in a VR Game (2026), Electronics 15(17), 3929](https://www.mdpi.com/2079-9292/15/17/3929) | N=28 w analizie głównej; pojedynczy 210 s przebieg, trzy strategie, przydział cykliczny bez randomizacji, oceny po sesji | Uzasadnia randomizację, wyrównanie ekspozycji i powtarzany wynik flow. |
| [Segment-Based Dynamic Difficulty Adjustment for Motor Learning in VR Rhythm Games (2026)](https://ieeexplore.ieee.org/abstract/document/11778761) | Rekord abstraktu: DDA segmentowa, pomiary flow i wykonania; pełny tekst UNAVAILABLE | Bliski precedens; nie deklarować pierwszeństwa. Sprawdzić szczegóły procedury przed zamrożeniem T02. |
| [Polish Adaptation of the Flow Short Scale for Board Game Players (2024)](https://ac-psych.org/en/issues/volume/20/issue/4) | Rekord publikacji dotyczącej graczy planszowych; pełny tekst i transfer do XR UNAVAILABLE | Kandydat do weryfikacji polskiej wersji; nie zakładać automatycznej równoważności psychometrycznej. |

**Luka i decyzja GO dla przygotowania T02.** Wkład jest przyrostowy: przyczynowy kontrast stałego i adaptowanego wyzwania oraz przebieg powtarzanych ocen flow przy porównywalnej ekspozycji. Dotychczasowe prace obejmują zarówno DDA, jak i dynamikę flow; nie ma podstaw do twierdzenia o bezwzględnym pierwszeństwie. P08 bada odroczony transfer i poprawność, P23 subiektywne flow; w razie wspólnej próby jawnie raportować nakładanie i odrębne hipotezy oraz analizy. Sama dodatkowa tabela P08 nie stanowi odrębnego wkładu.

**Minimalna ścieżka (propozycja, nie zamrożony protokół):** dwa randomizowane warunki, wspólna kalibracja wyjściowych umiejętności, identyczny czas oraz harmonogram przerw i pomiarów, prosta reguła DDA bazująca na poprawności poprzedniego bloku. Stały warunek wykorzystuje skalibrowany poziom początkowy. Model mieszany: warunek, blok, interakcja warunek × blok oraz efekt uczestnika, z kontrolą kolejności przy crossover. Główny kontrast i hierarchię dynamiki ustalić w T02; unikać traktowania poprawności po randomizacji jako zwykłego konfudera (potencjalny mediator). Wnioskowanie dotyczy uczestników, nie liczby bloków. Ustalić wersję językową FSS, zasady braków, minimalny efekt i moc/precyzję przed pomiarem. Odrębnie rejestrować frustrację, zmęczenie oraz przerwania.

**Wykonalność:** ST-03 NOT_VERIFIED (study.md); realizacja wymaga kwalifikacji stanowiska, scenariusza, bezpieczeństwa i zatwierdzonego protokołu. EEG, eye tracking i modele ML nie są niezbędne do minimalnego kontrastu. Brak danych, zgód i pomiarów: NOT_VERIFIED/NOT_RUN. Dokumentacyjny T01 PASS; nie jest to potwierdzenie efektu empirycznego ani autoryzacja zmiany statusu naukowego, protokołu, pomiarów, publikacji lub merge. Testy repozytorium i CI exact HEAD: NOT_RUN w chwili zapisu.

### Decyzja projektowa T02 (2026-12-13)

Dwa warunki AB/BA: adaptacja trudności vs stała trudność; ten sam czas i zadanie. Główny wynik stan flow po bloku, Flow Short Scale (Rheinberg i in., 2003), po sprawdzeniu wersji językowej i praw użycia; średnia zgodna z kluczem, sparowana różnica, SESOI planistyczny d_z=0,4. Dynamika przebiegu, poprawność i czas pomocniczo. Nie utożsamiać z transferem P08 ani retencją P10. Pilotaż 20.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; dynamika flow z powtarzanych pomiarów oraz niepewność. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

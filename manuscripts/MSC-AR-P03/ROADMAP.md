# ROADMAP — MSC-AR-P03 — Opóźnienie renderowania AR a dyskomfort okulomotoryczny

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P03, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz źródeł i decyzja GO dla T02 poniżej (2026-12-10); kwalifikacja sprzętu pozostaje NOT_VERIFIED |
| T02 | Porównać renderowanie referencyjne z jednym kontrolowanym poziomem opóźnienia; główny wynik: zmiana podskali okulomotorycznej SSQ. Pełny układ okluzja × opóźnienie pozostaje rozszerzeniem. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować scenę Unity z kontrolowanym opóźnieniem; zmierzyć rzeczywistą latencję, ustalić limit ekspozycji i reguły przerwania. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Technicznie zweryfikować latencję, potem po zgodach ocenić wykonalność dwóch warunków; pilotaż nie jest testem potwierdzającym. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować zmianę dyskomfortu względem warunku referencyjnego, raportować faktyczną latencję i przerwania. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, przygotowanie projektu estymandu, instrumentu i analizy mocy do zatwierdzenia przez właściciela. Zamrożenie protokołu, test fizyczny i pomiary pozostają odrębnymi bramkami. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalne renderowanie referencyjne vs jeden kontrolowany poziom opóźnienia; kandydat: zmiana wcześniej wybranej skali dyskomfortu wzrokowego. Mierzyć rzeczywistą latencję, kontrolować czas i oświetlenie, zachować kryteria przerwania. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.


## T01 — wartość naukowa i wykonalność (2026-12-10)

Podstawa: main `0fafb5785c4743f080087efb878946dcad1b5887`, aktualne AGENTS.md, study.md, protokół, plan MVP i Issue #10. Ukierunkowany przegląd źródeł pierwotnych (PubMed, Frontiers, PMC, Springer, ISMAR); nie jest przeglądem systematycznym.

| Źródło i zakres | Wynik / podobieństwo | Znaczenie dla P03 |
| --- | --- | --- |
| Buker, Vincenzi i Deaton (2012), [Human Factors](https://doi.org/10.1177/0018720811428734), abstrakt pierwotny | Kompensacja predykcyjna zmniejszała pozorną latencję i chorobę symulatorową w see-through HMD. | Bezpośredni precedens; P03 ma charakter replikacji kontekstowej, nie odkrycia samego związku. |
| Nabiyouni i in. (2017), [Frontiers](https://doi.org/10.3389/fict.2016.00034) | Symulacja AR rozróżniała opóźnienie świata realnego i wirtualnego, z oceną wykonania zadania. | W VST należy mierzyć oba tory lub jawnie ograniczyć zakres interpretacji do mierzonego toru; główny wynik P03 to dyskomfort wzrokowy. |
| Freiwald, Katzakis i Steinicke (2018), [ISMAR](https://ismar2018.vgtc.org/papers/ismar2018_pcs_poster_1052.html), abstrakt pierwotny | CamWarp ogranicza błąd rejestracji obrazu realnego i warstwy wirtualnej. | Asynchronia względna i bezwzględna latencja mają różne znaczenie; nie zakładać monotonicznego pogorszenia komfortu. |
| [Measuring motion-to-photon latency for sensorimotor experiments with virtual reality systems](https://pmc.ncbi.nlm.nih.gov/articles/PMC10616216/) (2023) | Metoda kamery 240 fps, synchronizacja ruchu kontrolera i obrazu; w badanych systemach VR predykcja zmieniała latencję w trakcie ruchu. | Punkt wyjścia dla testu technicznego; adaptację do HMD AR należy zweryfikować, wartości VR nie są parametrami Quest 3. |
| [Are you drunk? No, I am CybAR sick!](https://doi.org/10.3389/frvir.2025.1533236) (2025) | Badanie passthrough AR wykazało zróżnicowanie objawów i wykonania między urządzeniami; różnice sprzętowe współwystępują. | P03 izoluje jeden kontrast w ramach tej samej platformy; zmęczenie wzrokowe nie jest tożsame z całkowitym wynikiem cyberchoroby. |
| [A high-fidelity testbed for evaluating ambulatory augmented reality human-machine interfaces](https://doi.org/10.1007/s42454-026-00092-4) (2026) | Bliski precedens: symulowany HUD referencyjny vs opóźniony, 34 uczestników, 23 w analizie, 5 wycofań z powodu VR sickness. | Wkład P03: replikacja na konkretnej platformie AR, pomiar rzeczywistej latencji i dedykowany wynik wzrokowy; przerwania raportować osobno. Poziom opóźnienia z publikacji nie jest zaleceniem bezpieczeństwa. |

**GO dla T02 (projekt metody)**: wartość stanowi test przenoszalności efektu na określony HMD VST, przy identycznej treści i czasie zadania, jednym wcześniej ustalonym kontraście oraz instrumentalnej kontroli opóźnienia. Dopuszczalny jest wynik zerowy lub odwrotny. Okluzja pozostaje stała; pełny układ czynnikowy pozostaje rozszerzeniem. P01 dotyczy adaptacji HUD i błędów, P02 predykcji frustracji, P03 dyskomfortu i latencji; ewentualne wspólne próbki wymagają jawnego raportowania.

**Wykonalność warunkowa:** ST-03 NOT_VERIFIED, app-xr według study.md PLANNED_NOT_CREATED. Minimalna metoda nie wymaga okulometrii ani płatnego API. T03 musi potwierdzić dostęp do urządzenia, możliwość niezależnej manipulacji warstwą wirtualną, optyczny pomiar rzeczywistej latencji i powtarzalność. Znaczniki Unity same nie są pomiarem motion-to-photon; przy VST trzeba odróżnić camera-to-display, motion-to-photon i różnicę czasową warstw. Bez rozdzielenia efektów wnioski ograniczyć do manipulacji aplikacyjnej albo NO-GO dla eksperymentu w T04. Nie dobierać dawki opóźnienia ani czasu ekspozycji z cudzych prac bez oceny ryzyka. Rozbieżność: starszy protokół opisuje układ czynnikowy i zmęczenie ogólne, natomiast aktualny MVP i main.tex wskazują dwa warunki i dyskomfort wzrokowy; T02 ma przygotować spójny projekt do akceptacji, bez cichej zmiany protokołu.

Walidacja T01: odczyt źródeł i porównanie dokumentów PASS (przegląd własny, dokumentacyjny); fizyczna kwalifikacja NOT_VERIFIED, pomiary uczestników NOT_RUN, zgody NOT_VERIFIED. Nie zmieniono statusu PLANNED ani hipotez. Ryzyko R1 dokumentacyjne, rollback przez odwrócenie zmiany tego pliku. Testy repozytorium i CI wymagają odrębnego dowodu.

## Decyzja projektowa T02 (2026-12-13)

Dwa warunki AB/BA, okluzja stała; poziom opóźnienia ustalony wyłącznie po pomiarze technicznym i ocenie bezpieczeństwa. Wynik główny: zmiana podskali okulomotorycznej SSQ (Kennedy i in., 1993, https://doi.org/10.1207/s15327108ijap0303_3) od przed do po ekspozycji; pomiar również przy wcześniejszym przerwaniu, jeśli uczestnik wyrazi zgodę. Sparowany kontrast zmian i 95% CI; analiza braków zależnych od dyskomfortu. Pilotaż n=20 wyłącznie po zgodach; progi ekspozycji do kwalifikacji, bez automatycznego zwiększania opóźnienia. Plan prospektywny; szczegóły pilotażu i bramki w [planie minimalnym](../mvp_plan.md). Nie zmienia statusu T01/T02 ani zgód.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; faktyczna latencja, kontrast dyskomfortu i przerwania; nie utożsamiać nastaw z pomiarem. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

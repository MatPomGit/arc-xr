# ROADMAP — MSC-AR-P07 — Wyprzedzająca predykcja błędów zadaniowych w AR z historii telemetrii

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P07, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO dla przygotowania T02 poniżej; 2026-12-10 |
| T02 | Porównać historię telemetrii z regułą reaktywną: horyzont 2 s, budżet 2 alarmów fałszywych/h na walidacji; użyteczne wyprzedzenie ze zerem dla niewykrytych. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_VERIFIED | NOT_RUN; przygotowanie projektu dopuszczalne, zamrożenie po zatwierdzeniu właściciela |
| T03 | Zbudować replay zdarzeń i cech dostępnych przed błędem, z podziałem po osobach. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Testować przesunięcie okien, brak sygnału i przeciek zdarzeń. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować średni użyteczny czas wyprzedzenia wszystkich błędów, bootstrap osób; raportować czułość i faktyczne alarmy/h. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: przygotować T02 do zatwierdzenia przez właściciela; pomiary i zamrożenie protokołu wymagają właściwych decyzji. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## T01. Macierz źródeł i decyzja (2026-12-10)

Ukierunkowany przegląd dokumentacyjny, bez roszczenia do kompletności systematycznej. Wyszukiwanie: AR cognitive load, prospective error prediction, hand-eye coordination, false alarms, workload prediction. Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`. Odczyt streszczeń wydawców/repozytoriów i pełnego tekstu Sun i Liao.

| Źródło | Dowód i podobieństwo | Kontrast P07 |
| --- | --- | --- |
| [Wolf i in., ISMAR 2021](https://ieeexplore.ieee.org/document/9583740/); [opis autorów](https://siplab.org/projects/Hand_Eye_Coordination) | Bezpośredni precedens: predykcja błędnego wyboru karty z koordynacji wzrok–ręka. N=10 w badaniu wstępnym; w 73,3% przypadków fiksacja celu 350 ms przed dotknięciem; N=12 w drugim badaniu, trafność alertów 85,9%. | Replikacja/rozszerzenie w innym zadaniu; ocena przyrostu predykcyjnego cech związanych z obciążeniem ponad telemetrię, przy porównywalnym budżecie alarmów. Nie przypisywać sobie pierwszej predykcji błędu w AR. |
| [Sun i Liao, 2025, Design Science](https://doi.org/10.1017/dsj.2025.10040) | Adaptacja i przerwy na podstawie skumulowanej reakcji skórno-galwanicznej (CSCR); zadanie labiryntu AR. | Prognoza przyszłego błędu zamiast reakcji na bieżący stan; osobna ocena predykcji, bez interwencji. |
| [Lee i in., UIST 2025, Sensible Agent](https://discovery.ucl.ac.uk/id/eprint/10224695/) | Proaktywny agent AR wykorzystujący kontekst interakcji. | Ilościowa walidacja czasu wyprzedzenia i fałszywych alarmów zamiast oceny użyteczności agenta. |
| [Visualizing Eye-Tracking Dynamics for Predicting Human Error in Virtual Reality, CHI EA 2026](https://orbilu.uni.lu/handle/10993/67892) | Bliski precedens predykcji błędów z dynamiki wzroku w VR; dostępne metadane/streszczenie, pełny tekst niezweryfikowany. | AR i kontrolowany kontrast względem telemetrii; nie przesądzać różnic szczegółowych bez pełnego tekstu. |
| [Decision support impact and error prediction in control room, 2026](https://www.sciencedirect.com/science/article/pii/S095183202600428X) | Predykcja błędu operatora w symulatorze przemysłowym z regresji logistycznej i sieci bayesowskiej. | Transfer do AR oraz jawne rozliczenie horyzontu i alarmów na jednostkę czasu. |
| [Application of LLM for Multitasking Workload Prediction in Mixed-Reality Environments, 2026](https://doi.org/10.1049/ccs2.70006) | Predykcja obciążenia w MR; eksperyment N=36, model wykorzystuje kodowanie semantyczne oraz NASA-TLX i augmentację danych. | Przyszły obiektywny błąd jest odrębnym celem od estymacji obciążenia; proste modele bez konieczności LLM. |

**Wkład i decyzja: GO dla przygotowania T02.** Wartość naukowa polega na porównaniu modeli predykcji błędu i ilościowej ocenie użytecznego wyprzedzenia przy budżecie fałszywych alarmów. Przewaga modelu pozostaje hipotezą. P01 dotyczy skuteczności adaptacji HUD, P27 odporności sterowania HUD na zakłócenia; P07 dotyczy prognozy w trybie pasywnym. Ewentualne wspólne dane wymagają jawnego ujawnienia nakładania się próby. Nie ma podstaw do wnioskowania o redukcji błędów przez ostrzeganie bez osobnego eksperymentu interwencyjnego.

**Minimalna ścieżka wykonalności:** jedno bezpieczne zadanie AR z jednoznacznym timestampem błędu; zapis zdarzeń i historii telemetrii; prosta regresja logistyczna oraz reguła bieżącego obciążenia jako kandydaci do porównania. Cechy obciążenia muszą być niezależnie operacjonalizowane i dostępne przed predykcją: sam błąd nie jest pomiarem przeciążenia. Nie zakładać eye trackingu w standardowym Quest 3, konieczności EEG, płatnych API ani nowej aplikacji. ST-03, dostępność sygnału i dane pozostają NOT_VERIFIED. Bez niezależnej miary obciążenia ograniczyć interpretację do ryzyka błędu, a ewentualne zawężenie tytułu uzgodnić z właścicielem.

**Wskazania T02 (propozycje, nie zamrożony protokół):** porównać telemetrię, regułę reaktywną i model wzbogacony o dostępne wcześniej wskaźniki obciążenia przy identycznym horyzoncie oraz podziale po osobach. Zdefiniować bufor opóźnienia akwizycji i przetwarzania, alarmy na godzinę, dopasowanie alarmu do błędu jeden do jednego oraz czułość i kalibrację. Średni lead time wśród trafień może premiować model wykrywający jedynie łatwe zdarzenia; uwzględnić wszystkie kwalifikujące się błędy (np. zero dla niewykrytych) lub jawnie powiązać lead time z czułością. Próg wyznaczać wyłącznie na danych treningowych/walidacyjnych. Plan mocy zależy od częstości błędów i korelacji wewnątrzosobniczej; brak podstaw do przyjęcia liczebności bez pilotażu lub uzasadnionych założeń.

**Walidacja:** PASS dla kryterium dokumentacyjnego T01 (macierz, kontrast, warunkowe GO); sprawdzono stan źródeł i istniejące szkice. Protokół P07 pod ścieżką protocol/README.md: UNAVAILABLE (404). Test aparatury, dane empiryczne, testy repozytorium i CI exact HEAD: NOT_RUN w chwili opracowania. Status concept/planned i IDEA_UNREVIEWED bez zmian; decyzja o zamrożeniu protokołu, pomiarach i publikacji należy do właściciela.

## Decyzja projektowa T02 (2026-12-13)

Predykcja pasywna: regresja logistyczna z historią telemetrii vs reguła reaktywna; cechy dostępne przed rzeczywistą chwilą alarmu, bez danych po błędzie. Horyzont projektowy 2 s, budżet 2 fałszywe alarmy/h na walidacji, jeden alarm na błąd. Średni użyteczny lead time po wszystkich błędach (0 dla niewykrytych); uwzględnić opóźnienie end-to-end. Bootstrap po osobach/sesjach, podział po osobach; raport także czułość i alarmy/h. Próg 0,25 s jako projektowy SESOI; pilotaż 20, liczebność na podstawie częstości błędów. Bez niezależnej etykiety obciążenia wnioskować o błędzie, nie przeciążeniu. Reguła liczebności i hierarchii w [planie minimalnym](../mvp_plan.md). Projekt nie zmienia statusu naukowego, uprawnień, T01 ani formalnego zamrożenia T02.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; czas wyprzedzenia wszystkich błędów, w tym braków alarmów, z czułością i fałszywymi alarmami. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

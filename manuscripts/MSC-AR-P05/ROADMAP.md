# ROADMAP — MSC-AR-P05 — Weryfikacja poprawności sekwencji manualnej w AR na podstawie dowodów wizualnych

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P05, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać wykrywanie kroków bez pamięci z prostą sekwencją stanów; główny wynik: czułość pominięć przy ustalonym limicie fałszywych alarmów. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować offline Python/VLM benchmark jednej bezpiecznej procedury z etykietami kroków i pominięć; rozbudowane grafy odłożyć. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić zgodność etykiet i podział niezależnych procedur; bez autonomicznych interwencji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzony benchmark techniczny na legalnie dostępnych danych; udział ludzi tylko po odrębnej decyzji i zgodach. | Manifest scen/sekwencji, wersje, logi i odchylenia | T04 GO i wymagane uprawnienia | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować czułość pominięć przy ustalonym limicie fałszywych alarmów i niepewność. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, przygotować projekt estymandu, komparatorów, reguł oceny i planu precyzji do zatwierdzenia przez właściciela. T01 GO dotyczy wartości naukowej i wykonalności projektu offline, nie zatwierdzenia protokołu. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast VLM bez pamięci vs VLM z sekwencją kroków; czułość pominięć przy ustalonym limicie fałszywych alarmów. Jedna bezpieczna procedura, offline, bez autonomicznych interwencji. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## T01 — macierz wkładu i wykonalności (2026-12-10)

Selektywny przegląd źródeł pierwotnych: zapytania „procedural mistake detection missing steps assembly state machine”, „AR assembly error detection”, „egocentric procedural video task graph”. Podstawą są dostępne abstrakty i strony autorów, nie pełny systematyczny przegląd.

| Źródło | Pokrywający się wkład | Znaczenie dla P05 |
| --- | --- | --- |
| [Assembly101 (CVPR 2022)](https://assembly-101.github.io/) | Wielowidokowe nagrania montażu i demontażu zabawek; dostępne anotacje błędów | Kandydat na dane; swobodna kolejność wymaga sprawdzenia obowiązkowych kroków, licencji i podziałów. |
| [Real-time action localization of manual assembly operations using deep learning and augmented inference state machines (2024)](https://www.sciencedirect.com/science/article/abs/pii/S027861252300256X) | Maszyny stanów w montażu, wykrywanie pominięć i naruszeń kolejności | Bezpośredni precedens; P05 jako kontrolowane porównanie/replicacja, nie pierwsza maszyna stanów. Odczyt abstraktu z indeksu; pełny tekst UNAVAILABLE. |
| [Error Management for Augmented Reality Assembly Instructions (ISMAR 2024)](https://immersive-technology-lab.github.io/projects/errormanagement/index.html) | Detektor stanów montażu i korekty AR | Precedens systemowy; P05 izoluje wpływ pamięci przy wspólnym wejściu wizualnym, bez interwencji. |
| [Differentiable Task Graph Learning (NeurIPS 2024)](https://papers.nips.cc/paper_files/paper/2024/hash/6d19163eaec3b0f0accbe462a0139466-Abstract-Conference.html) | Uczenie grafów i wykrywanie błędów online na Assembly101-O i EPIC-Tent-O | Uzasadnia prosty komparator i pytanie o wystarczalność pamięci zamiast złożonego grafu. |
| [CaptainCook4D](https://aria-research-lab.github.io/projects/CaptainCook4D/) | Anotowane błędy czynności i lokalizacja kroków w nagraniach egocentrycznych | Kandydat alternatywny; dostęp, prawa, etykiety pominięć i adekwatność domeny wymagają weryfikacji. |
| [Online Mistake Detection in Instruction-Conditioned Procedural Video (2026, preprint)](https://arxiv.org/abs/2611.25567) | Porównanie architektury modularnej i wspólnej, wykorzystanie poprzednich predykcji, pominięcia oceniane po końcu nagrania | Aktualny precedens; ustalić jednakowy horyzont decyzji i dostęp do informacji dla obu wariantów. |

**GO dla T02:** wartość naukowa polega na izolowanym oszacowaniu przyrostu czułości po dodaniu minimalnej pamięci przy ustalonym budżecie fałszywych alarmów. Wynik zerowy także informacyjny. Brak roszczenia pierwszeństwa. Odrębność od P04 (grounding obiektu) i P25 (moment wskazówki); P28 wymaga sprawdzenia współdzielenia materiału przed eksperymentem. Kandydat: jedna bezpieczna, odwracalna procedura montażowa, wyłącznie offline; ten sam zamrożony detektor, identyczne klatki, instrukcja i horyzont oceny. Baseline bez pamięci musi otrzymać równoważne informacje o bieżącym kroku i końcu procedury, ale bez historii predykcji; w T02 określić wykrywalność pominięć przy częściowej obserwowalności, dopasowanie alarmów do kroków i kalibrację progu wyłącznie poza testem. Nie utożsamiać braku widoczności z pominięciem. Jednostka niezależna: procedura/sesja, nie klatka. Nie zmieniono protokołu ani H1.

Wykonalność: ST-03 NOT_VERIFIED, lokalny VLM NOT_VERIFIED; dane, prawa, zgodność anotacji i inferencja NOT_RUN. Kandydackie dane istnieją, lecz nie pobrano ani nie potwierdzono ich przydatności. T02 przygotowanie dokumentacyjne wykonalne bez sprzętu; formalne zamrożenie wymaga decyzji właściciela (Issue #10). T03–T07 pozostają BLOCKED zgodnie z zależnościami. Bez kosztów, pomiarów, rekrutacji, publikacji i merge. Walidacja T01: PASS dla macierzy, pytania i decyzji; testy repozytorium i CI exact HEAD niepotwierdzone. Baza main: 0fafb5785c4743f080087efb878946dcad1b5887; wcześniejszy HEAD gałęzi: e796bba7bba8418523b4b2505ce995be9b99e552.

## Decyzja projektowa T02 (2026-12-13)

Benchmark offline z tym samym strumieniem detekcji: bez pamięci vs automat skończony kroków. Pominięcie oznaczone niezależnie; alarm sparowany z pominięciem jeden do jednego, nie wielokrotnie. Budżet projektowy 0,1 fałszywego alarmu/procedurę, próg wyłącznie na walidacji; raport rzeczywistego budżetu na teście i brak przewagi, gdy przekroczony. Δ czułości, bootstrap po niezależnych procedurach/źródłowych osobach. SESOI 5 p.p.; liczebność techniczna z precyzji. Bez badania interwencyjnego. Plan prospektywny; szczegóły pilotażu i bramki w [planie minimalnym](../mvp_plan.md). Nie zmienia statusu T01/T02 ani zgód.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; offline, czułość pominięć przy ustalonym budżecie fałszywych alarmów i niezależnej referencji. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

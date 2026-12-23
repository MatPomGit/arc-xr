# ROADMAP — MSC-AR-P04 — Grounding przestrzenny obiektów w instrukcjach AR na podstawie VLM

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P04, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | GO dla projektu T02; macierz sześciu źródeł i decyzja poniżej (2026-12-10); baza `0fafb5785c4743f080087efb878946dcad1b5887` |
| T02 | Porównać ten sam VLM 2D z VLM wzbogaconym o jawną geometrię 3D; proponowany główny wynik: odsetek poprawnie wskazanych obiektów. Kotwiczenie i abstencja pozostają rozszerzeniem. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | Projekt metodologii dopuszczalny; zatwierdzenie protokołu przez właściciela przed pomiarami |
| T03 | Zbudować Python/VLM benchmark znanych pozycji i markerów; nie zakładać surowej głębi Quest 3. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | Częściowy dowód techniczny: [demo offline](experiments/benchmark/README.md), PR #52, `34b326a` (kod i testy). 39 testów; reguła geometrii na dwóch syntetycznych scenach development (4 zapytania). Inferencja VLM i walidacja AR: NOT_RUN. |
| T04 | Zweryfikować prawdę referencyjną, podział niewidzianych scen i identyczną pulę instrukcji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzony benchmark techniczny na legalnie dostępnych danych; udział ludzi tylko po odrębnej decyzji i zgodach. | Manifest scen/sekwencji, wersje, logi i odchylenia | T04 GO i wymagane uprawnienia | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować sparowaną różnicę trafności wskazania obiektów z niepewnością na poziomie scen. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, przygotowanie kompletnego planu estymandu i precyzji do zatwierdzenia przez właściciela. T01 GO dotyczy wartości naukowej i wykonalności projektu technicznego. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast tego samego VLM 2D vs VLM z jawną geometrią 3D; jeden główny wynik (odsetek poprawnych referencji lub błąd pozycji, do decyzji). Niewidziane sceny, ta sama pula instrukcji; geometria znanych pozycji lub markerów, bez założenia dostępu do surowej głębi Quest 3. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Uzupełnienia do weryfikacji (2026-12-01)

Do rozstrzygnięcia w T02: ocenić zależność przyrostu trafności identyfikacji od błędu geometrii oraz okluzji. Rozdzielić identyfikację obiektu od dokładności kotwiczenia AR i uzgodnić niespójny opis wyniku głównego w [study.md](study.md) z [main.tex](main.tex). Nie zmieniać estymandu przed T02.

Kandydackie sugestie z rekonstrukcji wcześniejszych odpowiedzi; pełne źródło i macierz dowodów niepotwierdzone. Nie stanowią wyniku T01 ani zmiany protokołu.


## T01: macierz wkładu i wykonalność (2026-12-10)

Ocena ukierunkowana na źródła pierwotne, nie przegląd systematyczny. Zgodnie z AGENTS.md wkład może stanowić replikacja, walidacja lub analiza ograniczeń. Zweryfikowano następujące źródła i ich zakres:

| Źródło | Podobieństwo | Zakres P04 i granica wnioskowania |
| --- | --- | --- |
| Chen, Chang i Nießner (2020), [ScanRefer](https://www.ecva.net/papers/eccv_2020/papers_ECCV/html/3408_ECCV_2020_paper.php), ECCV | Lokalizacja obiektów na podstawie RGB-D i języka | Identyfikacja z ustalonej puli kandydatów przy dwóch wejściach tego samego VLM |
| Li i in. (2025), [SeeGround](https://arxiv.org/abs/2412.04383), CVPR | Połączenie obrazów i przestrzennych opisów dla zero-shot 3D grounding | Kontrolowane porównanie wejść, zamiast oceny całego potoku generowania widoków |
| Yang i in. (2025), [Thinking in Space](https://vision-x-nyu.github.io/thinking-in-space.github.io/), CVPR | Benchmark rozumowania przestrzennego na nagraniach | Zadania identyfikacji referenta instrukcji, a nie szeroka bateria pytań wideo |
| Li i in. (2025), [ViewSpatial-Bench](https://arxiv.org/abs/2505.21500), preprint | Lokalizacja z różnych perspektyw, etykiety przestrzenne | Ustalona perspektywa i sparowany kontrast bez dostrajania modelu |
| Guo i Höllerer (2025), [Words into World](https://arxiv.org/abs/2512.00294), preprint | Agent AR z relacjami przestrzennymi i kotwicami 3D | Izolowany kontrast informacyjny bez rozbudowanego agenta i bez deklaracji walidacji kotwic |
| Kocour i in. (2026), [Structured 3D Scene Representations Improve VLM Spatial Reasoning](https://arxiv.org/abs/2611.38360), preprint 27.11.2026 | Ten sam VLM z geometrią i bez niej, także kontrolowane błędy reprezentacji; w próbce VSI-Bench 68,6% vs 94,8% dla referencyjnych brył 3D | Bezpośredni precedens: P04 jako replikacja kontekstowa dla instrukcji obiektowych AR, z ograniczoną pulą kandydatów, błędem geometrii i zasłanianiem obrazu; bez twierdzenia o nowości mechanizmu |

**GO:** pytanie o wielkość sparowanego przyrostu poprawnej identyfikacji obiektu w kontekście instrukcji AR pozostaje zasadne. Wartość stanowi ilościowa replikacja kontekstowa i ocena ograniczeń, także przy wyniku zerowym. P04 odróżnia się od P05 wynikiem identyfikacji obiektu zamiast detekcji kolejności kroków. Nie wymaga wykazania pierwszeństwa ani przewagi SOTA.

**Wykonalność:** istnieje [prototyp Python/VLM](experiments/benchmark/README.md) z generatorem, oddzielną referencją, adapterem lokalnego Ollama i scenami rozwojowymi/testowymi. Dotychczasowy dowód dotyczy reguły deterministycznej, nie VLM. Znane pozycje syntetyczne lub znaczniki pozwalają przygotować projekt bez surowej głębi Quest 3 i bez udziału ludzi. Geometria syntetyczna to warunek oracle, nie dowód kalibracji fizycznej. Kwalifikacja ST-03, dostępność lokalnego modelu i jego digest pozostają NOT_VERIFIED; inferencja NOT_RUN. W T02 należy zapobiec przeciekowi etykiet odpowiedzi, ujednolicić pulę kandydatów, określić precyzję/liczebność scen, rozdzielić wyniki syntetyczne od fizycznych i uzgodnić niespójny endpoint study.md/protocol/main.tex. Szum geometrii i maskowanie obrazu pozostają analizą eksploracyjną; maskowanie nie jest fizyczną okluzją. Wymagane zatwierdzenie protokołu i uprawnienia przed właściwymi pomiarami. Status planned bez zmian.

Walidacja T01: PASS dla odczytu sześciu źródeł i kryterium dokumentacyjnego; testy repozytorium i CI exact HEAD odrębne, NOT_RUN w tym przebiegu. Bez zmiany protokołu, pomiarów, wydatków, publikacji i merge.

## Decyzja projektowa T02 (2026-12-13)

Benchmark offline: ten sam VLM, obraz, lista obiektów i prompt; jedyna różnica to jawna geometria 3D. Wszystkie zapytania w mianowniku, odmowa i błędny format jako niepoprawne; awarie infrastruktury raportować osobno. Średnia sparowanych różnic trafności per niezależna scena i bootstrap po rodzinach scen. SESOI 5 p.p.; projekt precyzji na development, zablokowany test po rodzinie/geometrii. Użyć istniejącego benchmarku; nie utożsamiać jego geometrii referencyjnej ani testów syntetycznych z wynikiem VLM. Brak rekrutacji w tym etapie. Plan prospektywny; szczegóły pilotażu i bramki w [planie minimalnym](../mvp_plan.md). Nie zmienia statusu T01/T02 ani zgód.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; offline, sparowana trafność wskazania per niezależna scena i równoważne wejście; geometria syntetyczna nie jest wynikiem VLM ani walidacją fizyczną. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

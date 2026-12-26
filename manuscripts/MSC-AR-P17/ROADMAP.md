# ROADMAP — MSC-AR-P17 — Kalibracja niepewności rozpoznania stanu użytkownika a selektywna abstencja adaptatora XR

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P17, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz źródeł i decyzja GO dla projektu T02 poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać selekcję według rankingu niepewności z losową abstencją przy 80% pokrycia; kalibracja pomocniczo. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować replay selekcji według niepewności i porównania z oczekiwanym ryzykiem losowej selekcji. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić rozłączność osób, kwalifikację etykiet, precyzję ryzyka i faktyczne pokrycie; kalibracja pomocniczo. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Raportować główną różnicę ryzyka, faktyczne pokrycie i przedział bootstrapowy; AURC i kalibracja pomocniczo; koszt poza głównym estymandem. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: przygotować projekt T02; zamrożenie protokołu wymaga zatwierdzenia właściciela. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## T01. Wartość naukowa i wykonalność (2026-12-10)

Ocena ukierunkowana na podstawie abstraktów i stron wydawców, bez twierdzenia o wyczerpującym przeglądzie. Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`. Właściciel naukowy: Mateusz Pomianek (MatPomGit).

| Źródło pierwotne | Precedens | Kontrast dla P17 |
| --- | --- | --- |
| Chow (1970), [On optimum recognition error and reject tradeoff](https://doi.org/10.1109/TIT.1970.1054406) | Optymalna reguła odrzucenia przy kosztach błędów | Zastosowanie kosztów do decyzji o zmianie interfejsu XR, z jawnym kosztem utrzymania stanu |
| Geifman i El-Yaniv (2017), [Selective Classification for Deep Neural Networks](https://papers.neurips.cc/paper_files/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) | Kontrola ryzyka i pokrycia klasyfikacji selektywnej | Walidacja decyzji adaptacyjnych w rozłącznych sesjach, zamiast nowej teorii selekcji |
| Guo i in. (2017), [On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html) | Kalibracja post hoc i temperature scaling | Ocena progów kosztowych i jakości prawdopodobieństw, oddzielona od rankingu |
| Ovadia i in. (2019), [Can You Trust Your Model's Uncertainty?](https://arxiv.org/abs/1906.02530) | Pogorszenie kalibracji przy zmianie rozkładu | Test na nowych użytkownikach/sesjach bez dostrajania na teście |
| [Designing adaptive feedback systems for managing cognitive load in augmented reality](https://doi.org/10.1017/dsj.2025.10040) (2025) | Adaptacja AR oparta na informacji fizjologicznej | Identyczny predyktor i kontrast polityk selekcji zamiast testu skuteczności samej adaptacji |
| [Towards Intelligent VR Training: A Physiological Adaptation Framework for Cognitive Load and Stress Detection](https://doi.org/10.1145/3699682.3727575) (2025; [preprint](https://arxiv.org/abs/2504.06461)) | Adaptacja VR do stanu poznawczego i stresu | Ocena niepewności błędnej decyzji i kosztu zaniechania |
| [Towards VR Training Adapted to Affective and Cognitive States: General Method and Evaluation of Mental Workload](https://pubmed.ncbi.nlm.nih.gov/42030182/) (2026) | Metoda adaptacji VR do stanów afektywnych i poznawczych oraz ocena obciążenia | Walidacja selekcji przy stałym predyktorze i kosztach, bez wnioskowania o skutku behawioralnym |

**Wkład i granice:** przyrostowa walidacja znanych metod w domenie XR, z rozdzieleniem kalibracji, rankingu błędów i użyteczności decyzji. P01 dotyczy adaptacji interfejsu i obciążenia poznawczego; P25 dotyczy behawioralnych skutków wstrzymania adaptacji. P17 dotyczy jakości polityki decyzji na tym samym materiale i nie przypisuje abstencji skutku przyczynowego dla użytkownika. Nie deklaruje pierwszeństwa metody.

**Rozstrzygnięcie metodologiczne do T02:** przy binarnym wyniku poprawności decyzji ściśle rosnąca kalibracja zachowuje ranking (przy identycznej obsłudze remisów), zatem AURC i ryzyko przy tym samym pokryciu pozostają identyczne. Wymuszony wybór dostarcza jednego punktu przy pokryciu 1, nie osobnej krzywej AURC. Porównać surową i skalibrowaną selekcję na wspólnych progach kosztowych, ryzyko/pokrycie oraz Brier score; osobny rankingowy komparator przy równym pokryciu. Jeżeli q oznacza prawdopodobieństwo błędnej interwencji, koszt poprawnej interwencji przyjmujemy jako 0, koszt błędu c_E i stały koszt abstencji c_A (0 < c_A < c_E), reguła modelowa wybiera interwencję, gdy q*c_E <= c_A. Koszty zależne od stanu wymagają osobnego modelu. To założenia projektowe, nie wyniki. Niezależna etykieta poprawności, grupowy podział train/calibration/test po uczestnikach, ocena zmiany domeny i bootstrap po niezależnych uczestnikach (lub sesjach tylko przy ich niezależności). H1 i główny estymand doprecyzować w T02 przed zamrożeniem; żadnych zmian protokołu w T01.

**GO dla przygotowania T02:** najkrótsza ścieżka to replay offline w Pythonie, bez nowej aplikacji; syntetyczne scenariusze mogą sprawdzić poprawność algorytmu, lecz nie walidują rzeczywistych stanów użytkowników. Dostępność odpowiednio oznaczonych danych, prawa do ich użycia i stanowisko ST-03: NOT_VERIFIED; protokół: UNAVAILABLE (odczyt 404). Status IDEA_UNREVIEWED pozostaje bez zmian. Pomiary, zamrożenie protokołu, publikacja i merge wymagają właściwych zgód. Testy repozytorium i CI: NOT_RUN; weryfikacja dokumentacyjna źródeł i zgodności kontrastu: PASS.

### Decyzja projektowa T02 (2026-12-13)

Nie utożsamiać kalibracji monotonicznej z poprawą rankingu niepewności (AURC pozostaje niezmienne przy ściśle rosnącej transformacji tego samego wyniku). Główny kontrast projektowy: ryzyko błędu przy 80% pokrycia vs losowa abstencja przy takim samym pokryciu; porównywać na tych samych przypadkach, offline wybierać z góry ustaloną część przypadków według rankingu bez etykiet, odrębnie raportować faktyczne pokrycie progu zamrożonego na walidacji. AURC pomocniczo tylko dla porównywalnych rankingów, Brier i wykres kalibracji osobno. Test po osobach, przedziały z resamplingu osób. Estymand główny zaktualizowano w main.tex; przed zamrożeniem zweryfikować precyzję; wybrać floor(0,8*n) przypadków o najmniejszej niepewności, remisy według identyfikatora niezależnego od etykiet. Powtórzyć selekcję przy bootstrapie osób.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.

### Doprecyzowanie estymandu (2026-12-14)

Na niezależnym zbiorze testowym z co najmniej dwiema kwalifikującymi się decyzjami (n >= 2) wybierać k = floor(0,8*n) decyzji o najmniejszej niepewności; faktyczne pokrycie k/n może być niższe niż 0,8. Każda kwalifikująca się decyzja ma jednakową wagę, więc osoby z większą liczbą decyzji wnoszą większą wagę; jest to estymand decyzjowy, nie średnia ryzyk po osobach. Ryzyko selekcji to liczba błędów wśród k wybranych podzielona przez k. Oczekiwane ryzyko losowej selekcji bez zwracania wynosi liczba błędów wśród n podzielona przez n. Kontrast to pierwsze ryzyko minus drugie; ujemna wartość oznacza przewagę. Remisy rozstrzygać deterministycznie identyfikatorem niezależnym od etykiety, unikalnym w obrębie testu. Bootstrap losuje osoby ze zwracaniem i zachowuje wszystkie ich decyzje; powtórzona osoba otrzymuje numer kopii, a klucz remisu składa się z identyfikatora oryginalnej decyzji i numeru kopii. W każdej replice ponownie obliczyć n, k, selekcję i kontrast; raportować odrębnie faktyczne pokrycie progu zamrożonego na walidacji. Koszty abstencji i interwencji wymagają dodatkowych założeń i nie stanowią głównego wyniku.


### Checkpoint T02: estymator rozwojowy (2026-12-26)

Kod [selective_risk.py](analysis/selective_risk.py), wersja 1.0.0, implementuje kontrast decyzjowy, dokładne zaokrąglenie pokrycia, deterministyczne remisy i bootstrap osób. Wagi kopii uczestników pozwalają ponownie wyznaczać n i k bez materializacji duplikatów decyzji. Przedział percentylowy 95% jest kandydatem do walidacji symulacyjnej; degeneracja przedziału na danych syntetycznych nie dowodzi jego poprawnego pokrycia. Wejście wymaga uprzednio zakwalifikowanych decyzji z niezależnymi etykietami. Testy: `python -m unittest discover -s tests -p test_ar_p17_selective_risk.py -v`, 7/7 PASS w Pythonie 3.12.16 na lokalnie przygotowanych źródłach; CI exact HEAD jeszcze NOT_RUN. Nie ustalono SESOI, ostatecznego N ani parametrów empirycznych. Następny krok: warunkowa symulacja Monte Carlo z kontrolą błędu I rodzaju, mocy, pokrycia i precyzji oraz jawnie syntetycznymi założeniami. T02 pozostaje BLOCKED do spełnienia kryteriów; protokół i status naukowy bez zmian.

### Checkpoint T02: warunkowe planowanie Monte Carlo (2026-12-26)

[Implementacja](analysis/planning.py) 1.0.0 i [raport](results/planning.json) obejmują 12 syntetycznych scenariuszy, po 500 replik Monte Carlo i 199 replik bootstrapu osób, seed 171226, Python 3.12.16, NumPy 2.3.5. Odtworzenie z katalogu repozytorium: `python manuscripts/MSC-AR-P17/analysis/planning.py`. SHA-256 raportu: `f94e0f111fa614d7dcfb213f9821e50866cf2cb5bf63709f0fd7ed2e0d190b70`.

Założenie generatora: U jednostajne na [0,1], b niezależny efekt uczestnika +/- spread z równą szansą, P(błąd|U,b) = p + slope*(U-0,5) + b. Liczba decyzji jest niezależnie losowana z dwóch podanych wartości. Prawdziwy kontrast populacyjny wynosi -0,1*slope. Referencja: p=0,35, spread=0,08, 8 lub 12 decyzji na osobę, N=40/80/120, slope=0/0,3/0,5. Scenariusz łączny niekorzystny: p=0,45, spread=0,15, 4 lub 6 decyzji, N=80. Po 15% utraty przyjęto zachowawczo floor(0,85*N) osób. Generator zakłada ustalony predyktor i niezależny test; nie symuluje jego treningu ani braków zależnych od stanu. W każdej replice ponownie obliczono selekcję, faktyczne pokrycie i kontrast. Wektorowa implementacja bootstrapu została porównana z referencyjnym estymatorem na nierównych klastrach i remisach.

| N rekrutowane | Błąd I rodzaju | Moc dla -3 p.p. | Moc dla -5 p.p. |
| --- | --- | --- | --- |
| 40 | 0,048 | 0,612 | 0,954 |
| 80 | 0,048 | 0,882 | 1,000 |
| 120 | 0,058 | 0,970 | 1,000 |
| 80, scenariusz niekorzystny | 0,052 | 0,582 | 0,964 |

Moc oznacza wykrycie ujemnej różnicy przez dwustronny 95% przedział wykluczający zero. Pokrycie przedziałów we wszystkich scenariuszach 0,942–0,960; mediana połowy szerokości 0,0143–0,0264. Przy N=80 i -3 p.p. mediana połowy szerokości 0,0184 (referencja), 0,0263 (niekorzystny). Raport zawiera także obciążenie i błąd Monte Carlo. 500 replik i 199 bootstrapów stanowią wstępną kwalifikację, nie końcową kalibrację; obserwowane 1,000 nie oznacza pewności. Testy P17: 12/12 PASS (Python 3.12.16, `python -m unittest discover -s tests -p 'test_ar_p17*.py' -v`); pełne testy i CI nowego HEAD jeszcze nieweryfikowane. Brak danych rozwojowych i uzasadnionego SESOI uniemożliwia ostateczny wybór N. Następny krok: rozszerzona kalibracja scenariusza niekorzystnego i dokładności Monte Carlo, następnie decyzja właściciela. T02 nadal BLOCKED; bez zamrożenia protokołu, zmiany statusu naukowego ani wyników empirycznych.

### Checkpoint T02: rozszerzona analiza wrażliwości (2026-12-26)

[Implementacja](analysis/sensitivity.py) 1.0.0 i [raport](results/sensitivity.json) zachowują checkpoint E1.3 bez zmian. Niezależny seed 171227; dziewięć scenariuszy, po dwa niezależne przebiegi po 500 replik Monte Carlo, 399 replik bootstrapu osób. Python 3.12.16, NumPy 2.3.5. Odtworzenie: `python manuscripts/MSC-AR-P17/analysis/sensitivity.py`. SHA-256 raportu: `3278758fe4a5c55f25c578552a835af41378d3a5fc17e547e4ec95546ca04ae9`. Raport zachowuje szczegóły obu przebiegów i 95% przedziały Wilsona dla proporcji Monte Carlo; nie są to przedziały dla efektu empirycznego.

Scenariusz łączny niekorzystny: p=0,45, spread=0,15, 4 lub 6 decyzji na osobę, slope=0 lub 0,3. Zachowano utratę 15%, N rekrutowane jako wielokrotność 20 i docelową moc >=0,80.

| N rekrutowane (dostępne) | Błąd I rodzaju | Moc dla -3 p.p. (95% MC) | Pokrycie CI dla -3 p.p. |
| --- | --- | --- | --- |
| 80 (68) | 0,035 | 0,606 (0,575–0,636) | 0,953 |
| 120 (102) | 0,040 | 0,771 (0,744–0,796) | 0,961 |
| 160 (136) | 0,043 | 0,864 (0,841–0,884) | 0,940 |

Dla N=160 moc w niezależnych przebiegach wynosiła 0,840 i 0,888, mediana połowy szerokości CI odpowiednio 0,0186 i 0,0187. Pokrycie 0,940 (95% MC 0,924–0,953) wymaga uwzględnienia niepewności w dalszej kalibracji. Dla N=80 i -3 p.p. pojedyncze zmiany względem referencji E1.3: mniej decyzji 0,607; większa heterogeniczność 0,896; wyższa bazowa częstość błędów 0,890. Sugeruje to dominujący wpływ liczby decyzji w zbadanym generatorze, nie uogólnioną zależność empiryczną. N=160 jest kandydatem warunkowym dla -3 p.p. w scenariuszu niekorzystnym, przy konserwatywnej pomocniczej regule dolnej granicy 95% MC >0,80; nie jest ostatecznym N ani minimalnym N (siatka nie obejmowała N=140). Brak zatwierdzonego SESOI, danych rozwojowych i oceny braków zależnych od stanu. Nie zamrażać protokołu. Testy P17: 16/16 PASS, `python -m unittest discover -s tests -p 'test_ar_p17*.py' -v`; pełne testy lokalne repozytorium NOT_RUN. Następny krok: przegląd metodologiczny, kwalifikacja warunkowych założeń i decyzja o SESOI oraz dostępności danych. T02 BLOCKED do spełnienia kryteriów.

### Checkpoint T02: kwalifikacja metodologiczna i SESOI (2026-12-26)

Przegląd własny dokumentów [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex), [planu minimalnego](../mvp_plan.md), raportów E1.3/E1.4 i drzewa repozytorium na HEAD `eefe71db36e9f7d7b90f5e79e0647cefaf4af57d`. Oba workflow CI tego HEAD zakończyły się success. Nie jest to niezależna recenzja. Nie ponawiano symulacji.

| Obszar | Werdykt | Uzasadnienie i warunek odbioru |
| --- | --- | --- |
| Estymand i komparator | PASS (projekt) | Różnica ryzyka przy k=floor(0,8*n), oczekiwane ryzyko losowej selekcji na identycznych decyzjach. Waga każdej decyzji równa; osoba stanowi niezależną jednostkę próbkowania i bootstrapu, nie jednostkę uśredniania efektu. Sformułowania „jednostka analizy: osoba” w study.yaml/main.tex wymagają tego doprecyzowania przed zamrożeniem, bez zmiany H1. |
| Hipotezy i metryki | PASS (projekt) | H1 jako jedyny kontrast potwierdzający; H2/H3, AURC i Brier pomocniczo. Ściśle monotoniczna kalibracja nie poprawia rankingu przy stałej obsłudze remisów. Próg wdrożeniowy definiować na walidacji i raportować jego faktyczne pokrycie osobno. |
| SESOI | PROPOSED, NOT_APPROVED | Kandydat 3 p.p. bezwzględnej redukcji ryzyka (Delta=-0,03): 30 mniej błędnych decyzji na 1000 zaakceptowanych lub 24 na 1000 kwalifikujących się przy dokładnym pokryciu 80%. Równoważnie przy c=0,8 zachodzi Delta=(1-c)*(R_selekcji-R_odrzucone), stąd różnica ryzyka między zaakceptowanymi a odrzuconymi wynosi -15 p.p. To interpretacja progu, nie niezależne uzasadnienie jego wartości. Właściciel musi uzasadnić praktyczną istotność na podstawie akceptowalnej częstości błędnych adaptacji, kontekstu i kosztów oraz przyjąć próg niezależnie od efektu pilotażu. Bez wniosków behawioralnych. |
| Moc / precyzja | PASS warunkowo | N=160 rekrutowanych (136 dostępnych po 15% utraty) przy Delta=-0,03: moc 0,864 (95% MC 0,841–0,884), błąd I rodzaju 0,043 (95% MC 0,032–0,057), pokrycie przy alternatywie 0,940 (95% MC 0,924–0,953), mediana połowy szerokości CI 1,86–1,87 p.p. Symulowana moc dotyczy uzyskania górnej granicy CI <0, nie wykazania efektu co najmniej 3 p.p. (dla takiego twierdzenia potrzebny byłby odrębny próg i plan). N=140 nie sprawdzano; 160 nie jest minimum. Nie ustalono dopuszczalnej szerokości CI ani tolerancji kalibracji. |
| Dane i założenia | NOT_VERIFIED | Generator zakłada niezależny rozkład U, prostą zależność liniową prawdopodobieństwa błędu od U, dwupunktowy efekt osoby, niezależną od stanu liczbę decyzji i deterministyczną retencję. Nie przedstawia zależności sesyjnej, remisów przy skwantowanych ocenach, selektywnego braku etykiet, zmiany domeny i niepewności treningu modelu. Wyniki warunkowe dla ustalonego predyktora. Na exact HEAD katalog P17 zawiera wyłącznie dokumentację, kod i syntetyczne raporty; brak zweryfikowanego manifestu rzeczywistych danych lub protokołu. Nie przesądza to o dostępności danych poza repozytorium. ST-03 NOT_VERIFIED. |

**Warunek dalszego planowania:** osobny pilotaż 20 po zgodach, jeżeli konieczne jest pozyskanie danych rozwojowych; nie wliczać go do próby głównej. Zatwierdzić źródło danych i prawa, definicję niezależnej etykiety błędu i kwalifikacji decyzji oraz jawnie rozłączne osoby w train/calibration/test. Na materiale rozwojowym oszacować częstość błędów, rozkład niepewności i remisów, liczby kwalifikujących się decyzji i sesji na osobę, zależność wewnątrzosobniczą i rozkład braków; nie wykorzystywać testu końcowego. Utrzymać zasadę 15% jako założenie planistyczne do weryfikacji. Przed zamrożeniem zaktualizować symulację dla rzeczywistych założeń rozwojowych, sprawdzić pokrycie i precyzję, zatwierdzić SESOI oraz N. Brak uzasadnienia do dalszych obliczeń z identycznym generatorem w celu deklarowania ostatecznego N.

**Decyzja E1.5:** GO dla dalszego przygotowania dokumentacyjnego; NO-GO dla zamrożenia protokołu lub rozpoczęcia badania. T02 nadal BLOCKED; nie zmieniono statusu naukowego, H1 ani zgód. Wymagana decyzja właściciela o kandydacie SESOI i kwalifikowanym źródle danych; przed integracją także techniczna weryfikacja PR na aktualnym HEAD i uprawniony merge. Dalsza realizacja T03 nie zastępuje kryteriów T02.

### Checkpoint T02: kwalifikacja źródeł danych i akceptacja R2 (2026-12-26)

Właściciel zaakceptował R2 dla prac technicznych E1.6. Akceptacja nie jest zatwierdzeniem SESOI, ostatecznego N, protokołu, rekrutacji, wykorzystania danych osób ani publikacji. Nie interpretowano jej jako polecenia natychmiastowego merge. Zakres kwalifikacji: repozytorium i dokumentacja na HEAD `0829a50847fbf974556fc3adb06f75a6d298e374`, bez odczytu danych osobowych i bez ponawiania symulacji.

| Potencjalne źródło | Dowód | Kwalifikacja |
| --- | --- | --- |
| P17 | Dwa syntetyczne raporty E1.3/E1.4 i kod; pełny wykaz drzewa nie zawiera manifestu danych P17 ani protokołu. | NOT_VERIFIED dla danych empirycznych; wyłącznie warunkowe planowanie. |
| P01 | [Rejestr wyników](../MSC-AR-P01/results/README.md) (blob `7935c7f5b055f8de5a39a5678df6fad7a7563deb`): brak danych empirycznych; [protokół](../MSC-AR-P01/protocol/README.md) niezatwierdzony. | NOT_AVAILABLE w repozytorium; przyszły kandydat tylko z niezależną etykietą poprawności decyzji XR i wynikiem niepewności tego samego predyktora. Sam wynik zadaniowy P01 nie jest taką etykietą. |
| P25 | [Opis analizy](../MSC-AR-P25/analysis/README.md) (blob `8931a61992415d41070ec25ca27335606896bfe9`): 108 hipotetycznych kombinacji, bez uczestników. | NOT_APPLICABLE jako dane rozwojowe P17; nie przenosić SESOI ani wyniku behawioralnego P25. |
| Odrębny pilotaż P17 (20 osób) | Propozycja z planu minimalnego, ST-03 NOT_VERIFIED. | PROPOSED; realizacja dopiero po osobnej kwalifikacji, odpowiednich zgodach i zatwierdzeniu protokołu pilotażu. Jeżeli właściciel posiada już odpowiedni zbiór, najpierw kwalifikować jego manifest. |

**Minimalna bramka przyjęcia danych (zgodnie z [REPRODUCIBILITY.md](../../REPRODUCIBILITY.md)):** wskazać źródło i wersję zbioru, właściciela, podstawę dostępu/zgody/licencję, cel pierwotnego pozyskania i zgodność z P17. Wymagać unikalnego identyfikatora decyzji niezależnego od etykiety, pseudonimowego identyfikatora osoby i sesji, wyniku niepewności ustalonego predyktora, niezależnej binarnej etykiety błędu wraz z regułą jej wytworzenia i kwalifikacji oraz jawnych braków i odrzuceń. Zapisać wersję modelu i podział po osobach; sprawdzić rozłączność train/calibration/test. Na danych rozwojowych wyznaczyć rozkład liczby decyzji, częstość błędów, remisy, korelację i braki. Do publicznego Git nie trafiają identyfikatory osób ani surowe pomiary; jedynie uprawnione, zagregowane dane lub metadane po ocenie ryzyka. Brak manifestu poza repozytorium pozostaje niezweryfikowany, nie oznacza braku wszystkich danych użytkownika.

**Decyzja do właściciela:** SESOI 3 p.p. pozostaje propozycją, z interpretacją 30 mniej błędnych decyzji na 1000 zaakceptowanych. Potrzebne jest niezależne uzasadnienie praktyczne (akceptowalna skala błędów adaptacji w docelowym zadaniu) i potwierdzenie źródła danych. N=160/136 pozostaje warunkowe dla syntetycznego generatora. Nie wybierać SESOI na podstawie uzyskanej mocy. Bez kwalifikacji danych i decyzji naukowej nie ma podstawy do dalszego ustalania ostatecznego N ani zamrażania protokołu.

**Weryfikacja E1.6:** na HEAD E1.5 offline research contract success ([run 51945707977](https://github.com/MatPomGit/arc-xr/actions/runs/51945707977)), manuscript validation in_progress ([run 51945707974](https://github.com/MatPomGit/arc-xr/actions/runs/51945707974)) w chwili odczytu; CI nowego HEAD wymaga osobnego sprawdzenia. Przegląd dokumentacyjny PASS, dane NOT_VERIFIED, T02 BLOCKED. Techniczny checkpoint można zachować w PR #68 bez zmiany statusu naukowego; nie rozpoczynać T03–T07. Następny krok: rozstrzygnięcie wskazanego źródła i praktycznej wartości SESOI lub rozliczenie blokady; weryfikacja CI przed ewentualną integracją.

## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; główna różnica ryzyka, faktyczne pokrycie i niepewność; koszt poza głównym estymandem. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

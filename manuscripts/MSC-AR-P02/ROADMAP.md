# Roadmap: MSC-AR-P02 — Frustracja i dekoncentracja w procedurach manualnych AR

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-AR-P02 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | PASS (GO do T02; dowód poniżej) |
| T02 | Rozdzielić frustrację od dekoncentracji; ustalić niezależne etykiety i porównać modele z telemetrią zadania. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | READY |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T02. T01 zakończono ukierunkowanym przeglądem i decyzją o wykonalności projektu; pozostałe stany wymagają własnych dowodów. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast model globalny vs indywidualnie kalibrowany na przyszłych sesjach; kandydat macro-F1 względem niezależnego samoopisu frustracji, nie diagnoza. Bez uczenia ciągłego i mikrointerwencji w pierwszym etapie. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Uzupełnienia do weryfikacji (2026-12-01)

Do rozstrzygnięcia w T02: ocenić dodatkową wartość telemetrii w porównaniach modeli z równym budżetem etykiet; operacjonalizować frustrację i dekoncentrację oddzielnie. Walidacja międzysesyjna i model globalny vs kalibrowany są już opisane w [main.tex](main.tex).

Kandydackie sugestie z rekonstrukcji wcześniejszych odpowiedzi; pełne źródło i macierz dowodów niepotwierdzone. Nie stanowią zmiany protokołu; wynik T01 znajduje się poniżej.

## T01 — udokumentowany wkład i wykonalność (2026-12-10)

Zakres: ukierunkowane wyszukiwanie prac pierwotnych dotyczących AR manual assembly + frustration/workload, frustration detection + interaction patterns, personalized affective models oraz thought probes + attentional lapses. Weryfikacja stron publikacji, abstraktów i dostępnego pełnego tekstu; nie jest to przegląd systematyczny. Baza audytu: main 0fafb5785c4743f080087efb878946dcad1b5887; gałąź przed zmianą 4947b94fcf0509312a29bf902936b98bc791b62d.

| Źródło i poziom dostępu | Istniejący wkład | Różnica P02 / konsekwencja |
| --- | --- | --- |
| [Scheirer i in., 2002, Frustrating the user on purpose](https://academic.oup.com/iwc/article-abstract/14/2/93/758896), abstrakt wydawcy | Indukcja frustracji w grze komputerowej; dane fizjologiczne, behawioralne i wideo. | Frustracja i jej detekcja mają precedens; P02 ocenia samoopis i transfer między sesjami w procedurze manualnej. |
| [Drouot i in., 2022, Applied Ergonomics](https://doi.org/10.1016/j.apergo.2022.103793), abstrakt PubMed | Montaż przemysłowy, AR vs instrukcje komputerowe, NASA-TLX, okulometria, zadanie podwójne, czas i błędy. | Kontekst AR i pomiar obciążenia są znane; P02 bada predykcję afektu, nie efekt instrukcji. |
| [Cognitive support for assembly operations by means of augmented reality, 2020](https://www.sciencedirect.com/science/article/pii/S1071581920300823), abstrakt indeksowany | N=44 operatorów, porównanie instrukcji, m.in. frustracja kompetencji i pomoc. | Nie przypisywać P02 pierwszeństwa w pomiarze frustracji podczas montażu; odróżnić frustrację kompetencji od bieżącego samoopisu. |
| [Kargarandehkordi, Kaisti i Washington, 2024](https://doi.org/10.3390/app14041337), pełny tekst PMC | N=10, personalizacja klasycznych modeli rozpoznawania emocji na klatkach Emognition; wcześniejsze klatki do treningu, późniejsze do testu; przewaga personalizacji u 7/10 osób. | Personalizacja ma precedens; P02 wymaga całej przyszłej sesji jako testu, równego budżetu etykiet i odrębnego pomiaru dekoncentracji. |
| [Smallwood i in., Subjective experience and the attentional lapse, 2004](https://www.sciencedirect.com/science/article/pii/S1053810004000510), abstrakt indeksowany | W SART rozróżniono myśli niezwiązane z zadaniem i zaabsorbowanie własnym wykonaniem. | Błąd lub wolna reakcja nie definiują dekoncentracji; osobny samoopis uwagi, bez wymuszania rozłączności z frustracją. |
| [Ellemose i in., 2026, Frustrometer](https://arxiv.org/abs/2606.13687), pełny preprint, status recenzji niepotwierdzony | N=14, predykcja utknięcia w analizie wizualnej, CNN, F1 około 0,77; silna informacja z myszy i spojrzenia. | Najbliższy precedens telemetrii; utknięcie nie jest tożsame z frustracją. P02 porównuje modele na nowych sesjach manualnych z niezależnym samoopisem; telemetria jako tani komparator. |

Wkład: kontekstowa replikacja i rozszerzenie metod personalizacji, ocena przyrostu predykcyjnego oraz granic transferu czasowego w zadaniu manualnym. Luka robocza dotyczy łącznego kontrastu, nie bezwzględnego pierwszeństwa. Wskazane źródła nie rozstrzygają przewagi P02. Odrębność wewnętrzna: P01 bada wpływ adaptacji HUD na błędy; P05 wykrywanie błędów kolejności; P02 przewiduje deklarowany stan użytkownika, a błędy zadania mogą być cechami, nie etykietą. Przy współdzieleniu danych ujawnić kohorty i nakładanie się analiz.

**GO do T02**: zachować H1 oraz minimalny kontrast globalny vs indywidualnie kalibrowany, bez uczenia ciągłego i interwencji. Najprostszy kandydat: regularizowana regresja logistyczna z telemetrią czasu, powtórzeń i korekt jako baseline; osobna etykieta frustracji i uwagi, próg i budżet do ustalenia w T02. Pilotaż ekranowy może sprawdzić pipeline, ale nie zastępuje walidacji AR. Aparatura, licencje, rekrutacja, etyka i dane empiryczne pozostają niezweryfikowane; T03–T07 zachowują zależności. Nie zatwierdza się protokołu ani pomiarów. Ryzyko R1: zapis rozstrzygnięcia T01, bez zmiany hipotezy lub zatwierdzenia protokołu. Wycofanie: revert tej zmiany ROADMAP.md. Walidacja merytoryczna T01: macierz sześciu źródeł z zakresem dostępu, odrębność, pytanie i decyzja GO; testy repozytorium pozostają do weryfikacji na exact HEAD.

## Decyzja projektowa T02 (2026-12-13)

Dwie sesje ekranowe z niezależnym samoopisem frustracji (0–100; ≥60 jako kandydacki próg etykiety, zamrozić przed testem); dekoncentracja oddzielna. Regresja logistyczna globalna vs ten sam model z indywidualnym przesunięciem interceptu wyznaczonym wyłącznie na wcześniejszej sesji; zewnętrzny split po osobach. Macro-F1 na drugiej sesji, różnica i bootstrap po osobach; raportować też częstość klas i kalibrację. Pilotaż 20, SESOI planistyczny ΔF1=0,05; symulacja po osobach po oszacowaniu częstości klas. Plan prospektywny; szczegóły pilotażu i bramki w [planie minimalnym](../mvp_plan.md). Nie zmienia statusu T01/T02 ani zgód.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; indywidualna kalibracja a globalny komparator na przyszłych sesjach, osobny samoopis uwagi i frustracji. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

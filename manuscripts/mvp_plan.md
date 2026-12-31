# ARC-XR: minimalny plan badań P01–P06

**Wersja:** 0.3.2 (2026-12-31; uzgodnienie dokumentacji). **Status:** kierunek uproszczenia zaakceptowany, ale hipotezy i protokoły nie są zamrożone. Brak zweryfikowanych danych empirycznych, prerejestracji i decyzji etycznej. Kierunek zintegrowano w PR #11; indywidualne sekcje roadmap w article.yaml są kanonicznymi rejestrami wykonania.

## Zasada minimum viable research

W każdym badaniu przewidzieć jeden główny kontrast, jeden zdefiniowany przed analizą wynik główny i najprostszy adekwatny model. W pilotażu preferować dwa warunki. Nie dodawać nowych czujników, ciężkich sieci ani autonomicznych agentów bez wykazanej konieczności.

W P01, P02, P03 i P06 planowany osobny pilotaż n=20 może ocenić wykonalność, ergonomię i rejestrowanie danych po właściwych zgodach. Benchmarki P04/P05 mają niezależne jednostki scen/procedur, nie wymagają rekrutacji w pierwszym etapie. Pilotaż nie zastępuje badania potwierdzającego, analizy mocy/precyzji ani wymaganej oceny etycznej. Warianty uproszczone nie potwierdzają automatycznie rozbudowanych hipotez z istniejących szkiców manuskryptów.

## Minimalne eksperymenty

| ID | Porównanie minimalne | Proponowany wynik główny | Odłożone rozszerzenie |
| --- | --- | --- | --- |
| [P01](MSC-AR-P01/article.yaml) | Statyczny HUD vs HUD z prostą regułą adaptacji zachowania | Odsetek rozpoczętych prób błędnych lub nieukończonych do limitu | Multimodalny estymator i trzy warunki odłożone; pilotaż ocenia wykonalność aktualnej H1, nie potwierdza jej |
| [P02](MSC-AR-P02/article.yaml) | Predyktor globalny vs model indywidualnie kalibrowany na kolejnych sesjach | Macro-F1 względem niezależnych samoopisów frustracji | Uczenie ciągłe i mikrointerwencje |
| [P03](MSC-AR-P03/article.yaml) | Renderowanie referencyjne vs jeden kontrolowany poziom opóźnienia | Zmiana podskali okulomotorycznej SSQ | Pełny układ okluzja × opóźnienie |
| [P04](MSC-AR-P04/article.yaml) | Ten sam VLM 2D vs VLM z jawną geometrią 3D | Odsetek poprawnie wskazanych obiektów | Precyzyjne kotwiczenie, abstencja i złożone sceny |
| [P05](MSC-AR-P05/article.yaml) | Wykrywanie kroków bez pamięci vs z prostą sekwencją stanów | Czułość pominięć przy ustalonym limicie fałszywych alarmów | Rozbudowane grafy i aktywne instrukcje |
| [P06](MSC-AR-P06/article.yaml) | Prosty kursor przestrzenny vs prosty awatar | Czas poprawnego ustanowienia wspólnego obiektu | Gesty, mowa i pełny agent |

Każdy wynik główny, próg i jednostkę analizy zatwierdzić przed badaniem. Nie wybierać korzystniejszych metryk po zobaczeniu danych. Rozdzielać ocenę skuteczności predykcji od przyczynowego wpływu interwencji.

## Dwa lekkie środowiska

**Unity/AR:** planowana wspólna baza dla P01, P03 i P06, ale odrębne sceny, warunki i analizy. P02 przewiduje osobny eksperyment ekranowy. Kwalifikacja techniczna i połączenie aplikacji pozostają do weryfikacji.

**Python/VLM:** planowana wspólna baza scen referencyjnych i skryptów dla P04/P05. P04 bada wskazanie obiektu, P05 kolejność kroków. [Prototyp P04](MSC-AR-P04/experiments/benchmark/README.md) ma testy syntetyczne reguły deterministycznej; inferencja VLM, fizyczna kalibracja scen i integracja P05 nie są potwierdzone. Nie zakładać wspólnych kohort ani danych bez udokumentowanego dowodu; jeśli zostaną wykorzystane w kilku pracach, raportować ich nakładanie się.

## Granice aparatury

Standardowy Meta Quest 3 nie ma eye trackingu. Tobii Eye Tracker 5 działa przy monitorze; nie jest zintegrowanym okulometrem Quest 3. Minimalne badania AR nie mogą wymagać eye trackingu HMD. Ekranowy pilotaż z Tobii to odrębne środowisko i nie zastępuje walidacji wewnątrz gogli.

P04 może opierać się na znanych pozycjach obiektów lub skalibrowanych znacznikach, bez zakładania dostępu do surowych map głębi Quest 3. W P03 mierzyć faktyczną latencję, ograniczać ekspozycję i stosować kryteria przerwania.

## Minimalne dane i kontrola jakości

Wystarczają schematyczne CSV/JSON z anonimowymi identyfikatorami sesji/prób, wersją aplikacji i sprzętu, warunkiem, timestampem, wynikiem i odrzuceniami. Rejestrować SHA kodu, parametry, podziały trening/test oraz efekty i przedziały niepewności. Dane osobowe, biometryczne i nagrania nie trafiają do publicznego Git.

Bez płatnych API, dodatkowych schedulerów i nowych agentów. Research Autopilot pozostaje wspólnym kontrolerem, ale integracja wymaga osobnego potwierdzenia. Plan nie upoważnia do rekrutacji, wydatków ani wysyłki artykułu.

## Kolejność

1. P04 i P06: szybkie prototypy i testy techniczne.
2. P01 i P03: próby techniczne, a następnie badania po spełnieniu bramek etycznych.
3. P05 i P02: po walidacji danych i etykiet.

Stan sześciu kierunków podstawowych: [PROJECT_STATE.yaml](../PROJECT_STATE.yaml). Stan i dowody każdej pracy: podlinkowane powyżej article.yaml. W pozostałych pracach [portfolio](INDEX.md) stosować indywidualne plany, bez automatycznego narzucania zasad liczebności tego MVP.

## Wspólne kryteria odbioru

Przed zamrożeniem sprawdzić zgodność głównego wyniku w README, hipotezach, protokole, analizach i main.tex; nie zmieniać H1 bez decyzji autora. Rozdzielić zasoby sprawdzone i opcjonalne, kohorty oraz pomiary; raportować współdzielenie uczestników, zachować bibliografię i uzasadnienia wariantów rozszerzonych. Sprawdzić linki i exact-SHA CI. WIP: 4 PR i 4 aktywne gałęzie na ARC dla pozostałych kolejek, bez sumowania portfela; kolejka artykułów AutoCzat ma wyjątek od limitu liczbowego zgodnie z AGENTS.md (2026-12-13). Zachować bramki, exact-SHA CI, zgody i zasadę jednego PR na zadanie. Brak rekrutacji i pomiarów bez zgód. Statusy oraz dowody aktualizować w sekcjach roadmap indywidualnych article.yaml, nie w odrębnej kolejce.

## Wspólna reguła planowania liczebności (2026-12-13)

Dla P01, P02, P03 i P06: planowany osobny pilotaż n=20 po zgodach; docelową liczbę rekrutowanych zaokrąglać w górę do wielokrotności 20 z zachowaniem równowagi grup i sekwencji. Założenie planistyczne 15% utraty wyników, dwustronne α=0,05, moc ≥0,80. Obliczenie w Python/SciPy (niecentralny rozkład t): dla d_z (standaryzowana różnica sparowana) lub d (różnica grup względem wspólnego SD) = 0,30/0,40/0,50 odpowiednio 120/80/40 rekrutowanych w układzie parowanym oraz 420/240/160 w układzie dwóch równych grup. Są to scenariusze czułości dla ciągłego wyniku na poziomie osoby, nie dowód mocy dla danych binarnych, klastrowych ani predykcji. Dla takich wyników symulować docelowy estymator przy rozkładzie, częstości i korelacjach z danych rozwojowych; nie używać d jako automatycznego substytutu. Ostateczne N i SESOI uzasadnić niezależnie od obserwowanej wielkości efektu pilotażu i zamrozić przed testem. Dla układu dyad liczyć niezależne dyady. W badaniach scen bez uczestników liczebność wyznaczać z dokładności przedziału na poziomie niezależnej rodziny scen/procedur. Odtworzenie tabeli: `python scripts/plan_power.py` (SciPy z requirements-research.txt). Zachowawczo zaokrąglać w dół liczbę dostępnych wyników, w układzie równoległym osobno w każdym ramieniu. Wielokrotność 60 dla sześciu dokładnie równych sekwencji przy zachowaniu wielokrotności 20, o ile właściwy projekt tego wymaga.

H1: kontrast główny z dwustronnym 95% przedziałem; H2/H3 eksploracyjne, bez potwierdzających twierdzeń. Dla dodatkowych formalnie potwierdzających kontrastów uprzednio ustalić rodzinę i korektę Holma. Wszędzie zachować intencję przydziału, jawne przyczyny braków, analizę wrażliwości i rozdzielenie wyników uczestników od testów syntetycznych. Rejestrować monotoniczne znaczniki czasu, identyfikatory warunku/sceny/sesji, SHA, wersję aparatury, zdarzenia utraty śledzenia, rzeczywiste opóźnienie i przyczyny przerwania; replay deterministyczny dla tego samego logu i konfiguracji. Nie powielać bibliotek ani zakładać niezweryfikowanej integracji.

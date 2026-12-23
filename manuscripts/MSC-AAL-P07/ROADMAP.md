# ROADMAP — MSC-AAL-P07 — Pomoc przestrzenna AR wobec interfejsu 2D w wykonywaniu bezpiecznych czynności domowych

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AAL-P07, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | Dowody częściowe: sekcja T01 poniżej; pełny odbiór NOT_RUN |
| T02 | Porównać przestrzenne instrukcje AR i 2D na równoważnych bezpiecznych czynnościach; mierzyć błędy i czas. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Przygotować sparowane instrukcje AR i 2D, logowanie błędów i czasu dla bezpiecznych czynności. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić równoważność instrukcji i scenariuszy, reguły przerwania i dostępność urządzenia. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować kontrast błędów oraz czasu z kontrolą trudności czynności. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Uzupełnienia do weryfikacji (2026-12-01)

Do rozstrzygnięcia w T01/T02: czy interakcja formy instrukcji z charakterem kroku (przestrzenny vs sekwencyjny) stanowi odrębny wkład ponad prosty kontrast AR–2D. To kandydackie zawężenie problemu, nie zmiana głównego estymandu opisanego w [main.tex](main.tex). Nowość wymaga weryfikacji źródeł.

Kandydackie sugestie z rekonstrukcji wcześniejszych odpowiedzi; pełne źródło i macierz dowodów niepotwierdzone. Nie stanowią wyniku T01 ani zmiany protokołu.

## Dowody częściowe T01 (2026-12-03)

Ukierunkowany przegląd, nie przegląd systematyczny. Werdykt: GO warunkowe wyłącznie dla dalszej oceny koncepcji; T01 pozostaje NOT_VERIFIED, T02 pozostaje BLOCKED. Nie zmienia to statusu deferred ani zgód.

| Źródło | Zakres i znaczenie | Ograniczenie |
| --- | --- | --- |
| Tang i in. (2003), [DOI](https://doi.org/10.1145/642611.642626) | Eksperyment montażowy porównujący instrukcje zakotwiczone przestrzennie z instrukcjami drukowanymi i ekranowymi; raportowana redukcja błędów | Nie dowodzi skuteczności w czynnościach domowych |
| Influences of Augmented Reality Assistance (2019), [DOI](https://doi.org/10.3389/fpsyg.2019.01703) | Bezpośrednie porównanie AR z dokumentacją ekranową; interakcja trybu wsparcia i złożoności dla wybranych miar czasu i błędów | Złożoność manipulowana w montażu, nie niezależny kontrast przestrzenności i sekwencyjności w ADL |
| Vanneste i in. (2020), [DOI](https://doi.org/10.1016/j.ijhcs.2020.102480) | Eksperyment wewnątrzosobniczy, 44 operatorów; AR poprawiała jakość względem instrukcji ustnych i papierowych | Brak ekranowego komparatora 2D; kontekst montażu |
| Herskovitz i in. (2019), [DOI](https://doi.org/10.1145/3290607.3312933) | Wskazówki AR w zadaniu oznaczania punktów na powierzchni w kontekście prac domowych | Brak bezpośredniego kontrastu AR–2D w opisanym eksperymencie; nie jest testem sekwencji ADL |
| Zhang i in. (2024), [DOI](https://doi.org/10.1016/j.displa.2024.102768) | Porównanie wskazówek wizualnych i multisensorycznych AR; rekord istniejącej bibliografii | Nie jest bezpośrednim kontrastem AR–2D |
| Zhang i in. (2025), [DOI](https://doi.org/10.1016/j.aei.2024.102954) | Instrukcje AR i tolerancje montażowe; rekord istniejącej bibliografii | Nie rozstrzyga efektu charakteru kroku |

Odrębność na podstawie dokumentów study.md: MSC-AAL-P02 (arc-neuro) bada adaptację interfejsu i Mental Demand; MSC-AR-P05 bada automatyczne wykrywanie błędów sekwencji; MSC-AR-P06 bada komunikację człowiek–agent i współdzielenie uwagi. MSC-AAL-P07 bada poprawność działania człowieka przy zmianie formy instrukcji. Wspólna aparatura nie oznacza wspólnego wyniku.

Kandydacka luka: kontrast AR–2D dla kroków przestrzennych i sekwencyjnych przy kontrolowanej trudności. Nie potwierdzono pierwszeństwa. Interakcja pozostaje eksploracyjna; główny kontrast poprawności kroku pozostaje bez zmian. Minimalny wariant nie wymaga EEG, okulometrii ani VLM. Równoważność informacji, ergonomia, kolejność i trudność wymagają kontroli. ST-03 pozostaje NOT_VERIFIED. Przegląd z 2026-12-03 (zapytanie: augmented reality instructions 2D activities daily living task complexity spatial sequential instructions experiment augmented reality assistance assembly) potwierdza precedens moderacji przez złożoność i zastosowania domowe, ale nie rozstrzyga niezależnego efektu przestrzenności. Przed pełnym GO potrzebna jest weryfikacja stanowiska i bezpośrednich badań ADL; brak trafienia w pojedynczym wyszukiwaniu nie dowodzi nowości. Bez rekrutacji, pomiarów i zmiany protokołu.

Baza audytu arc-xr: `9aafd33d065e755e75a92426c9a3ca64c6e22161`. Walidacja techniczna zmian: NOT_RUN przed zapisem.

## Rozstrzygnięcie naukowe i wykonalność T01 (2026-12-10)

Uzupełnienie wcześniejszej macierzy, przegląd ukierunkowany (nie systematyczny). Zapytania: `augmented reality activities of daily living step by step instructions comparison tablet 2D cognitive impairment household task augmented reality experiment`; `augmented reality guidance activities of daily living comparison screen instructions task errors spatial household experiment`; `augmented reality instructions spatial sequential task performance comparison 2D household activities daily living AR study`.

| Źródło | Projekt i obserwacja | Granica względem MSC-AAL-P07 |
| --- | --- | --- |
| Blattgerste, Krumstroh i Pfeiffer (2026), [DOI](https://doi.org/10.1145/3820253.3831407) | N=18, wewnątrzosobniczy układ 3 modalności (monitor, handheld AR, HMD AR) × 3 poziomy złożoności przestrzennej montażu; interakcja modalności i złożoności dla czasu: F(4,68)=13,89, p<0,001, częściowe eta²=0,45 | Najbliższy precedens: moderacja przestrzennością nie jest sama w sobie nowa. Autorzy wskazują współzmienność poziomu trudności, kolejności i rozmiaru zadania. Replikacja w ADL z niezależnym kontrastem charakteru kroku i kontrolą kolejności ma sens. Dostępny indeksowany tekst i metadane; pełna strona DOI niedostępna w odczycie. |
| An augmented reality approach for ADL support in Alzheimer's disease: a crossover trial (2019), [DOI](https://doi.org/10.1186/s12984-019-0530-z) | N=10; przygotowanie herbaty z AR i bez wskazówek; p=0,250 dla sukcesu i p=0,887 dla błędów; dłuższe wykonanie w AR (Glass Delta=1,475) | Brak równoważnego komparatora ekranowego. Inna populacja i zadanie; dodatnie obciążenie obsługą AR jest wiarygodnym konkurencyjnym wyjaśnieniem. |
| Optimizing Technology-Based Prompts for Supporting People Living With Dementia in Completing Activities of Daily Living at Home (2024), [DOI](https://doi.org/10.2196/56055) | Eksperymentalne porównania modalności wskazówek na iPadzie oraz podziału czynności na 1, 3 i 7 instrukcji; lista wykonanych kroków | Pokazuje znaczenie granularności instrukcji i definicji poprawności. Bez zakotwiczonego AR; inna populacja. |
| An Augmented Reality and AI-Based System for Contextual Appliance Guidance (2026), [tekst wydawcy](https://www.mdpi.com/2076-3425/16/8/783) | Eksploracyjne porównanie aplikacji AR z instrukcją papierową i wyszukiwaniem przepisu; średni czas 4,2 vs 10,8 min w opisanym zadaniu | Różnice treści, wyszukiwania i generowania instrukcji współwystępują z AR; nie izoluje efektu prezentacji. Wyniki opisowe i niekliniczne; nie przenosić ich na MSC-AAL-P07. |

**Werdykt wartości naukowej: GO.** Wkład to kontrolowana replikacja kontekstowa i rozszerzenie metodologiczne, nie roszczenie pierwszeństwa. Główny kontrast pozostaje poprawnością kroku AR względem 2D; charakter przestrzenny/sekwencyjny jest moderatorem eksploracyjnym. Odrębność od MSC-AAL-P02, MSC-AR-P05 i MSC-AR-P06 pozostaje zgodna z macierzą z 2026-12-03. Zgodnie z AGENTS.md (2026-12-10) podobieństwo do precedensu nie blokuje wkładu.

**Wykonalność dokumentacyjna:** [rejestr platform ST-03](https://github.com/MatPomGit/research-autopilot/blob/c15d51c23ce40f3870171d6507bec74fb75a0b10/docs/portfolio/reorganizacja-systemu-badan/shared_research_platforms.md) przypisuje ST-03 poziom P (planowane stanowisko fizyczne); [inwentarz](https://github.com/MatPomGit/devices/blob/main/inventory.yaml), blob `dd86c3b251ff0dd058637472e1494f409870f4bb`, wymienia Meta Quest 3 i VITURE XR Luma Pro jako reported. To potwierdza zasób planistyczny, nie dostępność operacyjną, poprawność zakotwiczenia ani licencje. study.md nadal wskazuje NOT_VERIFIED.

**Minimalny wariant do kwalifikacji:** jedna statyczna scena z bezpiecznymi przedmiotami, dwie prezentacje identycznej instrukcji (zakotwiczona AR i 2D), ręcznie oceniane kroki, lokalne znaczniki czasu, bez EEG, gaze, AI, dostępu do strumieni kamer ani integracji CareHome. Przed pełnym GO T01 potrzebny jest aktualny dowód dostępności urządzenia oraz możliwości uruchomienia obu trybów na stanowisku bez zakupów. Szczegółowa kwalifikacja scenariuszy, równoważności i przerwań pozostaje w T04. Nie zmieniono hipotez, estymandu ani protokołu.

**Decyzja wykonawcza:** HOLD/NO-GO dla uruchomienia badania na obecnych dowodach; T01 pozostaje NOT_VERIFIED w zakresie wykonalności stanowiska, T02 BLOCKED. Następna czynność: jednorazowe potwierdzenie dostępności ST-03 i obu trybów instrukcji, z dowodem technicznym lub udokumentowaną decyzją właściciela o odroczeniu. Bez powtarzania przeglądu literatury przy niezmienionym pytaniu badawczym. Status concept/deferred pozostaje bez zmian. Brak autoryzacji rekrutacji, pomiarów, publikacji i merge.

Baza: `0fafb5785c4743f080087efb878946dcad1b5887`. Weryfikacja dokumentacyjna: odczyt źródeł i zgodności z roadmapą; test fizyczny NOT_RUN, CI NOT_RUN przed zapisem.

## Decyzja projektowa T02 (2026-12-14)

AB/BA, równoważne sekwencje AR i 2D; główny kontrast to średnia sparowanych różnic odsetka poprawnych przydzielonych kroków (pierwsza próba) per osoba, bootstrap osób, SESOI 5 p.p. Oddzielny pilotaż 20 po zgodach. Nie zmienia HOLD ani kwalifikacji T01/ST-03.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; kontrast błędów i czasu dla bezpiecznych czynności, kontrola trudności i odrębne granice wykonalności. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

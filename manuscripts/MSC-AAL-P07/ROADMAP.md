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

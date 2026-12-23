# ROADMAP — MSC-AR-P10 — Adaptacyjne uczenie w VR i odroczona retencja pamięciowa

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P10, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać adaptacyjne i stałe uczenie przy równym czasie ekspozycji; ustalić odroczony test retencji. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | Projekt T02 dopuszczalny; zamrożenie wymaga decyzji właściciela |
| T03 | Przygotować równoważny materiał, czas nauki i odroczony test. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić trudność zestawów, efekt praktyki i utratę obserwacji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować kontrast retencji z uwzględnieniem wyniku wyjściowego i braków. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, przygotowanie projektu estymandu i planu mocy; zamrożenie po akceptacji właściciela. Publikacja i pomiary wymagają odrębnych zgód.

## T01: wartość naukowa i wykonalność (2026-12-10)

Podstawa: main `0fafb5785c4743f080087efb878946dcad1b5887`, study.md, main.tex, AGENTS.md i study.md P08. Przegląd ukierunkowany, nie systematyczny: adaptive VR learning, fixed difficulty, delayed retention, declarative knowledge.

| Źródło | Dowód i pokrycie | Znaczenie dla P10 |
| --- | --- | --- |
| [Revolutionizing safety training: adaptive VR-LLM integration (2025)](https://doi.org/10.1007/s10055-025-01261-7) | Adaptacyjny VR-LLM, klasyczne VR i slajdy; raportowana przewaga retencji AIVR (p < 0,001) | Bezpośredni precedens; zmienia się pakiet dydaktyczny, P10 ogranicza kontrast do polityki adaptacji |
| [Lui i in., The efficacy of adaptive training in immersive virtual reality for a fine motor skill task (2025)](https://doi.org/10.1007/s10055-024-01083-z) | Prerejestrowane N=130, adaptacja ciągła vs ustalony trening; brak istotnej przewagi adaptacji | Uzasadnienie pomiaru efektów zerowych; wynik motoryczny odmienny od deklaratywnego P10 |
| [Makransky i Mayer, Benefits of Taking a Virtual Field Trip (2022)](https://doi.org/10.1007/s10648-022-09675-4) | HMD vs wideo, różnica odroczonej wiedzy deklaratywnej d=0,70 | Pomiar retencji wykonalny; efekt medium nie jest efektem adaptacji |
| [Designing adaptive feedback for hands-on learning in VR (2026)](https://doi.org/10.1007/s10639-026-13968-4) | Randomizowany pilotaż adaptacyjnej vs stałej informacji zwrotnej, różnice także w motywacyjnej informacji zwrotnej; autorzy postulują ocenę długofalową | Uzasadnienie kontrolowanego kontrastu i osobnego testu bez wsparcia |
| [Immersive ecological landscape teaching algorithm based on AI and VR (2026)](https://doi.org/10.1007/s42452-026-08792-x) | N=120, cztery pakiety nauczania, test po 14 dniach; raportowany wynik IET-VR 86,2% | Precedens odroczonej retencji; złożona interwencja i niespójności raportowania ograniczają wykorzystanie efektu do planowania mocy |
| [AI-Adaptive Virtual Reality for STEM (2026), preprint](https://arxiv.org/abs/2611.13774) | Autorzy raportują N=120, adaptacyjne VR, standardowe VR i nauczanie klasyczne, odroczenie tygodniowe i miesięczne | Bardzo bliski precedens; status preprintu i deklarowane pomiary biometryczne wymagają niezależnej weryfikacji; nie przyjmować efektu jako podstawy mocy |
| [Personalized Learning in Mixed Reality: A Systematic Review (2026)](https://doi.org/10.3390/app162211299) | Synteza 40 raportów; cztery z silną atrybucją do personalizacji, cztery z dowodem retencji lub transferu | Wspiera izolowanie komponentu i pomiar trwałości, nie dowodzi braku wcześniejszych badań |

**GO dla przygotowania T02.** Wkład: replikacja koncepcyjna i oszacowanie efektu prostej reguły adaptacji trudności na odroczoną wiedzę deklaratywną, przy wspólnej treści, medium, czasie ekspozycji i formie informacji zwrotnej. Zbieżność z wcześniejszymi pracami nie stanowi blokady. Propozycja minimalna (nie zamrożony protokół): dwa równoległe losowane warunki, wspólne fakty do zapamiętania, z góry ustalona reguła zmiany trudności pytań treningowych na podstawie poprawności oraz stały komparator, jednakowa liczba okazji do kontaktu z każdym faktem, test równoległych wcześniej niećwiczonych pytań bez adaptacji po 7 dniach. Wynik główny: różnica średniego odsetka poprawnych odpowiedzi uczestnika w teście odroczonym, z korektą o wiedzę przed randomizacją. Wynik natychmiastowy jest zmienną po interwencji; jego uwzględnienie wyłącznie w analizie eksploracyjnej, nie w głównym efekcie całkowitym. Dwa warunki identyfikują efekt polityki, nie oddzielają zmienności trudności od kontyngencji; yoked control opcjonalny. Rejestrować odchylenia czasu, dodatkową naukę, rezygnację i rzeczywiste odroczenie; plan braków i minimalny interesujący efekt w T02. Wynik zerowy ma wartość przy adekwatnej precyzji.

Odrębność P08: odroczony transfer wykonania nowej procedury vs pamięć deklaratywna P10; P01: bieżące obciążenie i adaptacja interfejsu. Przy wspólnych próbach jawnie wskazać nakładanie danych. ST-03 NOT_VERIFIED, aplikacja opcjonalna i planowana według study.md, protokół README UNAVAILABLE (404). Wystarcza telemetria odpowiedzi; EEG, okulometria i LLM zbędne. Wykonalność koncepcyjna, kwalifikacja stanowiska i oprogramowania przed pomiarami. Status concept/planned bez zmian; etyka, zgody, autoryzacja zamrożenia, pomiarów i merge wymagane. T01 PASS wyłącznie dokumentacyjny; pomiary i testy repozytorium NOT_RUN. Walidacja: odczyt źródeł, porównanie kontrastów i zgodności z roadmapą; bez deklaracji pierwszeństwa. Cofnięcie: revert tego commitu.

## Decyzja projektowa T02 (2026-12-13)

Randomizacja równoległa 1:1, wyrównane treść i czas, adaptacja kolejności/trudności vs stała wersja. Pierwszorzędowy wynik: odsetek poprawnych odpowiedzi w odroczonym teście po 7 dniach, z równoważnymi nowymi pytaniami. Różnica ryzyka per osoba, regresja z wynikiem bazowym i bootstrap po osobach; wynik natychmiastowy drugorzędowy (nie współzmienna dla efektu całkowitego). Pilotaż 20, SESOI 5 p.p.; N z wariancji i braków odroczonych. P08 bada transfer wykonania, nie pamięć treści. Reguła liczebności i hierarchii w [planie minimalnym](../mvp_plan.md). Projekt nie zmienia statusu naukowego, uprawnień, T01 ani formalnego zamrożenia T02.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; kontrast odroczonej retencji z wynikiem wyjściowym i brakami. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

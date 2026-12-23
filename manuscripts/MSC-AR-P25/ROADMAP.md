# ROADMAP — MSC-AR-P25 — Behawioralny koszt wstrzymania adaptacji XR wobec adaptacji statycznej i reaktywnej

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P25, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Ocena T01 poniżej; GO dla przygotowania T02, kwalifikacja ST-03 NOT_VERIFIED |
| T02 | Porównać abstencję zależną od niepewności ze stałą regułą reaktywną przy identycznej dostępności pomocy; kontrola statyczna jedynie opisowa. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_RUN | Projekt T02 dopuszczalny; zamrożenie wymaga decyzji właściciela |
| T03 | Zbudować dwie polityki głównego kontrastu z identycznymi okazjami do pomocy i wspólnym logowaniem; kontrola statyczna nie jest dodatkowym wymaganym ramieniem. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić równoważność bodźców i scenariusze błędnej abstencji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować sparowaną różnicę odsetka błędów na przydzielony krok, bez warunkowania na dostarczonej pomocy. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: przygotować T02 do decyzji właściciela. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## T01: ocena wkładu i wykonalności (2026-12-11)

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`; odczyt gałęzi przed zapisem: `ddcdf36d48f5cd3d04a562f7023f1872d2066386`. Ukierunkowany przegląd stron wydawców i abstraktów, nie przegląd systematyczny. Zapytania: adaptive feedback augmented reality cognitive load; adaptive AR instruction task performance; interruption timing task performance; selective classification reject option.

| Źródło pierwotne | Zbieżność | Odrębny test P25 |
| --- | --- | --- |
| Sun i Liao (2025), Designing adaptive feedback systems for managing cognitive load in augmented reality, [DOI](https://doi.org/10.1017/dsj.2025.10040) | Adaptacja i przerwy zależne od obciążenia w AR | Kontrast polityki selektywnego wstrzymania z dwiema kontrolami |
| Bailey i Konstan (2006), On the need for attention-aware systems, [DOI](https://doi.org/10.1016/j.chb.2005.12.009) | Eksperyment nad momentem przerwania i błędami | Koszt przerwania i pominięcia pomocy w XR |
| McFarlane (2002), Comparison of Four Primary Methods for Coordinating the Interruption of People in Human-Computer Interaction, [DOI](https://doi.org/10.1207/S15327051HCI1701_2) | Porównanie polityk koordynowania przerwań | Abstencja uzależniona od niepewności estymacji |
| Geifman i El-Yaniv (2019), SelectiveNet, [PMLR 97](https://proceedings.mlr.press/v97/geifman19a.html) | Kompromis ryzyko–pokrycie predykcji | Błędy uczestnika jako skutek polityki, zamiast jakości klasyfikacji |
| Focus-Aware Task Guidance: Adaptive AR Instruction Playback Via Gaze and Location Tracking (2025), [IEEE 11220360](https://ieeexplore.ieee.org/document/11220360) | Porównanie czterech wariantów wskazówek i koszt nadmiaru sygnałów | Jawna abstencja przy wspólnym wejściu i kontrolach statycznej oraz reaktywnej |

**GO dla przygotowania T02.** Wkład porównawczy i przyrostowy: przyczynowy wpływ polityki abstencji na zachowanie uczestnika. P17 bada selektywne ryzyko i pokrycie predykcji; P01 bada adaptację do obciążenia. Wspólne sygnały, dane i kod wymagają jawnego wskazania. Pierwszeństwo naukowe pozostaje nieustalone; źródła wspierają zasadność porównania, a nie hipotezę o jego wyniku.

**Wykonalność koncepcyjna:** jeden bezpieczny scenariusz manualny, trzy polityki w obrębie uczestnika, losowana kolejność, identyczny interfejs bazowy, wspólne wejście estymatora, rejestr każdej okazji interwencji i niezależna ocena błędu kroku. W T02 należy rozstrzygnąć dwa uprzednio określone kontrasty z kontrolą wielokrotności zamiast wyboru silniejszego komparatora po obserwacji wyników; rozdzielić odmowę od awarii sygnału, odroczenia i pominięcia potrzebnej pomocy. Wyrównanie budżetu wskazówek wymaga ustalenia przed badaniem; faktyczna liczba interwencji może być mediatorem, więc korekta post hoc grozi obciążeniem estymandu. Zapis jest rekomendacją metodologiczną, nie zmianą zatwierdzonego protokołu.

**Bramki:** ST-03 NOT_VERIFIED; aplikacje i integracje niezweryfikowane; protokół/README.md UNAVAILABLE (404); zgody, pilotaż, pomiary i wyniki NOT_RUN. T01 PASS wyłącznie w zakresie dokumentacyjnego kryterium odbioru. R1: odwracalna aktualizacja roadmapy, bez zmian hipotez, statusu naukowego, kodu lub danych. Testy repozytorium NOT_RUN; hosted CI bez wymaganej autoryzacji pozostaje niewykonane, merge zabroniony do spełnienia bramek. Odwrócenie: wycofanie wyłącznie tej zmiany przez uprawnionego właściciela.

### Decyzja projektowa T02 (2026-12-13)

Główny kontrast: abstencja zależna od niepewności vs stała reguła reaktywna, oba warunki z identyczną liczbą okazji i dostępnością pomocy; kontrola statyczna jedynie opisowa. Nie warunkować efektu na faktycznie dostarczonej pomocy (zmienna po randomizacji). Błędy na przydzielony krok, sparowana różnica per osoba, planistyczny SESOI 5 p.p., pilotaż 20 po zgodach. Próg wyznaczyć na niezależnej walidacji.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; różnica odsetka błędów na przydzielony krok, bez warunkowania na dostarczonej pomocy. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## Uzupełnienie projektu T02 (2026-12-23)

Opracowano model kosztu abstencji oraz dokładną analizę ilustracyjną 108 konfiguracji; kod i wynik w analysis/. T02 pozostaje NOT_RUN: próg, protokół i liczebność wymagają decyzji właściciela, kwalifikacja i zgody niepotwierdzone. T03–T07/PUB1–3 nadal BLOCKED. Bez pomiarów, publikowania i zmiany statusu.

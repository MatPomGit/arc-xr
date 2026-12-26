# Roadmap: MSC-AR-P01 — Adaptacja zagęszczenia informacji HUD a błędy zadaniowe w AR

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-AR-P01 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | PASS |
| T02 | Porównać statyczny HUD z prostą jawną regułą zagęszczania; fuzja multimodalna jest odłożonym rozszerzeniem. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | PASS |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T03 (weryfikacja zasobów i pipeline; po odbiorze T02). Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Przed zamknięciem T01 przejrzeć [related_work.md](related_work.md), sześć rekordów [references.bib](references.bib), rozszerzyć kwerendę według jawnych kryteriów i zweryfikować granicę nowości. PR #9 integrował selektywny przegląd, nie cały M1. Uzgodnić sprzeczność starszego protokołu trzech warunków z aktualnym minimalnym wariantem main.tex: statyczny HUD vs jawna reguła adaptacji; kandydat na wynik główny to odsetek błędnych prób. Fuzja multimodalna to osobne rozszerzenie; LOSO, kontrola luminancji, abstencja, latencja, budżet obliczeniowy i jakość sygnałów przy rozszerzeniu. Rozdzielić predykcję i efekt przyczynowy. Zweryfikować spójność cytowań TeX/BibTeX, definicję mianownika i braków, estymand i plan mocy. Bez zamrożenia hipotez lub rekrutacji bez zgody. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Uzupełnienia do weryfikacji (2026-12-01)

Do rozstrzygnięcia w T02: oddzielić efekt zmniejszenia ilości informacji od efektu dopasowania momentu prezentacji. NASA-TLX to kandydat na miarę dodatkową, wymagający sprawdzenia adekwatności, wersji i warunków użycia. Estymand i model pozostają opisane w [main.tex](main.tex).

Kandydackie sugestie z rekonstrukcji wcześniejszych odpowiedzi; pełne źródło i macierz dowodów niepotwierdzone. Nie stanowią wyniku T01 ani zmiany protokołu.

## T01: rozstrzygnięcie wkładu i wykonalności (2026-12-10)

Decyzja: **GO dla dalszego projektowania T02**, warunkowa wykonalność fizyczna. Wkład przyrostowy/porównawczy jest wystarczającym uzasadnieniem badania zgodnie z polityką AGENTS.md z 2026-12-10; decyzja nie stanowi zgody na zmianę protokołu, rekrutację ani pomiary.

Kwerenda celowa 2026-12-10: wyszukiwarka internetowa i strony wydawców/indeksy, frazy „augmented reality adaptive information density HUD cognitive load”, „adaptive interface visual clutter task performance head mounted”, „adaptive information push product assembly”; preferowano badania empiryczne 2023–2026 z manipulacją HUD, adaptacją lub miarami wykonania, a także wcześniejsze źródła metodologiczne z bibliografii. Wyłączono opisy technologii bez związku z kontrastem lub pomiarem. Selekcja celowa, bez deklaracji kompletności, PRISMA ani oceny ryzyka błędu; dla części publikacji dostępne jedynie abstrakty. Przejrzano wcześniejsze related_work.md i sześć rekordów references.bib. Poniżej rozszerzenie macierzy, a nie nowe wyniki ARC-XR.

| Źródło i poziom dostępu | Istotne porównanie / pomiar | Znaczenie dla P01 |
| --- | --- | --- |
| [Sun i Liao 2025](https://doi.org/10.1017/dsj.2025.10040), pełny tekst | Adaptacyjne przerwy oparte na CSCR; efekt na wskaźnik fizjologiczny, niejednoznaczny wynik wykonania | Precedens pętli fizjologicznej; P01 bada zmianę widoczności informacji zamiast przerw. |
| [Gonnermann-Müller i in. 2024](https://aisel.aisnet.org/icis2024/humtechinter/humtechinter/18/), abstrakt wydawcy | N=55, AR z wyróżnianiem wskazówek, AR bez wyróżniania, instrukcja papierowa; samoopis i okulometria | Precedens selekcji informacji; odróżnić wyróżnianie od dynamicznej gęstości. |
| [Chiossi i in. 2024](https://pubmed.ncbi.nlm.nih.gov/39264778/), rekord/abstrakt | Wyszukiwanie wzrokowe w MR, ERP i okulometria | Mechanizmy uwagi, nie bezpośrednia ocena regulatora HUD. |
| [Suzuki i in. 2024](https://doi.org/10.1111/jcal.12882), rekord wydawcy | Przegląd metod fizjologicznych w AR | Uzasadnienie oddzielnej walidacji pomiaru, nie efektu interwencji. |
| [Mathôt 2018](https://doi.org/10.5334/joc.18), rekord/abstrakt | Pupilometria, wpływ procesów fizjologicznych i poznawczych | Kontrola luminancji w rozszerzeniu. |
| [Hart i Staveland 1988](https://doi.org/10.1016/S0166-4115(08)62386-9), rekord bibliograficzny; opis z istniejącego przeglądu | NASA-TLX, subiektywne obciążenie | Miara dodatkowa; pełny tekst i warunki użycia do sprawdzenia w T02/T03. |
| [Context-aware AR adaptive information push for product assembly, 2025](https://doi.org/10.1016/j.aei.2024.103086), abstrakt/metadane | Dopasowanie obciążenia informacyjnego do możliwości operatora i stanu montażu | Najbliższy precedens, wyklucza twierdzenie o pierwszej adaptacji ilości informacji. Wartość P01: prosty jawny regulator, inny scenariusz i kontrolowany kontrast. |
| [Clutter costs in head-mounted displays, 2025](https://doi.org/10.1186/s41235-025-00650-5), pełny tekst | Nakładka vs prezentacja obok; dla wyszukiwania w dalszej scenie większy błąd przy nakładce: d=0,50, p=0,002; dla zadania na bliskiej mapie kierunek odwrotny | Istotna zależność od lokalizacji zadania; zachować niezmienną treść i położenie wskazówek koniecznych. Nie przenosić wielkości efektu do P01. |
| [Characterizing information access needs in gaze-adaptive AR interfaces, 2023](https://doi.org/10.1080/07370024.2023.2260788), fragment/abstrakt wydawcy | Symulowane interfejsy adaptowane spojrzeniem w zadaniu VR | Precedens dynamicznego udostępniania informacji; ograniczona przenoszalność do docelowego AR. |
| [Impact of highlighting strategies in AR-HUD and digital interfaces, 2026](https://doi.org/10.1080/0144929X.2026.2670379), abstrakt wydawcy | N=35, symulowana jazda, dwie strategie wyróżniania i trzy poziomy złożoności | Aktualny precedens kontroli złożoności, inna dziedzina i interwencja. |

Rozstrzygnięcie zakresu: zaakceptowany kierunek minimalny w mvp_plan.md i main.tex ma pierwszeństwo przy projektowaniu pierwszego eksperymentu: statyczny HUD vs jawna reguła adaptacji, błąd zadaniowy jako wynik główny. T02 ma doprecyzować również porównanie planowanej fuzji multimodalnej z tymi dwoma warunkami jako odłożone rozszerzenie. Proponowany test podstawowy ocenia skuteczność całej reguły, a rozdzielenie efektu ilości i synchronizacji wymaga kontrolowanego, dopasowanego komparatora; nie przypisywać redukcji błędów wyłącznie dopasowaniu czasowemu bez takiego porównania. Tytuł multimodalny będzie wymagał dopasowania do faktycznego zakresu wyników, jeśli rozszerzenie pozostanie odłożone. Bez zmiany hipotez lub zamrożenia protokołu w T01.

Odrębność w portfolio: MSC-AR-P07 dotyczy predykcji przed błędem (trafność i wyprzedzenie), MSC-AR-P27 odporności na błędy estymatora (opóźnienie/dropout); P01 ocenia efekt przyczynowy polityki HUD na błędy zadaniowe w zwykłych warunkach. Nie traktować wspólnych danych jako niezależnych prób.

Wykonalność: ST-03 pozostaje NOT_VERIFIED, app-xr według study.md PLANNED_NOT_CREATED; stan rzeczywisty narzędzi sprawdzić w T03. Minimalna reguła nie wymaga okulometrii HMD, fuzji ani płatnych API. Quest 3 i Tobii Eye Tracker 5 nie stanowią zintegrowanego okulometru HMD według mvp_plan.md. Brak zweryfikowanej zgody etycznej, danych i zamrożonego protokołu (PROJECT_STATE.yaml). Fizyczne uruchomienie, licencje i zgody: NOT_RUN/NOT_VERIFIED; T02 może być projektowany bez pomiarów. T03 weryfikuje sprzęt oraz oprogramowanie, T05 wymaga odpowiednich zgód.

Walidacja T01: odczyt źródeł w zakresie wskazanym w macierzy, porównanie z related_work.md, references.bib, main.tex, protocol/README.md, mvp_plan.md oraz study.md P07/P27. Kryterium dokumentacyjne spełnione; weryfikacja kompletnych tekstów pozycji dostępnych jedynie bibliograficznie, bibliografia docelowa i kompilacja pozostają otwarte. Brak wyników empirycznych. T02: NOT_RUN. Status naukowy draft/planned pozostaje bez zmian.

## Decyzja projektowa T02 (2026-12-14)

AB/BA, ten sam czas i wymagana treść. Główny estymand: średnia sparowanych różnic per osoba odsetka rozpoczętych prób błędnych lub nieukończonych do limitu; bootstrap osób. SESOI 5 p.p., odrębny pilotaż 20 po zgodach. Efekt dotyczy całej reguły, nie izolowanego timingu ani fuzji. Status T02 w dniu decyzji i bramki bez zmian.


## Odbiór dokumentacyjny T02 (2026-12-25)

Na bazie `0a06c4b3b6de30b212608d6146b45de9c6fc6230` porównano [protokół](protocol/README.md), [plan analiz](analyses/README.md) i [manuskrypt](main.tex). Kryteria T02: estymand — średnia sparowanych różnic (adaptacja minus statyczny HUD); komparator — statyczny HUD, AB/BA; jednostka analizy — uczestnik; miara główna — odsetek rozpoczętych prób błędnych lub nieukończonych do limitu; niepewność — 95% CI bootstrap po uczestnikach. Awaria przed ekspozycją odrębna, braki po ekspozycji oceniane scenariuszami skrajnymi. Pięć kryteriów dokumentacyjnych spełnionych. PASS dotyczy projektu metodologicznego, nie zamrożenia protokołu, zgód, pomiarów ani wyników. T03–T07 zachowują dotychczasowe statusy do odrębnej kwalifikacji. Testy repozytorium pozostają do wykonania.

## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; błędy wszystkich rozpoczętych prób dla całej reguły HUD; nie przypisywać efektu wyłącznie timingowi ani fuzji. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

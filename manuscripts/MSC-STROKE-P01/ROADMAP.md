# MSC-STROKE-P01: plan realizacji

Status: IDEA_HOLD. Właściciel naukowy: Mateusz Pomianek. Kanoniczny opis: [study.md](study.md). Nie zebrano danych, nie zatwierdzono protokołu ani publikacji.

| Zadanie | Zależność | Status | Rezultat i kryterium odbioru | Dowód |
| --- | --- | --- | --- | --- |
| T01 | brak | PARTIAL | Przegląd literatury i wykonalności dla pytania: Czy trening VR łączący zadania poznawcze i motoryczne poprawia wykonanie niezależnego zadania podwójnego względem równoważnego treningu 2D? Wskazać rzeczywiste źródła, wkład i odrębność oraz uzasadnić GO/NO-GO. | [Weryfikacja literatury i wykonalności](#t01-weryfikacja-literatury-i-wykonalności) |
| T02 | T01 GO | NOT_RUN | Zamrozić warunki porównania, definicję wskaźnika głównego (Koszt zadania podwójnego w niezależnej próbie), plan analizy, liczebność lub liczbę replikacji, kryteria wyłączeń i bramki etyczne. Uzyskać właściwą decyzję właściciela. | Brak |
| T03 | T02 | NOT_RUN | Przygotować minimalne narzędzie pomiarowe i sprawdzić poprawność, dostępność oraz mechanizm przerwania na danych syntetycznych. Odbiór: testy na przypiętej wersji. | Brak |
| T04 | T03 | NOT_RUN | Po wymaganych zgodach przeprowadzić pilotaż wykonalności i zaktualizować parametry przed badaniem głównym. Odbiór: kompletna ewidencja i kryteria protokołu. | Brak |
| T05 | T04 | NOT_RUN | Po zatwierdzeniu protokołu i rekrutacji zebrać dane, wykonać analizę i zredagować manuskrypt. Odbiór: odtwarzalne wyniki, rzetelne wnioski, przegląd i kompilacja PDF. | Brak |

Następne zadanie: T01 (uzupełnić dowody wykonalności klinicznej i rozstrzygnąć GO/NO-GO). Nie rozpoczynać pomiarów ani publikacji w ramach tego etapu.


## T01: weryfikacja literatury i wykonalności

Checkpoint 2026-12-26, baza `11b2eb0842438ff88831d1c91d0368f489eb9747`. Kontynuacja [PR #63](https://github.com/MatPomGit/arc-xr/pull/63) (literatura) i [PR #64](https://github.com/MatPomGit/arc-xr/pull/64) (prospektywny SAP). Weryfikacja ukierunkowana na trzy istniejące źródła, nie przegląd systematyczny ani niezależna recenzja manuskryptu.

| Źródło i zakres odczytu | Ustalenie | Granice dowodu |
| --- | --- | --- |
| Shi i in. (2025), [PMID 41497234](https://pubmed.ncbi.nlm.nih.gov/41497234/), [pełny tekst](https://doi.org/10.3389/fneur.2025.1417364), metody, tabela charakterystyki badań i wyniki | 15 RCT; 7 faza podostra, 3 przewlekła, 5 nieokreślona. Zróżnicowane kontrole, bez osobnej syntezy według komparatora; MD/SMD z 95% CI, modele stałe lub losowe, I². Wyniki dla wybranych miar poznawczych wspierają zasadność treningu dwuzadaniowego. | Najliczniejsza kategoria nie oznacza przewagi terapeutycznej fazy; brak izolacji VR; rozbieżne daty zakończenia wyszukiwania (1 czerwca i 15 października 2023 r.). |
| Fishbein i in. (2019), [PMID 31495668](https://pubmed.ncbi.nlm.nih.gov/31495668/), [DOI](https://doi.org/10.1016/j.jstrokecerebrovasdis.2019.104343), abstrakt | 22 osoby w fazie przewlekłej, 8 sesji; chód na bieżni z zadaniem kończyną górną w VR vs chód bez dodatkowego zadania. Korzyści w wybranych wskaźnikach równowagi i chodu; brak efektu interakcji TUG. | Różnica technologii i rodzaju treningu, brak izolacji efektu VR; pełny tekst i komplet estymat/CI niezweryfikowane. |
| Wei i in. (2025), [PMID 40551196](https://pubmed.ncbi.nlm.nih.gov/40551196/), [pełny tekst](https://doi.org/10.1186/s12984-025-01675-z), charakterystyka prób, wyniki i ryc. 6m | 21 RCT, 935 uczestników w wieku ≥60 lat; 16 badań zdrowych osób starszych, 3 choroby Parkinsona, 2 MCI. DTC prędkości chodu: SMD −0,32 (95% CI −0,57; −0,07). Poznawczy RT: SMD 0,17 (95% CI −0,26; 0,60), p=0,43; po wykluczeniu jednego badania dwie próby, model stały, I²=0%. | Brak istotnej różnicy w RT nie dowodzi równoważności. Mała liczba prób ogranicza wnioskowanie o heterogeniczności. Liczebność podgrupy RT niezweryfikowana; dowody pośrednie względem udaru, hemiplegia poudarowa wykluczona. |

**Wkład naukowy:** ocena odroczonego transferu w niezależnej próbie po równoważnym treningu dwuzadaniowym VR i 2D; równoległa ocena kosztu poznawczego oraz niepogorszenia wykonania ruchowego pozwala wykryć zmianę priorytetów. Porównanie dotyczy pakietu interwencji, nie izoluje mechanizmu adaptacji. Odrębność od MSC-STROKE-P02: trening poznawczo-ruchowy, nie okulograficzny trening przestrzenny. Źródła uzasadniają dalsze dopracowanie projektu, ale nie dowodzą pierwszeństwa ani skuteczności proponowanego treningu.

**Wykonalność i decyzja:** HOLD (GO/NO-GO klinicznego jeszcze nie rozstrzygnięto). Nie potwierdzono ośrodka i nadzoru klinicznego, stanowiska, kwalifikacji dostępności i bezpieczeństwa, możliwości rekrutacji, kryterium przerwania, formalnych zgód ani klinicznego marginesu niepogorszenia ruchowego. T01 pozostaje PARTIAL; T02 wymaga GO. Następny krok: udokumentować realne zasoby, ograniczenia i warunki dopuszczenia projektu, bez rekrutacji lub pomiarów. Nie zmieniono IDEA_HOLD/DEFER.

**Planowanie statystyczne:** istniejąca w manuskrypcie moc 0,8258 i błąd I rodzaju 0,0451 dla N=240 po 10 000 replikacji dotyczą wstępnej symulacji pojedynczego wyniku ANCOVA, nie danych empirycznych; artefakt i proweniencja pozostają niezweryfikowane w przebiegu T01. Nie kalibrować N na podstawie GLMM MSC-STROKE-P02 ani efektu Wei i in. Docelowo oddzielna wspólna symulacja poznawczo-ruchowa po ustaleniu klinicznego marginesu i pozostałych parametrów T02.

**Zakres zapisu:** korekta metadanych Shi i in., doprecyzowanie interpretacji źródeł w manuskrypcie, niniejszy checkpoint. Bez zmian hipotezy, zamrożenia protokołu, liczebności, kodu, Pages lub publikacji. Kontrole repozytorium i kompilacja wymagają weryfikacji exact HEAD; odczyt źródeł nie zastępuje testów. Wycofanie: revert commitów PR.

## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T05; kwalifikacja narzędzia, dostępności, bezpieczeństwa; dowody zgodne z zakresem rehabilitacji, bez klinicznych twierdzeń z samego prototypu. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T05, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

# ROADMAP — MSC-AR-P13 — Generatywna sztuka interaktywna XR a zadaniowe poczucie sprawczości

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P13, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO dla opracowania T02 poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać adaptacyjne i nieadaptacyjne doświadczenie artystyczne przy równoważnych bodźcach; określić bezpieczeństwo i zadaniową ocenę sprawczości. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Przygotować równoważne bodźce artystyczne i kontrolę nieadaptacyjną. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić tolerancję, kryteria przerwania i wierność bodźców. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować wynik sprawczości, bez wnioskowania o skuteczności terapii. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: przygotować projekt T02 do zatwierdzenia przez właściciela; formalne zamrożenie protokołu pozostaje BLOCKED do autoryzacji. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## T01 — wartość naukowa i wykonalność (2026-12-10)

Ocena ukierunkowana (nie przegląd systematyczny), zgodnie z polityką wkładu przyrostowego z AGENTS.md. Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`; odczytano study.md i main.tex. Poniżej źródła pierwotne, z rozróżnieniem zakresu dostępu.

| Źródło | Pokrywający się zakres | Różnica / implikacja dla P13 |
| --- | --- | --- |
| [Cen i in. (2026), Frontiers in Psychology](https://doi.org/10.3389/fpsyg.2026.1943163) — pełny tekst | Indywidualne EEG jako materiał generatywnej sztuki VR; pilot pre–post, 30 osób, bez grupy kontrolnej | Bezpośredni precedens; kontrola kontyngencji i pomiar sprawczości odpowiadają na ograniczenie projektu jednoramiennego. |
| [Wu i in. (2026), Bio-Aesthetic Resonance](https://doi.org/10.4108/eetpht.11.11055) — abstrakt wydawcy | Zamknięta pętla HRV/GSR, adaptacyjne sceny artystyczne, pilot randomizowany z kontrolą sham | Bardzo bliski precedens; wyklucza roszczenie pierwszeństwa pętli i kontroli. P13: prosty generator, sprawczość zamiast stresu klinicznego, równoważna dynamika bodźców. |
| [Zhang i Dong (2025), Mindscapes](https://doi.org/10.1145/3779232.3779287) — abstrakt i metadane repozytorium autorów | EEG w czasie rzeczywistym, adaptacyjne środowisko VR i ekspresja emocjonalna; iteracyjne prototypowanie | P13 ocenia określony kontrast eksperymentalny i punkt końcowy, zamiast samej demonstracji projektu. |
| [Zito i in. (2023), Cerebral Cortex](https://doi.org/10.1093/cercor/bhad360) — abstrakt PubMed; istnieje [korekta](https://doi.org/10.1093/cercor/bhad419) | EEG-neurofeedback i sprawczość, kontrola sham, zadanie motoryczne | Sprawczość jest już badana w neurofeedbacku; P13 przenosi kontrast do doświadczenia generatywnej sztuki, bez twierdzenia o samoregulacji pasm EEG. |
| [The Sense of Agency Is More Sensitive to Manipulations of Outcome than Movement-Related Feedback (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4990337/) — pełny tekst | Manipulacja kontyngencją czasową w VR i atrybucją sprawstwa | Podstawa mechanizmu; P13 bada doświadczenie estetyczne zamiast dyskretnego wyniku ruchu. |
| [EEG alpha rhythm modulation using sham neurofeedback during attentional control in a virtual reality environment (2026)](https://doi.org/10.1016/j.cortex.2026.03.020) — abstrakt PubMed | Informacja niezależna od rzeczywistego EEG może oddziaływać na EEG podczas zadania uwagowego | Kontrola o porównywalnej dynamice i instrukcji jest konieczna; zmiana fizjologiczna sama w sobie nie dowodzi specyficznego działania kontyngencji. |

**Luka / wkład:** kontrolowana replikacja i rozszerzenie metodologiczne w kontekście generatywnej sztuki XR: oszacowanie efektu rzeczywistej zależności bodźców od sygnału użytkownika na subiektywne poczucie sprawczości, przy porównywalnej dynamice i estetyce obrazu. Nie przypisuje się pierwszeństwa XR, EEG, biofeedbacku ani generatywnej arteterapii. P12 bada wizualizację estymowanego afektu i późniejszą samoświadomość, P14 adaptację stylu komunikacji awatara i poprawność wskazówek; P13 bada kontyngencję sztuki i sprawczość. Nie deklaruje się skuteczności klinicznej.

**GO dla przygotowania T02:** najprostszy kandydat to dwuwarunkowy kontrast wewnątrzosobniczy z losowaną kolejnością: generator reagujący na sygnał versus dynamiczny odtwarzany przebieg niezależny od aktualnego sygnału (np. yoked replay); ten sam renderer, zakres parametrów, czas i instrukcje. Konieczna kontrola rozkładu parametrów, opóźnień i zależności wejście–wyjście, a nie deklaracja identyczności pojedynczych klatek. Jeden główny wynik sprawczości; afekt, komfort i zaangażowanie jako wyniki wtórne. To propozycja do T02, nie zamrożony protokół. Jawny sygnał ruchowy/sterowania wystarczy do testu interakcji; określenie neuroadaptacja wymaga zweryfikowanego sygnału neuronalnego, a bioadaptacja — fizjologicznego. Bez niego zawęzić terminologię po decyzji właściciela. Wykorzystać lokalny deterministyczny generator proceduralny bez płatnych API; nie wymagać DRL ani generowania dyfuzyjnego. ST-03 NOT_VERIFIED; aplikacja opcjonalna; dostęp do protokołu README: UNAVAILABLE (404). Przed pomiarami wymagane kwalifikacja stanowiska, zgody, kontrola dyskomfortu i bezpieczne przerwanie sesji. Status concept/planned i zgody bez zmian.

**Walidacja:** PASS kryterium dokumentacyjnego T01 (macierz sześciu źródeł, luka, decyzja i odrębność); ocena własna, nie niezależna recenzja. Pełne teksty pozostałych pozycji do sprawdzenia przed finalną bibliografią; brak twierdzenia o wyczerpującym przeglądzie. Pomiary, testy sprzętu i kodu NOT_RUN. Testy repozytorium i CI exact HEAD niepotwierdzone. T02 wymaga zatwierdzenia przed zamrożeniem; żadnych pomiarów, publikacji, merge ani wydatków.

## Decyzja projektowa T02 (2026-12-13)

Kontrast AB/BA: kontyngentny generator wizualny vs odtwarzanie dopasowanej wcześniej sekwencji niezależnie od uczestnika, ta sama estetyka i ekspozycja. Główny wynik: bezpośrednia zadaniowa ocena sprawczości 0–100 po bloku, nie nowa skala psychometryczna i nie ogólna cecha sprawczości (SoAS mierzy konstrukt przekrojowy: https://doi.org/10.3389/fpsyg.2017.01552). Sparowana różnica i bootstrap po osobach; pilotaż 20, SESOI 10 punktów jako założenie projektowe. Bez efektów terapeutycznych; warunkowy projekt po ocenie etycznej. Reguła liczebności i hierarchii w [planie minimalnym](../mvp_plan.md). Projekt nie zmienia statusu naukowego, uprawnień, T01 ani formalnego zamrożenia T02.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; wynik sprawczości w zadaniu, bez wnioskowania o skuteczności terapii. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

## Dopracowanie projektu T02 (2026-12-23)

Wersja 0.5.0: proponowane 12 okien działania/blok, w każdym warunku identyczny renderer i zbilansowana sekwencja znaków; niezależne odtwarzanie z innego losowania. Weryfikacja wpływu przez kontrfaktyczne próby tego samego scenariusza i odrębny wskaźnik zgodności. Modelowe wyniki w `results/contingency.json` (dokładna enumeracja, 13870 przypadków, 4 testy PASS; bez danych ludzi). David 2016, Tapal 2017, Cen 2026: pełne teksty odpowiednio Methods/Discussion, opis konstruktu i walidacji SoAS oraz Methods/Discussion z jednoramiennym pilotażem. Kontrast, SESOI, status i bramki niezmienione. Projekt analizy braków i kolejności w main.tex; przed zamrożeniem nadal potrzebne techniczne testy renderera, zgoda, założenia wariancji i pilotaż.

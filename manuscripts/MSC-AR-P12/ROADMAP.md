# ROADMAP — MSC-AR-P12 — Niepewna informacja zwrotna XR a zgodność samoopisów afektu

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P12, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja T01 poniżej (2026-12-10); ocena dokumentacyjna |
| T02 | Porównać jawnie niepewną informację zwrotną z neutralnym HUD; wynik główny: zgodność wcześniejszego i późniejszego samoopisu. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować neutralną kontrolę i wizualizację estymowanego afektu z oznaczeniem niepewności. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić scenariusze błędnych estymacji, zrozumiałość i bezpieczeństwo. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować sparowaną różnicę zgodności samoopisów; reakcje i sugestia opisowo, bez twierdzeń o trafności. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: T02, przygotować projekt estymandu i analizy; formalne zamrożenie wymaga decyzji właściciela. T02 pozostaje BLOCKED dla zamrożenia do kwalifikacji ST-03 i zatwierdzenia protokołu. Statusy dalszych zadań pozostają bez zmian. Publikacja i pomiary wymagają odrębnych zgód.


## T01: udokumentowana wartość naukowa i wykonalność (2026-12-10)

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Baza main: 0fafb5785c4743f080087efb878946dcad1b5887. Ocena ukierunkowana (nie przegląd systematyczny), na podstawie rekordów wydawców/abstraktów i repozytorium instytucjonalnego; pełny dostęp do wszystkich tekstów niepotwierdzony. Klasa R1: dokumentacja wykonalności bez zmiany protokołu. Źródła sprawdzono 2026-12-10.

| Źródło | Wspólny element | Granica proponowanego wkładu P12 |
| --- | --- | --- |
| [Mirror Face: A Large Language Model-Based Workplace System for Emotion Regulation (2026)](https://doi.org/10.1080/10447318.2026.2649396) | Lustro afektywne, rozpoznawanie emocji i generatywna informacja zwrotna | Kontrast neutralny oraz ryzyko sugestii przy niepewnej estymacji, zamiast oceny regulacji w miejscu pracy |
| [Teo i in., EmpathicMirror, ISMAR 2026](https://ksp.etri.re.kr/ksp/article/read?id=73645) | Lustro VR i wizualizacja sygnałów emocjonalnych | Własny samoopis i jego późniejsza zgodność zamiast komunikacji z partnerem |
| [Arabian i in., Feasibility study of emotion mimicry analysis in human–machine interaction (2025)](https://doi.org/10.1038/s41598-025-87688-z) | Cyfrowe lustro, sprzężenie zwrotne dotyczące ekspresji, N=8 | Ocena skutków sugestii dotyczącej własnego afektu zamiast poprawności naśladowania mimiki |
| [Feasibility of an AI-Enabled Smart Mirror Integrating MA-rPPG, Facial Affect, and Conversational Guidance in Realtime (2025)](https://doi.org/10.3390/s25185831) | Integracja estymacji afektu i informacji zwrotnej | Kontrolowany efekt samej wizualizacji, bez wymagania LLM, usług zewnętrznych ani nowych sensorów |
| [Somatosensory false feedback biases emotional ratings through interoceptive embodiment (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11968835/) | Wpływ fałszywego feedbacku na ocenę emocjonalną | Przeniesienie mechanizmu do jawnej, niepewnej wizualizacji XR własnego stanu |
| [Modulation of Emotional Appraisal by False Physiological Feedback during fMRI (2007)](https://pubmed.ncbi.nlm.nih.gov/17579718/) | Prawdziwy i fałszywy feedback tętna, ocena bodźców emocjonalnych | Wynik odnoszący się do własnych deklaracji i późniejszego przypominania reakcji zamiast oceny twarzy |
| [Barrett i in., Emotional Expressions Reconsidered (2019)](https://doi.org/10.1177/1529100619832930) | Ograniczenia wnioskowania o emocjach z mimiki; przegląd | Uzasadnienie oddzielenia estymatora, samoopisu i kryterium odniesienia; bez diagnozy |

**Decyzja GO dla przygotowania T02.** Lustro afektywne nie jest samo w sobie nowym rozwiązaniem. Wartość naukowa: kontrolowana ocena wpływu niepewnej informacji zwrotnej na późniejszą zgodność samoopisu oraz ryzyko sugestii. P02 dotyczy frustracji/dekoncentracji podczas procedur, P11 metapoznania obciążenia poznawczego; P12 dotyczy afektu i podatności na sugestię. Odrębność jest hipotezą zakresową, nie twierdzeniem o pierwszeństwie. Współdzielone dane, gdy powstaną, wymagają jawnego wskazania.

**Najmniejsza wykonalna ścieżka:** identyczne środowisko XR, czas i forma prezentacji, neutralny komunikat versus oszacowanie afektu z jawną niepewnością. Samoopis zarejestrowany przed wskazówką i ukryty przed estymatorem może stanowić referencję zgodności późniejszej deklaracji, lecz nie prawdę o emocji ani dowód wzrostu samoświadomości. T02 rozstrzygnie trafność konstruktu i alternatywę w postaci osobnego zadania transferowego; efekt sugestii analizować oddzielnie. Błędne wskazania najpierw sprawdzić offline na jawnie syntetycznych scenariuszach; scenariusze z ludźmi wyłącznie po ocenie etycznej i autoryzacji. Prosty lokalny renderer oraz odtwarzanie ustalonych wejść wystarczą do testu technicznego; nie są dowodem skuteczności estymacji w rzeczywistych sesjach.

ST-03: NOT_VERIFIED (study.md); app-xr opcjonalna i PLANNED_NOT_CREATED. Protokół README: UNAVAILABLE (404). Przed zamrożeniem T02 potwierdzić dostępność stanowiska, źródło estymacji, niezależność kryterium, miarę, jednostkę, moc/precyzję, zakres zgód i bezpieczne postępowanie z błędną wskazówką. Status IDEA/concept pozostaje bez zmian. Pomiary, wyniki, test aparatury i testy repozytorium: NOT_RUN. Walidacja T01: porównanie dokumentacji i źródeł; brak niezależnej recenzji, brak autoryzacji merge/publikacji. Wycofanie: revert wyłącznie zmiany ROADMAP.md przez uprawnionego właściciela.

## Decyzja projektowa T02 (2026-12-13)

Warunkowe GO dla nieklinicznego projektu: neutralny HUD vs jawnie niepewna informacja zwrotna, bez pozorowanej pewności i ukrytej manipulacji. Trafność operacjonalizować jako zgodność z własną niezależną oceną afektu zarejestrowaną przed feedbackiem na dopasowanych próbach, nie obiektywną prawdę emocji; bez stabilnej referencji ograniczyć do zmiany deklaracji. Wynik główny: różnica odsetka zgodnych kategorii na późniejszym zadaniu, bootstrap po osobach. Pilotaż 20 po zgodach, SESOI 5 p.p. Zgłosić sugestię i dyskomfort; bez diagnozy lub terapii. Reguła liczebności i hierarchii w [planie minimalnym](../mvp_plan.md). Projekt nie zmienia statusu naukowego, uprawnień, T01 ani formalnego zamrożenia T02.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; sparowana zgodność samoopisów, sugestia i reakcje opisowo, bez twierdzeń o trafności. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

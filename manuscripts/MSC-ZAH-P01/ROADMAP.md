# ROADMAP — MSC-ZAH-P01 — Wierne przenoszenie naturalnych zachowań społecznych z nagrań na awatary o zróżnicowanym realizmie

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Zachować IDEA_HOLD.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-ZAH-P01, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Utrzymać IDEA_HOLD; po audycie licencji porównać baseline z proponowanym retargetingiem tej samej sekwencji na skalibrowanych poziomach realizmu; wynik: wierność czasowa, kinematyczna i percepcyjna, nie skutki psychologiczne. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Po decyzji GO i potwierdzeniu praw przygotować techniczny pilotaż 3×3, parametry animacji i kontrolę synchronizacji; bez upubliczniania nagrań pochodnych. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Ocenić artefakty i zgodność czasową/kinematyczną na uprawnionych sekwencjach; oceny ludzkie wymagają odrębnej zgody. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzony benchmark techniczny na legalnie dostępnych danych; udział ludzi tylko po odrębnej decyzji i zgodach. | Manifest scen/sekwencji, wersje, logi i odchylenia | T04 GO i wymagane uprawnienia | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Raportować błędy retargetingu i granice generalizacji między poziomami realizmu; nie interpretować niesamowitości jako wyniku tej pracy. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Audyt licencji UDIVA/RECOLA i assetów 3D; ekstrakcja mimiki, głowy, dłoni, ciała, szacowanego wzroku, prozodii i opóźnień reakcji. Wierny retargeting tej samej sekwencji na skalibrowane awatary Unreal/MetaHuman i modele mechaniczne Blender. Zachować techniczną odrębność od ARC Neuro P02–P04, ARC Robo P05, ARC AI P06. Nie publikować nagrań pochodnych bez praw.

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

### Decyzja projektowa T02 (2026-12-13)

Warunkowo, bez zmiany IDEA_HOLD: techniczny kontrast avatarów na identycznych sekwencjach względem prostego wzorca, główny błąd bezwzględny synchronizacji (ms) dla zdarzeń anotowanych niezależnie; resampling po osobie źródłowej/klipie. Wygląd robota i fotorealistyczny jako warunki kwalifikacji technicznej, nie dowód równoważności psychologicznej. Weryfikacja praw do danych oraz jakości anotacji przed użyciem. Brak założenia dostępu do realnego robota; oddzielna zgoda dla późniejszego badania ludzkiego.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; błędy retargetingu i granice generalizacji między poziomami realizmu, nie interpretować niesamowitości jako wyniku. Stan DEFER pozostaje w mocy; kolejne etapy wyłącznie po dopuszczeniu zakresu.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

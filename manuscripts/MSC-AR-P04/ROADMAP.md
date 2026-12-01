# ROADMAP — MSC-AR-P04 — Grounding przestrzenny obiektów w instrukcjach AR na podstawie VLM

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.
Powiązany [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10) i [plan MVP](../mvp_plan.md); wariant rozszerzony wymaga odrębnej decyzji.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P04, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Porównać ten sam VLM 2D z VLM wzbogaconym o jawną geometrię 3D; proponowany główny wynik: odsetek poprawnie wskazanych obiektów. Kotwiczenie i abstencja pozostają rozszerzeniem. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować Python/VLM benchmark znanych pozycji i markerów; nie zakładać surowej głębi Quest 3. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Zweryfikować prawdę referencyjną, podział niewidzianych scen i identyczną pulę instrukcji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzony benchmark techniczny na legalnie dostępnych danych; udział ludzi tylko po odrębnej decyzji i zgodach. | Manifest scen/sekwencji, wersje, logi i odchylenia | T04 GO i wymagane uprawnienia | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować sparowaną różnicę trafności wskazania obiektów z niepewnością na poziomie scen. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast tego samego VLM 2D vs VLM z jawną geometrią 3D; jeden główny wynik (odsetek poprawnych referencji lub błąd pozycji, do decyzji). Niewidziane sceny, ta sama pula instrukcji; geometria znanych pozycji lub markerów, bez założenia dostępu do surowej głębi Quest 3. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Ustalenia wstępne T01 (2026-12-01)

Wstępny audyt wskazał ograniczoną nowość samego wzbogacenia VLM o geometrię. Kandydat na wkład: kontrolowany przyrost trafności identyfikacji przy tym samym VLM w funkcji błędu geometrii i okluzji. Oddzielić trafność identyfikacji od dokładności kotwiczenia AR; nie łączyć obu w jeden wynik. T01 wymaga kompletnej weryfikacji źródeł.

Rekonstrukcja z zachowanej treści odpowiedzi z 1 grudnia 2026 r. (rewizja bazowa `62f538f507417597ea8a793fdb7198091794aab6`), nie odzysk oryginalnego blobu ani pełnego przeglądu literatury. Brak potwierdzonego zapisu pierwotnego etapu. Statusy tabeli, zgody i bramki pozostają bez zmian.

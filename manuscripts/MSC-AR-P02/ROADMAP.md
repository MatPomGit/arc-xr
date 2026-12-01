# Roadmap: MSC-AR-P02 — Frustracja i dekoncentracja w procedurach manualnych AR

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-AR-P02 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Rozdzielić frustrację od dekoncentracji; ustalić niezależne etykiety i porównać modele z telemetrią zadania. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | BLOCKED |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T01 (najpierw sprawdzić istniejące dowody i aktualne Issues). Wszystkie stany początkowe są niezweryfikowane; nie oznaczają cofnięcia wcześniejszego postępu. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Uzgodnić minimalny kontrast model globalny vs indywidualnie kalibrowany na przyszłych sesjach; kandydat macro-F1 względem niezależnego samoopisu frustracji, nie diagnoza. Bez uczenia ciągłego i mikrointerwencji w pierwszym etapie. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Ustalenia wstępne T01 (2026-12-01)

Wstępny kierunek T01: ocena przyrostu predykcyjnego indywidualnej kalibracji względem modelu globalnego w przyszłych sesjach, przy równym budżecie etykiet i kontroli dodatkowej wartości telemetrii zadania. Walidacja międzysesyjna; frustracja i dekoncentracja wymagają rozdzielnych etykiet. Warunkowa zasadność metodologiczna nie jest dowodem nowości ani zaliczeniem T01.

Rekonstrukcja z zachowanej treści odpowiedzi z 1 grudnia 2026 r. (rewizja bazowa `62f538f507417597ea8a793fdb7198091794aab6`), nie odzysk oryginalnego blobu ani pełnego przeglądu literatury. Brak potwierdzonego zapisu pierwotnego etapu. Statusy tabeli, zgody i bramki pozostają bez zmian.

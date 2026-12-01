# Roadmap: MSC-AR-P01 — Multimodalne obciążenie poznawcze i adaptacja interfejsu AR

Status planu: PROPOSED; nie zmienia statusu naukowego. Źródło: [study.md](study.md). ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt nowości, wykonalności i pokrewnych prac dla MSC-AR-P01 | Macierz źródeł, luka, decyzja GO/NO-GO | brak | NOT_RUN |
| T02 | Porównać adaptację multimodalną ze statycznym interfejsem i prostą adaptacją; zdefiniować wynik wykonania i koszt poznawczy. | Zapisany estymand, komparator, jednostka analizy, miara główna i plan niepewności | T01 GO | BLOCKED |
| T03 | Zweryfikować dostępność narzędzi, danych, licencji i wymaganych zgód z protokołu; przygotować minimalny reprodukowalny pipeline | Manifest wersji, test syntetyczny lub uzasadnienie braku potrzeby | T02 | BLOCKED |
| T04 | Pilotaż lub symulacja kontrastu T02, ocena wykonalności i precyzji | Raport z kryteriami GO/NO-GO, bez traktowania symulacji jako danych empirycznych | T03 | BLOCKED |
| T05 | Wykonać zatwierdzony protokół z kontrolą jakości | Manifest danych i log wykonania albo jawna blokada | T04 GO i wymagane zgody | BLOCKED |
| T06 | Analiza główna, niepewność i wrażliwość dla kontrastu T02 | Odtwarzalny skrypt Python, wyniki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: T01 (najpierw sprawdzić istniejące dowody i aktualne Issues). Wszystkie stany początkowe są niezweryfikowane; nie oznaczają cofnięcia wcześniejszego postępu. Publikacja i pomiary wymagają odrębnych zgód.

## Kryteria zachowane w konsolidacji

Przed zamknięciem T01 przejrzeć [related_work.md](related_work.md), sześć rekordów [references.bib](references.bib), rozszerzyć kwerendę według jawnych kryteriów i zweryfikować granicę nowości. PR #9 integrował selektywny przegląd, nie cały M1. Uzgodnić sprzeczność starszego protokołu trzech warunków z aktualnym minimalnym wariantem main.tex: statyczny HUD vs jawna reguła adaptacji; kandydat na wynik główny to odsetek błędnych prób. Fuzja multimodalna to osobne rozszerzenie; LOSO, kontrola luminancji, abstencja, latencja, budżet obliczeniowy i jakość sygnałów przy rozszerzeniu. Rozdzielić predykcję i efekt przyczynowy. Zweryfikować spójność cytowań TeX/BibTeX, definicję mianownika i braków, estymand i plan mocy. Bez zamrożenia hipotez lub rekrutacji bez zgody. Wspólne wymagania i kolejność: [minimalny plan badań](../mvp_plan.md).

Stan: do weryfikacji w odpowiednich etapach; nie tworzy osobnej kolejki ani nowych zgód.

## Ustalenia wstępne T01 (2026-12-01)

Wstępne NO-GO dla nowości samej adaptacyjnej gęstości HUD; warunkowa kontynuacja prac metodologicznych po rozdzieleniu efektu redukcji ilości informacji od efektu dopasowania momentu prezentacji. Kandydat na estymand: marginalna różnica ryzyka błędnego wykonania, uczestnik jako jednostka niezależna, hierarchiczny model logistyczny, NASA-TLX jako miara dodatkowa. Nie zamrażać tego wyboru przed przeglądem źródeł i T02.

Rekonstrukcja z zachowanej treści odpowiedzi z 1 grudnia 2026 r. (rewizja bazowa `62f538f507417597ea8a793fdb7198091794aab6`), nie odzysk oryginalnego blobu ani pełnego przeglądu literatury. Brak potwierdzonego zapisu pierwotnego etapu. Statusy tabeli, zgody i bramki pozostają bez zmian.

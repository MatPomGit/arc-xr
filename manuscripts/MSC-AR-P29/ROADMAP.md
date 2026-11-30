# ROADMAP — MSC-AR-P29 — Predykcja subiektywnej niepewności decyzji z mikroruchów dłoni, spojrzenia i EEG

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. Przed realizacją odczytać istniejące Issues, protokół i dowody; nie powielać ukończonych prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P29, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Operacjonalizować subiektywną niepewność decyzji i jej moment pomiaru; ocenić przyrost wartości mikroruchów dłoni, spojrzenia i EEG nad telemetrią. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED |
| T03 | Przygotować minimalny pipeline i kontrolę jakości zgodnie z protokołem; sprawdzić dostęp do aparatury i licencje | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED |
| T04 | Pilotaż/symulacja kontrastu T02; sprawdzić precyzję, bezpieczeństwo i wykonalność | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED |
| T06 | Analiza kontrastu T02 z niepewnością i analizą wrażliwości | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

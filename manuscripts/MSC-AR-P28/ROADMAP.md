# ROADMAP — MSC-AR-P28 — Wyprzedzające wykrywanie ryzyka błędu manipulacji z kinematyki dłoni i VLM

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P28, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | NOT_VERIFIED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T02 | Opracować zdarzenia referencyjne błędów manipulacji; ocenić wyprzedzającą predykcję z kinematyki, VLM i ich fuzji bez przecieku przyszłości. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T03 | Zbudować etykietowany replay błędów, modele kinematyczne, VLM i fuzję z odcięciem czasowym. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić niezależne sceny/osoby, artefakty i przeciek przyszłych zdarzeń. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować przyrost trafności wyprzedzającej z niepewnością i kalibracją. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

### Decyzja projektowa T02 (2026-12-13)

Pasywna predykcja chwytu: kinematyka dłoni vs te same dane + VLM. Alert musi rzeczywiście dotrzeć przed kontaktem po uwzględnieniu opóźnień end-to-end. Jeden alert na chwyt, budżet fałszywych alertów/min ustalony na walidacji, podział po osobach, resampling osób/sesji; nie traktować chwytów jako niezależnych uczestników. Dane P04/P05 wyłącznie z rozłącznym testem. Brak wnioskowania o redukcji błędów przez pasywną predykcję. Pilotaż 20 po zgodach.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.

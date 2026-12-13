# P01 — plan analiz (przed zebraniem danych)

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Pytanie i efekt

Czy jawna adaptacja zagęszczania informacji według fazy zadania zmniejsza odsetek błędnych lub nieukończonych prób względem statycznego HUD?

**Główny estymand projektowy:** Średnia sparowanych różnic odsetka błędnych lub nieukończonych do limitu rozpoczętych prób (adaptacja minus statyczny HUD); SESOI 5 p.p.

## Podejście statystyczne

Obliczyć odsetki per osoba i warunek, średnią różnicę oraz 95% CI bootstrap po osobach. Awaria przed ekspozycją odrębna, braki po ekspozycji: scenariusze skrajne. Analiza kolejności pomocniczo. Fuzja multimodalna i predykcja obciążenia to rozszerzenia, nie główny kontrast.

Jeden kontrast potwierdzający, dwustronne alfa 0,05, przedział ufności 95%; pozostałe kontrasty eksploracyjne (Holm w razie formalnego testowania rodziny hipotez). Planistyczne założenia liczebności oraz osobny pilotaż zgodnie z [planem wspólnym](../../mvp_plan.md). Ostateczne kryteria jakości, braków i liczebność zamrozić przed testem końcowym. Protokół kanoniczny dla warunków: [protokół](../protocol/README.md).

## Kontrole i odporność

Oświetlenie i luminancja (pupilometria), kalibracja eye trackera, akomodacja, okulary, zmęczenie, efekt uczenia; mikroekspresje nie stanowią zweryfikowanej samodzielnej miary obciążenia.

Oddzielić tuning/trening od oceny końcowej. Raportować zarówno efekty, jak i ich przedziały ufności, jednostki pomiaru, denominatory oraz wyniki analiz wrażliwości. Wszystkie analizy dokonane po zobaczeniu wyników oznaczyć jako eksploracyjne.

## Dostarczane pliki

Skrypt lub notebook odtwarzający analizę (do dodania po implementacji), manifest wejść i wersji, tabele wyników oraz dziennik decyzji metodologicznych. Nie deklarować uzyskanych wyników bez śladu audytowego.

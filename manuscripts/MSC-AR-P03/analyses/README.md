# P03 — plan analiz (przed zebraniem danych)

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Pytanie i efekt

Czy jeden kontrolowany poziom opóźnienia względem renderowania referencyjnego zwiększa dyskomfort okulomotoryczny?

**Główny estymand projektowy:** Sparowana różnica zmian podskali okulomotorycznej SSQ (Kennedy i in., 1993) przed i po ekspozycji.

## Podejście statystyczne

Średnia różnic zmian i 95% CI bootstrap po osobach, pomiar przy przerwaniu za zgodą; osobno przerwania i brakujące wyniki, wrażliwość na braki zależne od dyskomfortu. Rejestrować rzeczywistą latencję i jitter. Okluzja stała, pełny schemat czynnikowy odłożony.

Jeden kontrast potwierdzający, dwustronne alfa 0,05, przedział ufności 95%; pozostałe kontrasty eksploracyjne (Holm w razie formalnego testowania rodziny hipotez). Planistyczne założenia liczebności oraz osobny pilotaż zgodnie z [planem wspólnym](../../mvp_plan.md). Ostateczne kryteria jakości, braków i liczebność zamrozić przed testem końcowym. Protokół kanoniczny dla warunków: [protokół](../protocol/README.md).

## Kontrole i odporność

Luminancja, kontrast, długość ekspozycji, pole widzenia, akomodacja–wergencja, różnice HMD i kolejność warunków; metryki okulometryczne są wskaźnikami nieswoistymi.

Oddzielić tuning/trening od oceny końcowej. Raportować zarówno efekty, jak i ich przedziały ufności, jednostki pomiaru, denominatory oraz wyniki analiz wrażliwości. Wszystkie analizy dokonane po zobaczeniu wyników oznaczyć jako eksploracyjne.

## Dostarczane pliki

Skrypt lub notebook odtwarzający analizę (do dodania po implementacji), manifest wejść i wersji, tabele wyników oraz dziennik decyzji metodologicznych. Nie deklarować uzyskanych wyników bez śladu audytowego.

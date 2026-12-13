# P06 — plan analiz (przed zebraniem danych)

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Pytanie i efekt

Czy awatar względem kursora, przy identycznej treści i czasie wskazówki, zmienia czas prawidłowego ustalenia referencji?

**Główny estymand projektowy:** Różnica median czasu do pierwszego poprawnego wyboru (awatar minus kursor); SESOI 10% mediany referencyjnej.

## Podejście statystyczne

Estymować mediany metodą Kaplana–Meiera przy administracyjnym cenzurowaniu prób bez sukcesu w limicie, z klastrowym bootstrapem po osobach. Jeżeli mediana nieidentyfikowalna, raportować to i ograniczony średni czas jako pomocniczy. Nie usuwać nieudanych prób. Gesty, mowa i okulometria odłożone.

Jeden kontrast potwierdzający, dwustronne alfa 0,05, przedział ufności 95%; pozostałe kontrasty eksploracyjne (Holm w razie formalnego testowania rodziny hipotez). Planistyczne założenia liczebności oraz osobny pilotaż zgodnie z [planem wspólnym](../../mvp_plan.md). Ostateczne kryteria jakości, braków i liczebność zamrozić przed testem końcowym. Protokół kanoniczny dla warunków: [protokół](../protocol/README.md).

## Kontrole i odporność

Wygląd i antropomorfizacja awatara, saliencja sygnałów, ruch oraz opóźnienie animacji, przyzwyczajenie do XR i różnice w dostępie percepcyjnym.

Oddzielić tuning/trening od oceny końcowej. Raportować zarówno efekty, jak i ich przedziały ufności, jednostki pomiaru, denominatory oraz wyniki analiz wrażliwości. Wszystkie analizy dokonane po zobaczeniu wyników oznaczyć jako eksploracyjne.

## Dostarczane pliki

Skrypt lub notebook odtwarzający analizę (do dodania po implementacji), manifest wejść i wersji, tabele wyników oraz dziennik decyzji metodologicznych. Nie deklarować uzyskanych wyników bez śladu audytowego.

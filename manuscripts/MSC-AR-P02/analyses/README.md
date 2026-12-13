# P02 — plan analiz (przed zebraniem danych)

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Pytanie i efekt

Czy kalibracja interceptu globalnego modelu na wcześniejszej sesji poprawia rozpoznawanie deklarowanej frustracji w późniejszej sesji?

**Główny estymand projektowy:** Różnica macro-F1, kalibracja minus model globalny; samoopis 0–100, kandydacki próg 60 zamrożony przed testem; SESOI 0,05.

## Podejście statystyczne

Zewnętrzny podział po osobach, dopasowanie interceptu na pierwszej sesji osoby testowej, ocena wyłącznie na drugiej; bootstrap po osobach, obie metody na tych samych etykietach. Raport częstości klas, kalibracji, braków i abstencji. Nie imputować brakującej etykiety jako klasy ujemnej.

Jeden kontrast potwierdzający, dwustronne alfa 0,05, przedział ufności 95%; pozostałe kontrasty eksploracyjne (Holm w razie formalnego testowania rodziny hipotez). Planistyczne założenia liczebności oraz osobny pilotaż zgodnie z [planem wspólnym](../../mvp_plan.md). Ostateczne kryteria jakości, braków i liczebność zamrozić przed testem końcowym. Protokół kanoniczny dla warunków: [protokół](../protocol/README.md).

## Kontrole i odporność

Frustracja nie jest tożsama z koncentracją, błędem manualnym ani rozpoznaniem klinicznym; ryzyko stronniczych etykiet, dryfu, przecieku danych czasowych i nadmiernej ingerencji w zadanie.

Oddzielić tuning/trening od oceny końcowej. Raportować zarówno efekty, jak i ich przedziały ufności, jednostki pomiaru, denominatory oraz wyniki analiz wrażliwości. Wszystkie analizy dokonane po zobaczeniu wyników oznaczyć jako eksploracyjne.

## Dostarczane pliki

Skrypt lub notebook odtwarzający analizę (do dodania po implementacji), manifest wejść i wersji, tabele wyników oraz dziennik decyzji metodologicznych. Nie deklarować uzyskanych wyników bez śladu audytowego.

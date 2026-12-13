# P04 — plan analiz (przed zebraniem danych)

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Pytanie i efekt

Czy dodanie niezależnie kalibrowanej geometrii 3D do identycznego VLM poprawia trafność referencji?

**Główny estymand projektowy:** Różnica odsetka poprawnych referencji na identycznych scenach, 3D minus obraz, SESOI 5 p.p.

## Podejście statystyczne

Średnia sparowanych różnic per scena, 95% CI bootstrap po niezależnych rodzinach scen. Odmowa i błędny format jako niepoprawne; awarie infrastruktury odrębnie. Development/test rozłączne po rodzinie/geometrii. N techniczne z precyzji, bez rekrutacji. Kotwiczenie i abstencja rozszerzenia.

Jeden kontrast potwierdzający, dwustronne alfa 0,05, przedział ufności 95%; pozostałe kontrasty eksploracyjne (Holm w razie formalnego testowania rodziny hipotez). Planistyczne założenia liczebności oraz osobny pilotaż zgodnie z [planem wspólnym](../../mvp_plan.md). Ostateczne kryteria jakości, braków i liczebność zamrozić przed testem końcowym. Protokół kanoniczny dla warunków: [protokół](../protocol/README.md).

## Kontrole i odporność

Niedokładna kalibracja kamera–głębia–świat, dryf kotwic AR, zasłanianie obiektów, niejednoznaczność języka i błąd niezależnej referencji.

Oddzielić tuning/trening od oceny końcowej. Raportować zarówno efekty, jak i ich przedziały ufności, jednostki pomiaru, denominatory oraz wyniki analiz wrażliwości. Wszystkie analizy dokonane po zobaczeniu wyników oznaczyć jako eksploracyjne.

## Dostarczane pliki

Skrypt lub notebook odtwarzający analizę (do dodania po implementacji), manifest wejść i wersji, tabele wyników oraz dziennik decyzji metodologicznych. Nie deklarować uzyskanych wyników bez śladu audytowego.

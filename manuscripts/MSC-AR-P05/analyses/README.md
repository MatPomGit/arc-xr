# P05 — plan analiz (przed zebraniem danych)

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Pytanie i efekt

Czy automat skończony kroków względem detektora bez pamięci poprawia czułość wykrywania pominięć przy porównywalnym budżecie fałszywych alarmów?

**Główny estymand projektowy:** Różnica czułości wykrycia pominięć przy projektowym budżecie 0,1 fałszywego alarmu/procedurę; SESOI 5 p.p.

## Podejście statystyczne

Próg tylko na walidacji; dopasowanie zdarzeń jeden do jednego; bootstrap po niezależnych procedurach/źródłowych osobach. Raport przekroczeń budżetu na teście, nie dostrajać progu. Brak obserwacji nie oznacza poprawności.

Jeden kontrast potwierdzający, dwustronne alfa 0,05, przedział ufności 95%; pozostałe kontrasty eksploracyjne (Holm w razie formalnego testowania rodziny hipotez). Planistyczne założenia liczebności oraz osobny pilotaż zgodnie z [planem wspólnym](../../mvp_plan.md). Ostateczne kryteria jakości, braków i liczebność zamrozić przed testem końcowym. Protokół kanoniczny dla warunków: [protokół](../protocol/README.md).

## Kontrole i odporność

Niejednoznaczne granice kroków, brak widoczności dłoni, częściowa obserwowalność stanu, opóźnienia inferencji i błędne ostrzeżenia generowane przez VLM.

Oddzielić tuning/trening od oceny końcowej. Raportować zarówno efekty, jak i ich przedziały ufności, jednostki pomiaru, denominatory oraz wyniki analiz wrażliwości. Wszystkie analizy dokonane po zobaczeniu wyników oznaczyć jako eksploracyjne.

## Dostarczane pliki

Skrypt lub notebook odtwarzający analizę (do dodania po implementacji), manifest wejść i wersji, tabele wyników oraz dziennik decyzji metodologicznych. Nie deklarować uzyskanych wyników bez śladu audytowego.

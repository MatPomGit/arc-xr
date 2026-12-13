# P05 — protokół badania (wersja robocza)

**Stan:** NIEZATWIERDZONY. Nie jest to prerejestracja ani zgoda etyczna.

## Cel

Czy automat skończony kroków względem detektora bez pamięci poprawia czułość wykrywania pominięć przy porównywalnym budżecie fałszywych alarmów?

## Uczestnicy / jednostki obserwacji

Standaryzowane zadania montażowe o odwracalnych błędach; uczestnicy o zarejestrowanym doświadczeniu.

Kryteria kwalifikacji scen/procedur, liczebność techniczną i analizę precyzji określić przed odblokowaniem zbioru testowego.

## Schemat i warunki

Offline: detektor bez pamięci vs automat skończony kroków korzystający z tego samego strumienia dowodów. Podział całych procedur i źródłowych osób; interwencja odłożona.

## Pomiar

Różnica czułości wykrycia pominięć przy budżecie projektowym 0,1 fałszywego alarmu/procedurę; próg wyznaczony tylko na walidacji. Alarmy i pominięcia dopasowane jeden do jednego; raportować rzeczywiste przekroczenia budżetu. Bootstrap po procedurach/źródłowych osobach, SESOI 5 p.p., precyzja z danych rozwojowych.

Bezpieczne, odwracalne czynności; brak obserwacji nie oznacza poprawnego wykonania kroku.

## Przebieg i jakość danych

Zarejestrować czas próby, identyfikator sesji, parametry urządzenia, synchronizację sygnałów, jakość kalibracji i reguły odrzuceń. Zaplanować pilotaż oraz losowanie/zrównoważenie kolejności. Zabezpieczyć niezależny test końcowy i unikać strojenia analizy na jego podstawie.

## Etyka i bezpieczeństwo

Ocena etyczna i świadoma zgoda wymagają rozstrzygnięcia przed badaniem z ludźmi. Minimalizować zbieranie danych biometrycznych; rozdzielić identyfikatory od zapisów pomiarowych. Zapewnić możliwość przerwania sesji AR w razie dyskomfortu i kontrolę nad działaniami asystenta.

## Rejestr decyzji (do wypełnienia)

| Decyzja | Stan |
| --- | --- |
| Ostateczny punkt końcowy | Projekt wybrany powyżej; zamrożenie i zatwierdzenie oczekujące |
| Liczebność i analiza mocy | Planistyczna reguła w [mvp_plan.md](../../mvp_plan.md); finalna kwalifikacja przed testem |
| Kryteria wykluczeń i braków danych | DO USTALENIA |
| Etyka, zgoda i retencja | DO USTALENIA |
| Zamrożony plan analiz | [Projekt analizy](../analyses/README.md); zamrożenie oczekujące |
| Ewentualny identyfikator prerejestracji | BRAK |

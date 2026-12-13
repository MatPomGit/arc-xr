# P04 — protokół badania (wersja robocza)

**Stan:** NIEZATWIERDZONY. Nie jest to prerejestracja ani zgoda etyczna.

## Cel

Czy dodanie niezależnie kalibrowanej geometrii 3D do identycznego VLM poprawia trafność referencji?

## Uczestnicy / jednostki obserwacji

Zestaw obiektów i scen montażowych z niezależną referencją geometryczną; ocena użytkowników możliwa jako odrębny etap.

Kryteria kwalifikacji scen/procedur, liczebność techniczną i analizę precyzji określić przed odblokowaniem zbioru testowego.

## Schemat i warunki

Offline: identyczny VLM, obraz, lista obiektów i prompt; zmienia się wyłącznie obecność niezależnie kalibrowanej geometrii 3D. Sceny development i test rozłączne po rodzinie/geometrii. Kotwiczenie i abstencja odłożone jako osobne rozszerzenia.

## Pomiar

Sparowana różnica odsetka poprawnych referencji; odmowa i błędny format jako niepoprawne, awarie infrastruktury raportowane osobno. Średnia różnic per scena, bootstrap po niezależnych rodzinach scen. Planistyczny SESOI 5 p.p., precyzja na podstawie development. Brak rekrutacji w benchmarku.

Użyć istniejącego experiments/benchmark. Nie zakładać surowej głębi HMD ani traktować syntetycznej prawdy jako empirycznej walidacji VLM.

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

# P01 — protokół badania (wersja robocza)

**Stan:** NIEZATWIERDZONY. Nie jest to prerejestracja ani zgoda etyczna.

## Cel

Czy jawna adaptacja zagęszczania informacji według fazy zadania zmniejsza odsetek błędnych lub nieukończonych prób względem statycznego HUD?

## Uczestnicy / jednostki obserwacji

Dorośli użytkownicy wykonywający standaryzowane zadania wymagające selekcji informacji w AR; kryteria i liczebność do uzasadnienia analizą mocy.

Dorośli uczestnicy zdolni do świadomej zgody i realizacji zadania; dodatkowe kryteria bezpieczeństwa i kwalifikacja aparatury przed rekrutacją. Wszyscy mogą przerwać udział bez konsekwencji.

## Schemat i warunki

Statyczny HUD vs jawna adaptacja zagęszczania informacji według bieżącej fazy zadania; AB/BA w obrębie uczestnika, losowanie zrównoważone, identyczne wymagane wskazówki i czas. Fuzja multimodalna i izolacja mechanizmu timing vs gęstość pozostają rozszerzeniem.

## Pomiar

Odsetek rozpoczętych prób zakończonych błędem lub nieukończonych do ustalonego limitu; awaria przed ekspozycją odrębna. Estymand: adaptacja minus statyczny HUD, średnia sparowanych różnic per uczestnik, 95% CI bootstrap po osobach. Planistyczny SESOI 5 p.p., oddzielny pilotaż 20 osób po zgodach. W razie braków po ekspozycji analiza skrajnych scenariuszy.

Nie wymaga okulometrii HMD; NASA-TLX dodatkowo po sprawdzeniu wersji i warunków użycia.

## Przebieg i jakość danych

Zarejestrować czas próby, identyfikator sesji, parametry urządzenia, synchronizację sygnałów, jakość kalibracji i reguły odrzuceń. Zaplanować pilotaż oraz losowanie/zrównoważenie kolejności. Zabezpieczyć niezależny test końcowy i unikać strojenia analizy na jego podstawie.

## Etyka i bezpieczeństwo

Ocena etyczna i świadoma zgoda wymagają rozstrzygnięcia przed badaniem z ludźmi. Minimalizować zbieranie danych biometrycznych; rozdzielić identyfikatory od zapisów pomiarowych. Zapewnić możliwość przerwania sesji AR w razie dyskomfortu i kontrolę nad działaniami asystenta.

## Historyczne propozycje M2 (wariant rozszerzony, nie dotyczy minimalnego kontrastu powyżej)

Na podstawie przeglądu M1 proponuje się poniższe definicje. Nie stanowią zamrożonego protokołu, prerejestracji ani uprawnienia do rozpoczęcia pomiarów.

- **Kandydat na pojedynczy wynik główny:** odsetek błędnych prób zadaniowych w każdym warunku. Kryterium błędu, mianownik i los prób nieukończonych wymagają wcześniejszego ustalenia. Czas poprawnego wykonania pozostaje wynikiem dodatkowym.
- **Kandydat na estymand:** średnia różnica prawdopodobieństwa błędu między adaptacją multimodalną a statycznym HUD w docelowej populacji dorosłych osób. Definicja rozkładu trudności i sposobu standaryzacji wymaga decyzji.
- **Jednostka niezależna:** uczestnik. Próby i sesje są pomiarami zagnieżdżonymi. Drugorzędne porównania obejmują adaptację jedno- i multimodalną oraz jednomodalną i statyczną; wymagają uprzedniej kontroli wielokrotnych testów.
- **Walidacja predykcji:** podział po tożsamości osoby (np. LOSO), bez przecieku klatek i sesji. Dobór hiperparametrów i kalibrację prowadzić w obrębie danych treningowych.
- **Kontrola pomiarowa:** rejestrować luminancję sceny i HUD, jakość kalibracji eye trackera, brakujące próbki, okulary, zmęczenie i kolejność warunków. Średnica źrenicy nie stanowi swoistej etykiety obciążenia.
- **Regulator i bezpieczeństwo:** z góry określić maksymalną liczbę przełączeń HUD, opóźnienie adaptacji i reguły abstencji; oddzielnie oszacować koszt obliczeniowy modeli.
- **Otwarte bramki:** analiza mocy, liczebność, decyzja etyczna lub udokumentowane zwolnienie, świadoma zgoda oraz retencja danych.

## Rejestr decyzji (do wypełnienia)

| Decyzja | Stan |
| --- | --- |
| Ostateczny punkt końcowy | Projekt wybrany powyżej; zamrożenie i zatwierdzenie oczekujące |
| Liczebność i analiza mocy | Planistyczna reguła w [mvp_plan.md](../../mvp_plan.md); finalna kwalifikacja przed testem |
| Kryteria wykluczeń i braków danych | DO USTALENIA |
| Etyka, zgoda i retencja | DO USTALENIA |
| Zamrożony plan analiz | [Projekt analizy](../analyses/README.md); zamrożenie oczekujące |
| Ewentualny identyfikator prerejestracji | BRAK |

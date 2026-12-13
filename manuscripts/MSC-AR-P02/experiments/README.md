# P02 — eksperymenty i pomiary

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Projekt wykonywalnych etapów

1. Zdefiniować samoopis frustracji i niezależnie dekoncentracji.
2. Przygotować dwie sesje ekranowe i globalny model regresji logistycznej.
3. Kalibrować tylko intercept na wcześniejszej sesji; późniejsza sesja pozostaje testowa.
4. Po zgodach przeprowadzić pilotaż 20 osób; sprawdzić etykiety, braki i częstości klas.

## Proponowana konfiguracja

Porównanie pasywnej predykcji, nie interwencja; podział zewnętrzny po osobach. Uczenie ciągłe odłożone.

Jednostki rejestrowane: uczestnik/scena, sesja, warunek, próba, znacznik czasu, wersja konfiguracji, status jakości pomiaru. Nazwy narzędzi, wersje urządzeń i konkretne parametry nie zostały jeszcze ustalone.

## Wymagane artefakty każdego uruchomienia

Dokument konfiguracji (w tym seed, jeśli dotyczy), identyfikatory wersji danych/modelu/kodu, manifest podziału na grupy, raport kompletności i synchronizacji, log wykluczeń, skrypt odtworzeniowy oraz rezultaty zagregowane bez danych osobowych.

Nie umieszczać w repozytorium surowych nagrań uczestników. Etapy z ludźmi realizować wyłącznie po zamknięciu wymagań z [protokołu](../protocol/README.md).

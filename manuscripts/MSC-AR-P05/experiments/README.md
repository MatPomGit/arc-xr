# P05 — eksperymenty i pomiary

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Projekt wykonywalnych etapów

1. Zdefiniować prosty automat skończony kroków i detektor bez pamięci z identycznym wejściem.
2. Przygotować legalne dane referencyjne z niezależnymi etykietami pominięć.
3. Ustalić próg na walidacji przy budżecie 0,1 fałszywego alarmu/procedurę.
4. Dopasować alarmy jeden do jednego; ocenić na rozłącznych procedurach/osobach.

## Proponowana konfiguracja

Wyłącznie benchmark offline; interwencje i złożony graf odłożone.

Jednostki rejestrowane: uczestnik/scena, sesja, warunek, próba, znacznik czasu, wersja konfiguracji, status jakości pomiaru. Nazwy narzędzi, wersje urządzeń i konkretne parametry nie zostały jeszcze ustalone.

## Wymagane artefakty każdego uruchomienia

Dokument konfiguracji (w tym seed, jeśli dotyczy), identyfikatory wersji danych/modelu/kodu, manifest podziału na grupy, raport kompletności i synchronizacji, log wykluczeń, skrypt odtworzeniowy oraz rezultaty zagregowane bez danych osobowych.

Nie umieszczać w repozytorium surowych nagrań uczestników. Etapy z ludźmi realizować wyłącznie po zamknięciu wymagań z [protokołu](../protocol/README.md).

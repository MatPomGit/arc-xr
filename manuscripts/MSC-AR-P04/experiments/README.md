# P04 — eksperymenty i pomiary

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Projekt wykonywalnych etapów

1. Zdefiniować ramy współrzędnych i niezależną referencję geometrii.
2. Przygotować identyczne instrukcje i obrazy dla obu wariantów.
3. Zapisać rodziny scen i rozłączność development/test.
4. Uruchomić istniejący benchmark po kwalifikacji zasobów; awarie wykonania nie mogą być po cichu pomijane.

## Proponowana konfiguracja

Offline, identyczny VLM RGB vs RGB+geometria; odmowa i błędny format jako niepoprawne; bootstrap rodzin. Bez rekrutacji. Kotwiczenie i polityka abstencji jako rozszerzenia.

Jednostki rejestrowane: uczestnik/scena, sesja, warunek, próba, znacznik czasu, wersja konfiguracji, status jakości pomiaru. Nazwy narzędzi, wersje urządzeń i konkretne parametry nie zostały jeszcze ustalone.

## Wymagane artefakty każdego uruchomienia

Dokument konfiguracji (w tym seed, jeśli dotyczy), identyfikatory wersji danych/modelu/kodu, manifest podziału na grupy, raport kompletności i synchronizacji, log wykluczeń, skrypt odtworzeniowy oraz rezultaty zagregowane bez danych osobowych.

Nie umieszczać w repozytorium surowych nagrań uczestników. Etapy z ludźmi realizować wyłącznie po zamknięciu wymagań z [protokołu](../protocol/README.md).

## Implementacja techniczna v0.2.0

[Benchmark Python i instrukcja odtworzenia](benchmark/README.md) zawierają generator scen, adapter Ollama i ewaluator parowany. Wariant techniczny realizuje minimalne porównanie RGB vs RGB+geometria; wariant trójwarunkowy pozostaje odłożonym rozszerzeniem. Prototyp nie zamraża protokołu badania. Scientific owner: Mateusz Pomianek (MatPomGit).

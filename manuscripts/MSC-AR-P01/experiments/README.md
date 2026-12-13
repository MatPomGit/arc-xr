# P01 — eksperymenty i pomiary

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Projekt wykonywalnych etapów

1. Zaimplementować statyczny HUD oraz jawną regułę zagęszczania informacji według fazy zadania.
2. Sprawdzić równoważność wymaganej treści i rzeczywiste czasy prezentacji.
3. Przetestować przypisanie AB/BA oraz rejestrację prób, błędów, przerwań i awarii.
4. Po zgodach przeprowadzić odrębny pilotaż 20 osób.

## Proponowana konfiguracja

Dwa warunki AB/BA, nie trzy; fuzja i walidacja predyktora obciążenia pozostają rozszerzeniem.

Jednostki rejestrowane: uczestnik/scena, sesja, warunek, próba, znacznik czasu, wersja konfiguracji, status jakości pomiaru. Nazwy narzędzi, wersje urządzeń i konkretne parametry nie zostały jeszcze ustalone.

## Wymagane artefakty każdego uruchomienia

Dokument konfiguracji (w tym seed, jeśli dotyczy), identyfikatory wersji danych/modelu/kodu, manifest podziału na grupy, raport kompletności i synchronizacji, log wykluczeń, skrypt odtworzeniowy oraz rezultaty zagregowane bez danych osobowych.

Nie umieszczać w repozytorium surowych nagrań uczestników. Etapy z ludźmi realizować wyłącznie po zamknięciu wymagań z [protokołu](../protocol/README.md).

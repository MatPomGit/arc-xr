# P03 — eksperymenty i pomiary

**Status:** planowana publikacja; hipotezy i procedury nie są jeszcze prerejestrowane. Nie przeprowadzono tutaj eksperymentów, nie ma wyników empirycznych ani zatwierdzenia komisji etycznej.

## Projekt wykonywalnych etapów

1. Przygotować referencyjny tor renderowania i jeden kontrolowany profil opóźnienia.
2. Zmierzyć rzeczywistą latencję i jitter; utrzymać okluzję i treść stałe.
3. Ustalić kryteria bezpieczeństwa, przerwania i sposób punktowania SSQ przed ekspozycją.
4. Po kwalifikacji technicznej i zgodach przeprowadzić pilotaż 20 osób.

## Proponowana konfiguracja

AB/BA, pomiar podskali okulomotorycznej SSQ przed i po ekspozycji; pełny układ czynnikowy odłożony.

Jednostki rejestrowane: uczestnik/scena, sesja, warunek, próba, znacznik czasu, wersja konfiguracji, status jakości pomiaru. Nazwy narzędzi, wersje urządzeń i konkretne parametry nie zostały jeszcze ustalone.

## Wymagane artefakty każdego uruchomienia

Dokument konfiguracji (w tym seed, jeśli dotyczy), identyfikatory wersji danych/modelu/kodu, manifest podziału na grupy, raport kompletności i synchronizacji, log wykluczeń, skrypt odtworzeniowy oraz rezultaty zagregowane bez danych osobowych.

Nie umieszczać w repozytorium surowych nagrań uczestników. Etapy z ludźmi realizować wyłącznie po zamknięciu wymagań z [protokołu](../protocol/README.md).

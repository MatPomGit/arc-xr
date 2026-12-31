# ARC XR: inteligentna rzeczywistość rozszerzona

ARC XR jest programem badawczym poświęconym adaptacyjnym interfejsom rzeczywistości rozszerzonej, multimodalnej analizie stanu użytkownika i współpracy człowieka z systemami sztucznej inteligencji. Aktualne materiały obejmują przede wszystkim koncepcje naukowe, protokoły i plany eksperymentów.

## Główne kierunki badawcze

| Kierunek | Problematyka |
| --- | --- |
| Adaptacja interfejsu | Prezentacja wskazówek i informacji zależnie od obciążenia użytkownika |
| Afekt i poznanie | Multimodalne pomiary koncentracji, frustracji i zmęczenia |
| Percepcja 3D | Rozumienie sceny przestrzennej i wskazywanie obiektów przez modele VLM |
| Procedury manualne | Weryfikacja kolejności czynności i wykrywanie błędów |
| Współpraca człowiek–agent | Komunikacja, współdzielenie uwagi i koordynacja działań |
| Komfort XR | Znaczenie okluzji, opóźnień i spójności obrazu dla doświadczenia użytkownika |

## Portfolio naukowe

[Katalog tematów badawczych](site/articles.md) zawiera krótkie omówienia proponowanych manuskryptów. Rejestr wszystkich 30 pozycji (`29` lokalnych i `1` zewnętrzna) znajduje się w [manuscripts/INDEX.md](manuscripts/INDEX.md) oraz w opisie [kanonicznych rejestrów](docs/registry.md); szczegółowe metadane są w `manuscripts/MSC-*/article.yaml`. Pierwsze sześć prac (`MSC-AR-P01`–`P06`) ma rozbudowane plany badawcze. Wpis w katalogu nie oznacza uzyskania wyników ani potwierdzenia hipotez.

[Historyczny rejestr v2](migration/provenance/papers-v2.json) dokumentuje pochodzenie migrowanych prac. Źródłowe manuskrypty, plany analiz i dokumentacja eksperymentów są powiązane z odpowiednimi pozycjami portfolio.

## Lokalne pliki PDF

Na Windows uruchom `build-pdfs.bat`. Na innych systemach: `python scripts/compile_manuscripts.py --export`. Po pomyślnej kompilacji każdego lokalnego źródła w `build/` skrypt atomowo aktualizuje `manuscripts/<MSC-ID>/<MSC-ID>.pdf` dla lokalnego manuskryptu. Błąd zachowuje jego poprzedni PDF i nie zatrzymuje pozostałych prac. Nie publikuje plików. [Wymagania i diagnostyka](docs/runbook.md#lokalna-kompilacja-pdf).

## Publiczna witryna

[Witryna programu](site/index.md) przedstawia zakres badań, metody i katalog tematów. Jej pliki źródłowe znajdują się w odrębnym katalogu `site/`. W nagłówku może być wykorzystywane logo ARC XR, gdy zatwierdzona grafika istnieje. Odrębne projekty naukowe mogą mieć własną identyfikację wizualną na swoich stronach.

## Podejście metodologiczne

Badania obejmują kontrolowane zadania w AR, analizy modeli, eksperymenty ekranowe i pilotaże. Oceniane są jakość adaptacji, bezpieczeństwo procedur, skuteczność interakcji, opóźnienia, błędy oraz niepewność predykcji. Zasady odtwarzalności opisano w [REPRODUCIBILITY.md](REPRODUCIBILITY.md), a zakres odpowiedzialności w [ARCHITECTURE.md](ARCHITECTURE.md). Kwestie bezpieczeństwa i udostępniania zasobów przedstawia [SECURITY.md](SECURITY.md).

Warunki rozpowszechniania kodu i dokumentacji określa [licencja](LICENSE); zasoby zewnętrzne podlegają odrębnym prawom.

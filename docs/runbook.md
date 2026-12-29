# Runbook ARC-XR

**Stan:** program przed eksperymentami, bez aktywnego pipeline publikacyjnego i bez konfiguracji aparatury zweryfikowanej w tym repo.

## Przygotowanie zmiany

Sprawdź `main` i exact SHA, Issues/PR/draft, `PROJECT_STATE.yaml`, potrzebny protokół oraz klasę ryzyka. Dla dokumentów uruchom:

```bash
python scripts/validate_repository.py
python scripts/validate_documentation.py
python scripts/validate_pages.py
python -m unittest discover -s tests -v
```

Ten zestaw kontroluje strukturę i dokumentację, **nie** jakość pomiaru, poprawność etyczną, urządzenia ani kompilację manuskryptów. Dla nowych implementacji odrębnie uruchom testy platformy Unity/Python i rzeczywistej aparatury po uzyskaniu uprawnienia.

## Lokalna kompilacja PDF

Wymagania: Python 3.10+ z PyYAML (wersja określona w `requirements-research.txt`), kompletna dystrybucja TeX Live lub MiKTeX, `latexmk`, `pdflatex`, BibTeX, Biber i Poppler (`pdfinfo`) dostępne w PATH. Dla MiKTeX może być potrzebny Perl i wcześniej zainstalowane pakiety LaTeX. Na Windows:

```powershell
py -3 -m pip install PyYAML==6.0.4
latexmk -v
pdflatex --version
biber --version
pdfinfo -v
.\build-pdfs.bat
```

Jeżeli nie ma launchera `py`, użyj `python -m pip` tego samego interpretera, który uruchomi skrypt. Kompilator buduje źródła w odizolowanym katalogu tymczasowym; dopiero po poprawnym sprawdzeniu wszystkich źródeł zapisuje PDF lokalnych manuskryptów do nowego `build/pdf-<czas>-<identyfikator>`. Zwraca kod 1 przy błędzie; poprzednie eksporty pozostają bez zmian. Katalog `build/` jest ignorowany przez Git. To kandydaci do przeglądu, nie publikacja, nie akceptacja autora i nie zgoda na udostępnienie.

Na Linux/macOS równoważne polecenie to `python3 scripts/compile_manuscripts.py --export`. Bez `--export` lub `--pdf-dir` kompilator wyłącznie waliduje, bez zachowania plików.

## Badania i reprodukcja

Przed każdym eksperymentem odczytaj właściwy protokół, status zgód, wersję kodu, konfigurację, kalibrację i warunki przerwania. Używaj pustych/syntetycznych danych do testów inżynierskich. Dane uczestników i poufne ścieżki przechowuj poza repo publicznym. Raportuj rzeczywiste liczby prób, brakujące pomiary, niepewność i wykluczenia wraz z wersją analizy.

## Publikacje i witryna

Publikacja manuskryptu wymaga decyzji autora. Strona GitHub Pages korzysta wyłącznie z `site/`, jawnej allowlisty i osobnej recenzji. Nie ustawiaj publikacji `docs/` z gałęzi głównej ani automatycznego deploymentu po merge. Weryfikacja źródeł i linków nie jest dowodem poprawnego renderu lub poufności.

## Obowiązkowy CI

Każdy PR do main wymaga sukcesu `python-contract`, `latex-plans` i `Validate policy, Pages and planned research structure` na aktualnym HEAD. Brak wyniku, SKIPPED lub FAIL blokuje merge. Ruleset 27790410 nadal CI_NOT_ENFORCED (pusta lista statusów i bypass always, odczyt 2026-12-01); [#21](https://github.com/MatPomGit/arc-xr/issues/21) śledzi konfigurację administracyjną. Niezależne review opcjonalne.

## Powrót po przerwaniu

W istniejącym Issue/PR zapisz finalny SHA, wykonane testy i ich status, aktualne blokady i minimalną kolejną czynność. Nie twórz niezależnego schedulera ani nie zatrzymuj cudzych obliczeń.

Zasady: [AGENTS.md](../AGENTS.md), [REPRODUCIBILITY.md](../REPRODUCIBILITY.md), [Pages](pages.md).

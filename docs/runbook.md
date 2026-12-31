# Runbook ARC-XR

**Stan:** program przed eksperymentami, bez aktywnego pipeline publikacyjnego i bez konfiguracji aparatury zweryfikowanej w tym repo.

## Przygotowanie zmiany

Sprawdź `main` i exact SHA, Issues/PR/draft, `PROJECT_STATE.yaml`, potrzebny protokół oraz klasę ryzyka. Dla dokumentów uruchom:

```bash
python scripts/validate_repository.py
python scripts/validate_documentation.py
python scripts/validate_arc_standard.py --report
python scripts/validate_pages.py
python -m unittest discover -s tests -v
```

Ten zestaw kontroluje strukturę i dokumentację, **nie** jakość pomiaru, poprawność etyczną, urządzenia ani kompilację manuskryptów. Dla nowych implementacji odrębnie uruchom testy platformy Unity/Python i rzeczywistej aparatury po uzyskaniu uprawnienia.

## Lokalna kompilacja PDF

Wymagania: Python 3.11+ z PyYAML (wersja określona w `requirements-research.txt`), kompletna dystrybucja TeX Live lub MiKTeX, `latexmk`, `pdflatex`, BibTeX i Poppler (`pdfinfo`) dostępne w PATH. Lokalne MSC-AGN-P01 i MSC-STROKE-P01 używają BibTeX. Biber jest potrzebny do kompilacji lokalnego MSC-ADHD-P04 (APA 7 i biblatex). Jego brak powoduje błąd tego manuskryptu, ale nie zatrzymuje lokalnego eksportu pozostałych prac. Dla MiKTeX może być potrzebny Perl i wcześniej zainstalowane pakiety LaTeX. Na Windows:

```powershell
py -3 -m pip install PyYAML==6.0.4
latexmk -v
pdflatex --version
bibtex --version
biber --version
pdfinfo -v
.\build-pdfs.bat
```

Jeżeli nie ma launchera `py`, użyj `python -m pip` tego samego interpretera, który uruchomi skrypt. Kompilator najpierw sprawdza wymagane programy w PATH i wskazuje brakujące narzędzia. W trybie `--export` kompiluje wyłącznie lokalne źródła w osobnym katalogu tymczasowym w `build/`; pomija prace o własności zewnętrznej przed uruchomieniem LaTeX. Po poprawnej kompilacji i kontroli `pdfinfo` przenosi PDF danego lokalnego manuskryptu atomowo do `manuscripts/<MSC-ID>/<MSC-ID>.pdf`, zastępując poprzedni plik. Błąd zachowuje jego dotychczasowy PDF i nie zatrzymuje pozostałych kompilacji. Przy błędzie przenoszenia (np. PDF otwarty w programie) zamknij plik i powtórz. Pozostałe źródła, pliki wersjonowanych wydań, PDF własności zewnętrznej i Pages pozostają bez zmian. Katalog `build/` jest ignorowany przez Git; pliki PDF w katalogach manuskryptów pozostają normalnymi plikami, które można dodać do repozytorium po przeglądzie. Skrypt nie tworzy commitów ani nie wysyła ich do GitHub. Zwrócony kod 1 oznacza błąd. To lokalne kandydaty do przeglądu, nie publikacja ani akceptacja autora.

Na Linux/macOS równoważne polecenie to `python3 scripts/compile_manuscripts.py --export`. Bez `--export` lub `--pdf-dir` kompilator waliduje wszystkie zarejestrowane źródła; samo `--pdf-dir build/pdf-<nazwa>` wykonuje tę samą walidację i zachowuje kandydatów lokalnych w nowym katalogu, bez aktualizacji manuskryptów.

## Badania i reprodukcja

Przed każdym eksperymentem odczytaj właściwy protokół, status zgód, wersję kodu, konfigurację, kalibrację i warunki przerwania. Używaj pustych/syntetycznych danych do testów inżynierskich. Dane uczestników i poufne ścieżki przechowuj poza repo publicznym. Raportuj rzeczywiste liczby prób, brakujące pomiary, niepewność i wykluczenia wraz z wersją analizy.

## Publikacje i witryna

Publikacja manuskryptu wymaga decyzji autora. Strona GitHub Pages korzysta wyłącznie z `site/`, jawnej allowlisty i osobnej recenzji. Nie ustawiaj publikacji `docs/` z gałęzi głównej ani automatycznego deploymentu po merge. Weryfikacja źródeł i linków nie jest dowodem poprawnego renderu lub poufności.

## Obowiązkowy CI

Każdy PR do main wymaga sukcesu `python-contract`, `latex-plans` i `Validate policy, Pages and planned research structure` na aktualnym HEAD. Brak wyniku, SKIPPED lub FAIL blokuje merge. Ruleset 27790410 nadal CI_NOT_ENFORCED (pusta lista statusów i bypass always, odczyt 2026-12-01); [#21](https://github.com/MatPomGit/arc-xr/issues/21) śledzi konfigurację administracyjną. Niezależne review opcjonalne.

## Powrót po przerwaniu

W istniejącym Issue/PR zapisz finalny SHA, wykonane testy i ich status, aktualne blokady i minimalną kolejną czynność. Nie twórz niezależnego schedulera ani nie zatrzymuj cudzych obliczeń.

Zasady: [AGENTS.md](../AGENTS.md), [REPRODUCIBILITY.md](../REPRODUCIBILITY.md), [Pages](pages.md).

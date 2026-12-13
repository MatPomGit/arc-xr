# MSC-AR-P04 — benchmark techniczny v0.5.1

Scientific owner: Mateusz Pomianek (MatPomGit).
Powiązane zadanie: [Issue #10](https://github.com/MatPomGit/arc-xr/issues/10).
Status: prototyp techniczny, inferencja rzeczywista NOT_RUN.

## Demo techniczne bez modelu

Z katalogu benchmarku, po zainstalowaniu zależności:

    python demo.py /tmp/arc-xr-p04-demo

Wskaż nowy katalog. Polecenie generuje sześć scen z manifestem, ocenia regułę
geometryczną na dwóch scenach development i zapisuje obrazy, szczegóły prób
oraz `summary.json`. Podsumowanie nie zawiera czasów wykonania; można je porównać
dla tego samego ziarna i środowiska. Szczegóły prób zachowują czasy diagnostyczne.
Reguła korzysta z dokładnej geometrii syntetycznej. Demonstracja sprawdza tor
obliczeniowy, nie porównuje VLM i nie stanowi walidacji AR ani wyniku badania.

## Odtworzenie

Python 3.13, Pillow 12.3.0. Z katalogu benchmark:

    python -m pip install -r requirements.txt
    python -m unittest discover -v
    python scenes.py generated --seed 42 --n 30
    ollama list
    python run_vlm.py run generated pilot.jsonl --model qwen3-vl:8b --split development --limit 2
    python run_vlm.py score generated pilot.jsonl

Wybierz dokładną nazwę już zainstalowanego modelu multimodalnego. Adapter nie pobiera modeli. Wymaga działającego lokalnego Ollama. Katalog generated oraz plik logu muszą nie istnieć przed odpowiednimi operacjami. Generator odtwarza 30 scen, 60 instrukcji, PNG RGB, geometrię JSON, manifest SHA-256 i oddzielny ground_truth.json; 10 scen development i 20 test. Artefakty generowane i logi są lokalne, nie są śledzone w Git.

## Projekt i ograniczenia

Ten sam VLM porównywany w warunkach RGB i RGB+geometry. Estymator: średnia po scenach z parowanych różnic trafności, przedział bootstrapowy przez resampling niezależnych rodzin scen (z zachowaniem ważenia scen). Generator oznacza każdą niezależnie wylosowaną geometrię jako własną rodzinę; perturbacje dziedziczą rodzinę. Adapter odrzuca rodzinę przecinającą podział development/test. Starsze generatory syntetyczne mają jawnie ograniczony fallback do identyfikatora sceny; nie stosować go do nowych zbiorów empirycznych. Abstencja liczona jako niepoprawne wskazanie; błąd wykonania blokuje estymację. Pilotaż dwóch scen to osiem żądań, nie badanie potwierdzające. Zbiór testowy stosować dopiero po ustaleniu modelu, promptów i reguł oceny. Geometria zawiera wysokość celowo niewidoczną w RGB, więc obecne fixtures sprawdzają mechanizm techniczny, a nie przewagę w rzeczywistym AR. Model digest rejestrowany na początku; nie zmieniać modelu podczas wykonania. Seed i temperatura nie gwarantują deterministyczności GPU.

## Dowody wcześniejsze

Windows Python 3.13: użytkownik przekazał wynik 4/4 testów generatora i 7/7 testów ewaluatora. Wcześniejszy lokalny test adaptera z mockiem 4/4 PASS. Nie są to dowody CI dla aktualnego SHA. Nie wykonano inferencji na rzeczywistym modelu. Następny etap: izolowana walidacja źródeł repozytorium i pilotaż development, następnie realistyczne sceny perspektywiczne z okluzją i bez przecieku danych. Protokół naukowy pozostaje niezatwierdzony.

## Sceny perspektywiczne v0.3.0

    python perspective.py generated_perspective --seed 42 --n 30
    python -m unittest test_perspective -v
    python run_vlm.py run generated_perspective perspective-pilot.jsonl --model qwen3-vl:8b --split development --limit 2
    python run_vlm.py score generated_perspective perspective-pilot.jsonl

Model kamery otworkowej: 640 × 480 px, ogniskowa 440 px, osie x w prawo, y w górę, głębokość dodatnia od kamery; wysokość podłogi względem kamery −0,65 m. Sześciany/prostopadłościany mają rozłączne kolumny projekcji; głębokość i wysokość są zróżnicowane. Dwa zadania: minimalna głębokość środka obiektu oraz maksymalna wysokość fizyczna. Geometryczne referencje są syntetyczne, nie pochodzą z fizycznej kalibracji. Brak okluzji między obiektami, tekstur i szumu sensorowego; wyniki nie świadczą o działaniu w realnym AR. Nie łączyć wyników ortograficznych i perspektywicznych w jeden estymand bez osobnego planu. Cztery nowe testy zapisano, ich wykonanie na exact SHA pozostaje NOT_RUN.

## Odporność v0.4.0

    python perturbations.py generated_perspective generated_noise --sigma 0.02 --fraction 0.1 --seed 42
    python -m unittest test_perturbations -v
    python run_vlm.py run generated_noise noise-pilot.jsonl --model qwen3-vl:8b --split development --limit 2
    python run_vlm.py score generated_noise noise-pilot.jsonl

Proponowane poziomy: sigma = 0, 0.02, 0.05 m; zasłonięcie 0, 0.10, 0.25 szerokości obrazu. Każda konfiguracja powstaje z tego samego źródłowego manifestu, z identycznym seed. Szum dotyczy x, głębokości i wysokości, nie zmienia referencji; zasłonięcie jest sztucznym pasem obrazu, nie fizyczną okluzją obiektów. Odrębne strumienie pseudolosowe dla geometrii i obrazu. Nie traktować powtórzonych scen z różnych konfiguracji jako niezależnych jednostek; analiza interakcji wymaga parowania po scenie i osobnego planu. Pięć nowych testów, wykonanie na exact SHA NOT_RUN. Nie uruchomiono inferencji.

### Niepewność macierzy odporności (v0.5.1)

`robustness.py` wykorzystuje ten sam bootstrap rodzin scen co główny ewaluator. W każdej komórce macierzy sprawdza się identyczność mapowania scen na rodziny i rozłączność development/test. Różnice trafności i interakcje różnic są liczone na sparowanych scenach, z równą wagą scen; resampling zachowuje wszystkie sceny z wylosowanej rodziny. Co najmniej dwie niezależne rodziny są wymagane. Macierz nadal ma charakter eksploracyjny i działa wyłącznie na development. Nie uruchomiono inferencji VLM.

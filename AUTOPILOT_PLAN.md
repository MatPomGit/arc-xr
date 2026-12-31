# ARC-XR: plan prac dla Research Autopilot

**Wersja:** 0.2.1, 2026-12-31 (uzgodnienie dokumentacji). **Status:** plan, nie uruchomiony pipeline ani zadanie kontrolera.

Ten plan opisuje priorytety pracy nad sześcioma badaniami. Nie stanowi autoryzacji nowych automatyzacji, runnerów, kontaktów z uczestnikami, wysyłania publikacji ani wydatków. Przed pracą należy odczytać aktualny stan [PROJECT_STATE.yaml](PROJECT_STATE.yaml), bieżące Issues/PR i [AGENTS.md](AGENTS.md).

## Minimalny zakres wykonawczy

Priorytetem jest jeden główny kontrast i najprostszy adekwatny model. Dla P01, P02, P03 i P06 plan MVP przewiduje osobny pilotaż n=20 po wymaganych zgodach. P04 i P05 zaczynają od benchmarków na niezależnych scenach lub procedurach, bez rekrutacji. Liczebność próby głównej wynika z mocy lub precyzji właściwego estymatora, zgodnie z [planem MVP](manuscripts/mvp_plan.md). Nie zmieniać hipotez ani bramek bez wymaganej decyzji.

Kolejność: **P04 + P06**, potem **P01 + P03**, na końcu **P05 + P02**. Plan zakłada wspólne środowisko Unity dla P01/P03/P06 i niewielkie środowisko Python/VLM dla P04/P05; nie potwierdza ich integracji. P02 jest planowany ekranowo. [Plan minimalny](manuscripts/mvp_plan.md).

## Priorytety i bramki

1. **M0: Uporządkowanie repozytorium.** Utrzymać jeden katalog `manuscripts/`, stabilne identyfikatory P01 do P06, jedno źródło stanu, minimalne reguły agentów i zgodne linki. Kryterium: kompletna struktura bez utraty zawartości oraz przegląd zmiany.
2. **M1: Przegląd literatury.** Dla każdego PXX zebrać zweryfikowane prace pierwotne, różnice metodologiczne i granice nowości. Kryterium: pochodzenie źródeł i brak zmyślonych cytowań.
3. **M2: Protokół i etyka.** Ustalić główny punkt końcowy, estymand, próbkowanie, grupowanie, wielkość efektu, liczebność, plan braków danych, koszt interwencji i zasady bezpieczeństwa. Kryterium: decyzje i wymagane zgody zatwierdzone przez autora, zanim pojawią się badania potwierdzające.
4. **M3: Reprodukowalna implementacja.** Dodać tylko potrzebny kod pomiarowy i walidacyjny, testy na syntetycznych danych oraz wersjonowane manifesty eksperymentów. Kryterium: dokładny SHA, odrębne testy i poprawna kontrola pochodzenia.
5. **M4: Badanie i analiza.** Wykonywać dozwolone eksperymenty, rejestrować niepowodzenia, wyniki negatywne i niepewność; rozdzielać pilot, symulację i badania z uczestnikami. Kryterium: audytowalny raport i niezależna ocena naukowa.
6. **M5: Manuskrypt i decyzja redakcyjna.** Przygotować artykuł, załączniki, ograniczenia i sprawdzoną listę czasopism. Wysłanie wyłącznie po wyraźnej zgodzie autora i sprawdzeniu bramek formalnych.

## Kolejka prac

Najpierw naprawiaj istniejące blokady i otwarte PR. Stosuj limity oraz wyjątek kolejki artykułów AutoCzat opisane w [AGENTS.md](AGENTS.md). Wspólny kontroler Research Autopilot pozostaje jedynym źródłem zadań cyklicznych, leasingów i dowodów. Nie tworzyć lokalnego autopilota w `arc-xr`.

## Stan realizacji

M0 zintegrowano przez [PR #3](https://github.com/MatPomGit/arc-xr/pull/3) (18.11.2026). Selektywną literaturę P01 zintegrowano przez [PR #9](https://github.com/MatPomGit/arc-xr/pull/9) (19.11.2026). Nie oznacza to ukończenia M1 we wszystkich pracach. Uproszczenie zintegrowano w PR #11; pozostałe kryteria odbioru w [minimalnym planie](manuscripts/mvp_plan.md) i sekcjach roadmap w indywidualnych article.yaml.

[PROJECT_STATE.yaml](PROJECT_STATE.yaml) określa stan sześciu kierunków podstawowych. Stan każdego artykułu, zadania i dowody znajdują się w jego article.yaml; [indeks](manuscripts/INDEX.md) wskazuje karty całego portfolio. Etapy M1 do M5 nie są automatycznie uznawane za wykonane przez dodanie planu. Integracja projektu z kontrolerem wymaga odrębnego, zweryfikowanego potwierdzenia.

Zmiana treści protokołu, hipotezy lub kolejności priorytetów wymaga aktualizacji źródła stanu i sekcji roadmap właściwego article.yaml, nie tylko komentarza w PR.

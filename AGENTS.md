# ARC-XR: kontrakt pracy agentów

Zakres obejmuje wszystkie pliki repozytorium. Obowiązują przepisy, uprawnienia, bieżąca dyspozycja właściciela oraz ochrona danych. Stosuj aktualne zasady [Research Autopilot](https://github.com/MatPomGit/research-autopilot/blob/main/AGENTS.md) i jego [procedurę Issues/PR](https://github.com/MatPomGit/research-autopilot/blob/main/docs/governance/AGENT_WORKFLOW_RULES.md), jeśli nie są sprzeczne z regułami ARC-XR. Dokument nie nadaje nowych uprawnień do infrastruktury, kosztów ani publikacji.

## Przed rozpoczęciem zadania

1. Przeczytaj `README.md`, `RESEARCH.md`, `PROJECT_STATE.yaml`, `AUTOPILOT_PLAN.md` oraz odpowiedni `manuscripts/MSC-AR-PNN/protocol/README.md`.
2. Sprawdź aktualny stan `main`, Issues, otwarte PR, gałęzie zadaniowe oraz potencjalne konflikty prac. Wykorzystaj istniejący Issue/PR, zamiast powielać zadania.
3. Ustal kryteria odbioru, ryzyko (R0 do R3), dokładny SHA bazowy, dozwolone skutki uboczne oraz możliwe testy. Zachowaj limity: najwyżej 4 otwarte PR i 4 aktywne gałęzie zadaniowe w repozytorium; limity obowiązują niezależnie w każdym ARC, bez sumowania portfela. Decyzja właściciela z 13.12.2026: liczbowy limit WIP otwartych PR i gałęzi nie dotyczy kolejki artykułów AutoCzat. Każdy artykuł z rzeczywistymi zmianami może mieć własny PR i gałąź, niezależnie od innych oczekujących artykułów. Nie twórz duplikatów, zachowaj zakres, uprawnienia, CI na aktualnym HEAD, bramki merge, zgody badawcze i zero-spend. Pozostałe kolejki nadal podlegają WIP.
4. Stosuj najmniejszą możliwą zmianę. Nie buduj osobnych kolejek, schedulerów, routerów modeli, rejestrów dowodów ani mechanizmów scalania. Research Autopilot pozostaje jedynym kontrolerem działań autonomicznych.

## Rzetelność i bezpieczeństwo

- Pracuj w trybie zero-spend. Nie uruchamiaj odpłatnych API, płatnych runnerów ani zewnętrznych usług bez osobnej autoryzacji.
- Nie uruchamiaj niezweryfikowanego kodu PR na trwałym HomeServerze lub Andromedzie. Nie zakładaj, że dostęp do runnera oznacza zgodę na jego wykorzystanie.
- Nie publikuj danych uczestników, nagrań biometrycznych, sekretów, identyfikatorów ani nieuprawnionych obrazów. Stosuj `REPRODUCIBILITY.md`.
- Zawsze odróżniaj: hipotezy, protokół, symulację, rzeczywisty pomiar, zweryfikowane wyniki, przegląd, scalenie i wdrożenie. Brak dowodu nie jest wynikiem pozytywnym.
- Badania z udziałem osób, przechwytywanie sygnałów i interwencje AR wymagają właściwej oceny etycznej i zgód. Nie prowadź niebezpiecznych interwencji ani nie przedstawiaj modeli afektywnych jako diagnostyki klinicznej.
- Rejestruj wersje danych, identyfikatory sesji, podziały na grupy, metryki, niepewność, konfiguracje i pełny SHA kodu. Nie fabrykuj danych, cytowań ani osiągnięć.
- Przed napisaniem wniosków przeglądaj źródła pierwotne i ograniczenia; w `PROJECT_STATE.yaml` aktualizuj tylko potwierdzony stan.

## PR, recenzja i scalanie

- Sekcja roadmap pliku article.yaml definiuje zadania naukowe, ich statusy i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. PR gromadzą zmiany i dowody. Nie tworzyć raportowego PR po każdym teście.
- Weryfikacje oznaczać `PASS`, `FAIL`, `SKIPPED`, `UNAVAILABLE`, `NOT_APPLICABLE` albo `NOT_RUN`; odnosić je do dokładnego SHA. Przegląd tekstu i struktury nie zastępuje testów kodu ani dowodu empirycznego.
- Nie przedstawiaj własnego przeglądu jako niezależnego. Niezależne review PR jest opcjonalne; wymagane są bieżące dowody techniczne i werdykt. Dla R2/R3 wymagane jest osobne upoważnienie do scalania przez agenta.
- Przed scaleniem sprawdź stan PR, aktualny HEAD, wymaganą recenzję, dostępne kontrole i ochronę gałęzi. Każdy PR do main wymaga pozytywnego CI na aktualnym HEAD; brak checka, SKIPPED i FAIL blokują merge. Nie obchodź tej bramki bypassem. Nie używaj force-push ani nie usuwaj cudzych gałęzi.
- Nie utożsamiaj `merged` z wdrożeniem, publikacją naukową lub wynikiem eksperymentu.

## Redakcja i autorstwo

Pisz poprawną polszczyzną, pełnymi zdaniami i zwięźle. Zachowuj anglojęzyczne nazwy techniczne, gdy są standardem danej dyscypliny. Wysyłka do redakcji, kontakt z wydawcą, opłaty i publikowanie danych wymagają wyraźnej zgody autora. Przestrzegaj [RESEARCH.md](RESEARCH.md).

## Uzupełnienie: definicje ryzyka i gotowości

**DoR:** cel i kryteria odbioru, właściciel, dokładny base SHA, powiązany Issue/PR, wpływ na badania i użytkownika, klasa R0–R3, uprawnienia, testy i rollback. **DoD:** zweryfikowane kryteria na exact HEAD SHA, zmieniona dokumentacja, przegląd techniczny, poprawne bramki i potwierdzenie uprawnionego merge. Publikacja i pomiary to odrębne etapy.

| Klasa | Zakres i minimalny dowód |
| --- | --- |
| **R0** | Korekta redakcyjna bez zmiany znaczenia: aktualny diff, linki i SHA |
| **R1** | Drobna zmiana bez wpływu na API, CI, bezpieczeństwo i protokół: adekwatny test |
| **R2** | Polityka agentów, CI, struktura, kontrakty, kod: testy exact SHA i przegląd techniczny |
| **R3** | Dane uczestników, udostępnianie, publikacja, uprawnienia, zmiana protokołu badania: odrębna zgoda i kontrola wycofania |

Stosuj szczegółową [procedurę](.github/AGENT_WORKFLOW.md). `APPROVED` od niezależnego recenzenta nie jest wymagane; własnego przeglądu nie przedstawiaj jako niezależnego.

**Dostępność materiałów:** `docs/` i `manuscripts/` są dokumentacją projektu, a `site/` jedynym źródłem publicznej witryny. Żadnych instrukcji dla agentów, treści edytorskich, porad o współtworzeniu repozytorium, prywatnych danych ani surowych pomiarów w Pages. Zobacz [politykę](docs/pages.md). Nie twórz `CONTRIBUTING.md`.


## GitHub Issues: nowy kontrakt

Stosuj [docs/issues.md](docs/issues.md) oraz formularze `.github/ISSUE_TEMPLATE/`. Przed otwarciem Issue sprawdź istniejące Issues i PR. Jeden rezultat = jedno zadanie, a JUMP jest krokiem wewnątrz zadania, nie nową kolejką. Używaj jednego poprawnego tagu typu zadania, np. `[docs]`, `[fix]`, `[paper]`, `[experiment]`, `[test]`, bez tworzenia własnych synonimów.

Agent podczas triage uzupełnia blok `agent-work-classification:v1`. Metadata, formularz, `status:ready-for-agent` i etykiety nie uruchamiają wykonania. Natywne Parent/Sub-issues i Blocked by potwierdzaj przez GitHub; przy samych odnośnikach tekstowych zapisz `NATIVE_RELATIONS_NOT_APPLIED`. Nie dodawaj automatycznych etykiet ani nie osłabiaj bramek `human_approval_required`. Research Autopilot jest jedynym upoważnionym kontrolerem.

## Właściciel naukowy wszystkich własnych publikacji

Każda publikacja, szkic manuskryptu i pozycja portfolio przygotowywana w ramach własnych badań programu musi jawnie wskazywać **Mateusza Pomianka (`MatPomGit`) jako właściciela naukowego** (`scientific_owner`). Kontroluj to podczas zakładania nowej pracy i jej przeglądu w README, metadanych oraz właściwym pliku źródłowym. W deklaracji autorów uwzględnij Mateusza Pomianka, gdy jest rzeczywistym autorem publikacji; zachowaj potwierdzonych współautorów. Nie zmieniaj autorstwa prac zewnętrznych, nie dopisuj fikcyjnych współautorów i nie utożsamiaj właściciela naukowego z lokalizacją kanonicznego repozytorium, prawami autorskimi czy wyłącznym autorstwem. Pusty rejestr portfolio nie jest dowodem braku właściciela. Nie publikuj ani nie zgłaszaj prac bez odrębnych wymaganych zgód.

## Wspólny standard dokumentacji

Stosuj [standard ARC](docs/arc-standard.md) i sprawdzaj `python scripts/validate_arc_standard.py --report`. Własne nowe prace muszą spełniać wspólny kontrakt; zastane braki usuwać bez wymyślania dowodów.

## KISS / DRY / YAGNI
Twórz wyłącznie potrzebne katalogi. Metody i wyniki przy właściwym manuskrypcie; konfiguracja w `config/`, schematy w `schemas/`, dokumentacja w `docs/`, skrypty w `scripts/`, testy w `tests/`. Źródła witryny: `site/`; wynik: `build/site/`. Katalog PDF obejmuje wszystkie lokalne publiczne manuskrypty z poprawnym i przejrzanym PDF, także szkice, z rzeczywistym statusem naukowym (decyzja 2026-12-01). Kontrola treści, praw i prywatności pozostaje obowiązkowa. Nie duplikuj metadanych, aparatury ani oprogramowania. `migration/` jest udokumentowanym źródłem dowodów migracji, nie pustym katalogiem szablonowym; zachowaj jego integralność.

## Plan realizacji manuskryptu

Przed pracą nad MSC odczytaj jego kanoniczny article.yaml (plan, badanie, publikacja, dowody), dokumentację, Issues i PR. Zachowaj istniejący plan, jeśli spełnia kontrakt; w przeciwnym razie uzupełnij go, w sekcji roadmap pliku `manuscripts/MSC-*/article.yaml` w repozytorium właściciela. Sekcja roadmap jest kanonicznym rejestrem zadań, statusów i dowodów; nie twórz osobnego epiku dla artykułu ani issue dla etapu już w planie. Plan zawiera indywidualne zadania w kolejności zależności, identyfikatory, status, mierzalny rezultat, kryterium odbioru, dowód ukończenia oraz następne dopuszczalne zadanie. Oddziel audyt nowości, metodologię, narzędzia, pilotaż, badanie, analizę i redakcję według potrzeb pracy; nie wymuszaj etapów nieadekwatnych. Dla IDEA/HOLD najpierw ustal wykonalność i GO/NO-GO; nie uruchamiaj pomiarów ani nie zmieniaj statusu bez zgody. Wybieraj pierwsze nieukończone zadanie z dostępnymi zależnościami i uprawnieniami; E0–E8 opisuje cykl wykonania, nie zastępuje planu naukowego. Aktualizuj dowody i stan w kanonicznym źródle w tym samym PR. Dla submodułów pracuj u właściciela, nie kopiuj planu. Brak dostępu oznacz UNAVAILABLE, brak dowodu NOT_RUN. Nie ujawniaj prywatnych planów w publicznych repozytoriach ani Pages.

## Wkład naukowy (2026-12-10)

W planach i audytach wszystkich artykułów oceniaj udokumentowaną wartość naukową zamiast bezwzględnej nowości. Wkładem może być przyrost wiedzy, rozszerzenie lub porównanie metod, replikacja, walidacja, analiza ograniczeń albo zastosowanie metody w innym kontekście.

Wskaż źródła, podobieństwa, pytanie badawcze i adekwatną metodę. Ogranicz wnioski do dowodów i zachowaj odrębność publikacji. Sama zbieżność z literaturą nie uzasadnia blokady. Oceń ponownie blokady oparte wyłącznie na nowości. Uzasadnij decyzję przed przejściem do pierwszego dopuszczalnego zadania.

Wymogi metodologiczne, etyczne, bezpieczeństwa, uprawnień, CI i publikacji pozostają w mocy. Ocena wkładu nie potwierdza wyników ani nie zastępuje zgody na pomiary, scalenie lub publikację.

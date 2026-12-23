# ROADMAP — MSC-AR-P14 — Empatyczny awatar AI adaptujący komunikację do pobudzenia użytkownika

Plan prospektywny; [projekt badania](study.md), [manuskrypt](main.tex). Nie zmienia statusu naukowego ani zgód. ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Przed realizacją odczytać protokół i dowody; Issues tylko dla konkretnych usterek, blokad i wspólnych zależności.


| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość i wykonalność MSC-AR-P14, rozdzielić wkład od pokrewnych prac | Macierz źródeł, luka i decyzja GO/NO-GO | brak | PASS | Macierz i decyzja GO dla przygotowania T02 poniżej; 2026-12-10 |
| T02 | Porównać komunikację dostosowaną do pobudzenia z ustaloną; kontrolować treść i ocenić akceptację oraz błędy adaptacji. | Zamrożony estymand, komparatory, jednostka analizy, miara główna, plan mocy i niepewności | T01 GO | NOT_VERIFIED | NOT_RUN; przygotowanie projektu dopuszczalne, zamrożenie po zatwierdzeniu właściciela |
| T03 | Przygotować sparowane komunikaty i logi zmian polityki awatara. | Reprodukowany scenariusz i logi testów, manifest wersji | T02 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T04 | Sprawdzić równoważność treści oraz błędy estymacji i adaptacji. | Raport GO/NO-GO z jawnymi kryteriami | T03 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T05 | Wykonać zatwierdzone badanie po uzyskaniu wymaganych zgód | Manifest danych, log wykonania i odchylenia od protokołu | T04 GO i zgody | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T06 | Oszacować akceptację i koszt błędnej adaptacji. | Skrypty Python, wyniki, rysunki i ograniczenia | T05 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |
| T07 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T06 | BLOCKED | NOT_RUN; wskazać istniejący artefakt i SHA po weryfikacji |

Następne zadanie: przygotować T02 do zatwierdzenia przez właściciela; pomiary i zamrożenie protokołu wymagają właściwych decyzji. Statusy są początkowym stanem audytu, nie cofają potwierdzonych prac. Publikacja i pomiary wymagają odrębnych zgód.

## T01. Macierz źródeł i decyzja (2026-12-10)

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Baza main: `0fafb5785c4743f080087efb878946dcad1b5887`. Przegląd ukierunkowany, niesystematyczny: embodied conversational agent, physiological arousal, empathic adaptive dialogue, virtual reality, communication comprehension. Odczyt streszczeń wydawców oraz pełnych tekstów prac z 2020, 2022 i badania coacha z 2026 r. W przypadku EMBRACE dostępne streszczenie; pełny tekst UNAVAILABLE.

| Źródło | Dowód i podobieństwo | Kontrast P14 |
| --- | --- | --- |
| [Prendinger i Ishizuka, 2005](https://doi.org/10.1080/08839510590910174) | Empathic Companion wykorzystuje fizjologię do adaptacji agenta w wirtualnej rozmowie kwalifikacyjnej; ogólny efekt dodatni nie został wykazany. | Przyrost wiedzy przez obiektywną poprawność wykonania instrukcji w XR; nie przypisywać sobie pierwszej adaptacji afektywnej. |
| [Prendinger, Becker i Ishizuka, 2006](https://doi.org/10.1142/S0219843606000801) | Ocena reakcji fizjologicznych na empatycznego agenta w grze. | Oddzielna ocena skuteczności instrukcji, akceptacji i kosztu nietrafnego dopasowania. |
| [Adapting a Virtual Advisor’s Verbal Conversation, 2020](https://doi.org/10.3390/mti4030055) | Bardzo bliski precedens: dialog neutralny, empatyczny i personalizowany, sparowane wersje zdań; redukcja stresu nieistotna w grupie adaptacyjnej, autorzy wskazują słabą trafność reguł. | Rozszerzenie o bieżący wskaźnik pobudzenia, obiektywną poprawność instrukcji i kontrolowaną randomizację polityki; równoważność treści sama w sobie nie jest nowością. |
| [Socially Supported by an Embodied Agent, 2022](https://doi.org/10.3389/frvir.2022.826241) | Paradygmat immersyjny do badania wsparcia społecznego i regulacji emocji. | Nacisk na komunikację instruktażową, nie indukcję stresu ani skuteczność terapeutyczną. |
| [Designing Emotionally Intelligent Embodied Agents for Immersive Virtual Reality Experiences, 2026](https://ieeexplore.ieee.org/abstract/document/11450021) | EMBRACE: porównanie empatycznego i nieempatycznego agenta VR; wyniki obecności i zaangażowania fizjologicznego według streszczenia. | Porównanie polityki zależnej od pobudzenia ze stałą przy identycznej treści i liczbie wskazówek; szczegółową odrębność zweryfikować po dostępie do tekstu. |
| [Preventing escalation in customer service, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13683627/) | Wirtualny coach generuje informację zwrotną po sesji na podstawie m.in. progowego HR; próg niezwalidowany jako miara stresu. | Adaptacja w trakcie instrukcji XR, jawna niepewność sygnału, behawioralny wynik zadania zamiast efektu treningu zawodowego. |

**Decyzja GO dla przygotowania T02.** Wkład ma charakter rozszerzenia metodologicznego i walidacji kontekstowej: oszacowanie efektu polityki dopasowania stylu do wskaźnika pobudzenia na poprawność wykonania instrukcji w XR przy niezmiennej treści, liczbie i porównywalnym czasie komunikatów. Skuteczność pozostaje hipotezą. P06 bada reprezentację agenta (kursor kontra awatar) i czas wspólnego odniesienia; P12 wizualizację estymowanego afektu; P11 informację zwrotną o obciążeniu. P14 utrzymuje reprezentację awatara i zmienia politykę stylu. Ewentualna wspólna próba wymaga jawnego rozliczenia nakładania się danych.

**Minimalna ścieżka wykonalności:** jeden prosty scenariusz XR, uprzednio przygotowane pary równoważnych instrukcji, deterministyczna reguła wyboru stylu oraz stały wariant kontrolny. W T02 rozważyć dodatkowy komparator yoked (ta sama częstość wariantów, bez sprzężenia z własnym stanem), jeżeli celem jest wyizolowanie efektu dopasowania od ogólnego efektu stylu; dwa warunki wystarczają do oceny efektu całej polityki. Wskaźnik pobudzenia musi mieć określoną operacjonalizację, jakość i niezależną miarę odniesienia; samo HR lub błąd zadania nie identyfikują emocji. W przypadku niepewności stosować neutralny styl, rejestrować abstencję i błędy. ST-03, dostępność czujnika i zgody: NOT_VERIFIED. Bez odpowiedniej miary pobudzenia dopuszczalne są tylko testy logiki na jawnie syntetycznych wejściach; brak podstaw do wniosków o skuteczności empirycznej. Nie wymagać generatywnego modelu, płatnego API ani nowej aplikacji na etapie projektowania. Nie rozpoczynać pomiarów.

**Wskazania T02 (propozycje):** rozstrzygnąć czy główny wynik to poprawność pierwszego wykonania instrukcji; zdefiniować mianownik, timeout, jednostkę uczestnik × instrukcja i klastrowanie po uczestniku, randomizację i kolejność, z góry ustalony próg praktycznej istotności oraz analizę mocy/precyzji. Raportować różnicę prawdopodobieństw z przedziałem ufności; akceptacja, błąd adaptacji i odsetek abstencji jako wyniki dodatkowe. Percepcja empatii jest wynikiem po interwencji i jej kontrolowanie w modelu efektu całkowitego może obciążyć estymand; ewentualną mediację analizować eksploracyjnie. Protokół, liczebność i progi do zatwierdzenia; stan IDEA_UNREVIEWED pozostaje bez zmian.

**Ograniczenia i walidacja:** T01 spełnia dokumentacyjne kryterium macierzy, odrębności i decyzji. Nie potwierdza aparatury, danych, etyki, skuteczności ani gotowości publikacyjnej. Testy repozytorium i CI na historycznym zapisie: NOT_RUN. Odzyskano opracowany przegląd 13.12.2026 z gałęzi work/autoczat-full-p14 do aktualnej bazy main; integracja przez PR po pozytywnych kontrolach. Bez zmiany protokołu, aktywacji badań ani publikacji.

### Decyzja projektowa T02 (2026-12-13)

Porównanie wewnątrzosobnicze AB/BA: krótkie skryptowane komunikaty adaptowane prostą regułą vs stałe, przy identycznej semantyce, liczbie i długości komunikatów. Główny wynik: odsetek poprawnie wykonanych instrukcji (wszystkie rozpoczęte instrukcje w mianowniku), różnica 5 p.p. jako planistyczny SESOI; analiza sparowana po uczestniku. Stan pobudzenia musi zostać niezależnie zweryfikowany; bez takiej walidacji nie interpretować reguły jako detekcji emocji. Oddzielny pilotaż 20 osób po zgodach.

Wspólne zasady doboru próby: [mvp_plan.md](../mvp_plan.md). Decyzja prospektywna; nie oznacza zamrożenia protokołu, zaliczenia T01/T02 ani zgody na badanie.


## Ścieżka publikacyjna do zgłoszenia

**Bramka wejściowa:** T07; akceptacja i koszt błędnej adaptacji, bez roszczeń klinicznych. Zachować wcześniejsze kryteria, stan i zatwierdzony zakres; kolejne etapy po udokumentowanym odbiorze.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Wybrać czasopismo i alternatywę odpowiednie dla zatwierdzonego typu pracy; potwierdzić tematykę, format, limity, koszty, wymagane pliki, oficjalne źródło i datę. | T07, BLOCKED |
| PUB2 | Sprawdzić zgodność wniosków z dowodami, odtworzyć kod i wyniki, jeśli dotyczy, rozliczyć cytowania; skompilować i ocenić wizualnie PDF, przygotować pliki w formacie wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza wersję i składa artykuł; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję. | PUB2, BLOCKED |

### Uzupełnienie projektu T02 (2026-12-23)
Model kontrastu polityki i dopasowania, równoważność skryptów, logowanie i granice braków opisano w [manuskrypcie](main.tex). [Skrypt](analysis/policy.py) sprawdza algebraiczne przypadki syntetyczne. Pełne teksty Ranjbartabar et al. (2020), Stallmann et al. (2022), odpowiednio wyniki/dyskusja oraz metody, dostępne u wydawców. T02 pozostaje NOT_VERIFIED, T03–T07 BLOCKED; N i bramki bez zmian.

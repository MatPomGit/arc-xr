# Personalized Affective-State Modeling for Frustration-Aware Augmented Reality Assistance

> **Archiwalny szkic M1/M2:** zachowano poprzednią koncepcję i bibliografię jako historię. Bieżące metody i hipotezy określają [main.tex](main.tex), [protokół](protocol/README.md), [plan analiz](analyses/README.md) i [ROADMAP](article.yaml). Nie stosować niżej opisanych rozszerzeń jako protokołu minimalnego.

> Draft v0.1.0 — prospective structure only; NOT SUBMITTED. No empirical results are reported.

## Abstract

**To be completed after the study.** This section must summarize the background, predefined methods, observed results with uncertainty and limitations; do not use anticipated results as if they were measured.

## 1. Introduction

Spersonalizowane modele sekwencyjne i uczenie ciągłe do estymacji frustracji i spadku koncentracji podczas zadań precyzyjnych; interwencje AR o niskiej uciążliwości.

Research question: Czy personalizacja i uczenie ciągłe poprawiają rozpoznawanie deklarowanej frustracji oraz skuteczność wspierających mikrointerwencji AR?

## 2. Related work

A structured comparison of primary literature, available benchmarks and the specific research gap is required. All citations must be verified against original publications; `references.bib` has intentionally not been populated with invented entries.

## 3. Research questions and hypotheses

- H1 (proposed): Model aktualizowany na danych danego użytkownika osiąga lepszą jakość na jego przyszłych sesjach niż model globalny, przy kontrolowanym koszcie aktualizacji.
- H2 (proposed): Dobrze skalibrowane mikrointerwencje AR ograniczają błędy proceduralne względem wariantu bez interwencji, bez nadmiernego wzrostu liczby fałszywych alertów.

These hypotheses must be operationalized and preregistered, if applicable, prior to confirmatory data collection.

## 4. Materials and methods

Proposed design: Badanie wielosesyjne: bazowy model globalny, model spersonalizowany, model aktualizowany ciągle; w osobnym etapie porównanie interwencji z warunkiem kontrolnym.

Sample and setting: Osoby wykonujące powtarzalne zadania montażowe lub precyzyjne; poziom doświadczenia i zmienność między sesjami do rejestracji.

Manipulated factors or comparators: Strategia uczenia i sposób interwencji (podświetlenie, kontrast, komunikat).

Primary endpoint candidate: Jakość predykcji względem niezależnych samoopisowych etykiet frustracji na przyszłych sesjach (metryka pierwotna do wskazania).

Secondary outcomes: Fałszywe alerty na godzinę, błąd wykonania, czas ukończenia, kalibracja modelu, zapominanie katastroficzne i akceptowalność wsparcia.

For acquisition settings, ethics, missing data, exclusions and sample-size justification, see [protocol](protocol/README.md).

## 5. Analysis plan

Walidacja chronologiczna w obrębie osoby i test na nowych osobach; porównania sparowane i analiza zmian między sesjami. Separować jakość detekcji od efektu interwencji.

See [analyses](analyses/README.md) for the proposed estimand, validation partitions and reporting requirements.

## 6. Results

**No results are available.** Populate this section only from traceable recorded observations and analysis scripts. Refer to [results](results/README.md).

## 7. Discussion

To be completed after results. Discuss alternative explanations, generalizability, uncertainty, false alarms, real-world constraints and comparison with verified prior work.

## 8. Limitations

Frustracja nie jest tożsama z koncentracją, błędem manualnym ani rozpoznaniem klinicznym; ryzyko stronniczych etykiet, dryfu, przecieku danych czasowych i nadmiernej ingerencji w zadanie.

## 9. Ethics, data and code availability

**Pending.** Provide the actual ethics decision or documented exemption, consent approach, lawful data-access terms, exact code revision and sanitized data-release strategy.

## 10. Conclusions

To be written only after the observations support a bounded conclusion.

## References

Bibliographic entries will be curated in [references.bib](references.bib).

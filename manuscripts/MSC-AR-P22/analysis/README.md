# Analiza modelowa P22

`python analysis/coupling.py > results/coupling.json` i `python -m unittest discover -s analysis -v` uruchamiają dokładne obliczenia bez dodatkowych zależności. 225 zestawów marginesów, 441 par marginesów w teście granic; brak danych uczestników, liczebność 20 jest wyłącznie siatką modelową. Raport odtworzono bajtowo identycznie.

Źródła zweryfikowane 2026-12-23: Grandi et al. 2019, pełny PDF, abstrakt i §1 (36 uczestników, trzy konfiguracje współmanipulacji, nie personalizacja); Zhang et al. 2025, pełny tekst §3.7 i §4.3 (36 osób, porównanie PC/VR i wynik punktowy); Rubo 2025, pełny tekst §Software/Architecture i §Information flow (architektura klientów, serwer, logi; tutorial nie dowodzi skuteczności). Li et al. arXiv:2510.13123v2, zweryfikowano oficjalny abstrakt i metadane aktualnego preprintu, nie pełen tekst. Nie twierdzimy, że przegląd jest systematyczny.

# Kanoniczne rejestry programu ARC-XR

Każdy z 30 pakietów ma jeden `manuscripts/MSC-*/article.yaml` zgodny ze standardem ARC 2.0. Zawiera metadane, metodologię, plan, zależności, dowody, etap publikacji i historię. Własność `local` oznacza kanoniczne źródło LaTeX w tym repozytorium (29 pozycji). Jeden rekord `external` opisuje zachowany manuskrypt przekrojowy; nie upoważnia do promowania jego stanu publikacji.

`PROJECT_STATE.yaml` opisuje sześć podstawowych kierunków P01–P06 i wspólne bramki naukowe. Nie jest drugim rejestrem artykułów. Aktualny stan każdej publikacji odczytuje się z jej `article.yaml`. `migration/provenance/` zachowuje historyczne migawki, których nie należy aktualizować ani wykorzystywać jako bieżących danych.

Walidacja: `python scripts/validate_v3_metadata.py` i `python scripts/validate_arc_standard.py --strict --report`. [Indeks katalogów](../manuscripts/INDEX.md) jest generowany; publiczny katalog w `site/` nie ujawnia automatycznie pełnych danych badawczych.

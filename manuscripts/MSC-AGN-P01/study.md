# Prospektywny plan badania: MSC-AGN-P01

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; protokół niezamrożony, brak wyników.

## Pytanie badawcze

Czy zakotwiczone przestrzennie wskazówki AR wspomagają prawidłowy wybór przedmiotów względem równoważnych wskazówek ekranowych?

## Hipoteza robocza H1

AR zwiększa udział prawidłowych wyborów przedmiotu względem 2D przy identycznej treści wskazówek i porównywalnej dostępności.

## Projekt i populacja

Porównanie kontrbalansowane AR i 2D w bezpiecznych zadaniach wyboru przedmiotów. Najpierw kwalifikacja detektora, rejestracji przestrzennej i interfejsu na scenach testowych.

Osoby z klinicznie rozpoznaną agnozją wzrokową; podtyp i kryteria do ustalenia

Jednostka analizy: Osoba; wybory obiektów zagnieżdżone. Kandydat na podstawie symulacji: 60 analizowalnych osób; 80 rekrutowanych przy 15% utraty i zaokrągleniu do 20, oddzielnie pilotaż 20. Nie jest to zatwierdzona liczebność.

## Wskaźnik główny

Poprawny wybór przedmiotu przy pierwszej próbie (proporcja). Liczba prawidłowych pierwszych wyborów podzielona przez liczbę przydzielonych prób; awarie detekcji i brak obserwacji oddzielnie.

## Wskaźniki dodatkowe

Czas wyboru, pomyłki oznaczenia, obciążenie i dyskomfort.

## Analiza i ograniczenia

Sparowane różnice poprawności z przedziałami niepewności na poziomie osoby; odrębna analiza błędów detektora i interfejsu.

Pomoc kompensacyjna, nie test rozpoznania choroby ani dowód przywrócenia rozpoznawania. Nie zakładać zdolności czytania etykiet. Odrębne od ogólnego prowadzenia krokowego MSC-AAL-P07.

Protokół i etyka: Niepotwierdzone; plan nie upoważnia do rekrutacji, pomiarów ani publikacji. Plan maszynowy: [study.yaml](study.yaml).

## Kalibracja i analiza wrażliwości (SAP, wersja robocza)

Logistyczny GLMM z efektami losowymi osoby i bodźca oraz stałymi efektami warunku, okresu i trudności; test warunkowego kontrastu logitowego, osobno standaryzowana marginalna różnica prawdopodobieństw. Niezależne awarie interfejsu o prawdopodobieństwie 0,03 kodowano jako błędy (0), co może osłabiać kontrast logitowy. Braki obserwacji pozostają odrębnym problemem.

E1.18: N=60, moc 0.8764, empiryczny błąd I rodzaju 0.0442, próg 2.8057764623. 10000 replikacji na etap, trzy niezależne etapy. Liczebność robocza 80 + odrębny pilotaż 20. Dane pochodzą z raportu autora; SHA-256 źródła zgodny. Surowe checkpointy nie zostały niezależnie odtworzone.

Scenariusze E1.19: efekty 0,2 i 0,3, SD osób 1,1, SD bodźców 0,8, liczba prób 12/40, 15% braków prób MCAR, dodatkowo 10% awarii dla AGN oraz scenariusz łączny niekorzystny. Ocena niezależnych replikacji przy zamrożonym progu E1.18, przed ponowną kalibracją. Źródło wspólne: [kod i raport kalibracji](https://github.com/MatPomGit/arc-neuro/tree/16b6803505a8450bcb0f5f6c06a9cda7d79c0a6e/scripts/neurorehab). Protokół nadal niezamrożony.

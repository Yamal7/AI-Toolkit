# Ocena strony według celu

Wybierz profil przed pokazaniem wariantów. Dla reklamy nastawionej na natychmiastową sprzedaż wybierz sprzedaż. Jeśli serwis ma kilka celów, oceń ścieżki osobno. Nie uśredniaj profili.

| Cel | Funkcjonalność U | Design D | Kreatywność K | Treść T | Warunek końcowy |
|---|---:|---:|---:|---:|---|
| sprzedaz | 60 | 20 | 5 | 15 | Poprawny zakup w środowisku testowym |
| kontakt | 55 | 20 | 5 | 20 | Potwierdzone zgłoszenie testowe |
| reklama | 30 | 40 | 20 | 10 | Przejście do materiału kampanii lub wskazanej akcji |

Wagi komercyjne to decyzja projektowa do sprawdzenia na danych o skuteczności. Profil reklamowy stosuje [proporcje Awwwards](https://www.awwwards.com/about-evaluation/). Nasze próby i sposób rozstrzygania są własne.

## Włączenie w Pracowni

Dodaj obok BRIEF.md plik `quality.json`. Przykład dla firmy instalacyjnej

```json
{"profile":"kontakt","task":"Poproś o wycenę instalacji i odbierz potwierdzenie na koncie testowym."}
```

W briefie ustal grupę odbiorców, konkretne warunki oferty i progi badania, zanim zobaczysz wynik. W `check` udokumentuj sukces, błąd, ponowienie i obsługę klawiaturą na danych testowych. Zapisuj dowody bez danych osobowych. W Pracowni recenzent dostaje profil, arkusz, zrzuty i wyniki testów. Wnioski zawierają wiersze przed i po. Brak pliku zachowuje dotychczasową ocenę opisową. Wywołanie płatne wymaga osobnego upoważnienia.

## Odbiór lokalny bez API

```sh
./tools/score init kontakt > A.json
# Uzupełnij A.json oraz oddzielny B.json według tego samego briefu
./tools/score review A.json
./tools/score compare A.json B.json
./tools/score calibrate
```

Wpisz identyfikator wersji w `subject`, recenzenta w `reviewer`, lokalizację materiałów i warunki pomiaru w `evidence`. W `task` zapisz identyczne zadanie dla obu wersji. Wyniki porównuj tylko przy tych samych stanach, treści, urządzeniach i czasie obserwacji. Przykłady zawiera [arkusz pilotażowy](examples.json).

**[40 prób](rubric.json)**. Każdy wiersz ma cztery niezależne warunki. Znak `+` oznacza dowód spełnienia, `-` udokumentowaną wadę, `?` brak rozstrzygnięcia. Po czterech znakach zapisz uzasadnienie dla wszystkich ocenionych warunków z ekranem, elementem lub testem. Np. dla U1

```json
["+-++", "Kontakt widoczny na 1440, na 390 dopiero w menu. Etykieta Kontakt otwiera formularz, test 03."]
```

Przy profilu kontakt każda z 16 prób U jest warta 55/16 pkt. Wiersz powyżej zdobywa 3 × 55/16 = 10,3125 pkt. Każda kategoria dzieli swoją wagę równo między swoje próby. Skrypt sprawdza format i obecność uzasadnienia. Rzetelność powiązania obserwacji z dowodem nadal wymaga recenzji.

- **Zakres wyniku** od zdobytych punktów do zdobytych plus waga niewiadomych. 40 z 50 sprawdzonych oznacza zakres 40–90/100. Nie przeliczaj tego na ocenę 80/100.
- **Odbiór** wymaga sprawnej ścieżki U2 i odporności na błędy U3.1–2. Udowodniona wada blokuje akceptację. Brak dowodu kieruje do weryfikacji. Nawet przy reklamie. Pełne pokrycie nie oznacza automatycznego zatwierdzenia.
- **Porównanie** liczy różnicę B minus A na wspólnych próbach. Różne zestawy znanych prób, niewiadome warunki krytyczne lub różnica do 5,5 pkt włącznie wymagają decyzji człowieka. Wskazanie zwycięzcy dotyczy tylko zbadanych właściwości. W Pracowni sprzeczność z pozytywną opinią modelu obniża ją do wątpliwości, a blokada B wstrzymuje publikację. Wynik nie podnosi samodzielnie werdyktu modelu.
- **Dane od ludzi** są konieczne dla U4.3–4, K2.4 i T2.4. Automatyczna recenzja w Pracowni zawsze zostawia je nieznane. Ruch i interakcje wymagają potwierdzenia w testach lub nagraniach. Reputacja źródła nie jest dowodem.

## Kalibracja pilotażowa · 19.12.2026

Chromium, 1440×900 i emulacja dotykowa 390×844, publiczne strony, bez logowania. Oceniono widoczny stan po ok. 4,8 s od DOMContentLoaded, dla The Content Architecture po 18 s, gdy zniknął ekran ładowania. Nie porównuj szybkości tych renderów. Zawartość jest sezonowa i regionalna. Zachowujemy adresy, pomiary i własne opisy. Media pozostają u autorów.

| Przykład | Obserwacja użyta do rozróżnienia ocen |
|---|---|
| [Linear](https://linear.app/) | Kontakt widoczny w obu kadrach mimo słabszego wyróżnienia od rejestracji. U1 i D1 mierzą różne cechy. |
| [Stripe AT](https://stripe.com/at) | Mobile pokazuje rejestrację, kontakt handlowy wymaga innej drogi. Obecność dowolnego CTA nie zalicza U1. |
| [Apple](https://www.apple.com/) | Shop gifts prowadzi do sklepu. Dostęp do sklepu nie wystarcza do zaliczenia zakupu. |
| [Fine Acts](https://fineacts.co/) | Odznaka nachodzi na słowo studio przy 390 px mimo braku przepełnienia dokumentu. D1 nie wynika z U4. |
| [The Content Architecture](https://www.contentarchitecture.dev/) | Get access wskazuje cennik. Widoczność przycisku i przewidywalność celu oceniono osobno. |
| [Griflan Labs](https://labs.griflan.com/) | W badanym Chromium brak WebGPU zablokował galerię. Blokada dotyczy tego środowiska. Wygląd galerii pozostał nieoceniony. |

**Drugi pomiar**. Dla Linear, Stripe AT i Apple sprawdzono niezależnie widoczność techniczną odnośnika przez obecność jego środka w pierwszym widoku i `elementFromPoint`. Wszystkie 6 odczytów zgadza się z U1.1–2. Środki na komputerze i telefonie w px wyniosły odpowiednio Linear (267,445) i (178,329), Stripe (1232,38) i brak, Apple (720,721) i (195,622). Adresy docelowe zwróciły HTTP 200 i pasujące tytuły. Nie wysyłano formularzy ani zamówień. W Fine Acts wynik automatyczny na komputerze zależał od przebiegu, dlatego sam test selektora nie zastąpił oględzin.

**Rozrzut ocen**. W [jury.json](jury.json) zapisano anonimowe wartości z publicznej części Jury dla Site of the Day. Pole score to wynik opublikowany na 10, votes to posortowane głosy indywidualne na 100, przeliczone jako 4D + 3U + 2K + T z ocen na 10. Użyto wszystkich widocznych głosów do pomiaru rozrzutu, bez prób odtwarzania końcowej oceny Awwwards.

| SOTD | Wynik /10 | Mediana bezwzględnej różnicy par /100 |
|---|---:|---:|
| [Fine Acts](https://www.awwwards.com/sites/fine-acts) | 7,33 | 4 |
| [Griflan Labs](https://www.awwwards.com/sites/griflan-labs) | 7,47 | 6 |
| [No Mercy Michel](https://www.awwwards.com/sites/no-mercy-michel) | 7,45 | 5 |
| [Quynh Folio](https://www.awwwards.com/sites/quynh-folio) | 7,44 | 5 |
| [The Content Architecture](https://www.awwwards.com/sites/the-content-architecture) | 7,46 | 8 |
| [Yogi Suria](https://www.awwwards.com/sites/yogi-suria-one-thread) | 7,46 | 7 |

18 ocen na stronę daje 153 pary na stronę. Mediana sześciu median wynosi 5,5 pkt. To robocza granica ostrożności, bez interpretacji jako test istotności lub miara błędu modeli. Próba zawiera tylko laureatów o zbliżonych wynikach. Nie ustala granicy między projektem przeciętnym a wybitnym.

## Powtarzalność

Przy kolejnej kalibracji zamroź dowody, rozdziel przypadki szkoleniowe i kontrolne. Daj recenzentom te same dowody i puste arkusze w losowej kolejności, bez odpowiedzi wzorcowych. Zbierz dwie listy arkuszy jak w examples.json i uruchom `./tools/score agree wzorzec.json drugi.json`. Raport pokazuje liczbę znanych i wspólnych prób, zgodność na wspólnych odpowiedziach oraz miejsca rozbieżności lub pominięć. Sprawdź każdy spór krytyczny. Nie uznawaj wysokiej zgodności przy niskim pokryciu. To prosty odsetek zgodności, bez korekty o przypadek. Osobno badaj skuteczność wśród użytkowników. Przed zmianą wag zbierz dane biznesowe i powtórz ocenę na odłożonych przypadkach.

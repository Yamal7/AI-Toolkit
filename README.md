# AI-Toolkit

**[Otwórz mapę](MAPA.md)** · [Pliki](MAPA.md#struktura) · [Przebieg pracy](MAPA.md#przebieg-pracy) · [Źródła](MAPA.md#źródła) · [Integracje](MAPA.md#integracje)

Jedno repozytorium dla inżyniera i agentów AI. Właściciel opisuje efekt i granice. Agent buduje działający fragment, porównuje go z punktem wyjścia i dostarcza materiał do szybkiego odbioru.

**Pierwsza próba** · Otwórz lokalnie [profil trasy](projects/szlak/library/index.html), ustaw 3 km i sprawdź wysokość. W [briefie](projects/szlak/BRIEF.md) znajdziesz decyzje projektowe i kryteria. [Test](projects/szlak/check) powtarza tę czynność w przeglądarce.

## Co zlecić z telefonu

W czacie agenta z dostępem do repozytorium możesz zacząć od zera.

> Załóż projekt `serwis`. Technik bez zasięgu ma zapisać protokół przeglądu na telefonie, zamknąć aplikację i po powrocie odzyskać wpis. Przygotuj brief, test i działającą wersję lokalną na fikcyjnych danych. Sprawdź też przerwane zapisy.

Przy kolejnych zmianach wystarczy nazwa projektu i oczekiwany efekt.

> Projekt szlak. Osoba planująca marsz chce jednym dotknięciem wrócić na najwyższy punkt po obejrzeniu zejścia. Porównaj dwa sposoby, wybierz prostszy i sprawdź na telefonie oraz klawiaturą. Pokaż różnicę w działaniu. Bez publikacji.

[AGENTS.md](AGENTS.md) opisuje sposób pracy. Claude Code wczytuje ten sam plik przez [CLAUDE.md](CLAUDE.md). W innych narzędziach dołącz instrukcję i brief wybranego projektu. Do wykonania testów agent potrzebuje dostępu do plików i terminala.

**Przykładowy raport z pracy nad profilem trasy**

> Dolna część uchwytu nie reagowała na przeciągnięcie. Po poprawce można przesunąć go z 6 na 3 km i odczytać 1200 m. Test `./tools/check szlak` przeszedł przy 390 i 1440 px. Zrzuty są w `evidence/`. Do sprawdzenia z nowym użytkownikiem pozostaje, czy od razu odkryje sterowanie.

## Jak przekazać uwagi

W czacie z dostępem do repozytorium opisz własnymi słowami, co Ci przeszkadza i co warto zachować. W Codex możesz też wywołać umiejętność po nazwie.

> $analizuj-uwagi Projekt szlak. 1. Nie wiem, czy kropka pokazuje moją pozycję GPS. 2. Brakuje mi podglądu na wąskim telefonie 320 px. 3. Podoba mi się kreskowanie, zostaw je.

Przykładowe zalecenia po sprawdzeniu obecnych plików

1. **Doprecyzuj wskazówkę** w [index.html](projects/szlak/library/index.html), przy etykiecie suwaka. Proponowany tekst „Przesuń znacznik, aby sprawdzić wysokość. To nie jest pozycja GPS”. [Brief](projects/szlak/BRIEF.md) już przewiduje próbę z nowym odbiorcą, więc wystarczy ją przeprowadzić.
2. **Rozszerz [check](projects/szlak/check)**. Dodaj widok 320 × 640 do pętli rozmiarów i uwzględnij go w warunkach obsługi dotyku oraz ograniczonego ruchu. Sprawdź, czy skrajne odczyty mieszczą się na ekranie. Sam brak testu nie przesądza o błędzie wyglądu.
3. **Zachowaj kreskowanie**. [Brief](projects/szlak/BRIEF.md) już opisuje tę cechę. Zasady wspólne pozostają bez zmian.

Raport niczego nie zapisuje. Możesz odpowiedzieć „Wdróż tylko punkt 2 i sprawdź wynik”. Do samej analizy użyj czatu, bo workflow Pracownia oczekuje poprawki w kodzie.

## Jak przekazać inspirację

W czacie z dostępem do repozytorium załącz materiał lub wklej linki. Możesz napisać własnymi słowami, co Ci się podoba.

> $analizuj-inspiracje Podoba mi się światło i rytm w tych trzech reklamach z X. Porównaj je. Co możemy wykorzystać w reklamie latarki? Wskaż brakujące umiejętności, pliki do uzupełnienia i jeden tani eksperyment.

Najpierw dostaniesz raport. Jeśli odtworzenie filmu jest niemożliwe, agent wskaże brakujące materiały i przeanalizuje dostępne źródła. Same kadry wystarczą do oceny kompozycji. Do oceny rytmu i dźwięku potrzebne jest nagranie.

> Zapisz pierwszą inspirację jako kartę do sprawdzenia. Przygotuj dwa warianty storyboardu. Nie generuj jeszcze filmu.

Przy zapisie agent może uzupełnić bibliotekę projektu lub utworzyć kartę w `library/video/references/`. Zachowuje źródło, wnioski i status próby. Dopiero sprawdzona technika jest kandydatem do wspólnej procedury.

## Dobór zasobów i kontrola jakości

> $dobierz-zasoby Chcę na stronie obracać konkretny zegarek i odczytać grawer. Sprawdź, co mamy, znajdź brakujące narzędzia i oceń wykonalność. Bez zakupów. Najpierw raport.

Do audytu użyj czatu. Przy realizacji agent sprawdza kluczowy efekt na małej próbce. Przykładowo Three.js może wyświetlić model. Nadal potrzebujemy geometrii właściwego zegarka, czytelnego graweru i praw do użycia materiałów. Brak produktu blokuje odbiór tej części. Agent może w międzyczasie sprawdzić sterowanie.

| Co przekazujesz | Gdzie trafi |
|---|---|
| Zdjęcie klienta, styl marki, dedykowany komponent | `projects/<id>/library/` i [katalog projektu](projects/szlak/library/catalog.md) |
| Własny komponent przydatny w wielu projektach | `library/<dziedzina>/` i [katalog wspólny](library/catalog.md) |
| Pakiet lub narzędzie | Najpierw link w katalogu. Po próbie wersja, zależności i działająca integracja w projekcie |
| Duży model lub film | Uprawniony magazyn poza Git. W projekcie identyfikator, prawa i sposób sprawdzenia dostępu bez sekretów |

> Sprawdź załączony komponent animacji w projekcie szlak. Jeśli pomaga odczytać dane, zachowaj działający przykład, sposób uruchomienia i ograniczenia w lokalnym katalogu. Przy remisie zostaw prostszy wariant.

```sh
./tools/zasoby                         # wspólne
./tools/zasoby szlak                   # najpierw projekt, potem wspólne
./tools/zasoby szlak --szukaj suwak    # filtr tekstowy
./tools/zasoby szlak --wymagaj VIS-001 # dodatkowy warunek bez edycji briefu
```

W [briefie](projects/szlak/BRIEF.md) wiersz `**Wymagane zasoby** — SZLAK-01, SZLAK-02, SZLAK-03` wskazuje konieczne ID. Przy otwartym wyborze zostaw listę pustą. `./tools/check szlak` sprawdza katalogi przed uruchomieniem testu produktu. Błąd formatu, powtórzenie ID, brak wskazanego pliku lub wymagany zasób bez statusu `sprawdzony` zatrzymuje kontrolę. Przykładowo `./tools/zasoby szlak --wymagaj MODEL-01` celowo zgłasza brak modelu.

Skrypt sprawdza lokalne wpisy i obecność plików. Wyszukanie zewnętrznych rozwiązań, sprawdzenie licencji i próba wykonawcza należą do agenta z odpowiednimi narzędziami. W Pracowni agent może edytować katalog wybranego projektu. Zmiany wspólne, briefu i głównego testu przekazuje w raporcie.

> $ocen-jakosc-wizualna Porównaj stronę z inspiracją na telefonie i komputerze. Zachowaj naszą markę. Pokaż najważniejszą różnicę i sprawdź, czy przeszkadza w wykonaniu zadania.

Otwórz [podgląd A/B](library/web/porownanie.html) lokalnie w przeglądarce. Wybierz dwa obrazy PNG, JPEG lub WebP o tych samych proporcjach. Suwak odsłania wybraną część obrazu. Pliki pozostają na urządzeniu. Do oceny ruchu potrzebujesz też nagrania lub działającego przykładu.

**Próba Szlaku** · Po zastąpieniu koloru cyfr `#1645bb` kolorem `#c4c6c7` w kopii projektu na tle `#f7f6ef` oba warianty nadal obsługiwały suwak. Kontrast spadł z 7,45∶1 do 1,58∶1. [Test](projects/szlak/check) sprawdza teraz również próg 4,5∶1 dla tych odczytów na jednolitym tle.

## Gdzie co trafia

| Część wspólna | Zastosowanie |
|---|---|
| [AGENTS.md](AGENTS.md) | Jak zacząć, kiedy poprawiać, kiedy zatrzymać się i co przekazać |
| [Analiza inspiracji](.agents/skills/analizuj-inspiracje/SKILL.md) | Od przykładu do techniki, proponowanych zmian i próby A/B |
| [Dobór zasobów](.agents/skills/dobierz-zasoby/SKILL.md) i [wyszukiwarka](tools/zasoby) | Audyt wykonalności, wybór i próba rozwiązania |
| [Ocena wizualna](.agents/skills/ocen-jakosc-wizualna/SKILL.md) | Porównanie z inspiracją, priorytet poprawki i dowody |
| [Analiza uwag](.agents/skills/analizuj-uwagi/SKILL.md) | Diagnoza i wybór plików do ulepszenia |
| [Umiejętność porównywania wariantów](.agents/skills/porownaj-warianty/SKILL.md) | Wybór kierunku na małej próbce, zanim powstanie całość |
| [tools/check](tools/check) i [hook Git](.githooks/pre-push) | Jedno polecenie uruchamiające testy danego projektu lub wszystkich |
| [Pracownia](.github/workflows/pracownia.yml) | Opcjonalne zlecanie pracy oraz niezależny odbiór w GitHub Actions |

W **projects/** każdy projekt ma własną wiedzę. Wspólne zasady pozostają krótkie. Gdy coś sprawdzi się w kilku projektach, rozważ przeniesienie tego wyżej.

1. Agent lub inżynier kopiuje [szablon](projects/_start/BRIEF.md) do `projects/<id>/BRIEF.md`. Nazwę zacznij małą literą łacińską lub cyfrą. Dalej możesz użyć również `-` i `_`.
2. Wpisz odbiorcę, zadanie, wyróżnik i warunki odbioru. Do `library/` dodaj wybrane komponenty, przykłady lub materiały z prawem użycia. Przy każdej pozycji opisz, **kiedy po nią sięgnąć i kiedy ją odrzucić**.
3. Zleć agentowi przygotowanie pierwszej wersji i wykonywalnego pliku `check` w katalogu projektu. Test działa z tego katalogu, zwraca kod błędu przy niespełnieniu kryterium i zapisuje dowody w `evidence/`. Zweryfikuj, że uszkodzona próbka rzeczywiście oblewa test.
4. Przy dłuższej pracy agent może zapisać `STAN.md` z wynikiem i kolejnym krokiem. Wznawiaj na kopii z zachowanymi zmianami. Sam czat nie jest potrzebny do odtworzenia kontekstu.

## Jak podnosić poziom

| Projekt | Wzorzec do biblioteki | Co sprawdzić automatycznie | Co ocenić na próbce |
|---|---|---|---|
| Strona | Działający komponent, stany interakcji, nagranie ruchu | Ścieżka użytkownika, klawiatura, mały ekran, ograniczenie ruchu | Czy po zasłonięciu logo wciąż widać charakter marki? Czy ruch coś wyjaśnia? |
| Program | Prawdziwy, zanonimizowany przypadek pracy i poprawny wynik | Wynik, czas, uszkodzone wejście, zachowanie danych po błędzie | Czy użytkownik wykonał zadanie bez pomocy? Gdzie musiał się zatrzymać? |
| Krótki film | Licencjonowany materiał, storyboard i próbka montażu | Długość, proporcje, obecność dźwięku i napisów | Obejrzyj początek bez dźwięku. Czy wiadomo, o czym jest film? Obejrzyj całość, oceń rytm cięć. |

**Próba skuteczności samego zestawu** · Wybierz trzy stare zlecenia. W dwóch świeżych sesjach daj temu samemu modelowi te same dane, czas i cel, raz ze starymi instrukcjami, raz z nowymi. Ukryj pochodzenie prac podczas porównania. Zapisz wybór, błędy i minuty własnych poprawek. Powtórz próbę przy niejednoznacznym wyniku. Usuwaj reguły, które niczego nie poprawiają.

## Uruchomienie lokalne

Sama strona działa bez instalacji. Do testów użyj Pythona 3.10 lub nowszego. Poniższe polecenia uruchamiają test z głównego katalogu repozytorium w powłoce POSIX.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install playwright==1.62.0
python3 -m playwright install chromium  # pomiń przy dostępnym chromium lub google-chrome
./tools/check szlak
```

Zrzuty znajdziesz w `projects/szlak/evidence/`. Kolejny test zastępuje pliki. Zachowaj pierwsze zrzuty osobno, jeśli porównujesz wersje lokalnie. Polecenie `./tools/check` uruchamia [testy wspólne](tests/biblioteka.py) oraz wszystkie projekty. Uruchamiaj kod tylko z zaufanych źródeł.

Opcjonalny hook przed wysłaniem zmian sprawdza **bieżące pliki robocze**. Jeśli repozytorium nie ma własnego ustawienia `core.hooksPath`, włącz go poleceniem `git config --local core.hooksPath .githooks`. Wyłącz przez `git config --local --unset core.hooksPath`.

## GitHub Actions bez włączonego komputera

Otwórz [Pracownię](https://github.com/Yamal7/AI-Toolkit/actions/workflows/pracownia.yml) i wybierz **Run workflow**. Z telefonu można użyć strony GitHub w przeglądarce.

- **Same testy** · Wybierz projekt i pozostaw zadanie puste. Po zmianie na main i przy pull requeście testują się wszystkie projekty. Oba tryby działają bez klucza modelu.
- **Praca agenta** · Utwórz środowisko GitHub `pracownia`, w [Settings → Environments](https://github.com/Yamal7/AI-Toolkit/settings/environments). Wybierz **Selected branches and tags** i dodaj wyłącznie gałąź `main`. W **Required reviewers** wskaż właściciela. Przy pracy solo pozostaw możliwość zatwierdzania własnych uruchomień. Zapisz reguły i dodaj wyłącznie do tego środowiska sekret `OPENAI_API_KEY`. Ustaw budżet oraz alerty po stronie dostawcy. Wybierz domyślną gałąź i wpisz zadanie. Zaznacz zgodę na płatne API. W szczegółach uruchomienia na telefonie wybierz **Review deployments**, sprawdź wersję i zatwierdź lub odrzuć dostęp do środowiska. Zgoda uruchamia agenta, bez wdrożenia strony. Użycie API jest płatne. Limit 30 minut pracy agenta nie gwarantuje limitu kwoty.
- **Odbiór** · Agent proponuje zmiany w istniejącym projekcie. Drugi proces bez klucza API testuje wersje przed zmianą i po niej. Odrzuca pustą poprawkę oraz zmiany głównego testu i briefu. Otwórz raport w podsumowaniu i porównaj artefakty `przed` oraz `dowody`. Nowe wymagania i testy wprowadzaj oddzielnie.
- **Zastosowanie** · Artefakt `propozycja` powstaje jeszcze przed testem. Sprawdź wynik zadania `kontrola` i przejrzyj poprawkę. Na czystej gałęzi z tej samej wersji wykonaj `git apply --check /ścieżka/zmiany.patch`, następnie `git apply /ścieżka/zmiany.patch` i ponów test. Workflow nie zapisuje zmian w repozytorium ani ich nie wdraża.

Przed dodaniem projektu o innych wymaganiach uzupełnij instalację narzędzi w obu zadaniach workflow. Treść zlecenia, wyniki i artefakty mogą być widoczne dla osób z dostępem do uruchomienia. Nie wpisuj tam sekretów ani poufnych danych klientów.

## Skąd te decyzje

- [Andrej Karpathy · autoresearch](https://github.com/karpathy/autoresearch/blob/master/program.md) — stałe warunki próby, punkt odniesienia i wartość uproszczenia przy takim samym wyniku. W projektach twórczych dodatkowo potrzebna jest ocena odbiorcy.
- [Anthropic · Autonomous Coding Agent Demo](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding) — małe kompletne funkcje, testy w interfejsie i stan pracy przekazywany między sesjami.
- [OpenAI · specyfikacja Symphony](https://github.com/openai/symphony/blob/main/SPEC.md) — oddzielne obszary pracy, procedura w repozytorium i przekazanie do odbioru.
- [OpenAI · Codex Action](https://github.com/openai/codex-action) — uruchamianie agenta w GitHub Actions i zasady ograniczania uprawnień.

---
name: analizuj-uwagi
description: Użyj, gdy użytkownik przekazuje uwagi do rezultatu, pyta, które pliki ulepszyć, albo chce zapobiec powtórzeniu błędów. Przełóż zwykłe zdania na konkretne zalecenia dla projektu i wspólnych instrukcji.
---

# Od uwagi do poprawki

Przyjmij swobodną wypowiedź, listę lub zrzuty ekranu. Samodzielnie ustal projekt z kontekstu. Jeśli kilka projektów pasuje, poproś o wskazanie projektu, a w międzyczasie przeanalizuj uwagi ogólnie. Nie wymagaj nazw plików ani diagnozy od użytkownika.

**Domyślnie zwróć raport w czacie.** W tym trybie nie zapisuj plików, także raportu i zrzutów. Próby wymagające zapisu prowadź w odizolowanej kopii. Jeśli użytkownik zlecił również wdrożenie, wykonaj je w podanym zakresie i zweryfikuj wynik.

## Diagnoza

1. Ponumeruj uwagi. Połącz duplikaty, zachowując numery. Oddziel objaw, preferencję, nowe wymaganie i to, co użytkownik chce zachować.
2. Przeczytaj brief, właściwy fragment realizacji, testy i dostępne dowody. Sprawdź, czy zasada już istnieje i czy była egzekwowana. Podaj konkretną sekcję, funkcję lub selektor. Oznacz hipotezy i podaj najtańszą próbę ich sprawdzenia. Bez dostępu do plików oznacz ścieżki jako orientacyjne.
3. Dla każdej uwagi rozdziel naprawę obecnego wyniku i sposób uniknięcia powtórki. Wybierz najmniejszą skuteczną zmianę. Jeśli wystarczy poprawka w produkcie, napisz to. Gdy problem już usunięto i test go obejmuje, wskaż istniejące zabezpieczenie.
4. Odnieś ścieżki do katalogu głównego repozytorium. Sprawdź ich istnienie. Każdy proponowany nowy plik oznacz jako nowy i uzasadnij. Nie powielaj reguł w wielu miejscach.

## Gdzie zapisać wniosek

| Co wynika z uwagi | Pierwsze miejsce do sprawdzenia |
|---|---|
| Błąd konkretnego ekranu lub zachowania | Plik implementacji, np. w `projects/<id>/library/` |
| Preferencja marki, cel lub brakujące kryterium odbioru | `projects/<id>/BRIEF.md`, właściwa sekcja |
| Powtarzalny błąd, którego test nie wykrywa | `projects/<id>/check` lub test, który ten plik uruchamia |
| Subiektywny efekt, np. „za ciężko” | Dwa warianty tego samego fragmentu i pytanie do odbiorcy. Dopiero po wyborze utrwal wzorzec w projekcie |
| Powtarzalna luka w metodzie pracy | Właściwy plik `.agents/skills/<nazwa>/SKILL.md` |
| Test istnieje, lecz nie uruchamia się lub nie zatrzymuje procesu | Prześledź wywołania w `tools/`, hooku i workflow. Wskaż tylko wadliwy etap |
| Zasada dotycząca wszystkich projektów | `AGENTS.md`, po potwierdzeniu w różnych projektach lub wyraźnej deklaracji użytkownika |

Preferencje traktuj jako lokalne, dopóki brak podstaw do uogólnienia. Nie dopisuj kolejnego nakazu, gdy agent pominął istniejący. Sprawdź, dlaczego mógł go pominąć. Przy sprzecznych uwagach nazwij konflikt i zaproponuj próbę rozstrzygającą.

## Raport na telefon

Zacznij od najważniejszej rekomendacji. Najpierw uwzględnij utratę danych i blokady głównego zadania, potem usprawnienia i estetykę. Dla każdej uwagi podaj krótko

- **Numer i problem** — co zaobserwowano, co potwierdzają pliki, czego jeszcze nie wiadomo.
- **Teraz** — dokładna ścieżka, miejsce, proponowana zmiana i powód.
- **Na przyszłość** — miejsce oraz gotowe zdanie do wstawienia lub konkretny scenariusz testowy. Dopuszczalny wynik to „bez dodatkowej reguły”.
- **Odbiór** — czynność i oczekiwany rezultat. Oddziel test wykonany od planowanego oraz ocenę człowieka od pomiaru.

Zakończ listą plików do zmiany bez powtórzeń i ewentualnie jednym pytaniem, które najbardziej wpływa na decyzję. Umożliw wybór zaleceń według numeru. Nie przedstawiaj propozycji jako już zapisanej wiedzy.

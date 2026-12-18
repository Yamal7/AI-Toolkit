# Teren · zlecenia bez zasięgu

**Odbiorca i sytuacja** — kierownik ekip serwisowych na telefonie sprawdza, czy technik może zakończyć przegląd w górach bez dostępu do sieci. Fikcyjna marka, lokalizacje i dane to założenia eksperymentu.

**Efekt** — na działającej stronie marketingowej odbiorca odnajduje obiekt na mapie, uzupełnia przegląd, zapisuje raport i rozpoznaje różnicę między zapisem na urządzeniu a wysłaniem po powrocie sieci. Synchronizacja jest symulowana. Nie zbieramy danych.

**Wyróżnik** — ten sam obiekt na autorskiej mapie i karcie zlecenia podczas całej próby. Na telefonie zachowaj czytelne oznaczenie obiektu, wygodny formularz i wyraźny następny krok.

**Najtrudniejsza próba** — porównaj na telefonie pełny kadr mapy i zbliżenie. Zachowaj czytelny punkt docelowy oraz nazwę bez kolizji z kartą. Nie zastępuj dema statycznym obrazem.

## Biblioteka

[Zasoby projektu](library/catalog.md)

**Wymagane zasoby** — TEREN-01, TEREN-02

### Inspiracje

| Materiał | Co wykorzystać | Czego unikać | Pochodzenie i prawa |
|---|---|---|---|
| [Linear](https://linear.app/) | Na 1440 i 390 px nagłówek zajmuje dwie linie, a telefon pokazuje wycinek tego samego interfejsu. Produkt wyjaśnia obietnicę. | Skalowania całej aplikacji do miniatury, kopiowania identyfikacji i tekstu | Linear, obserwacja 18.12.2026. Wyłącznie odnośnik oraz własne notatki. |

## Odbiór

- Start → bez sieci. Uzupełnij dwa punkty, zapisz, odśwież, przywróć sieć, sprawdź dostarczenie i powtórz. Bez kompletu nie można zapisać.
- Trudny przypadek → brak pamięci lokalnej nie może dawać fałszywego potwierdzenia zapisu. Brak przewijania w bok i brak wymaganego ruchu. Obsługa dotykiem i klawiaturą.
- Ocena wizualna → porównaj hierarchię nagłówka i akcji, czytelność obiektu na mapie i zrozumiałość pierwszego kroku w obu kadrach. Wskaż konkretny widoczny dowód. Test z nową osobą pozostaje osobny. Czy po zapisie wie, czy biuro dostało już raport?
- Dowód → `./tools/check teren` uruchamia Chromium przez Playwright. Widoki 390 i 1440 px w `evidence/` pokazują ten sam stan startowy. Sprawdź również 320 i 768 px.

**Granice** — tylko demonstracja w przeglądarce. Bez prawdziwej lokalizacji, wysyłki, logowania, zewnętrznych usług i wdrożenia strony. Operacje GitHub i koszty API zgodnie ze zgodą właściciela.

## Próba wersji startowej

Na ekranie 390 px porównałem pełną mapę i zbliżenie przy tej samej wysokości 245 px, etykiecie 14 px i identycznej karcie. Pełny kadr pokazuje początek trasy, ale zwęża zakręty do małego fragmentu pod celem. Wybrałem zbliżenie. Pozwala odczytać ostatnie zakręty i odsuwa etykietę od kompasu kosztem widoczności początku trasy. Na 320 px wyłączyłem poboczną nazwę szczytu, która nachodziła na kompas. To obserwacja z renderów, bez badania z użytkownikami.

Do tej próby wystarczą lokalne fonty, Canvas do rzeźby terenu i SVG do trasy. Nie potrzeba usługi mapowej ani biblioteki animacji. Sprawdziłem również, że test odrzuca odblokowanie zapisu po jednej czynności. W kolejnej iteracji sprawdź przede wszystkim, czy przed przewinięciem strony wiadomo, co można zrobić z mapą i kartą.

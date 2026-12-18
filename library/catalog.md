# Biblioteka wspólna

Zacznij od potrzebnego efektu. W katalogu są zarówno gotowe przykłady, jak i źródła do sprawdzenia. Katalog projektu ma pierwszeństwo przy doborze. Identyfikatory muszą być jednoznaczne w obrębie tej pary katalogów.

| ID | Zasób | Status | Pochodzenie i prawa | Próba i granice |
|---|---|---|---|---|
| VIS-001 | [Porównanie dwóch obrazów](web/porownanie.html) | sprawdzony | Własny HTML, CSS i JS w repo | Chromium 156, 390 i 1440 px. Dwa zrzuty o zgodnych proporcjach, dotyk i klawisze Home/End działają, inne proporcje blokują suwak. Tylko obrazy statyczne, bez oceny ruchu. |
| MOT-001 | [Motion · animacje i gesty](https://github.com/motiondivision/motion) | kandydat | [MIT](https://github.com/motiondivision/motion/blob/main/LICENSE.md) | Pakiet motion. Wypróbuj przerwanie animacji i ograniczony ruch. Przy prostej zmianie stanu porównaj z CSS. |
| WEB-001 | [Radix Primitives · interfejs React](https://github.com/radix-ui/primitives) | kandydat | [MIT](https://github.com/radix-ui/primitives/blob/main/LICENSE) | Np. @radix-ui/react-dialog. Sprawdź Tab, Escape i powrót fokusu. Wymaga własnej stylistyki. |
| 3D-001 | [Three.js · rendering 3D](https://github.com/mrdoob/three.js) | kandydat | [MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE) | Pakiet three. Sprawdź docelowy model i czas klatki na telefonie. Silnik nie dostarcza modelu produktu ani praw do niego. |

## Jak dodać zasób

1. Materiał klienta, styl marki i zależności jednego projektu umieszczaj w `projects/<id>/library/`. Dla pierwszego wpisu skopiuj nagłówek tabeli do tamtejszego `catalog.md`. Dla zasobów wspólnych użyj odpowiedniego podkatalogu tutaj, np. `motion/`, `web/`, `3d/` lub `video/`. Nie kopiuj katalogów pakietów.
2. Jeden wiersz na zasób. Użyj unikalnego ID z wielkich liter ASCII i cyfr, np. `MOT-002`, oraz jednego odnośnika w kolumnie Zasób. Wskaż plik względem katalogu biblioteki lub publiczny URL HTTPS bez sekretów. Wpisz pochodzenie, prawa, wymagania, sposób sprawdzenia i ograniczenia. W komórkach pomijaj znak pionowej kreski.
3. Zacznij od statusu `kandydat`. Zewnętrzny link, także do modelu w magazynie, służy do odnalezienia zasobu. Do użycia zweryfikuj konkretną wersję i prawa. Zachowaj wymagane informacje licencyjne. Pakiety instaluj w projekcie z plikiem blokady wersji. Duże media trzymaj poza Git.
4. Status `sprawdzony` wymaga lokalnego pliku przykładu lub integracji, wykonanej próby, wyniku i warunków odtworzenia. Przy dużym zasobie wskaż lokalny test dostępności i zgodności z oczekiwaną wersją. Przy zmianie wersji powtórz próbę. Oznacz nietrafione rozwiązanie jako `wycofany` i podaj przyczynę.
5. Inspiracje opisuj osobno w `<dziedzina>/references/`. Do katalogu dodawaj rozwiązania wykonawcze. Współdziel je dopiero po potwierdzeniu przydatności poza pierwotnym projektem i sprawdzeniu praw.

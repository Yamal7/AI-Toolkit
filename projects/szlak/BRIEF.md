# Szlak · profil „Cicha Grań”

Turysta przegląda trasę na telefonie przed wyjściem. Chce szybko ustalić wysokość w wybranym miejscu i porównać ją z następnym odcinkiem. Dane są fikcyjne. Komponent nie służy do nawigacji.

**Punkt odniesienia** — statyczny profil pokazuje kształt grani. Żeby odczytać dokładną wysokość między liniami siatki, trzeba zgadywać.

**Wyróżnik** — palec lub klawisz przesuwa odczyt. Wypełnienie oddziela odcinek za znacznikiem od pozostałej trasy również bez rozróżniania kolorów. Stałe pozycje liczb ułatwiają porównywanie. Bez samoczynnego ruchu.

## Biblioteka

[Zasoby, warunki użycia i wyniki prób](library/catalog.md)

**Wymagane zasoby** — SZLAK-01, SZLAK-02, SZLAK-03

## Odbiór

- Start na grani → 6,0 km i 1860 m. Strzałka w prawo → 6,1 km i 1850 m. W lewo → powrót na grań.
- Początek i koniec → 840 i 920 m. Dotyk w ¼ wykresu lub przeciągnięcie tam uchwytu za jego dolną część → 3,0 km i 1200 m.
- Kontrast cyfr dystansu i wysokości względem jednolitego tła strony wynosi co najmniej 4,5∶1 w stanie początkowym.
- Na telefonie z ograniczonym ruchem wszystko działa bez animacji i przewijania w bok.
- [Test](check) wymaga Pythona 3, Playwright i Chromium. Zapisuje w `evidence/` dwa zrzuty do oceny.
- Poproś nowego odbiorcę o odczyt wysokości na 3 km bez instruktażu. Obserwuj, czy odkryje sterowanie i odróżni wybrany punkt od aktualnej pozycji GPS. Wynik badania pozostaje otwarty.

**Granice** — bez geolokalizacji, zewnętrznych usług, kont i publikacji.

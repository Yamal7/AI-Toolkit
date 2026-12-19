---
name: ocen-jakosc-wizualna
description: Porównaj rzeczywisty wygląd projektu z inspiracją, briefem lub poprzednią wersją. Użyj przy odbiorze interfejsu, grafiki, sceny 3D, filmu lub animacji i przed uznaniem efektu za gotowy.
---

# Odbiór wizualny

Dla stron najpierw sprawdź `projects/<id>/quality.json`. Dla nowego projektu na podstawie briefu ustal [profil i jedno zadanie](../../../quality/README.md) przed oceną. Zachowaj profil w obu wariantach. Użyj `./tools/score init PROFIL`, udokumentuj każdą czwórkę prób i porównaj arkusze przez `./tools/score compare A.json B.json`. Wskaż kryteria i brakujące dowody. Gdy nie ma badań użytkowników, pozostaw ich wyniki nieznane. W Pracowni ocenę punktową wykonuje osobny etap. Nie zmieniaj wag po obejrzeniu wyników.

1. **Ustal wzorzec.** Wskaż oczekiwany efekt dla odbiorcy i maksymalnie trzy cechy decydujące o jego jakości. Nazwij warunek dyskwalifikujący. Jeśli wzorzec jest niedostępny, oceń względem briefu i zaznacz brak porównania. Zachowaj celowe różnice wynikające z marki.
2. **Przygotuj dowody.** Porównaj A i B przy tej samej treści, skali, stanie i oświetleniu, o ile to możliwe. Zachowaj wyjściowe zrzuty przed ponownym testem. Obejrzyj oba obrazy w rozmiarze docelowym. Przy zgodnych proporcjach możesz użyć [lokalnego suwaka](../../../library/web/porownanie.html). Dla materiałów o różnych proporcjach zestaw je osobno bez rozciągania.
3. **Zbadaj główną ścieżkę.** Dla strony użyj telefonu lub emulacji i komputera. Sprawdź hierarchię, typografię, kadrowanie, kontrast, fokus, trudny stan i ograniczenie ruchu. Dla sceny sprawdź detale, światło, materiały oraz ciągłość przy obrocie. Dla filmu obejrzyj przebieg w normalnym tempie, potem kluczowe cięcia. Oceń rytm, tor kamery, spójność produktu i synchronizację z dostępnym dźwiękiem. Ze zdjęć nie wnioskuj o płynności.
4. **Opisz różnicę.** Wskaż ekran, stan, selektor lub czas, obserwację A i B, skutek dla użytkownika oraz priorytet poprawki. Oddziel pomiar od własnej oceny i badania z odbiorcą. Nie wyliczaj procentu podobieństwa bez zdefiniowanej miary.
5. **Powtórz próbę.** Przy zleconej realizacji popraw największą słabość, ponów tę samą próbę i uruchom `./tools/check <id>`. Sprawdź regresje. Jeśli wariant pogarsza wynik, zachowaj lepszą wersję. Przy samej recenzji podaj zalecenia bez edycji. Powtarzalną wadę przełóż na test, subiektywną różnicę na konkretne pytanie do odbiorcy.

**Raport** — podaj werdykt „spełnia”, „wymaga poprawy” lub „brak dowodu” dla każdej cechy. Dołącz dowody, najwyższy priorytet i informację, czego nie zweryfikowano. Niespełniony warunek konieczny blokuje akceptację, nawet jeśli pozostałe testy przeszły.

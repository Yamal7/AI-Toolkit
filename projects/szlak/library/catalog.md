# Szlak · zasoby lokalne

| ID | Zasób | Status | Pochodzenie i prawa | Próba i granice |
|---|---|---|---|---|
| SZLAK-01 | [Profil SVG z suwakiem](index.html) | sprawdzony | Własny przykład, fikcyjna trasa | HTML, fonty systemowe. W Chromium 156 test `./tools/check szlak` potwierdził dotyk, przeciąganie i klawiaturę. Przy wielu profilach rozdziel identyfikatory SVG. |
| SZLAK-02 | [Styl atlasu i ruch znacznika](profile.css) | sprawdzony | Własny CSS | Zrzuty przy 390 i 1440 px, brak przejścia przy ograniczeniu ruchu na telefonie. Sprawdzono w tej samej próbie. |
| SZLAK-03 | [Sterowanie i interpolacja](profile.js) | sprawdzony | Własny JS i dane demonstracyjne | Test jak wyżej. 6,1 km daje 1850 m. Próbki co 200 m, krok 100 m, trasa 12 km. Przy innych danych przelicz skalę. |

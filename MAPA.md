# Mapa AI-Toolkit

[Struktura](#struktura) · [Przebieg pracy](#przebieg-pracy) · [Źródła](#źródła) · [Integracje](#integracje)

| Chcę… | Otwieram |
|---|---|
| Sprawdzić środowisko i zgody | [Diagnostyka](tools/doctor) · [Autonomia](integrations/README.md#autonomia) · [Zasady](integrations/permissions.yaml) |
| Zacząć projekt | [Szablon](projects/_start/BRIEF.md) · [Szlak](projects/szlak/BRIEF.md) · [Teren](projects/teren/BRIEF.md) |
| Pokazać wzór | [Analiza inspiracji](.agents/skills/analizuj-inspiracje/SKILL.md) |
| Dobrać komponent | [Audyt](.agents/skills/dobierz-zasoby/SKILL.md) · [Katalog](library/catalog.md) |
| Wybrać wersję | [Próba A/B](.agents/skills/porownaj-warianty/SKILL.md) · [Suwak](library/web/porownanie.html) |
| Ocenić stronę według celu | [Profile i kalibracja](quality/README.md) · [Kryteria](quality/rubric.json) · [Punktacja](tools/score) |
| Odebrać wynik | [Ocena wizualna](.agents/skills/ocen-jakosc-wizualna/SKILL.md) · [Testy](tools/check) |
| Przekazać uwagi | [Analiza uwag](.agents/skills/analizuj-uwagi/SKILL.md) |
| Zlecić z telefonu | [Instrukcja](README.md#co-zlecić-z-telefonu) · [Pracownia](.github/workflows/pracownia.yml) |

## Struktura

`+` kierunek rozwoju · `~` powstaje w trakcie pracy · pozostałe są w repo

```text
AI-Toolkit/
├─ MAPA.md · README.md
├─ AGENTS.md · CLAUDE.md
├─ .agents/skills/
│  └─ <nazwa>/SKILL.md
├─ integrations/
│  ├─ README.md
│  └─ permissions.yaml
├─ library/               wspólne
│  ├─ catalog.md
│  ├─ sources.md
│  ├─ web/porownanie.html
│  ├─ motion/                    +
│  ├─ 3d/                        +
│  ├─ video/                     +
│  ├─ graphics/                  +
│  └─ <dziedzina>/references/    +
├─ quality/             rubric.json · examples.json · jury.json · README.md
├─ tools/
│  ├─ score · quality.py
│  ├─ browser.py · pracownia.py
│  ├─ doctor
│  ├─ zasoby
│  └─ check
├─ tests/biblioteka.py · pracownia.py · ocena.py
├─ .githooks/pre-push
├─ .github/workflows/
│  ├─ pracownia.yml
│  └─ runda.yml
├─ evals/                        +
│  ├─ tasks/                     +
│  └─ results/                   +
└─ projects/
   ├─ _start/BRIEF.md
   ├─ teren/            demo zlecenia bez zasięgu · BRIEF.md, library/, check
   └─ szlak/            przykład
      ├─ BRIEF.md
      ├─ library/
      │  ├─ catalog.md
      │  ├─ index.html
      │  ├─ profile.css
      │  └─ profile.js
      ├─ check
      ├─ evidence/               ~
      └─ STAN.md                 ~
```

[Zasady AI](AGENTS.md) · [Katalog projektu](projects/szlak/library/catalog.md) · [Wyszukiwarka](tools/zasoby) · [Test projektu](projects/szlak/check)

## Przebieg pracy

```mermaid
flowchart TD
    A["Brief i inspiracje"] --> P["Diagnostyka i zakres zgody"]
    P --> B["Dobór zasobów i próba"]
    B --> C{"Działa?"}
    C -->|Nie| D["Źródła i metoda dostępu"]
    D --> J{"Pozostał czas i nowa opcja?"}
    J -->|Tak| B
    J -->|Nie| K["Opisz brak i kontynuuj niezależne prace"]
    C -->|Tak| E["Realizacja"]
    E --> F["Testy i ocena wyglądu"]
    F -->|Błąd| G["Poprawka"]
    G --> F
    F -->|OK| H["Twój odbiór"]
    H --> I["Uwagi i wnioski"]
    I -.-> B
```

**Lokalnie** · `./tools/doctor --web` → `./tools/zasoby szlak` → `./tools/check szlak` → `evidence/`

**GitHub** · [Pracownia](README.md#github-actions-bez-włączonego-komputera) → zgoda na API → propozycja → niezależny test → ocena obrazów i wnioski → [decyzja](README.md#jak-czytać-wynik)

Poprawa → opcjonalny szkic · Wątpliwość → decyzja człowieka · Regresja → maks. jedna dodatkowa runda za zgodą · Awaria → diagnostyka

## Źródła

[Projekt](projects/szlak/library/catalog.md) → [Katalog wspólny](library/catalog.md) → [Źródła zewnętrzne](library/sources.md)

[Inspiracje](library/sources.md#inspiracje) · [Komponenty](library/sources.md#komponenty) · [Ruch i wideo](library/sources.md#ruch-i-wideo) · [3D](library/sources.md#3d) · [Typografia](library/sources.md#typografia) · [Jakość](library/sources.md#jakość) · [Repozytoria](library/sources.md#repozytoria)

Testy bez modelu · push na main, pull request lub ręczne uruchomienie z pustym zadaniem.

## Integracje

[W repozytorium](integrations/README.md#w-repozytorium) · [MCP, CLI i alternatywy](integrations/README.md#wybór-narzędzia) · [Konfiguracja i próba](integrations/README.md#konfiguracja-i-próba)

[Wróć na górę](#mapa-ai-toolkit) · [Pełna instrukcja](README.md)

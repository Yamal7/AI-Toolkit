# Jak uzyskać dostęp

[Mapa](../MAPA.md) · [Źródła](../library/sources.md) · [Dobór zasobów](../.agents/skills/dobierz-zasoby/SKILL.md)

## W repozytorium

[Playwright](../projects/szlak/check) · [Hook Git](../.githooks/pre-push) do włączenia · [GitHub Actions + Codex](../.github/workflows/pracownia.yml) · [odbiór i koszty](../README.md#odbiór-z-telefonu)

## Wybór narzędzia

To opcje do sprawdzenia w bieżącej sesji. Do powtarzalnych testów użyj skryptu projektu. MCP pozwala agentowi korzystać z funkcji udostępnionych przez serwer. Do publicznego źródła często wystarczy przeglądarka.

| Potrzeba | Integracja i minimalny zakres | Alternatywa |
|---|---|---|
| Kod i zgłoszenia | [GitHub MCP](https://github.com/github/github-mcp-server) · odczyt wybranego repo | Git, [Issues](https://github.com/features/issues) |
| Dokumentacja wersji | [Context7](https://github.com/upstash/context7) · publiczne zapytanie | Dokumentacja wydania |
| Widoki i interakcje | [Playwright MCP](https://github.com/microsoft/playwright-mcp) · sesja testowa | Lokalny Playwright |
| Wydajność | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) · profil testowy | Lighthouse |
| Projekt graficzny | [Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) · odczyt pliku | Eksport projektu |
| Komponenty | [shadcn MCP](https://ui.shadcn.com/docs/mcp) · odczyt rejestru | Dokumentacja lub CLI |
| Zadania | [Linear MCP](https://linear.app/docs/mcp) · odczyt zadania | [Linear i GitHub](https://linear.app/integrations/github) |
| Duże pliki | [Google Drive](https://drive.google.com/) · wskazany plik | Lokalny zasób |
| Podgląd strony | [Vercel MCP](https://vercel.com/docs/mcp) · odczyt stanu wdrożenia | [Integracja GitHub](https://vercel.com/docs/git/vercel-for-github) |
| Dane i konta | [Supabase MCP](https://supabase.com/docs/guides/getting-started/mcp) · odczyt projektu testowego | Lokalna baza testowa |
| Błędy | [Sentry MCP](https://docs.sentry.io/product/sentry-mcp/) · odczyt zgłoszenia | [Integracja GitHub](https://sentry.io/integrations/github/) |

Opcjonalnie do wyszukiwania publicznych materiałów — [Exa](https://github.com/exa-labs/exa-mcp-server) i [Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server). Do pracy na kopii sceny 3D — społecznościowy [Blender MCP](https://github.com/ahujasid/blender-mcp). Sprawdź wydawcę, koszty i możliwość wykonywania kodu przed podłączeniem.

## Konfiguracja i próba

1. Sprawdź dostępne narzędzia klienta AI i wybierz potrzebną operację. Przy braku integracji skorzystaj z dostępnej alternatywy w tych samych granicach uprawnień.
2. Przy konfiguracji skorzystaj z instrukcji wydawcy. Zweryfikuj adres serwera lub wersję lokalnego pakietu. Ogranicz dostęp do potrzebnego projektu. Użyj OAuth lub magazynu sekretów klienta. W repo zapisuj tylko nazwy zmiennych, bez tokenów, ciasteczek i prywatnych adresów z kluczem.
3. Potwierdź dostęp odczytem znanego obiektu, np. tytułu wskazanego zadania. Zapisz metodę, wynik i ograniczenia bez danych poufnych. Powtórz próbę osobno w CI, jeśli tam ma działać zadanie.
4. Przed automatyzacją sprawdź skutki zapisu, w tym wdrożenia uruchamiane przez push lub PR. Przestrzegaj [zasad pracy bez nadzoru](../AGENTS.md#praca-bez-nadzoru).

## Autonomia

[Zasady](permissions.yaml) dotyczą pracy agenta w zakresie zlecenia. Plik używa składni JSON zgodnej z YAML 1.2, dzięki czemu wystarcza standardowy Python. Zachowaj podwójne cudzysłowy i unikalne nazwy czynności. Ograniczenia techniczne ustaw w kliencie, kontach usług i środowisku wykonawczym. Diagnostyka tylko odczytuje zasady.

| Polecenie z korzenia repo | Wynik |
|---|---|
| `./tools/doctor` | Programy w PATH i pakiet Playwright. Braki opcjonalne są informacyjne. |
| `./tools/doctor --require blender ffmpeg` | Kod 1 przy braku wymaganego programu. Obecność pliku nie potwierdza działania. |
| `./tools/doctor --web` | Próba lokalnej strony w Chromium przez Playwright dla Pythona. Kod 1 przy błędzie próby. |
| `./tools/doctor --action install_mcp_server` | Zwraca zasadę. Kody wyjścia — 0 allow, 1 ask, 3 deny. Kod 2 oznacza błąd argumentów lub zasad. |

1. Rozłóż operację na skutki. Przy zbiegu zasad stosuj kolejno `deny`, `ask`, `allow`. Nieznana czynność daje `ask`. Przy błędzie odczytu wstrzymaj zależny krok. Nie zmieniaj zasad, żeby obejść blokadę.
2. **allow** — działaj w ramach zlecenia. Przy instalacji sprawdź wydawcę, wersję, licencję, zależności i skrypty instalacyjne. Użyj izolacji bez sekretów, menedżera projektu i pliku blokady wersji. Przejrzyj diff i powtórz test. Po porażce wycofaj tylko własne nieudane zmiany.
3. **ask** — uwzględnij zgodę już udzieloną dla danej operacji, danych i kosztu. W razie braku zgody podaj w rozmowie cel, zakres dostępu, koszt, alternatywę i rekomendację. Wykonaj niezależne kroki. Brak odpowiedzi nie oznacza zgody.
4. **deny** — pomiń operację i wybierz bezpieczną alternatywę. Zmiana MCP na terminal lub sterowanie pulpitem nie zmienia reguły.

### Przykład podłączenia MCP

Gdy do odczytu projektu potrzebny jest nowy serwer, sprawdź `install_mcp_server`, `connect_external_service` oraz odpowiednio `access_private_data`. Po zgodzie wykonaj [konfigurację i próbę](#konfiguracja-i-próba) w docelowym kliencie. Zachowaj możliwość cofnięcia konfiguracji. Jeśli klient wymaga OAuth, restartu lub ręcznej aktywacji, zapisz ten krok w projekcie. Obecność CLI i wpisu konfiguracyjnego nie potwierdza połączenia.

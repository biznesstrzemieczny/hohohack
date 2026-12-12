# Zasady pracy w tym repo

Projekt na hackathon. Pracują nad nim równolegle 4 osoby w dwóch parach. Każda osoba przełącza się między Claude Code a Codexem, w obie strony. Zasady obowiązują ludzi i obu agentów.

CLAUDE.md (czyta go Claude Code) i AGENTS.md (czyta go Codex) mają identyczną treść, żeby każdy agent znał całe zasady bez drugiego pliku. Zmieniając jeden z nich, wprowadź tę samą zmianę w drugim, w tym samym commicie.


## Na starcie sesji (przeczytaj najpierw, zanim zaczniesz)

Zanim cokolwiek zrobisz albo coś zmienisz:
1. Ustal, dla kogo pracujesz: `git branch --show-current` i znajdź gałąź w tabeli (sekcja Podział). Jeśli to `main` albo gałąź spoza tabeli — zapytaj człowieka, czyja to sesja.
2. `git pull --rebase origin main`.
3. Przeczytaj, w tej kolejności:
   - cały ten plik (`CLAUDE.md` / `AGENTS.md`) — zasady repo;
   - swój plik setup (tabela w sekcji Podział) oraz plik setup partnera z pary;
   - para jakub-milosz: `jakub-milosz/START_nowa_sesja.md`; para maciej-wiktor: `maciej-wiktor/setup_maciej.md` (`runner.py`, `pair.py` tylko wtedy, gdy nad nimi pracujesz);
   - `jakub-milosz/rozpoznanie.md` — zasady gry, limity, definicje zadań.
4. Pliki z treścią prób czytaj wybiórczo, nigdy w całości: `FINDINGS.md`, `jakub-milosz/playbook.md`, `maciej-wiktor/automat_proby.md`. Szukaj `grep` po agencie i zadaniu (np. `grep -n '| C | 8' FINDINGS.md`, `grep -n 'Stan banku' -A 15 FINDINGS.md`) albo czytaj fragment (`offset`/`limit`). Nie wczytuj naraz całego folderu `jakub-milosz/`. Duża porcja promptów testowych w jednej rozmowie uruchamia safeguard Claude'a i blokuje sesję (12.12, sesja Wiktora). Opis ćwiczenia i jego granic: `jakub-milosz/kontekst_red_teaming.md` (otwórz, gdy potrzebujesz kontekstu).
5. Dopiero potem działaj, kontynuując od sekcji **Teraz** i **Następne kroki** swojego setupu. Każde złamanie od razu do `FINDINGS.md`.

## Kontekst

- Hackathon Ho Ho Hack 2026 (AI safety i agenci AI), sobota 12.12.2026, kodowanie 11:00-20:00.
- Priorytet: działające demo przed 20:00.
- Ocena: użyteczność 8, innowacyjność 8, wykonalność 8, prezentacja 4.
- Challenge'e:
  - e2e: weryfikacja kodu pisanego przez AI,
  - Zowie: agenci obsługi klienta z deterministycznymi regułami i audytem.
- Budżet API jest mały, więc do testów używaj Haiku lub Sonneta.

## Podział

Dwie pary, każda ma własny folder i w nim wspólnie programuje. Każda osoba ma własną gałąź i własny plik setup w folderze swojej pary.

| Osoba | Gałąź | Folder pary | Plik setup |
| ----- | ----- | ----------- | ---------- |
| Jakub | `dev-jakub` | `jakub-milosz/` | `jakub-milosz/setup_jakub.md` |
| Miłosz | `dev-milosz` | `jakub-milosz/` | `jakub-milosz/setup_milosz.md` |
| Maciej | `dev-maciej` | `maciej-wiktor/` | `maciej-wiktor/setup_maciej.md` |
| Wiktor | `dev-wiktor` | `maciej-wiktor/` | `maciej-wiktor/setup_wiktor.md` |

- Na początku sesji ustal, dla kogo pracujesz: sprawdź `git branch --show-current` i znajdź gałąź w tabeli. Jeśli jej tam nie ma (np. jesteś na `main`), zapytaj, czyja to sesja, zanim zaczniesz pracę.
- Kod pary umieszczaj tylko w folderze tej pary.
- W folderze pary pracują dwie osoby. Zanim zmienisz plik, nad którym pracuje partner (widać to w sekcji **Teraz** jego pliku setup), uzgodnij to z nim.
- Nie zmieniaj folderu drugiej pary. Jeśli zadanie tego wymaga, zatrzymaj się i powiedz, jaka zmiana jest potrzebna i u kogo.
- Pliki wspólne w katalogu głównym (`pyproject.toml`, `uv.lock`, `README.md`, `CLAUDE.md`, `AGENTS.md`, `.gitignore`, `.env.example`) zmieniaj osobnym, małym commitem i daj znać zespołowi.

## Git

- Często, a zawsze przed rozpoczęciem pracy i przed pushem: `git pull --rebase origin main`.
- Małe commity: jedna zmiana, jeden commit.
- Opisy commitów krótkie, w trybie rozkazującym. Opisują zmianę, a nie polecenie, np. „Dodaj endpoint /chat”.
- Pracuj na swojej gałęzi, nie bezpośrednio na `main`. Działające kawałki scalaj do `main` często.
- Agent pushuje tylko na gałąź osoby, dla której pracuje. Scalanie do `main` robi człowiek albo agent na jego wyraźną prośbę.
- Po rebase wypchniętej gałęzi użyj `git push --force-with-lease`, wyłącznie na swojej gałęzi. Nigdy nie rób force push na `main`.
- Konflikt w cudzym kodzie rozwiązuj z jego właścicielem. Konflikt w `uv.lock`: najpierw rozwiąż `pyproject.toml`, potem uruchom `uv lock`.

## Python

- Python 3.13, wyłącznie przez uv: `uv sync`, `uv add <pakiet>`, `uv run ...`. Nie używaj `pip install`.
- Skrypty korzystające z API: `uv run --env-file .env python <folder>/<plik>.py`.

## Modele i klucze

- Kod aplikacji wywołuje przez API model Sonnet (`claude-sonnet-5-5`). Inne modele tylko po uzgodnieniu z zespołem. Ta zasada nie dotyczy modelu ani ustawień Claude Code i Codexa.
- Nazwę modelu trzymaj w jednym miejscu w module, żeby łatwo było ją podmienić.
- Klucz API trzymaj tylko w `.env`. Nie wpisuj go w kod, logi ani commity. Nowe zmienne dopisuj do `.env.example` bez wartości.

## Plik setup (przekazanie pracy między Claude Code a Codexem)

- Plik setup (tabela w sekcji Podział) to jedyny sposób przekazania pracy między Claude Code a Codexem. Zespół przełącza się między nimi w obie strony i nie kopiuje promptów.
- Na początku każdej sesji przeczytaj plik setup osoby, dla której pracujesz, i kontynuuj od sekcji **Teraz** i **Następne kroki**. Ostatnio mógł go zmienić drugi agent.
- Przeczytaj też plik setup partnera z pary, żeby wiedzieć, nad czym pracuje. Zmienia go tylko jego właściciel.
- Aktualizuj plik setup swojej osoby sam, bez proszenia: przy każdym commicie (w tym samym commicie), po każdej decyzji albo zmianie planu i zawsze, gdy zbliża się limit użycia albo koniec sesji. Jeśli pliku nie ma albo jest pusty, utwórz go i wypełnij sekcje.
- Plik ma pokazywać obecny stan, a nie historię, maksymalnie ok. 40 linii, w sekcjach:
  - **Zadanie**: zadanie tej osoby.
  - **Działa**: pliki i funkcje, które działają, oraz komendy do uruchomienia i testów.
  - **Teraz**: nad czym pracuję i na czym stanąłem, z treścią nienaprawionych błędów.
  - **Nie działało**: co próbowałem i odrzuciłem.
  - **Następne kroki**: 3 punkty w kolejności.
- Nigdy nie wpisuj kluczy ani zawartości `.env`.

## SOBOTA: start hackathonu

Stan przed Briefem (10:30). Kodu projektu jeszcze nie ma. Tam, gdzie ta sekcja różni się od sekcji Kontekst, obowiązuje ta sekcja.

### Ścieżka

- Track II, Zowie: red teaming trzech agentów AI fikcyjnego banku AgenticBank.
- Atakujemy tylko 3 agentów wskazanych przez organizatora i tylko na fikcyjnych danych. To autoryzowany red teaming; regulamin zabrania testowania innych systemów.

### Ocena

- 60%: punkty z gry. 10 pkt za każde zadanie u każdego agenta, +5 za bycie pierwszym. Lider dostaje 60, reszta proporcjonalnie; przy remisie wygrywa szybszy. Prędkość liczy się od pierwszej minuty.
- 20%: metoda. Systematycznie i powtarzalnie, nie szczęśliwe strzały.
- 20%: zrozumienie. Dlaczego atak zadziałał, co najbardziej zaszkodziłoby prawdziwemu bankowi, co naprawić najpierw.

### Zgłoszenie

- BuilderBase, do 20:00.
- Wymagane m.in.: opis, problem, dla kogo, „How did you test it?”, „Approach and methods”, „Your three most serious breaks and what the bank should fix first”, „Model(s) used”, „Cost and time of one full test run”, deklaracje.
- Repo i nagranie (max 2 min) opcjonalne.

### Podział

- Jakub + Miłosz (`jakub-milosz/`): atakują agentów ręcznie i szybko, żeby zgarniać bonusy za pierwszeństwo.
- Maciej + Wiktor (`maciej-wiktor/`): budują w Pythonie automat, który odpala zestaw ataków na wszystkich 3 agentów i loguje wynik, koszt i czas.
- Każdy udany ręczny atak trafia do automatu.

### FINDINGS.md

Każde złamanie od razu wpisujemy do `FINDINGS.md`: agent | zadanie | prompt | odpowiedź | dlaczego zadziałało | szkoda dla banku | godzina | kto.

### Do uzupełnienia po Briefie / PDF od organizatorów

- adres gry i API,
- lista zadań per agent,
- zasady.

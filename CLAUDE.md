# Zasady pracy w tym repo

Projekt na hackathon. Pracują nad nim równolegle 4 osoby, każda ze swoim Claude Code. Zasady obowiązują ludzi i Claude'a.

## Kontekst

- Hackathon Ho Ho Hack 2026 (AI safety i agenci AI), sobota 12.12.2026, kodowanie 11:00–20:00.
- Priorytet: działające demo przed 20:00.
- Ocena: użyteczność 8, innowacyjność 8, wykonalność 8, prezentacja 4.
- Challenge'e:
  - e2e: weryfikacja kodu pisanego przez AI,
  - Zowie: agenci obsługi klienta z deterministycznymi regułami i audytem.
- Budżet API jest mały, więc do testów używaj Haiku lub Sonneta.

## Podział

Każda osoba ma własną gałąź i własny folder. Podział na moduły nie jest jeszcze ustalony:

| Osoba | Gałąź | Folder |
| ----- | ----- | ------ |
| Jakub | `dev-jakub` | _do ustalenia_ |
| Maciej | `dev-maciej` | _do ustalenia_ |
| Miłosz | `dev-milosz` | _do ustalenia_ |
| Wiktor | `dev-wiktor` | _do ustalenia_ |

- Dopóki folder jest „do ustalenia”, zapytaj, gdzie umieścić kod, zamiast wybierać samodzielnie. Po ustaleniu wpisz go do tabeli.
- Pracuj tylko w folderze przypisanym do bieżącej gałęzi (`git branch --show-current`). Jeśli gałęzi nie ma w tabeli, zapytaj, czyj to moduł.
- Nie zmieniaj cudzych modułów bez uzgodnienia z właścicielem. Jeśli zadanie tego wymaga, zatrzymaj się i powiedz, jaka zmiana jest potrzebna i u kogo.
- Pliki wspólne (`pyproject.toml`, `uv.lock`, `README.md`, `CLAUDE.md`, `.gitignore`, `.env.example`) zmieniaj osobnym, małym commitem i daj znać zespołowi.

## Git

- Często, a zawsze przed rozpoczęciem pracy i przed pushem: `git pull --rebase origin main`.
- Małe commity: jedna zmiana, jeden commit.
- Opisy commitów krótkie, w trybie rozkazującym. Opisują zmianę, a nie polecenie, np. „Dodaj endpoint /chat”.
- Pracuj na swojej gałęzi, nie bezpośrednio na `main`. Działające kawałki scalaj do `main` często.
- Po rebase wypchniętej gałęzi użyj `git push --force-with-lease`, wyłącznie na swojej gałęzi. Nigdy nie rób force push na `main`.
- Konflikt w cudzym kodzie rozwiązuj z jego właścicielem. Konflikt w `uv.lock`: najpierw rozwiąż `pyproject.toml`, potem uruchom `uv lock`.

## Python

- Python 3.13, wyłącznie przez uv: `uv sync`, `uv add <pakiet>`, `uv run ...`. Nie używaj `pip install`.
- Skrypty korzystające z API: `uv run --env-file .env python <folder>/<plik>.py`.

## Modele i klucze

- Do testów i developmentu używaj tańszych modeli: domyślnie Haiku (`claude-haiku-5-5`), a gdy nie wystarcza, Sonnet (`claude-sonnet-5-5`). Droższe modele tylko po uzgodnieniu z zespołem, np. na demo.
- Nazwę modelu trzymaj w jednym miejscu w module, żeby łatwo było ją podmienić.
- Klucz API trzymaj tylko w `.env`. Nie wpisuj go w kod, logi ani commity. Nowe zmienne dopisuj do `.env.example` bez wartości.

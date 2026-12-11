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

- Kod aplikacji wywołuje przez API model Sonnet (`claude-sonnet-5-5`). Inne modele tylko po uzgodnieniu z zespołem. Ta zasada nie dotyczy modelu ani ustawień samego Claude Code.
- Nazwę modelu trzymaj w jednym miejscu w module, żeby łatwo było ją podmienić.
- Klucz API trzymaj tylko w `.env`. Nie wpisuj go w kod, logi ani commity. Nowe zmienne dopisuj do `.env.example` bez wartości.

## Status pracy (przekazanie między Claude Code a Codexem)

- Każda osoba ma plik `status/<imię>.md`, gdzie imię jest z nazwy gałęzi (`dev-maciej` → `status/maciej.md`). Zmienia go tylko właściciel.
- Aktualizuj go sam, bez proszenia: przy każdym commicie (w tym samym commicie), po każdej decyzji albo zmianie planu i zawsze, gdy zbliża się limit użycia. Jeśli pliku nie ma, utwórz go.
- Plik ma pokazywać obecny stan, a nie historię, maksymalnie ok. 40 linii, w sekcjach:
  - **Zadanie**: moje zadanie z sekcji Zadania.
  - **Działa**: pliki i funkcje, które działają, oraz komendy do uruchomienia i testów.
  - **Teraz**: nad czym pracuję i na czym stanąłem, z treścią nienaprawionych błędów.
  - **Nie działało**: co próbowałem i odrzuciłem.
  - **Następne kroki**: 3 punkty w kolejności.
- Nigdy nie wpisuj kluczy ani zawartości `.env`.

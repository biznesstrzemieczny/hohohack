# hohohack

Szkielet projektu na hackathon: Python 3.13, [uv](https://docs.astral.sh/uv/), `anthropic`, `claude-agent-sdk`, `mcp[cli]`.

## Uruchomienie

1. Zainstaluj uv, jeśli go nie masz: `brew install uv` (macOS) lub według [instrukcji](https://docs.astral.sh/uv/getting-started/installation/).
2. Pobierz repo i zainstaluj zależności (uv sam pobierze Pythona 3.13):

   ```bash
   git clone https://github.com/biznesstrzemieczny/hohohack.git
   cd hohohack
   uv sync
   ```

3. Utwórz `.env` i wpisz w nim swój klucz API:

   ```bash
   cp .env.example .env
   ```

4. Sprawdź, czy zależności działają:

   ```bash
   uv run python -c "import anthropic, claude_agent_sdk, mcp; print('OK')"
   ```

## Na co dzień

```bash
uv run --env-file .env python <folder>/<plik>.py   # uruchom skrypt z kluczem z .env
uv add <pakiet>                                    # dodaj zależność
uv sync                                            # po każdym pullu, który zmienił uv.lock
```

`.env` nie ładuje się sam, stąd `--env-file .env`. Pliku `.env` nigdy nie commitujemy.

Zasady pracy zespołu (gałęzie, foldery, commity, modele) są w [CLAUDE.md](CLAUDE.md).

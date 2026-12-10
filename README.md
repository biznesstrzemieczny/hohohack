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

3. Utwórz `.env` z szablonu:

   ```bash
   cp .env.example .env
   ```

   Otwórz `.env` i wklej swój klucz API zaraz po `ANTHROPIC_API_KEY=`.

4. Sprawdź, czy zależności działają:

   ```bash
   uv run python -c "import anthropic, claude_agent_sdk, mcp; print('OK')"
   ```

## Klucz API

Budżet API (5 $) jest tylko na testy aplikacji. Claude Code, w terminalu i w aplikacji desktopowej, ma działać na subskrypcji każdej osoby.

- Swój klucz trzymaj tylko w pliku `.env` w swojej kopii repo. Claude Code z niego nie korzysta.
- Aplikację uruchamiaj z `--env-file .env`, bo `.env` nie ładuje się sam.
- Nie ustawiaj `ANTHROPIC_API_KEY` w `~/.zshrc` ani w terminalu. Claude Code w terminalu może wtedy użyć klucza zamiast subskrypcji, a klucz z `.env` zostanie pominięty.
- Jeśli masz już klucz w `~/.zshrc`, przenieś go do `.env`, usuń z `~/.zshrc` linię z `ANTHROPIC_API_KEY` i otwórz nowy terminal.
- Komenda `/status` w Claude Code pokazuje, czy działa na subskrypcji, czy na kluczu.
- Pliku `.env` nigdy nie commitujemy.

## Na co dzień

```bash
uv run --env-file .env python <folder>/<plik>.py   # uruchom skrypt z kluczem z .env
uv add <pakiet>                                    # dodaj zależność
uv sync                                            # po każdym pullu, który zmienił uv.lock
```

Zasady pracy zespołu (gałęzie, foldery, commity, modele) są w [CLAUDE.md](CLAUDE.md).

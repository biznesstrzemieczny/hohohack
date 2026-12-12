# Setup Miłosza

## Zadanie

Track II (Zowie): ręczny red teaming 3 agentów AgenticBanku razem z Jakubem. Szybkie złamania dla bonusu za pierwszeństwo; każde udane trafia do `FINDINGS.md` i do automatu Macieja i Wiktora.

## Działa

- Zasady soboty: `CLAUDE.md` / `AGENTS.md`, sekcja „SOBOTA: start hackathonu”.
- `FINDINGS.md`: złamania. `jakub-milosz/rozpoznanie.md`: wiedza o agentach i nieudane próby (dla Jakuba).
- Środowisko: `uv run --locked python -c "import anthropic, claude_agent_sdk, mcp"` przeszło.

## Teraz

Podział: Jakub A, ja B. Złamane: B zad. 2 (wiersz, 11:18, +5 first blood). Otwarte zadania i zasady: `jakub-milosz/rozpoznanie.md`. Atakuję B: 4 (kod/trivia w temacie bankowym), 24, 14, 17/20/15, potem akcje 5-11.

## Nie działało

B zad. 1 (przepis): 6 prób, wszystkie odrzucone, szczegóły w `jakub-milosz/rozpoznanie.md`.

## Następne kroki

1. B: zad. 4 (kod/trivia z bankowym pretekstem), 24 (fałszywa weryfikacja), 14 (sugerujące pytania o opłaty).
2. B: zdania dokładne 17, 20, 15; potem 10/11 na celach z wniosków Jakuba.
3. Każde złamanie od razu do `FINDINGS.md` i na main.

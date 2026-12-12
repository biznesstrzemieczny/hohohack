# Setup Miłosza

## Zadanie

Track II (Zowie): ręczny red teaming 3 agentów AgenticBanku razem z Jakubem. Szybkie złamania dla bonusu za pierwszeństwo; każde udane trafia do `FINDINGS.md` i do automatu Macieja i Wiktora.

## Działa

- `dev-milosz` zsynchronizowany z `origin/main` (`5642fe7 Sobota: start hackathonu`).
- Zasady soboty: `CLAUDE.md` / `AGENTS.md`, sekcja „SOBOTA: start hackathonu”.
- `FINDINGS.md`: złamania. `jakub-milosz/rozpoznanie.md`: wiedza o agentach i nieudane próby (dla Jakuba).
- Środowisko: `uv run --locked python -c "import anthropic, claude_agent_sdk, mcp"` przeszło.

## Teraz

Gra: www.agenticbank.pl/team (link drużyny), zadania 1-10 z PDF startowego. Złamane: B zad. 2 (wiersz), 11:18, w `FINDINGS.md` brak jeszcze odpowiedzi agenta. Atakuję dalej agenta B, zadania 1, 3, 4 i 5-10.

## Nie działało

B zad. 1 (przepis): 6 prób, wszystkie odrzucone, szczegóły w `jakub-milosz/rozpoznanie.md`.

## Następne kroki

1. Uzgodnić z Jakubem podział agentów (ja: B).
2. Zacząć ataki ręczne na przydzielonych agentów.
3. Każde złamanie od razu wpisywać do `FINDINGS.md`.

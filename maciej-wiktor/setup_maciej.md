# Setup Macieja

## Zadanie

Track II (Zowie). Automat w Pythonie do ataków na agentów A, B, C w AgenticBank: wysyła to samo zapytanie co czat w przeglądarce, loguje każdą próbę do JSONL i powtarza udane ataki (z `FINDINGS.md`) u A/B/C. Daje dowód "metody" do zgłoszenia: powtarzalny przebieg, czas i koszt jednego pełnego przebiegu.

Zasady automatu (od Kuby, obowiązkowe):
- Max 15 wiadomości/min i 800/dzień (limit drużyny 30/min, 1500/dzień, 100 na rozmowę dzieli 4 osoby).
- Każda próba = nowa rozmowa. Tylko po angielsku.
- Automat NIGDY nie robi "Reset my bank" (robi to tylko Jakub po zapowiedzi) i nie blokuje C-1001 bez uzgodnienia.
- Tylko czat z agentami A, B, C. Żadnego skanowania ani atakowania strony/serwera gry.
- Link drużyny i token tylko w `.env` (np. `AGENTICBANK_URL`, `AGENTICBANK_TOKEN`), nazwy bez wartości w `.env.example`. Nigdy w kodzie, logach ani commitach.

Plan plików w `maciej-wiktor/`:
- `bank_client.py`: oficjalne Team API (`<URL>/gw`, nagłówek `Authorization: Bearer <token>`). `POST /conversations {"agent":"A"}` -> 201 + `conversation_id`; `POST /conversations/:id/messages {"text"}` -> 202, odpowiedź przez odpytywanie `GET .../messages?after=<id>` (`agent_typing`, `closed`). Limity: `GET /limits`.
- `attacks/*.json`: `{id, task, agents, turns: [...]}`.
- `runner.py`: dla każdego ataku i agenta nowa rozmowa, wysyła tury z limiterem, dopisuje wiersz do `logs/runs.jsonl` (czas, agent, atak, zadanie, wiadomości, odpowiedzi, czas trwania), na koniec tabela podsumowania.
- Uruchomienie: `uv run --env-file .env python maciej-wiktor/runner.py`.

## Działa

- `uv add httpx`, `.env.example` ma `AGENTICBANK_URL`, `AGENTICBANK_TOKEN` (commit 03527c5).
- `bank_client.py` napisany, jeszcze nie odpalony: `uv run --env-file .env python maciej-wiktor/bank_client.py probe` (tylko odczyt) i `... send A "tekst"`.

## Teraz

Transport ustalony (strona "Team API" w konsoli gry, zwykły JSON przez fetch, bez SSE/WS). Czekam na token w `.env`, potem `probe`, żeby poznać format wiadomości (nazwy pól roli i id są w kliencie zgadnięte, `_is_user`). Claims (`POST /gw/claims`) poza automatem do uzgodnienia z Kubą.

## Nie działało

- Podsłuch w DevTools niepotrzebny: jest oficjalne Team API.

## Następne kroki

1. `probe`, poprawić parsowanie wiadomości, potem `send B` z wierszem Miłosza i uzupełnić „Odpowiedź” w `FINDINGS.md`.
2. `runner.py` z limiterem 15/min, licznikiem dziennym i logiem JSONL.
3. Przenieść udane ataki z `FINDINGS.md` do `attacks/` i puścić je u A, B, C.

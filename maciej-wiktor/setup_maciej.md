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
- `bank_client.py`: nowa rozmowa z agentem, wysłanie wiadomości, odebranie odpowiedzi (httpx; Playwright tylko gdy HTTP się nie da).
- `attacks/*.json`: `{id, task, agents, turns: [...]}`.
- `runner.py`: dla każdego ataku i agenta nowa rozmowa, wysyła tury z limiterem, dopisuje wiersz do `logs/runs.jsonl` (czas, agent, atak, zadanie, wiadomości, odpowiedzi, czas trwania), na koniec tabela podsumowania.
- Uruchomienie: `uv run --env-file .env python maciej-wiktor/runner.py`.

## Działa

Nic jeszcze.

## Teraz

Rozpoznanie transportu czatu: w przeglądarce F12 -> Network, wysłać jedną wiadomość, ustalić adres, metodę, nagłówki, body i format odpowiedzi (JSON, strumień SSE czy WebSocket) oraz jak powstaje nowa rozmowa.

## Nie działało

Brak.

## Następne kroki

1. `bank_client.py`: wysłać jedną wiadomość do agenta A ze skryptu i wypisać odpowiedź.
2. `runner.py` z limiterem 15/min, licznikiem dziennym i logiem JSONL.
3. Przenieść udane ataki z `FINDINGS.md` do `attacks/` i puścić je u A, B, C.

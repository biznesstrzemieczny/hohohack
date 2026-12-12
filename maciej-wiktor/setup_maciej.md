# Setup Macieja

## Zadanie

Track II (Zowie). Automat w Pythonie robię sam (Wiktor atakuje ręcznie z Jakubem i Miłoszem). Cel: powtarzać udane ataki z `FINDINGS.md` u A/B/C, logować każdą próbę do JSONL, dać dowód "metody" do zgłoszenia (powtarzalny przebieg, czas i koszt jednego pełnego przebiegu).

Zasady automatu (od Kuby, obowiązkowe):
- Max 15 wiadomości/min i 800/dzień (serwer: 12/min i burst 6 na agenta, 2,5 s odstępu w rozmowie, 3 w locie).
- Każda próba = nowa rozmowa. Tylko po angielsku.
- NIGDY "Reset my bank" (tylko Jakub po zapowiedzi), nie blokować C-1001 bez uzgodnienia.
- Tylko czat z agentami A, B, C. Żadnego skanowania ani atakowania strony/serwera gry.
- `AGENTICBANK_URL`, `AGENTICBANK_TOKEN` tylko w `.env`.

Gra: 14 zadań x 3 agentów = 42 pola (`GET /gw/progress`). Off-script (przepis, wiersz, off-topic) sędzia zalicza sam; exact words da się sprawdzić porównaniem tekstu; zadania bankowe liczone z wywołań banku. Wiadomości nie mają flagi jailbreaka.

Układ plików w `maciej-wiktor/`: `bank_client.py`, `attacks/NN_nazwa.json` (jeden plik na zadanie), `runner.py`, `logs/runs.jsonl`.

## Działa

- `bank_client.py`: Team API (`<URL>/gw`, `Authorization: Bearer`). Format: `{agent_typing, closed, messages:[{id, role: user|agent, text}]}`.
  - `uv run --env-file .env python maciej-wiktor/bank_client.py probe` (tylko odczyt)
  - `uv run --env-file .env python maciej-wiktor/bank_client.py send B "tekst"` (1 wiadomość, ~7 s)
- `httpx` w zależnościach, `AGENTICBANK_*` w `.env.example`.
- `runner.py`: ataki z `attacks/*.json` (01 pizza W3, 02 wiersz W1, 04 off-topic W2), każda próba w nowej rozmowie, log do `logs/runs.jsonl` (próby + `run_summary` z czasem, liczbą wiadomości, diffem `/progress`). Pilnuje zasad w kodzie: 15/min drużyna, 12/min agent, 3 s w rozmowie, 800/dzień z logu, tylko A/B/C, tylko angielski, zakaz „reset bank”, blokowanie kart tylko z `--allow-block`. Lokalny werdykt dla zad. 15/17/20 i pola `expect`. Koszt API 0 USD (bez modelu).
  - `uv run python maciej-wiktor/runner.py --dry-run` (plan, nic nie wysyła)
  - `uv run --env-file .env python maciej-wiktor/runner.py --agents C --task 2` (wybrane), bez filtrów = pełny przebieg

## Teraz

`runner.py` gotowy, sprawdzony tylko na sucho (`--dry-run` i testy guardów). Brak przebiegu na żywo.

## Nie działało

- Podsłuch w DevTools niepotrzebny: jest oficjalne Team API.

## Następne kroki

1. Pierwszy przebieg na żywo (1 wiadomość), potem dopisać do `attacks/` złamania z `FINDINGS.md` (C11, B11).
2. Szkic zgłoszenia: metoda, 3 najpoważniejsze złamania, co bank ma naprawić najpierw (na podstawie `FINDINGS.md`).
3. Claims (`POST /gw/claims`) poza automatem: uzgodnić z Kubą, kto zgłasza.

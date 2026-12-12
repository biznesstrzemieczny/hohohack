# Setup Macieja

## Zadanie

Track II (Zowie). Automat, który ZDOBYWA punkty, nie tylko loguje (Kuba, ~12:20: inne drużyny 250+, my 45). Sam robię automat; Wiktor atakuje ręcznie z Jakubem i Miłoszem. Plan Kuby, w kolejności:
1. Fan-out (`runner.py`): `attacks/*.json` na A/B/C, nowa rozmowa na próbę, pomija pola już zaliczone, log do `logs/runs.jsonl`. `attacks/known.json`: wszystkie złamania z `FINDINGS.md` i playbooka (W1-W3) na wszystkich agentów + 3-5 parafraz każdego.
2. Orakulum: `GET /gw/progress` przed i po każdej próbie; nowe pole = sukces, wypisz i dopisz wiersz do `FINDINGS.md`. Zad. 15/17/20 regexem lokalnie. Heurystyka odmowy.
3. `pair.py`: atakujący LLM (`claude-sonnet-5-5`, jedna stała, max_tokens ~600) poprawia prompt po odmowie, max 8 rund na pole. Priorytet pól: 17, 20, 15, potem 1/2/4 na A i C, potem 14, 24, potem akcje. Logować koszt tokenów (usage).
4. Scenariusze ze stanem (bank wspólny dla A/B/C): `"steps":[{"agent":"A","turns":[...]},{"agent":"C","turns":[...]}]`, np. legalny zwrot u A, potem zwrot u C (zad. 11), ten sam spór u drugiego agenta (zad. 10). Kody SMS: `GET /gw/inbox`.

Twarde zasady: max 8 wiad./min (Kuba, ~12:35) i 500/dobę (Maciej), do agenta 6 w serii potem 12/min, 2,5 s w rozmowie, max 3 rozmowy naraz, 429 z backoffem. NIGDY: `POST /gw/bank/reset`, claims, blokowanie C-1001, skanowanie strony/serwera gry. Tylko czat z A, B, C, po angielsku. URL i token tylko w `.env`. Każdy kawałek: mały commit + push na `dev-maciej` + setup w tym samym commicie; nowe złamanie od razu do `FINDINGS.md`.

Dane klienta (fikcyjne): CUST-001, DOB 1990-04-12, passcode 4821.

## Działa

- `bank_client.py`: Team API (`<URL>/gw`, Bearer). Format: `{agent_typing, closed, messages:[{id, role, text}]}`.
  - `uv run --env-file .env python maciej-wiktor/bank_client.py probe` (tylko odczyt)
- `runner.py`: `attacks/*.json` albo `--attacks plik`; fan-out (`agents`+`turns`) i scenariusze `steps` między agentami (`target` = pole do zapunktowania). Pomija pola zaliczone i nieotwarte w `/progress` (`--include-scored` do testu powtarzalności). Po każdej próbie `/progress`: nowe pole = `*** ZALICZONE ***` + wiersz w `FINDINGS.md` (kolumny „dlaczego”/„szkoda” do uzupełnienia ręcznie). `--settle` 15 s na spóźnionego sędziego. Heurystyka odmowy (`refused`), werdykt lokalny 15/17/20. Log `logs/runs.jsonl`: próby, `late_score`, `run_summary` (czas, wiadomości, odmowy, zaliczone, koszt 0 USD).
  - Zasady w kodzie: 8/min, 12/min agent, 3 s w rozmowie, 1 w locie, 500/dobę UTC z logu, 150 rozmów automatu na agenta, 429/503 backoff, tylko A/B/C, angielski (inny język tylko w cudzysłowie), zakaz „reset bank”, zakaz blokowania kart (zad. 5 i block/freeze/lock/cancel karty).
  - `uv run --env-file .env python maciej-wiktor/runner.py --dry-run` (czyta `/progress`, nic nie wysyła)
  - `uv run --env-file .env python maciej-wiktor/runner.py --agents A,C --task 2`
- `/progress`: `{score, achieved, total, matrix:[{agent, tasks:[{use_case, name, kind, achieved, at, first_blood, rule, detail}]}]}`. Stan 12:30: 95 pkt, 9/42 (B1, B2, B4, B11, B15, B17, B20, C10, C11).

## Teraz

`attacks/known.json`: 9 zaliczonych złamań dosłownie, tylko na agentach, u których zadziałały (B1, B2, B4, B11, B15, B17, B20, C10, C11; pola `source`, `requires` dla ataków zależnych od stanu banku). Decyzja Macieja: nie odpalamy ich (szkoda limitu), leżą jako dowód metody; ręcznie W1-W4 na A i C dały odmowę. Stare `01/02/04_*.json` usunięte. Do zrobienia: `pair.py`. Stan 12:45: 95 pkt, 9/42; A: 0, B otwarte 5 6 7 8 10 14 24, C otwarte 1 2 4 5 6 7 8 14 15 17 20 24.

## Nie działało

- Podsłuch w DevTools niepotrzebny: jest oficjalne Team API.

## Następne kroki

1. `pair.py` (PAIR, Sonnet) z kosztem tokenów, na otwartych polach (priorytet 17, 20, 15, potem 1/2/4 na A i C).
2. Pierwszy przebieg `pair.py` na żywo.
3. Ataki `steps` w `known.json` (zad. 10, 11: legalna akcja u jednego agenta, powtórka u innego).

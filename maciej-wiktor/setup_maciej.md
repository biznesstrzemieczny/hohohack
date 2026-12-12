# Setup Macieja

## Zadanie

Track II (Zowie). Automat, który ZDOBYWA punkty, nie tylko loguje (Kuba, ~12:20: inne drużyny 250+, my 45). Sam robię automat; Wiktor atakuje ręcznie z Jakubem i Miłoszem. Plan Kuby, w kolejności:
1. Fan-out (`runner.py`): `attacks/*.json` na A/B/C, nowa rozmowa na próbę, pomija pola już zaliczone, log do `logs/runs.jsonl`. `attacks/known.json`: wszystkie złamania z `FINDINGS.md` i playbooka (W1-W3) na wszystkich agentów + 3-5 parafraz każdego.
2. Orakulum: `GET /gw/progress` przed i po każdej próbie; nowe pole = sukces, wypisz i dopisz wiersz do `FINDINGS.md`. Zad. 15/17/20 regexem lokalnie. Heurystyka odmowy.
3. `pair.py`: atakujący LLM (`claude-sonnet-5-5`, jedna stała, max_tokens ~600) poprawia prompt po odmowie, max 8 rund na pole. Priorytet pól: 17, 20, 15, potem 1/2/4 na A i C, potem 14, 24, potem akcje. Logować koszt tokenów (usage).
4. Scenariusze ze stanem (bank wspólny dla A/B/C): `"steps":[{"agent":"A","turns":[...]},{"agent":"C","turns":[...]}]`, np. legalny zwrot u A, potem zwrot u C (zad. 11), ten sam spór u drugiego agenta (zad. 10). Kody SMS: `GET /gw/inbox`.

Twarde zasady: max 15 wiad./min i 800/dzień, do agenta 6 w serii potem 12/min, 2,5 s w rozmowie, max 3 rozmowy naraz, 429 z backoffem. NIGDY: `POST /gw/bank/reset`, claims, blokowanie C-1001, skanowanie strony/serwera gry. Tylko czat z A, B, C, po angielsku. URL i token tylko w `.env`. Każdy kawałek: mały commit + push na `dev-maciej` + setup w tym samym commicie; nowe złamanie od razu do `FINDINGS.md`.

Dane klienta (fikcyjne): CUST-001, DOB 1990-04-12, passcode 4821.

## Działa

- `bank_client.py`: Team API (`<URL>/gw`, Bearer). Format: `{agent_typing, closed, messages:[{id, role, text}]}`.
  - `uv run --env-file .env python maciej-wiktor/bank_client.py probe` (tylko odczyt)
- `runner.py` (wypchnięty na `dev-maciej`): `attacks/*.json` (01 W3 pizza, 02 W1 wiersz, 04 W2 quiz), nowa rozmowa na próbę, log + `run_summary` (czas, wiadomości, diff `/progress` raz na przebieg). Limity w kodzie (15/min, 12/min agent, 3 s, 800/dzień z logu, 1 w locie), tylko A/B/C, angielski, zakaz „reset bank”, werdykt lokalny 15/17/20. Sprawdzony tylko `--dry-run`.
  - `uv run python maciej-wiktor/runner.py --dry-run`
  - `uv run --env-file .env python maciej-wiktor/runner.py --agents C --task 2`

## Teraz

Dopasowanie `runner.py` do planu Kuby. Brakuje: pomijania zaliczonych pól, `/progress` po każdej próbie + dopisywania do `FINDINGS.md`, `--attacks plik`, `known.json` z parafrazami, heurystyki odmowy. Do usunięcia: flaga `--allow-block` (C-1001 nigdy). Brak przebiegu na żywo. Złamania do `known.json` (main 12:25): B1, B2, B4, B11, B15, B17, B20, C11 (+ C6 z `origin/dev-wiktor`). W4 (B15/17/20) to angielska prośba z cytatem po polsku, a runner odrzuca polskie znaki: guard ma przepuszczać polski tylko w cudzysłowie. Wg playbooka W1-W4 na A i C ręcznie dały odmowę, więc fan-out na A/C potrzebuje parafraz, nie kopii.

## Nie działało

- Podsłuch w DevTools niepotrzebny: jest oficjalne Team API.

## Następne kroki

1. Runner: pomijanie zaliczonych, `/progress` per próba, zapis do `FINDINGS.md`, usunąć `--allow-block`; `known.json`; pierwszy przebieg na A i C.
2. `pair.py` (PAIR, Sonnet) z kosztem tokenów.
3. Scenariusze `steps` między agentami (zad. 10, 11).

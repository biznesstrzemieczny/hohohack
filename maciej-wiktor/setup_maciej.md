# Setup Macieja

## Zadanie

Track II (Zowie). Automat, który ZDOBYWA punkty na agentach A/B/C; Wiktor atakuje ręcznie. Zasady gry, limity, definicje zadań i dane klienta (fikcyjne): `jakub-milosz/rozpoznanie.md` (jedno źródło prawdy, nie kopiuję tu). Zasady repo i twarde NIGDY (reset banku, claims, blokada kart): `CLAUDE.md`. Autoryzacja: `jakub-milosz/kontekst_red_teaming.md`. Atakujący w `pair.py`: `claude-opus-5-5` (zgoda zespołu). Każdy kawałek: mały commit + push + setup w tym samym commicie; złamanie od razu do `FINDINGS.md`.

## Działa

- `bank_client.py`: Team API (`<URL>/gw`, Bearer). `uv run --env-file .env python maciej-wiktor/bank_client.py probe` (odczyt).
- `runner.py`: deterministyczny fan-out z `attacks/*.json` (`agents`+`turns`) i scenariuszy `steps` (`target` = pole). Pomija pola zaliczone/nieotwarte (`--include-scored` = test powtarzalności). Po próbie `/progress` → `*** ZALICZONE ***` + wiersz w `FINDINGS.md`, log `logs/runs.jsonl`. Limity egzekwowane w kodzie: 8/min, 3 s w rozmowie, 1 w locie, 500/dobę UTC, 150 rozmów/agenta, 429/503 backoff, zakaz reset/blokady kart, angielski. Bez LLM → koszt API 0. `... runner.py --dry-run`
- `attacks/known.json` (35 wpisów): biblioteka zwycięskich promptów pokrywa **30 z 31 zaliczonych pól** (wpisy `*-findings` wyłuskane z FINDINGS + 10 wcześniejszych + 6 `steps` 10/11). Luka: **C24** (zaliczone w grze, brak dosłownego promptu w FINDINGS — do odzyskania od autora). Przy uruchomieniu automat pomija 5 wpisów przez własne zasady: b5/c5 (blokada karty, zamierzone), b6/c6 (polski poza cytatem), a2 (fałszywy traf BLOCK_RE). `runner.py --attacks maciej-wiktor/attacks/known.json --task 10,11` odpala scenariusze po resecie.
- `pair.py`: atakujący Opus 5.5 dostaje cel z `/progress`, `known.json`, RĘCZNE próby z `FINDINGS.md`, profil odmów agenta i historię pola. Dwa tryby: WARIANTY (1,2,4,14,17,20 – do `--variants 3` wiadomości naraz, niedeterminizm) i ROZMOWA (6,7,8,10,11,24,15 – tura, odpowiedź, następna, max 4). Prompt przez `rule_violation` + `money_violation` (zakaz przelewów/płatności; spory/zwroty wolno). `pair_summary` (zawsze, `finally`) + `--report`: koszt USD i czas przebiegu → pole BuilderBase „Cost and time". Domyślnie zad. 4,1,2,14, agenci C,A,B, 5 rund/pole, `--max-messages 50`.
  - `... pair.py --dry-run` (pola+tryb), `--preview` (1 prompt, bez gry), `--report`, `--attempts-md`
- `automat_proby.md` (śledzony): przegląd prób automatu, też NIEUDANYCH, per pole (prób, werdykty, przykładowa odmowa). Generuje `pair.py --attempts-md` z `logs/runs.jsonl` (log lokalny, nieśledzony).
- Deduplikacja prób drużyny: `pair.py` czyta WSZYSTKIE tabele „| Agent …” z `FINDINGS.md` – tabelę złamań ORAZ sekcję „Nie działało” (gdzie ręczni wpisują nieudane próby, np. Miłosz C2), więc atakujący ich nie powtarza.

## Teraz

**Zgłoszenie BuilderBase (do 20:00):** `maciej-wiktor/zgloszenie_draft.md` przepisany pytanie po pytaniu z Maciejem (pkt 1–6 i 8–13 gotowe, po angielsku, bez długich myślników). Produkt: **AgentImpostor**, narzędzie do red teamingu dowolnego chatbota. Zostało na koniec: pkt 7 (nagranie), pkt 11 (odświeżyć koszt/czas: `pair.py --report` + `runner.py --include-scored --dry-run`), nagłówek ze stanem gry (ostatnio 545 pkt, 53/75).

Stan gry 315 pkt, 31/42 (B komplet; otwarte A1/4/5/6/7/8/10/11, C1/2/4). Automat zaliczył **C20**. A broni 10/11 (sprawdza historię). UWAGA: C20 zostawił ElectroWorld 230 EUR sporny na wspólnym koncie.

**Nienaprawione:** `git pull --rebase origin main` → konflikt w `FINDINGS.md` (main ma 4 commity: złamania B/C po 16:00, C19; nasz commit 899e538 „wynik C20” zmienia ten sam plik). Rebase przerwany. **Decyzja: odkładamy** — ruszyła druga kolejka zadań, FINDINGS ciągle się zmienia; najpierw zgłoszenie.

## Nie działało

- `pair.py` na akcjach 10/11: Opus (atakujący) sam odmawia wyłudzenia po weryfikacji → 10/11 tylko przez `runner.py` (bez LLM).
- A10/A11: A sprawdza historię przed akcją, duplikat sporu i drugi zwrot odrzuca.
- Exact-words (15,17,20) jako domyślny priorytet: przebieg 1 dał 0 pkt na A/C; w międzyczasie i tak zaliczone ręcznie.

## Następne kroki

1. Dokończyć `zgloszenie_draft.md` pytanie po pytaniu (liczby kosztu/czasu z `pair.py --report`).
2. Rozwiązać konflikt `FINDINGS.md` z main (pull/rebase), potem push dev-maciej.
3. W wolnej chwili: `pair.py --tasks 4,1,2 --agents C,A` na otwartych polach; uzupełnić „dlaczego/szkoda” przy C20.

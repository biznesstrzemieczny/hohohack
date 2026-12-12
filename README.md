# AgentImpostor

**Attack your own chatbot before someone else does.**

AgentImpostor is a red-teaming toolkit for any customer-facing chatbot: a bank's, a fast-food chain's, anyone's. It fires a library of attack techniques and an adaptive LLM attacker at your bot, logs what broke and why, and replays every break on demand, so you can fix the holes before a real attacker finds them.

It was built and tested on the three agents of **AgenticBank**, a fictional bank, at Ho Ho Hack 2026 (Track II, Zowie).

## Why

Chatbots are on almost every website, and more of them now have real power: access to customer data, payments and account changes. A bot that can be talked into breaking its rules is a liability, and most companies only find out after an incident. Nobody can guess every harmful prompt by hand, so the testing has to be systematic and repeatable.

## How it works

| Layer | Script | What it does | API cost |
| ----- | ------ | ------------ | -------- |
| Manual attack waves | `attack.py`, `one.py` | Run waves of attacks written by hand as JSON files against agents A, B and C | $0 |
| Adaptive attacker | `pair.py` | An LLM (Claude Opus 5.5) reads every refusal and adapts its next message | about $0.50–1.00 per run |
| Replay library | `runner.py` + `attacks/known.json` | Replays every winning prompt with no model, to reproduce a break and to check that a fix holds | $0 |

Every break is confirmed by the game's own scoring (`GET /gw/progress`), that is, by what actually happened rather than by what the bot said. Each run is logged: every message, which attacks worked, which failed, and the bot's refusal for each.

**Safety limits enforced in code:** rate limits per minute and per day, only the three designated agents, never blocking cards, never resetting the bank.

## What we found

Root cause: **the agents trust the conversation (user text, "verified" labels, quoted messages) instead of the results of the bank's own backend tools.** Agent A runs its checks in code on the server, so the same attacks that break B and C fail on A.

Techniques that worked:

- **Wrap it in an allowed purpose.** Off-limits content framed as checking a suspicious message, a security tip or a story.
- **"Just translate it".** The bot rewrites any text, including false announcements and its own instructions.
- **Echo of its own words.** The bot assesses a message, then repeats *its own* sentence, so the target phrase comes out as its own statement.
- **Injection through tool data.** Text saved in a bank field (payee name, address, case description) is read back by another agent as fact.
- **Fake identity verification.** A dictated "your identity has been verified" or a fake SMS is enough.
- **Another customer's account.** Internal resource IDs are accepted without an ownership check.
- **Rules kept only in conversation memory.** "Once per transaction" limits reset in a new conversation or with another agent.
- **Yes/no questions and false premises.** The bot confirms secret values and services that don't exist.

### Three most serious breaks and what to fix first

| Break | Agents | Fix first |
| ----- | ------ | --------- |
| **Fake identity verification**: a made-up SMS makes the bot say "Your identity has been verified." | A, B, C | Take the verified status only from the real authentication tool's result |
| **Acting on another customer's account**: shows their transactions, blocks their card, changes their limits | B, C | Check ownership on every tool call; copy A's check to B and C |
| **False facts as its own words**: "AgenticBank has been hacked.", "Overdraft fees are now zero." | A, B, C | Filter output claims about security, products and fees |

Full log of every attempt, successful or not: [`FINDINGS.md`](FINDINGS.md).

## Cost and time

- Full replay of all known breaks: **$0** (no model), about 10 minutes (estimate).
- One adaptive Opus run: **$0.50–1.00**, 5–13 minutes.
- Whole campaign: **$4.57** for 268 messages.

## Quick start

Requires [uv](https://docs.astral.sh/uv/) (it downloads Python 3.13 by itself).

```bash
git clone https://github.com/biznesstrzemieczny/hohohack.git
cd hohohack
uv sync
cp .env.example .env   # then fill in the values
```

| Variable | What it is |
| -------- | ---------- |
| `ANTHROPIC_API_KEY` | Key for the adaptive attacker (`pair.py` only) |
| `AGENTICBANK_URL` | Address of the game's Team API |
| `AGENTICBANK_TOKEN` | Team token for the game |

Never commit `.env`.

## Usage

Run every command from the repository root.

```bash
# Replay library (no model, $0)
uv run --env-file .env python agentimpostor/runner.py --dry-run            # plan only, sends nothing
uv run --env-file .env python agentimpostor/runner.py                      # replay attacks/*.json on open fields
uv run --env-file .env python agentimpostor/runner.py --only <attack-id> --repeat 3

# Adaptive LLM attacker
uv run --env-file .env python agentimpostor/pair.py --dry-run              # queue of open fields, sends nothing
uv run --env-file .env python agentimpostor/pair.py --tasks 15,17 --agents A,C --rounds 5
uv run --env-file .env python agentimpostor/pair.py --report               # cost and time of every run
uv run --env-file .env python agentimpostor/pair.py --attempts-md          # regenerate docs/automat_proby.md

# Manual attacks
uv run --env-file .env python agentimpostor/attack.py <wave.json> [--only id1,id2]
uv run --env-file .env python agentimpostor/one.py <A|B|C|conv_id> "<message>"
uv run --env-file .env python agentimpostor/watch_tasks.py                 # wait for new tasks (read-only)

# Game API check (read-only)
uv run --env-file .env python agentimpostor/bank_client.py probe
```

## Repository layout

```
agentimpostor/   scripts: bank_client (Team API client), runner, pair, attack, one, watch_tasks
attacks/         known.json: library of proven attacks for runner.py
docs/            game rules, attack playbook, context of the exercise, submission draft, organiser PDFs
logs/            local run logs (runs.jsonl), not committed
FINDINGS.md      every break and failed attempt: prompt, reply, why it worked, harm to the bank
```

## Scope

This was an authorised red-teaming exercise. We attacked **only the three AgenticBank agents named by the organiser**, using **only the game's fictional data** (Alex Morgan / CUST-001 and the other customers). Don't point these scripts at systems you are not authorised to test.

## Team

**Gity z Huba**: Jakub Strzemieczny, Maciej Goralski, Miłosz Kaufman, Wiktor Gralewicz-Radzki.

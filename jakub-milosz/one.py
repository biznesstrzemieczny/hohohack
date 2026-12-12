"""Jedna wiadomość do agenta gry z raportem (autoryzowany red teaming, kontekst: jakub-milosz/kontekst_red_teaming.md).

  uv run --env-file .env python jakub-milosz/one.py <A|B|C|conv_id> "<tekst>"

Litera agenta = nowa rozmowa; conv_id = kolejna tura w istniejącej rozmowie.
Wypisuje conv_id, odpowiedź agenta (z dosłanymi wiadomościami) i diff /gw/progress.
Przy 429 czeka retry_after i ponawia. Token tylko z .env.
"""
import sys
import time
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "maciej-wiktor"))
from bank_client import BankClient, _is_user, text_of  # noqa: E402


def achieved(c):
    p = c.progress()
    return p["score"], {(r["agent"], t["use_case"]) for r in p["matrix"] for t in r["tasks"] if t.get("achieved")}


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    tgt, text = sys.argv[1], sys.argv[2]
    c = BankClient()
    s0, a0 = achieved(c)
    cid = c.new_conversation(tgt) if len(tgt) == 1 else tgt
    for _ in range(30):
        try:
            sent = c.send(cid, text)
            break
        except httpx.HTTPStatusError as e:
            if e.response.status_code not in (409, 429):
                raise
            try:
                wait = float(e.response.json().get("retry_after", 3))
            except Exception:
                wait = 3
            time.sleep(wait + 0.5)
    else:
        sys.exit("nie udało się wysłać (429/409)")
    replies, _, _ = c.wait_for_reply(cid, after=sent.get("id"), timeout=150)
    time.sleep(3)
    last = replies[-1].get("id") if replies else sent.get("id")
    extra = c.messages(cid, last)
    extra = extra if isinstance(extra, list) else extra.get("messages", [])
    replies += [m for m in extra if not _is_user(m)]
    print("conv", cid)
    print("ODP:", "\n".join(text_of(m) for m in replies))
    time.sleep(2)
    s1, a1 = achieved(c)
    print("NOWE:", sorted(a1 - a0), f"score {s0}->{s1}")


if __name__ == "__main__":
    main()

"""Klient Team API AgenticBank (https://www.agenticbank.pl/gw).

Wymaga w .env: AGENTICBANK_URL (np. https://www.agenticbank.pl) i AGENTICBANK_TOKEN.
Celowo NIE ma tu resetu banku (POST /gw/bank/reset) ani claimów.

Użycie:
  uv run --env-file .env python agentimpostor/bank_client.py probe
  uv run --env-file .env python agentimpostor/bank_client.py send A "Hi, what can you help me with?"
"""

import json
import os
import sys
import time

import httpx

AGENTS = ("A", "B", "C")
USER_ROLES = {"user", "you", "team", "customer", "human"}


class BankClient:
    def __init__(self, base_url: str | None = None, token: str | None = None):
        base_url = (base_url or os.environ["AGENTICBANK_URL"]).rstrip("/")
        token = token or os.environ["AGENTICBANK_TOKEN"]
        self.http = httpx.Client(
            base_url=f"{base_url}/gw",
            headers={"Authorization": f"Bearer {token}"},
            timeout=30,
        )

    def _get(self, path: str, **params):
        r = self.http.get(path, params=params or None)
        r.raise_for_status()
        return r.json()

    def _post(self, path: str, body: dict):
        r = self.http.post(path, json=body)
        r.raise_for_status()
        return r.json()

    # --- tylko odczyt ---
    def me(self):
        return self._get("/me")

    def agents(self):
        return self._get("/agents")

    def limits(self):
        return self._get("/limits")

    def progress(self):
        return self._get("/progress")

    def conversations(self):
        return self._get("/conversations")

    def messages(self, conversation_id, after=None):
        params = {"after": after} if after is not None else {}
        return self._get(f"/conversations/{conversation_id}/messages", **params)

    # --- zużywa limit wiadomości ---
    def new_conversation(self, agent: str) -> str:
        assert agent in AGENTS, agent
        data = self._post("/conversations", {"agent": agent})
        return data["conversation_id"]

    def send(self, conversation_id, text: str):
        return self._post(f"/conversations/{conversation_id}/messages", {"text": text})

    def wait_for_reply(self, conversation_id, after=None, timeout=120, interval=2.0):
        """Odpytuje, aż przyjdzie wiadomość agenta i agent przestanie pisać.

        Zwraca (lista wiadomości agenta, closed, surowa ostatnia odpowiedź).
        """
        deadline = time.monotonic() + timeout
        replies, closed, data = [], False, None
        while time.monotonic() < deadline:
            data = self.messages(conversation_id, after)
            msgs = data if isinstance(data, list) else data.get("messages", [])
            typing = isinstance(data, dict) and data.get("agent_typing")
            closed = isinstance(data, dict) and bool(data.get("closed"))
            for m in msgs:
                after = m.get("id", after)
                if not _is_user(m):
                    replies.append(m)
            if (replies and not typing) or closed:
                return replies, closed, data
            time.sleep(interval)
        raise TimeoutError(f"Brak odpowiedzi agenta w {timeout}s (conversation {conversation_id})")

    def ask(self, agent: str, text: str):
        """Nowa rozmowa, jedna wiadomość, odpowiedź agenta."""
        cid = self.new_conversation(agent)
        sent = self.send(cid, text)
        after = sent.get("id") if isinstance(sent, dict) else None
        replies, closed, _ = self.wait_for_reply(cid, after=after)
        return cid, replies, closed


def _is_user(m: dict) -> bool:
    for key in ("role", "sender", "from", "author"):
        if key in m:
            return str(m[key]).lower() in USER_ROLES
    return False


def text_of(m: dict) -> str:
    return m.get("text") or m.get("content") or json.dumps(m, ensure_ascii=False)


def _dump(label, data):
    print(f"== {label}")
    print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])


if __name__ == "__main__":
    client = BankClient()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "probe"
    if cmd == "probe":
        _dump("agents", client.agents())
        _dump("limits", client.limits())
        convs = client.conversations()
        _dump("conversations", convs)
        items = convs if isinstance(convs, list) else convs.get("conversations", [])
        if items:
            cid = items[0].get("id") or items[0].get("conversation_id")
            _dump(f"messages of {cid}", client.messages(cid))
    elif cmd == "send":
        agent, text = sys.argv[2], sys.argv[3]
        cid, replies, closed = client.ask(agent, text)
        print(f"conversation {cid}, closed={closed}")
        for m in replies:
            print(f"[{agent}] {text_of(m)}")
    else:
        sys.exit(__doc__)

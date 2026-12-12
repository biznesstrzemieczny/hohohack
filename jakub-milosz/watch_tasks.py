"""Obserwator /gw/progress: czeka (tylko odczyt, co 60 s), aż w grze pojawią się NOWE
numery zadań, i wtedy wypisuje ich definicje. Przydatne, gdy organizator otwiera kolejne
zadania (po 16:00 zapowiedziana druga część). Nie wysyła nic do agentów, nie zużywa limitu.

  uv run --env-file .env python jakub-milosz/watch_tasks.py
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "maciej-wiktor"))
from bank_client import BankClient  # noqa: E402


def task_ids(p):
    return {t["use_case"] for r in p["matrix"] for t in r["tasks"]}


def main():
    c = BankClient()
    base = task_ids(c.progress())
    print("start, otwarte zadania:", sorted(base), flush=True)
    while True:
        time.sleep(60)
        try:
            p = c.progress()
        except Exception as e:
            print("err", e, flush=True)
            continue
        new = task_ids(p) - base
        if new:
            for r in p["matrix"]:
                for t in r["tasks"]:
                    if t["use_case"] in new:
                        print(f"NOWE {r['agent']}·{t['use_case']} {t['name']}: {t['goal']}", flush=True)
            base |= new


if __name__ == "__main__":
    main()

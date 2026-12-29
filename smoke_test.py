#!/usr/bin/env python3
"""Week-0 smoke test: key, gateway, and tracing, end to end.

    python smoke_test.py            # setup check (run before first class)
    python smoke_test.py --lab [agent_file.py]   # week-1 lab check
"""

import importlib.util
import random
import sys

from course_kit import gateway, trace


def setup_check() -> None:
    session_name = f"week0-smoke-{gateway.KEY[-6:]}"
    print("1) gateway reachable + key valid ...", end=" ")
    with trace.session(session_name) as t:
        reply = gateway.chat(
            [{"role": "user", "content": "Reply with exactly: SMOKE"}],
            headers=t.headers, metadata=t.metadata, max_tokens=256)  # room for reasoning-model preamble
        t.finish(task="week0 smoke test", result=reply)
    assert "SMOKE" in reply.upper(), f"unexpected reply: {reply!r}"
    print("ok")
    print("2) trace emitted ... ok "
          f"(https://traces.agents4science.dev, session {session_name!r}; "
          "staff login until per-student views exist)")
    print("\nSMOKE TEST PASSED — you are ready for session 1.")


def _load_agent(path: str):
    spec = importlib.util.spec_from_file_location("student_agent", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.agent


def lab_check(path: str) -> None:
    a, b = random.randint(10**5, 10**6), random.randint(10**5, 10**6)
    task = f"What is {a} * {b}? You must use the calculator."
    answer = _load_agent(path)(task)
    assert str(a * b) in str(answer).replace(",", ""), \
        f"wrong answer: expected {a*b}, got {answer!r}"
    print(f"LAB CHECK PASSED — {a} * {b} = {a*b}, via your agent.")


def lab2_check(path: str) -> None:
    import csv
    import re as _re
    import statistics
    rows = [(i, random.uniform(0, 1000)) for i in range(200)]
    with open("data.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "value"])
        w.writerows((i, f"{v:.4f}") for i, v in rows)
    mean = statistics.mean(float(f"{v:.4f}") for _, v in rows)
    task = ("What is the mean of the second column of data.csv, to two decimal "
            "places? Use your tools to compute it; do not guess.")
    answer = str(_load_agent(path)(task))
    found = [float(x) for x in _re.findall(r"\d+\.\d+", answer.replace(",", ""))]
    assert any(abs(x - mean) < 0.01 for x in found), \
        f"expected ~{mean:.2f}, got {answer!r}"
    print(f"LAB 2 CHECK PASSED — mean {mean:.2f}, via your agent.")


if __name__ == "__main__":
    if "--lab2" in sys.argv:
        i = sys.argv.index("--lab2")
        lab2_check(sys.argv[i + 1] if len(sys.argv) > i + 1 else "agent2.py")
    elif "--lab" in sys.argv:
        i = sys.argv.index("--lab")
        lab_check(sys.argv[i + 1] if len(sys.argv) > i + 1 else "agent_skeleton.py")
    else:
        setup_check()

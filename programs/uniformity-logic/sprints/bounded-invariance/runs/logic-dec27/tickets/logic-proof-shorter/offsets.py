"""Exact-size controls against the earlier grid, including its two adjacent sizes.

Run from any directory. The fixture is the one at
eaa4402520b36eeb742822d662dc4bb589f2e7fb in logic-proof-prescribed.
"""
from math import isqrt
from pathlib import Path
from runpy import run_path

OLD = run_path(str(Path(__file__).resolve().parent.parent / "logic-proof-prescribed" / "grids.py"))


def count(n):
    return 1 + isqrt(n.bit_length()-1)


def edges_without_history(padding):
    graph, lab = OLD["build"](0, padding=padding)
    m = OLD["M"]
    # Make every copied tile a legal, headless blank tag. Erase all
    # horizontal and vertical edges. The prefix roles stay intact.
    blank = (("_", None),)*3
    erased = 0
    for w in range(1 << m):
        for role in OLD["TILED"]:
            v = lab[role, m, w]
            code = OLD["ENC"][role, blank]
            for j in range(OLD["G"]-1):
                u = lab[4+j, 1]
                if code >> j & 1:
                    graph[u].add(v)
                    graph[v].add(u)
                else:
                    graph[u].discard(v)
                    graph[v].discard(u)
    roles, tags, bonus = OLD["parse"](graph, lab["I", 0])
    for v in roles["S"]:
        for u in graph[v] & (roles["H"] | roles["V"]):
            graph[u].remove(v)
            graph[v].remove(u)
            erased += 1
    assert erased == 2*(OLD["T"]-1)*OLD["T"]*2
    # Recover the predicates independently on the edited edge table.
    roles, tags, bonus = OLD["parse"](graph, lab["I", m-1])
    assert all(tags[lab[r, m, w]] == blank for w in range(1 << m) for r in OLD["TILED"])
    failed = {i for i in range(m)
              if not OLD["passes"](graph, roles, tags, lab["I", i])}
    assert failed == {m-1}
    b = len(bonus) + m - len(failed)
    n = len(graph)
    assert min(b, n-b) >= count(n)
    assert min(b, n-b) < n.bit_length()
    print(n, "edges erased", erased, "failed indices", sorted(failed),
          "true starts", b, "short and old thresholds", count(n), n.bit_length())


def arithmetic():
    trials = 0
    for c in (3, 5, 17):
        for d in (5, 9, 26):
            for a in range(1, 51):
                r = 2*c + 1
                k = d + r*a
                n = 3 * 2**(k-2) - 1
                assert n.bit_length() == (n+2**a-1).bit_length() == k
                assert k-1 >= count(n) and n >= 2*k
                bigger = 3 * 2**(k+r-2) - 1
                assert bigger.bit_length() <= 2*k <= (k-1)**2
                assert k+r-1 >= k
                trials += 1
    blocks = 0
    for q in (1, 2, 3, 6, 12, 33):
        for k in range(10*q+8, 10*q+48):
            s, u, g = 2*k, 2*k*q, 2**(q+1)
            envelope = (1+u)*(s*g)**2 + 3*u*g**s
            bottom = 1 << ((k-1)**2)
            top = (1 << (k**2))-1
            assert envelope <= 2**((10*q+6)*k) < bottom
            assert [count(n) for n in (bottom-1, bottom, top, top+1)] == [k-1, k, k, k+1]
            blocks += 1
    print(trials, "windows and", blocks, "block endpoints")


if __name__ == "__main__":
    arithmetic()
    for extra in (0, 1):
        edges_without_history(extra)

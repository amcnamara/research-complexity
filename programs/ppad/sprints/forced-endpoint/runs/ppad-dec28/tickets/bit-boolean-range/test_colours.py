"""Exhaust small instances of the modified two-name colour table."""
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path

# Input from the parent result, revision d9e8c96b346244a2c02eeb9e41f99de25ce0ff90.
tables = Path(__file__).resolve().parents[1] / "bit-boolean-degree" / "tables.py"
if sha256(tables.read_bytes()).hexdigest() != "13254f60f60a75fd810cc8050b339e3aea5e12b88f01e0ed517959cb9e27bf34":
    raise RuntimeError("Check the parent table definitions against the pinned file")
parent = run_path(str(tables))


def check(m):
    n = m // 2
    count = 0
    for k in range(1, n + 1):
        for A, B, c, b in product(combinations(range(1, n), k-1),
                                  combinations(range(1, n+1), k),
                                  range(1, n+1), range(2)):
            S, P = parent["maps"](m, A, B, 0, b)
            # Physical output c of P is D_c.  Copy its table directly.
            P[0] = P[c]
            assert parent["printed"](m, (S, P)) == 2*m*(2*(m-1).bit_length()+4)
            edges = parent["inspect"](m, (S, P))
            expected = {(parent["tail"](m, int(a >= c), a), parent["head"](m, b, v))
                        for a, v in zip((0,) + A, B, strict=True)}
            assert expected == edges
            assert {u for u, _ in edges}.isdisjoint({v for _, v in edges})
            count += 1
    assert count == 2*n*comb(2*n-1, n)
    print(m, count, count*2**m)
    return count, count*2**m


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("width, tables, vertex tests")
    print("totals", tuple(map(sum, zip(*(check(m) for m in range(4, 12))))))

"""Controls for rational shares, inclusion of the diagonal and low degree."""
from hashlib import sha256
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
from runpy import run_path

from masks import passes
from hierarchy import expected


def automata():
    # The sample recognizers are from logic-symmetry-degree at
    # 65c92b2356fd6c203e4bb7815879cd642ee42c06. Only the transitions are reused.
    p = Path(__file__).resolve().parents[1] / "logic-symmetry-degree" / "paths.py"
    assert sha256(p.read_bytes()).hexdigest() == (
        "347c07f84f15fcdb3f110fc985fc5f6a4ff4dcfab8876af2820ef31ad4135595")
    return run_path(str(p))["automata"]


def low():
    build = automata()
    graphs = cases = 0
    seen = {}
    for n in range(1, 7):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            h = [set() for _ in range(n)]
            for i, (u, v) in enumerate(edges):
                if mask >> i & 1:
                    h[u].add(v)
                    h[v].add(u)
            d = max(map(len, h))
            if d > 2:
                continue
            graphs += 1
            counts = [sum(len(ns) == k for ns in h) for k in range(3)]
            counts.append(sum(any(h[x] & ns for x in ns) for ns in h))
            for cap in range(d, 3):
                for i, b in enumerate(counts):
                    seen.setdefault((cap, i, n), set()).add(b)
    for d in range(3):
        for i, (_, edges) in enumerate(build(d)):
            reach = {(0, 0)}
            for n in range(1, 7):
                reach = {(v, b+(sign == 1)) for u, b in reach
                         for x, sign, v in edges if x == u}
                values = {b for v, b in reach if v == 1}
                assert values == seen[d, i, n]
                cases += 1
    print("degree at most two", graphs, "full vote-count sets compared", cases)


def rank_ok(order, chosen, a, s):
    def tags(k):
        return list(product(order[:2], repeat=(s-1).bit_length()))[:k]

    def match(other):
        moves = [dict(zip(seq, seq[1:])) for seq in (all_tagged, other)]
        if not other:
            return False
        x, y = all_tagged[0], other[0]
        while x in moves[0] and y in moves[1]:
            x, y = moves[0][x], moves[1][y]
        return x == all_tagged[-1]

    if len(order) < 2:
        return False
    all_tagged = list(product(order, tags(a)))
    return all(match(list(product([x for x in order if (x in chosen) == val], tags(s))))
               for val in (False, True))


def shares():
    ranks = sizes = 0
    for s in range(3, 12):
        for a in range(1, (s+1)//2):
            if gcd(a, s) != 1:
                continue
            for n in range(1, 6):
                for bits in product(range(2), repeat=n):
                    yes = {x for x in range(n) if bits[x]}
                    ok = min(len(yes), n-len(yes)) >= (a*n+s-1)//s
                    verdicts = set()
                    for order in permutations(range(n)):
                        hit = rank_ok(order, yes, a, s)
                        assert hit == ok
                        verdicts.add(hit and order[0] in yes)
                        ranks += 1
                    assert (len(verdicts) == 2) == ok
            for t in range(101):
                raw, _ = expected(t.bit_length(), t)
                n, b = raw*s, raw*a
                assert n-b > b == (n*a+s-1)//s
                assert b < ((n+1)*a+s-1)//s
                assert b-1 < (n*a+s-1)//s
                sizes += 1
    print("rational tag comparisons", ranks, "exact shares", sizes)


def diagonal():
    cases = different = 0
    for n in range(1, 501):
        for b in range(n+1):
            hit = passes(n, b)
            assert hit == passes(n, n-b)
            assert hit == (8*min(b, n-b)*(n-min(b, n-b)) >= n*n)
            if n > 1:
                different += hit != (8*b*(n-b) >= n*(n-1))
            cases += 1
    assert passes(6, 1) and not passes(7, 1)
    print("quarter tests", cases, "changed by excluding diagonal", different)


if __name__ == "__main__":
    low()
    shares()
    diagonal()

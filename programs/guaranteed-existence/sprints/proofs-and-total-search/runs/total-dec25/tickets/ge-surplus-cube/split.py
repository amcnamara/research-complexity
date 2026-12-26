"""Check (16)-(17) and replay the asymmetrical collision perturbation."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, lcm

from exact import atom_table, beta, choices, evaluator, restrict


def split(n, selected):
    """Numerators over 2n, indexed by denied then allowed hole."""
    edges = list(combinations(choices(n), 2))
    degrees = {s: sum(s in st for st in selected) for s in choices(n)}
    b = {}
    for s, t in edges:
        w = int((s, t) in selected)
        b[s, t] = n*w + degrees[t]-degrees[s]
        b[t, s] = n*w + degrees[s]-degrees[t]
        assert b[s, t]+b[t, s] == 2*n*w
    for s in choices(n):
        assert sum(b[s, t] for t in choices(n) if t != s) == 2*len(selected)
    assert max(map(abs, b.values())) <= 2*n
    return b


def cuts(n):
    count = 0
    edges = list(combinations(choices(n), 2))
    for values in product((0, 1), repeat=len(edges)):
        selected = {pair for pair, yes in zip(edges, values) if yes}
        b = split(n, selected)
        for denied in range(2**n):
            paid = sum(c for (s, t), c in b.items() if s & denied and not t & denied)
            internal = sum(bool(denied & s and denied & t) for s, t in selected)
            assert paid == 2*denied.bit_count()*len(selected)-2*n*internal
            count += 1
    print(f"n={n} selections={2**len(edges)} cut tests={count}")


def one_row(n, m):
    # Fix the special row at the end. Test every single-edge selector there.
    # Their linear combinations give every choice of row and pair weights.
    p, l = n-2, m-1
    scale = F(n-2, n-1)
    r, slope = F(n, m)*scale, F(1, 9)*scale
    atoms = atom_table(p, l, r, slope, True)
    Z, _, _ = evaluator(p, l, r, slope, True)
    holes = choices(n)
    pairs = list(combinations(holes, 2))
    outside = {(s, t): tuple(c for c in holes if c != s and c != t) for s, t in pairs}
    # Pin the first two rows to the first hole. Do not permute remaining holes.
    states = holes + tuple(s+t for s, t in pairs if s != 1)
    traces = set()
    for a in product((-1, 0, 1), repeat=n):
        pos = sum(b for b, x in zip(holes, a) if x > 0)
        neg = sum(b for b, x in zip(holes, a) if x < 0)
        traces.add(tuple(b for b in states if b & pos == pos and not b & neg))
    den = lcm(*(v.denominator for v in atoms.values()))
    checks = 0
    for selected in pairs:
        b = split(n, {selected})
        raw = defaultdict(int)
        for (s, t), rest in outside.items():
            rename = dict(zip(choices(p), rest))
            for word, coefficient in atoms.items():
                other = tuple(rename[x] for x in word)
                for row, c in ((s, b[t, s]), (t, b[s, t]),
                               (s+t, -2*n*int((s, t) == selected))):
                    assert not any(row & x for x in other)
                    raw[other+(row,)] += c*int(den*coefficient)
        assert sum(raw.values()) == 0
        assert {v[-1] for v, a in raw.items() if a and v[-1].bit_count() > 1} == {sum(selected)}
        for box in combinations_with_replacement(range(1 << n), m-3):
            opts = [tuple(c for c in holes if c & mask) for mask in box]
            sums = {r: sum(raw.get((1, 1)+w+(r,), 0) for w in product(*opts)) for r in states}
            factors = {(s, t): Z(tuple(sorted(restrict(mask, rest) for mask in box)))
                       for (s, t), rest in outside.items() if s != 1}
            for tr in traces:
                actual = F(sum(sums[row] for row in tr), den)
                expected = sum(
                    c*(b[t, s]*(s in tr) + b[s, t]*(t in tr)
                       - 2*n*((s, t) == selected and s+t in tr))
                    for (s, t), c in factors.items())
                assert actual == beta(p, l)*expected
                checks += 1
    assert checks == comb(n, 2)*comb(2**n+m-4, m-3)*len(traces)
    print(f"n={n} m={m} selectors={len(pairs)} special traces={len(traces)} "
          f"perturbation checks={checks}")


if __name__ == "__main__":
    for n in (2, 3, 4, 5):
        cuts(n)
    one_row(4, 6)

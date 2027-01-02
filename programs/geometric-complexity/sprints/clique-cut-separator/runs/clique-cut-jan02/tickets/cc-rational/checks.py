"""Finite exact tests for separate clique loss certificates. Run with python3 -B."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from controls import block_pairs, field_size, g, loss, moments, table  # noqa: E402


def power_set(s):
    for t in range(len(s) + 1):
        for x in combinations(s, t):
            yield frozenset(x)


def parity():
    # Both laws must give the same decision even though averaging the
    # pure numerator and denominator separately yields different answers.
    ps = []
    for parity_bit in (0, 1):
        law = {frozenset(2*i+b for i, b in enumerate(word)): Q(1, 4)
               for word in product((0, 1), repeat=3) if sum(word) % 2 == parity_bit}
        h, z = moments(law, 9)
        for x in power_set(range(9)):
            j = {a: len(a & x) for a in law}
            assert loss(h, z, x) == sum(law[a]*g(j[a]) for a in law) >= 0
            for t in j.values():
                assert (1 + comb(t, 2))*g(t) == g(t)**2 + 3*comb(t, 3)
        counts = [len(a & {0, 2, 4}) for a in law]
        den = sum(1 + comb(t, 2) for t in counts)
        num = sum(g(t)**2 + 3*comb(t, 3) for t in counts)
        ps.append((h, z, Q(num, den)))
    assert ps[0][:2] == ps[1][:2]
    assert [p[-1] for p in ps] == [Q(4, 7), Q(1, 7)]
    assert loss(*ps[0][:2], {0, 2, 4}) == Q(1, 4)
    return 2 * 2**9


def ties():
    w = field_size(5)
    zero_loss = block_pairs(Q(2))
    negative = block_pairs(Q(3, 2))
    assert min(table(block_pairs(Q(5, 2))).values()) == Q(1, 16)
    for b in (None, 1, 37, 257, 2048, 8192):
        tau = Q(0) if b is None else Q(1, 2**b)
        mix = tuple((1-tau)*x + tau*y for x, y in zip(zero_loss, negative))
        scale = lcm(*(v.denominator for v in mix))
        vals = [int(x * scale) for x in mix]
        assert all((v+71).bit_length() <= w for v in vals)
        data = tuple(Q(v+71-71, scale) for v in vals)
        assert data == mix
        assert table(data)[5, 0] == min(table(data).values()) == -tau/8
        assert (table(data)[5, 0] >= 0) == (b is None)
    return 6


def triangles(k, masks):
    return {(i, j): sum(i in a and j in a for a in masks)
            for i, j in combinations(range(k), 2)}


def read_unique_rows(r, counts):
    """Reconstruct one possible special list from its edge counts only."""
    k = 3*r
    candidates = set()
    for i in range(k):
        neighbors = {j for j in range(k) if j != i and counts[min(i, j), max(i, j)]}
        if len(neighbors) == r-1:
            candidates.add(frozenset({i} | neighbors))
    return candidates if triangles(k, candidates) == counts else None


def marked(r):
    k, u, b = 3*r, r//2, r
    data = range(r)
    core = frozenset(range(r, 2*r))
    uniform = comb(k-2, r-2)
    width = field_size(r)
    assert width-2 >= 9*r
    profiles = set()
    seen = set()
    cases = 0
    for a in combinations(data, u):
        a = frozenset(a)
        masks = [a | frozenset(range(r+1, 2*r-u+1))]
        masks.extend(frozenset({i} | set(range(r, 2*r-1))) for i in set(data)-a)
        assert all(len(m) == r for m in masks)
        counts = triangles(k, masks)
        # Each full positive field is represented symbolically as
        # (flag * 2^(width-2)) + low + cancellation.
        fields = {e: (int(set(e) <= core), (n << (8*r)) + uniform + 7, 7)
                  for e, n in counts.items()}
        assert all(0 <= low < 2**(9*r) for _, low, _ in fields.values())
        low = {e: v-c for e, (_, v, c) in fields.items()}
        profiles.add((tuple(f[0] for f in fields.values()),
                      tuple(sum(v for e, v in low.items() if i in e) for i in range(k))))
        seen.add(tuple(low.values()))
        high = {(i, j) for (i, j), (flag, _, _) in fields.items() if flag}
        assert high == set(combinations(sorted(core), 2))
        stripped = {e: (v-uniform) >> (8*r) for e, v in low.items()}
        recovered = read_unique_rows(r, stripped)
        assert recovered == set(masks)
        for x in power_set(data):
            word = x | {b}
            assert g(len(core & word)) == 0
            direct = sum(g(len(s & word)) for s in recovered)
            assert direct == g(len(a & x))
            j = len(word)
            err = Q(comb(k, r) - j*comb(k-1, r-1) + comb(j, 2)*uniform, 2**(8*r))
            assert 0 <= err <= Q(r*r, 2**(5*r))
            cases += 1
    assert len(profiles) == 1 and len(seen) == comb(r, u)
    return cases


def constants():
    assert Q(39, 320) + Q(65, 65536) + Q(1, 1024) < Q(1, 8)
    for t in (1, 2, 7, 64):
        m = 1 + 256*t*t
        assert Q(1, 100) - Q(m*m+1, 2**m) >= Q(1, 200)
        # Bound the interpolation coefficient at 2 for every nonzero node.
        for i in range(1, t+1):
            coeff = Q(1)
            for j in range(t+1):
                if j != i:
                    coeff *= Q(1-256*j*j, 256*(i*i-j*j))
            assert abs(coeff) <= Q(2, 256*i*i)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Parity cut words and pure identities", parity())
    print("Tie and strict negative scales", ties())
    print("Marked traces with fixed profiles", sum(marked(r) for r in range(4, 9)))
    constants()
    print("Localization and interpolation constants passed")

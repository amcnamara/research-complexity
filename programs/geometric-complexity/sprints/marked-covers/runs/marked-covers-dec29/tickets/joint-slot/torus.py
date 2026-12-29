"""Interaction between a torus copy and one slot of the folded braid."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import sys

siblings = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(siblings / name) for name in ("one-slot", "short-witness")]
from blocks import comm, cycles, data, frame, inv, mul, pairs, perm, power, propagate, reverse, trace
from witness import joined, transitive

COMB = [2, 3, 4, 5, 3, 4]
TORUS = COMB + [1, 2]*5 + reverse(COMB)


def loop(i):
    """Loop strand 8 around the pair beginning at i, then undo the route."""
    route = list(range(7, i+1, -1))
    return route + [i+1, i, i, i+1] + reverse(route)


def interaction():
    v = [3, 2, 3, 5, 4]
    return v + comm(reverse(loop(1))*2, reverse(loop(3))*3) + reverse(v)


def shift(word, n):
    return [s+n if s > 0 else s-n for s in word]


def tails(n, w, p):
    """The last torus and folded plat, after the standard upper joins."""
    v = interaction()
    a = shift(w, 6)
    return (reverse(a) + v + [-8, 10] + [8]*(1+p) + [-10] + reverse(v) +
            a + list(range(7, n+6)) + TORUS)


def small():
    a = data["ops"]["A"]
    one = perm(5)
    doubles = [d for d in permutations(range(5))
               if sorted(map(len, cycles(d))) == [1, 2, 2]]
    assert len(doubles) == 15
    tables = {}
    for m in doubles:
        tables[m] = []
        for u, z in product(doubles, repeat=2):
            top = pairs(u, z, m)
            t = trace(top, TORUS, first=4)
            if t:
                tables[m].append((top, t[3]))
        assert Counter(lam for _, lam in tables[m]) == {one: 1, m: 8}

    v = interaction()
    assert len(v) == 126
    for left, lam in tables[a]:
        changed = propagate(left + [a, a, a], v)
        b = changed[7]
        assert changed[8] == a and mul(a, b) == mul(b, a)
        assert (a != b) == (lam == a)
    sample = pairs(perm(5, (2, 5), (3, 4)), perm(5, (1, 3), (4, 5)), a)
    assert (sample, a) in tables[a]
    assert propagate(sample + [a, a], v)[7] == perm(5, (1, 4), (2, 3))

    def chains(m, count):
        if not count:
            yield []
            return
        for left, _ in tables[m]:
            for pre in chains(left[0], count-1):
                yield pre + [left]

    # Use a six-port unknot and the empty surrounding word here, to check
    # the interaction separately from the larger simultaneous construction.
    for q in range(3):
        counts = []
        for p in (0, 30, 60, 90):
            total = 0
            for line in chains(a, q+1):
                top, before = joined([(t, TORUS) for t in line[:-1]] +
                                     [(line[-1], []), (pairs(a, a, a), [])])
                word = before + shift(tails(6, [], p), 6*q)
                t = trace(top, word, first=6*q+4)
                assert t and t[3] in (one, a)
                if mul(a, power(t[3], 15)) == one:
                    assert transitive(top)
                    total += 1
            assert total % 8 == 0
            counts.append(total//8)
        old = (9**(q+1)-(-7)**(q+1))//16
        assert counts == [old, old-(-7)**q]*2
        print("other copies, classes for 0,30,60,90:", q, counts, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    small()

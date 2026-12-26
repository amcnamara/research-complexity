"""Check the occurrence transfer on switched gates and the forward-only control."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import sys

tickets = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(tickets / "ge-unary-three"), str(tickets / "ge-unary-sparse-cost")]
from cost import gates
from four import verify_assembly
from split import check_one, needs, bits


def raw(gate):
    plus, minus, scale = gate
    names = tuple(x for x in plus+minus if x > 0)
    assert len(names) == len(set(names))
    for w in bits(len(names)):
        values = {0: 0, -1: 1, **dict(zip(names, w))}
        d = sum(values[i] for i in plus)-sum(values[i] for i in minus)
        if d:
            yield tuple(needs(j, a) for j, a in zip(names, w)), scale*d


def toy():
    # n=1. Four ports and just one row per link for local proof checks.
    # Variables 1 and 2 are activities. Gates 3..6 and 7..10 feed equality checks.
    network = [((-1, -1), (3, 4), 1), ((-1, 0), (5, 6), 1)]
    network.extend(((i,), (j,), 1) for i, j in zip(range(3, 7), (1, 1, 2, 2)))
    network.extend([((1, 2), (7, 8), 2), ((0, 0), (9, 10), 2)])
    network.extend(((i,), (j,), 2) for i, j in zip(range(7, 11), (-1, 0, 0, 0)))
    terms = [term for gate in network for term in raw(gate)]
    check_one(terms)
    verify_assembly(terms, 10, False)


def counts(n):
    incidence = Counter()
    for gate in gates(n):
        for cube, _ in raw(gate):
            incidence.update(map(abs, cube))
    assert max(incidence.values()) <= 20
    print("full network", n, "raw bits, largest raw occurrence",
          len(incidence), max(incidence.values()))


def scan():
    # Forbidden lifted word: first pair 10, second pair 00. Both raw bits
    # are zero. z1=1 iff the second block is chosen.
    for balanced in (False, True):
        law = Counter()
        for a, b, reverse in product(range(2), repeat=3):
            bad_last = (b, b) != (0, 0)
            switch = int(balanced and reverse and bad_last)
            law[switch, b, b] += F(1, 8)
            assert not (switch and not bad_last)
        assert sum(v for (w, _, _), v in law.items() if w) == (F(1, 4) if balanced else 0)
        if balanced:
            continue
        # Sum the retained Fourier coefficients by multiplying the factors.
        for q in range(1, 81):
            p = [F(0)]*(q+1)
            for (w, b, c), prob in law.items():
                f = [prob]+[F(0)]*q
                for x in [2*w-1, 1-2*b, 1-2*c]+[1]*(2*q):
                    f = [a+x*d for a, d in zip(f, [0]+f[:-1])]
                p = [a+d for a, d in zip(p, f)]
            total = sum(p)/2**(2*q+3)
            extra = comb(2*q, q-2) if q >= 2 else 0
            assert total == F(comb(2*q, q)+extra, 2**(2*q+3))
            assert total >= F(1, 8*(2*q+1))
    print("balanced and deterministic scans, forward-only prices through cutoff 80")


if __name__ == "__main__":
    scan()
    toy()
    counts(1)
    counts(2)

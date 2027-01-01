"""Exact controls for the component argument, no vertex or lift computation."""

from fractions import Fraction as Q
from itertools import combinations


def loss(j):
    return (j - 1) * (j - 2) // 2


def test():
    # Disjoint pairs of nearly identical masks in three separate label sets.
    # Different stages operate at arbitrarily unequal scales.
    r, h = 24, 3
    labels = frozenset(range(3 * r))
    weights = [10**131, 10**55, 1]
    cores = [frozenset(range(i * r, (i + 1) * r - 1)) for i in range(h)]
    trials = [(i, x, core | {x}, weights[i]) for i, core in enumerate(cores)
              for x in (i*r+r-1, ((i+1) % h)*r+r-1)]
    edges = list(combinations(sorted(labels), 2))
    mass = {e: sum(w for _, _, a, w in trials if set(e) <= a) for e in edges}
    c, t = Q(1, 2*h), 6*h
    remaining = labels
    stages = []
    for i, core in enumerate(cores):
        live = [(a, w) for _, _, a, w in trials if len(a & remaining) >= 2]
        delta = sum(w for _, w in live)
        assert delta == 2 * sum(weights[i:])
        top = frozenset(e for e in edges if mass[e] >= c*delta)
        high = frozenset(j for e in top if set(e) <= remaining for j in e)
        assert all(sum(w for a, w in live if j in a) >= c*delta for j in high)
        extra = (core & remaining) - high
        assert len(extra) < 2
        remaining = remaining - high - extra
        exit_rows = [(a, w) for a, w in live if len(a & remaining) <= 1]
        stages.append((live, top, high, extra, remaining, exit_rows))
    assert all(len(a & remaining) <= 1 for _, _, a, _ in trials)

    unusual = labels - set(range(1, r))
    orders = [sorted(edges, key=lambda e: -mass[e]), sorted(edges, key=mass.get),
              sorted(edges, key=lambda e: not set(e) <= unusual),
              sorted(edges, key=lambda e: ((53*e[0]+149*e[1]) % 101, e))]
    tested = reversals = negative = corrections = 0
    for order in orders:
        for length in range(len(labels)+1):
            for step in (1, 5, 13):
                original = frozenset((j*step+3) % len(labels) for j in range(length))
                payload = original
                predicted = labels
                paid = 0
                for live, top, high, extra, remaining, exit_rows in stages:
                    guessed = set(order[:len(top)])
                    if guessed != top:
                        assert max(mass[e] for e in guessed-top) < min(
                            mass[e] for e in top-guessed)
                        reversals += 1
                    marked = frozenset(j for e in guessed if set(e) <= predicted for j in e)
                    predicted = predicted - marked - extra
                    chosen = marked & payload
                    if len(chosen) >= t:
                        payload -= chosen
                        for a, w in live:
                            x, y = len(a & chosen), len(a & payload)
                            paid += w * (x*y + x*(x-1)//2-x)
                        # Inspect one actual t-subset bracket, including off-order signs.
                        sample = set(sorted(chosen)[:t])
                        m = len(chosen)
                        bracket = sum(w * (m*(m-1)*z*(z-1) - 2*m*(t-1)*z)
                                      for a, w in live for z in [len(a & sample)])
                        if bracket < 0:
                            assert sample - high
                            negative += 1
                    word = payload & predicted
                    kept = payload - word
                    for a, w in exit_rows:
                        j = len(a & payload)
                        proxy = len(a & kept) + len(a & remaining & word)
                        assert j - proxy == len((a & word) - remaining)
                        if j != proxy:
                            assert (word & a) - remaining
                            corrections += 1
                        paid += w * (loss(proxy) + (j-proxy)*(j+proxy-3)//2)
                assert paid == sum(w * loss(len(original & a)) for _, _, a, w in trials)
                tested += 1
    assert reversals and negative and corrections
    print(tested, reversals, negative, corrections)


if __name__ == "__main__":
    test()

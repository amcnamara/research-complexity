"""The exact tie-refinement test in one selector of the binary product."""
from itertools import product
from math import factorial


def check(q):
    # We use 3/2 + (l+1)/(8q) in units 1/(8q). All rows have
    # constant weights across right labels only for this replay.
    x = [12*q + l+1 for l in range(q)]
    counts = {}
    signatures = {}
    for u in product(range(q+1), repeat=q):
        hist = tuple(u.count(j) for j in range(q))
        labels = tuple(u.index(j) for j, count in enumerate(hist) if count == 1)
        sign = []
        for j in range(q):
            bucket = sum(x[l] for l in range(q) if u[l] == j)
            for h in range(q-1):
                gap = 3 * bucket - 2*x[h] - x[h+1]
                assert gap
                sign.append(gap > 0)
                # Contraction on the jth input column never vanishes.
                coeff = 3*sum(1 << l for l in range(q) if u[l] <= j)
                assert coeff != 4*(1 << h)
        signatures[u] = tuple(sign)
        assert counts.setdefault(hist, {}).setdefault(tuple(sign), labels) == labels
    for hist, readings in counts.items():
        assert len(readings) == factorial(q)//factorial(q - hist.count(1))
    for j in range(q):
        for h in range(q-1):
            def singleton(l):
                return tuple(j if i == l else q for i in range(q))
            a, b = signatures[singleton(h)], signatures[singleton(h+1)]
            assert [i for i in range(len(a)) if a[i] != b[i]] == [j*(q-1)+h]
    print("q / positions / histograms / isolated columns",
          q, len(signatures), len(counts), q*(q-1))


if __name__ == "__main__":
    for q in (3, 4, 5):
        check(q)

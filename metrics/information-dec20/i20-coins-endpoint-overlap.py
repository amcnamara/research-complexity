"""Check the overlap recoupling, two history distributions and parity failure."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, log2, prod


def marginal(law, f):
    out = Counter()
    for a, p in law.items():
        if p:
            out[f(*a)] += p
    return out


def H(law, *indices):
    mass = marginal(law, lambda *a: tuple(a[i] for i in indices))
    return -sum(float(p)*log2(p) for p in mass.values())


def info(law, i, j, *given):
    return (H(law, i, *given) + H(law, j, *given)
            - H(law, *given) - H(law, i, j, *given))


def tilt(n):
    # Singular binary observation. Three reports exclude the input.
    # The shared seed, encoder coin and decoder coin all affect the protocol.
    words = list(product(range(2), repeat=n))
    law = Counter()
    for x, y, seed, coin, tape in product(words, words, range(2), range(2), range(2)):
        py = prod(row[a][b] for a, b in zip(x, y))
        if not py:
            continue
        m = (sum(x) + coin + seed) % 2
        z = tuple((a + i + sum(y) + m + tape + i*seed) % 3
                  for i, a in enumerate(y))
        law[x, (seed, m), y, z] += (py * F(1, 2**(n+1))
                                      * F(1+coin, 3)*F(1+2*tape, 4))
    assert sum(law.values()) == 1
    pairs = marginal(law, lambda x, j, y, z: (x, z))
    kept = {(x, j, y, z): p*min(1, F(1, 4**n)/pairs[x, z])
            for (x, j, y, z), p in law.items() if all(a != b for a, b in zip(x, z))}
    alpha = sum(kept.values())
    return alpha, {a: p/alpha for a, p in kept.items()}


row = ((F(1), F(0)), (F(1, 3), F(2, 3)))


def restore(q, n):
    # Sequential diagonal-maximal couplings given old prefixes. At zero
    # old atom there is no branch of the original sample to restore.
    prefixes = [marginal(q, lambda x, j, y, z: (x, j, y[:i])) for i in range(n+1)]
    out = Counter()
    null = 0
    for (x, j, y, z), mass in q.items():
        law = {(): mass}
        for i, (a, b) in enumerate(zip(x, y)):
            old = prefixes[i+1][x, j, y[:i+1]] / prefixes[i][x, j, y[:i]]
            null += (old == 1 and row[a][b] < 1)
            match = min(1, row[a][b]/old)
            law = {w+(c,): p*v for w, p in law.items()
                   for c, v in ((b, match), (1-b, 1-match)) if v}
        for fresh, p in law.items():
            out[x, j, y, z, fresh] += p
    assert marginal(out, lambda x, j, y, z, w: (x, j, y, z)) == q
    joint = marginal(out, lambda x, j, y, z, w: (x, j, w))
    for (x, j, _), mass in prefixes[0].items():
        for w in product(range(2), repeat=n):
            assert joint[x, j, w] == mass * prod(row[a][b] for a, b in zip(x, w))
    return out, null


def test(n):
    alpha, q = tilt(n)
    law, null = restore(q, n)
    edit = sum(p*sum(a != b for a, b in zip(y, w))
               for (x, j, y, z, w), p in law.items())/n
    assert edit**2 <= -log2(alpha)/n
    old = info(law, 0, 3, 1, 2)
    new = info(law, 0, 3, 1, 4)
    cost = H(law, 2, 4) - H(law, 4)
    assert abs(info(law, 3, 4, 0, 1, 2)) < 1e-10
    assert new <= old + cost + 1e-10
    worst = 0
    for order in permutations(range(n)):
        defect = uncertainty = 0
        for k, i in enumerate(order):
            def site(x, j, y, z, w):
                past = tuple(x[h] for h in order[:k])
                future = tuple(w[h] for h in order[k+1:])
                return x[i], (past, j, future), w[i], z[i]
            local = marginal(law, site)
            assert abs(info(local, 2, 1, 0)) < 1e-10
            defect += info(local, 0, 3, 1, 2)
            uncertainty += H(local, 0, 1, 2) - H(local, 1, 2)
        worst = max(worst, defect)
        assert defect <= new + 1e-10
        assert abs(uncertainty - H(law, 0, 1, 4) + H(law, 1, 4)) < 1e-10
    return alpha, len(q), len(law), null, edit, old, new, cost, worst


def histories(n):
    # For each particular upgraded set of size k, sum over possible
    # original subsets. Full mass for this k is binomial times that value.
    m = n-1
    total = 0
    for k in range(n):
        p = sum(F(comb(k, j), n*comb(m, j)*2**(m-j)) for j in range(k+1))
        assert 0 < p <= F(2, n*comb(m, k))
        total += comb(m, k)*p
    assert total == 1


def parity(n):
    # After conditioning iid fair bits on even parity, the first n-1
    # are fair. Sequential restoration changes only the last bit.
    words = list(product(range(2), repeat=n))
    even = [w for w in words if sum(w) % 2 == 0]
    assert all(len({w[:i]+w[i+1:] for w in even}) == len(even) for i in range(n))
    coupled = [(w, w[:-1]+(b,)) for w in even for b in range(2)]
    assert sorted(v for _, v in coupled) == words
    assert sum(w != v for w, v in coupled) == len(even)


if __name__ == "__main__":
    for n in range(2, 5):
        print("n, overlap, tilted, restored, nulls, edit, old/new/cost, local:", n, *test(n))
    for n in range(1, 65):
        histories(n)
    for n in range(2, 13):
        parity(n)
    print("Upgraded subset sizes checked:", sum(range(1, 65)), "Parity lengths:", 11)

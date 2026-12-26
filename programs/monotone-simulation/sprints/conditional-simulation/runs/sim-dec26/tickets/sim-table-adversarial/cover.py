"""Finite Boolean erasure tests. No instance of HC is needed."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, prod


def subsets(items, stop=None):
    for i in range(1+(len(items) if stop is None else min(stop, len(items)))):
        yield from map(frozenset, combinations(items, i))


count = Counter()

# Erase labels of independent zero groups. On each small lift the OR of
# proofs can retain more probability than the best proof chosen in advance.
n, d = 6, 2
labels = frozenset(range(n))
draws = list(product(range(d), repeat=n))
samples = []
for a in range(6):
    proofs = []
    for h in range(3):
        proofs.append(tuple(frozenset(j for j in range(d)
                                      if (a+3*i+2*j+h*(i+1)) % 5 < 2)
                            for i in labels))
    samples.append(proofs)


def single(p, e):
    return prod((Fraction(d-len(p[i]), d) for i in e), start=Fraction(1))


def boolean(proofs, e):
    good = sum(any(all(w[i] not in p[i] for i in e) for p in proofs) for w in draws)
    return Fraction(good, len(draws))


values = {e: sum(boolean(ps, e) for ps in samples) / len(samples)
          for e in subsets(labels)}
for e in subsets(labels):
    best = sum(max(single(p, e) for p in ps) for ps in samples) / len(samples)
    assert values[e] >= best
    count["beats_best"] += values[e] > best
for i in subsets(labels, 2):
    choose = [max(ps, key=lambda p: single(p, i)) for ps in samples]
    s = [single(p, i) for p in choose]
    mass = sum(s) / len(samples)
    assert values[i] >= mass > 0
    weight = [2*sum(v*Fraction(len(p[j]), d) for p, v in zip(choose, s))/sum(s)
              for j in labels]
    for e in subsets(labels):
        assert values[e] >= values[e | i]
        mass_both = sum(single(p, e | i) for p in choose) / len(samples)
        loss = sum((weight[j] for j in e-i), Fraction(0))
        assert values[e] >= mass_both >= mass*(1-loss/2)
        if values[e] < mass/2:
            assert loss >= 1
            count["bad"] += 1
        count["extensions"] += 1
        count["alternative"] += values[e | i] > mass_both

# Different successful draws for different challenges. One of m+1 modes
# is active. Each mode reads its full m-set. No common successful draw.
for m in range(1, 4):
    paid = [frozenset(range(i*m, (i+1)*m)) for i in range(m+1)]
    for i in subsets(frozenset().union(*paid), m):
        assert any(not (z & i) for z in paid)
        count["modes"] += 1
    assert all(0 < len(p) <= m for p in paid)
    for size in (1, 2, 4):
        # A fixed guess must match the fair orientation on its whole
        # support, while the address has to land in this support.
        for guess in product(range(3), repeat=size):  # 0, 1, or no guess
            used = sum(y < 2 for y in guess)
            hits = sum(all(y == 2 or y == x for x, y in zip(word, guess))
                       and guess[a] < 2 for word in product(range(2), repeat=size)
                       for a in range(size))
            assert Fraction(hits, size * 2**size) == Fraction(used, size * 2**used)
            assert 2*hits <= 2**size
            count["address"] += 1

# Actual OR of the successful threshold proofs. A low group loses its
# absence certificate exactly when the corresponding label is suppressed.
for l in range(3, 11):
    items = frozenset(range(l))
    half = ceil(l/2)
    limit = l-half+1
    accepted = list(map(frozenset, combinations(items, half)))
    for e in subsets(items):
        good = any(not e.intersection(p) for p in accepted)
        assert good == (len(e) < limit)
        count["boolean"] += 1
        if good:
            continue
        for i in subsets(items, l//6):
            cost = Fraction(l-len(i), limit-len(i))
            assert cost <= 3 and Fraction(len(e-i), limit-len(i)) >= 1
            count["certificates"] += 1
    for m in range(l//6+1):
        assert comb(l-m, limit-m) > 0
        assert l-limit+1 == half
        # Minimal failure extensions through a challenge of size m.
        optimum = Fraction(comb(l-m, limit-m), comb(l-m-1, limit-m-1))
        assert optimum == Fraction(l-m, limit-m)
        count["tight"] += 1

assert count["alternative"] and count["bad"] and count["beats_best"]
print(dict(count))

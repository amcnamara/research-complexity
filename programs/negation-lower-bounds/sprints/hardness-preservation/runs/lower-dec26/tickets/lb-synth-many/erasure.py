"""Check the mask averaging inequality on finite, dependent laws."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2
from random import Random


def entropy(dist):
    return -sum(float(p)*log2(float(p)) for p in dist.values() if p)


def project(law, function):
    out = defaultdict(F)
    for x, weight in law.items():
        out[function(x)] += weight
    return out


def check():
    rng = Random(87512)
    m = 6
    cube = list(product(range(2), repeat=m))
    systems = masks = terms = 0
    for _ in range(16):
        bits = [tuple(range(start, start+2)) for start in (0, 2, 4)]
        raw = [[{u: rng.randrange(2) for u in range(m)
                 if u not in own and rng.randrange(2)}
                for _ in range(3)] for own in bits]
        weights = [rng.randrange(15) for _ in cube]
        law = {x: F(t, sum(weights)) for t, x in zip(weights, cube) if t}
        beta, q = rng.choice([F(1, 16), F(3, 32)]), rng.choice([F(1, 3), F(1, 4)])
        cost = [sum(-float(p)*log2(float((1-beta, beta)[x[i]]))
                    for x, p in law.items()) for i in range(m)]
        d = sum(cost) - entropy(law)
        total = charge = mass = 0
        for mask in cube:
            prob = (1-q)**sum(mask)*q**(m-sum(mask))
            mass += prob
            visible = {i for i in range(m) if mask[i]}
            terms_here = 0
            for h, own in enumerate(bits):
                jobs = [a for a in raw[h] if a.keys() <= visible]
                hide = set(own)-visible
                if not jobs or not hide:
                    continue

                def before(x):
                    failures = tuple(all(x[u] != b for u, b in a.items()) for a in jobs)
                    return (failures, tuple(x[i] for i in own if i not in hide))

                def after(x):
                    return (before(x), tuple(x[i] for i in own if i in hide))

                conditional = entropy(project(law, after)) - entropy(project(law, before))
                local = sum(cost[i] for i in hide)-conditional
                assert local >= -1e-9
                terms_here += local
                terms += 1
            assert terms_here <= d+1e-9
            total += float(prob)*terms_here
            charge += float(prob)*sum(all(mask[u] for u in a)
                                      for batch in raw for a in batch)
            masks += 1
        assert mass == 1 and total <= d+1e-9
        assert abs(charge-sum(float((1-q)**len(a)) for batch in raw for a in batch)) < 1e-8
        systems += 1
    print("laws, masks, nonempty local comparisons", systems, masks, terms)


if __name__ == "__main__":
    check()

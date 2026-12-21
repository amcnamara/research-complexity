"""Small exact controls for adaptive crossing ranks and independent activation."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import factorial, prod

PM = (-1, 1)


def activation():
    checks = 0
    for q in map(F, ("1/10", "1/3", "1/2", "3/4")):
        b = 1 - (1-q)**3
        for x in product(PM, repeat=6):
            hits = (prod(x[:3]) == 1, prod(x[3:]) == -1)
            observed = 0
            for mask in product((0, 1), repeat=6):
                prob = q**sum(mask) * (1-q)**(6-sum(mask))
                for i in range(2):
                    if any(mask[3*i:3*i+3]):
                        prob *= 2*hits[i]
                observed += prob
            target = (1+b*prod(x[:3]))*(1-b*prod(x[3:]))
            assert observed == target
            checks += 1
    return checks


def residual():
    # Exact square of (3), including zero weights.
    checks = 0
    for m in range(1, 5):
        for seed in range(42):
            def a(i, j, k):
                return (seed*(1 + i*j + 5*k) + i + j*j + 2*i*k) % 11
            perms = list(permutations(range(m)))
            numerator = sum(prod(a(i, p[i], s[i]) for i in range(m))
                            for p, s in product(perms, repeat=2))
            rows = prod(sum(a(i, j, k)**2
                            for j, k in product(range(m), repeat=2))
                        for i in range(m))
            assert numerator**2*m**(2*m) <= factorial(m)**4*rows
            checks += 1
    return checks


def adaptive():
    # With b=1/2 a product sum of absolute value 2 first crosses.
    steps = 10
    edges = list(product(range(2), repeat=3))
    schedules = [(subset, signs) for h in range(3)
                 for subset in combinations(range(steps//2), h)
                 for signs in product(PM, repeat=h)]
    post_total = dict.fromkeys(schedules, 0)
    models = [(tuple((i, p[i], s[i]) for i in range(2)), eps)
              for p, s in product(permutations(range(2)), repeat=2)
              for eps in product(PM, repeat=2)]
    full_total = dict.fromkeys(models, 0)
    after = 0
    both = 0
    for word in product(PM, repeat=steps):
        tally = dict.fromkeys(edges, 0)
        record = {e: [] for e in edges}
        crossed = []
        pivot = 0
        for j, y in enumerate(word):
            e = edges[pivot]
            record[e].append(y)
            tally[e] += y
            if e not in crossed and abs(tally[e]) >= 2:
                crossed.append(e)
            # Sometimes revisit and sometimes move to a disjoint triple.
            if j % 3 == 2:
                pivot = (7-pivot if y > 0 else (pivot+1) % len(edges))
        post = []
        for e in crossed:
            ys = record[e]
            first = next(i for i in range(2, len(ys)+1)
                         if abs(sum(ys[:i])) >= 2)
            post.append(ys[first:])
            after += int(first < len(ys))
        for key in schedules:
            subset, signs = key
            post_total[key] += prod(1 + F(s*y, 2)
                                    for rank, s in zip(subset, signs)
                                    if rank < len(post) for y in post[rank])
        x = word[-6:]
        def chi(e):
            return prod(x[2*i+v] for i, v in enumerate(e))
        likes = {(e, s): prod(1+F(y*s, 2) for y in record[e])
                 for e in edges for s in PM}
        for (es, signs) in models:
            full_total[es, signs] += prod(likes[e, s] for e, s in zip(es, signs))
            if signs != (1, 1):
                continue
            both += int(all(e in crossed for e in es))
            weights = {sig: prod(likes[e, s] for e, s in zip(es, sig))
                       for sig in product(PM, repeat=2)}
            num = sum(w * sum(chi(e)*s for e, s in zip(es, sig))
                      for sig, w in weights.items())
            score = sum(chi(e)*F(likes[e, 1]-likes[e, -1],
                                 likes[e, 1]+likes[e, -1]) for e in es)
            assert num == sum(weights.values())*score
    assert after and both
    assert set(post_total.values()) == set(full_total.values()) == {2**steps}
    return 2**steps, len(post_total), len(full_total), after, both


if __name__ == "__main__":
    print("activation, residual", activation(), residual())
    print("paths, schedules, signed laws, revisits, both crossed", adaptive())

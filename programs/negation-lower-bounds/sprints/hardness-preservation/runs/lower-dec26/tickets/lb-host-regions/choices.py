"""Check noncanonical coverage, product choices and list sampling on small slices."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import log2, prod
from random import Random


def check():
    rnd = Random(129)
    counts = Counter()
    for length in range(1, 5):
        choices = tuple(product((0, 1), repeat=length))
        for _ in range(20):
            clause = range(length)
            words = list(range(7))
            r = [[rnd.randrange(2) for i in clause] for x in words]
            p = [[rnd.randrange(2) for i in clause] for x in words]
            accepted = [x for x in words if all(r[x][i] or p[x][i] for i in clause)]
            if not accepted:
                continue
            counts["terms"] += 1
            weights = {x: rnd.randrange(1, 10) for x in accepted}
            total = sum(weights.values())
            mu = {x: Q(w, total) for x, w in weights.items()}
            a = [sum((mu[x] for x in accepted if not r[x][i]), Q(0)) for i in clause]
            b = [sum((mu[x] for x in accepted if not p[x][i]), Q(0)) for i in clause]
            theta = [v/(u+v) if u+v else Q(1, 3) for u, v in zip(a, b)]
            law = {s: prod(theta[i] if s[i] else 1-theta[i] for i in clause) for s in choices}
            assert sum(law.values()) == 1
            canonical = {tuple(1-p[x][i] for i in clause) for x in accepted}
            covers, success = {}, {}
            for s in choices:
                raw = {x for x in words if all(r[x][i] for i in clause if s[i])}
                residual = [i for i in clause if any(not r[x][i] for x in raw)]
                covers[s] = {x for x in raw if all(p[x][i] for i in residual)}
                success[s] = {x for x in raw if all(p[x][i] for i in clause if not s[i])}
                assert success[s] <= covers[s] <= set(accepted)
                counts["noncanonical"] += int(s not in canonical)
                counts["strict"] += int(success[s] != covers[s])
            z = {x: sum(law[s] for s in choices if x in success[s]) for x in accepted}
            assert all(z.values())
            cost = sum(-float(mu[x])*log2(z[x]) for x in accepted)
            entropy = sum(float(v)*log2((a[i]+b[i])/v) for i in clause
                          for v in (a[i], b[i]) if v)
            assert abs(cost - entropy) < 1e-10
            for m in (1, 2, 3):
                delta = max(sum(mu[x] for x in set.union(*(covers[s] for s in draw)))
                            for draw in combinations_with_replacement(choices, m))
                mixture = sum(mu[x]*(1-(1-z[x])**m) for x in accepted)
                assert mixture <= delta
                for level in range(7):
                    event = sum(mu[x] for x in accepted if m*z[x]*2**level >= 1)
                    assert Q(5, 8)*event <= 2**level * delta
                    counts["tails"] += 1
                counts["lists"] += 1
    return dict(counts)


def joint():
    # Arbitrary correlated selectors depending on the word.
    count = 0
    rng = Random(512)
    for _ in range(200):
        relation = []
        for _ in range(6):
            row = [rng.randrange(5) if rng.randrange(2) else 0
                   for _ in range(10)]
            row[rng.randrange(10)] += 1
            relation.append(row)
        joint_mass = sum(map(sum, relation))
        col = list(map(sum, zip(*relation)))
        mi = surprise = 0.
        for row in relation:
            mass = sum(row)
            z = sum(c for w, c in zip(row, col) if w) / joint_mass
            surprise -= (mass/joint_mass)*log2(z)
            mi += sum((w/joint_mass)*log2(w*joint_mass/(c*mass))
                      for w, c in zip(row, col) if w)
        assert mi + 1e-10 >= surprise
        count += 1
    return count


if __name__ == "__main__":
    print(check(), joint())

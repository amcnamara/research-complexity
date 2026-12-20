"""Six-cycle checks. Exact integer scores first, floating checks second."""
from cmath import exp as phase
from itertools import combinations, product
from math import exp, log, sin
from random import Random

edges = [(i, (i+j) % 3) for i in range(3) for j in range(2)]
A = range(6)


def dense(rng, m):
    fields = [[rng.randint(-11, 11) for _ in A] for _ in range(m)]
    couplings = [(i, j, a, b, [[rng.randint(-12, 12) for _ in range(3)]
                              for _ in range(3)])
                 for i, j in combinations(range(m), 2) for a, b in product(range(2), repeat=2)]
    def score(w):
        return (sum(row[s] for row, s in zip(fields, w))
                + sum(v[edges[w[i]][a]][edges[w[j]][b]] for i, j, a, b, v in couplings))
    return score


def integer_checks():
    rng = Random(598)
    count = 0
    assert len({tuple(sorted((x[0], y[0]))) + tuple(sorted((x[1], y[1])))
                for x, y in combinations(edges, 2)}) == 15
    for _ in range(12):
        score = dense(rng, 5)
        for active in combinations(range(5), 3):
            rest = [i for i in range(5) if i not in active]
            base = [[rng.choice(A) for _ in range(5)] for _ in range(3)]
            for i in rest:
                base[1][i] = (base[0][i]+1) % 6

            def H(x):
                w = [b.copy() for b in base]
                for i, s in zip(active, x):
                    for a in w:
                        a[i] = s
                return score(w[0])+score(w[1])-2*score(w[2])

            c = H([0]*3)
            vals = [[H([s if j == k else 0 for k in range(3)])-c for s in A]
                    for j in range(3)]
            for row in vals:
                assert sum(row[::2]) == sum(row[1::2])
            for x in product(A, repeat=3):
                assert H(x) == c+sum(row[s] for row, s in zip(vals, x))
                count += 1
    return count


def strips():
    rng = Random(461)
    words = list(product(A, repeat=4))
    tests = 0
    for weights in ([1]*6, [1, 4, 2, 3, 2, 4]):
        p = [v/sum(weights) for v in weights]
        lp = [sum(log(p[s]) for s in x) for x in words]
        for mode in range(3):
            f = dense(rng, 4)
            h = [f(w) for w in words]
            for angle in (0.15, 1., 2.5, 4., 6.):
                # Three alternatives, including a proposal with a boundary resonance.
                vals = [[.03*a for a in h], [4*a for a in h],
                        [b-angle*x.count(0) for b, x in zip(lp, words)]][mode]
                z = max(vals)
                log_z = z + log(sum(exp(a-z) for a in vals))
                rel = [a-log_z-b for a, b in zip(vals, lp)]

                def value(u):
                    return abs(sum(phase(b+u*r+1j*angle*x.count(0))
                                   for b, r, x in zip(lp, rel, words)))

                loss = 4*min(p)**3*sin(angle/2)**2/3
                for t in (-1.1, 0., .005, .3, 1., 7.):
                    a, b = value(t*1j), value(2*t*1j)
                    assert a*a*b <= exp(-loss)+1e-10
                    if mode == 2 and t == 1:
                        assert abs(a-1) < 1e-10 and b < 1-1e-5
                    tests += 1
                for delta in (.0001, .2, .7, .95):
                    assert value(1-delta) <= exp(-delta*loss/5)+1e-10
                    tests += 1
    return tests


def overlap():
    # A whole six-letter exact type with one word per permutation.
    # Proposals include nulls, deterministic terms and mass outside the level.
    rng = Random(510)
    words = list(product(A, repeat=6))
    hit = [i for i, w in enumerate(words) if len(set(w)) == 6]
    assert len(hit) == 720
    u = 1/len(words)
    target = 1/len(hit)
    mixtures = [[.03*u for i in hit], [float(i == hit[0])*.24 for i in hit],
                [0. for i in hit]]
    for weight in (.09, .64):
        f = dense(rng, 6)
        v = [exp(.08*f(w)) for w in words]
        total = sum(v)
        mixtures.append([weight*v[i]/total for i in hit])
    v = sum(min(target, sum(x)) for x in zip(*mixtures))
    for d in (.00001, .01, .3, .75):
        c = sum((a**(1-d))*u**d for row in mixtures for a in row)
        assert v*(u/target)**d <= c+1e-12
        assert c <= len(mixtures)**d
    return len(hit)


if __name__ == "__main__":
    print("exact active assignments", integer_checks())
    print("numerical boundary and strip probes", strips())
    print("balanced target atoms", overlap())

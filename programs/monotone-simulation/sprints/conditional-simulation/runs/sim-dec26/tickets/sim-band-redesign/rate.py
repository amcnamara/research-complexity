"""Finite checks for predicting the rank when reserve collisions are free."""
from collections import defaultdict
from itertools import permutations
from math import exp, fsum, log2, sqrt
from random import Random


def programs(p):
    return [q for q in permutations(range(p**3), p)
            if len({x//p for x in q}) == p]


def entropy(prob):
    return -fsum(v*log2(v) for v in prob if v > 0)


def check_address(p, words):
    # Uniform input program. Enumerate both reports and every posterior reserve.
    b = p**3
    checked = 0
    for num in (0, 1, 3, 8, 19, 50, 99, 100):
        t = num/100
        masses = defaultdict(list)
        for q in words:
            for j, x in enumerate(q):
                masses[x].append((q, (t/(p-1) if j else 1-t)/len(words)))
        assert len(masses) == b
        error = 0
        actual_info = 0
        for x, table in masses.items():
            prob = fsum(w for _, w in table)
            assert abs(prob-1/b) < 1e-12
            reserve = [0.0]*b
            for q, w in table:
                reserve[q[0]] += w/prob
                if w:
                    actual_info += w*log2(w*len(words)/prob)
            assert abs(reserve[x]-(1-t)) < 1e-11
            for q, w in table:
                collision = sum(reserve[a] for a in q)
                assert abs(collision-(1-t+t*(p-1)/(b-p))) < 1e-11
                # Charge one miss only on data reports that avoid collision.
                if q[0] != x:
                    error += w*(1-collision)
                checked += 1
        assert abs(error-t*t*(1-(p-1)/(b-p))) < 1e-10
        expected = log2(b)-entropy((t, 1-t))-t*log2(p-1)
        assert abs(actual_info-expected) < 1e-10
    return checked


def bin_check(p, words):
    # Split each bucket internally. Enumerate all cutoffs for both
    # small role counts, including the posterior collision chance.
    checked = 0
    for width in range(1, p+1):
        bins = (p+width-1)//width

        def key(x):
            return x//p, (x % p)*bins//p

        counts = defaultdict(int)
        for q in words:
            counts[q[0]] += 1
        for q in words:
            candidates = [j for j in counts if key(j) == key(q[0])]
            assert max(1, width//2) <= len(candidates) <= width
            assert set(candidates).intersection(q) == {q[0]}
            assert counts[q[0]]*len(candidates) == sum(counts[j] for j in candidates)
            checked += 1
    return checked


def conditional_checks(p, words, rng, repetitions):
    # Fix an arbitrary conditional law on programs and a success value
    # no greater than the conditional chance of avoiding the reserve.
    b = p**3
    classes = [0, 0, 0, 0]
    for _ in range(repetitions):
        j = rng.randrange(b)
        K = rng.randrange(2, 10)
        factors = [rng.randrange(1, 6)*b, rng.randrange(1, 6)*b/(p-1), 1]
        weights = [factors[0 if q[0] == j else 1 if j in q else 2]*rng.random()
                   for q in words]
        total = fsum(weights)
        prob = [w/total for w in weights]
        reserve = [0.0]*b
        for q, w in zip(words, prob):
            reserve[q[0]] += w
        heavy = {i for i, s in enumerate(reserve) if s >= 1/K}
        assert len(heavy) <= K
        rare = cost = gain = miss = t = w = moment = tilted = 0.0
        for q, mass in zip(words, prob):
            collision = fsum(reserve[i] for i in q)
            low = fsum(reserve[i] for i in q if i not in heavy)
            mark = (1-collision)*rng.random()**4
            label = 3 if q[0] in heavy or mark >= 1/K else 2 if heavy.intersection(q) else 0
            classes[label] += 1
            t += mass*(label == 2)
            w += mass*(label == 0)
            rare += mass*low
            cost += mass*label
            gain += mark/len(words)
            miss += mass*(1-collision-mark)
            moment += p**(K*low)/len(words)
            tilted += p**label/len(words)
        kl = log2(len(words))-entropy(prob)
        assert moment <= 2*exp(K/p)+1e-9
        assert kl >= K*log2(p)*rare-log2(moment)-1e-9
        assert tilted <= 1+2*K+b*K*gain+1e-9
        assert kl >= cost*log2(p)-log2(tilted)-1e-9
        assert w+t*(t+w) <= miss+rare+1/K+1e-9
        assert abs(cost-(3-t-3*w)) < 1e-9
    return [classes[i] for i in (0, 2, 3)]


def rate(e):
    c = 3-2*sqrt(2)
    return 3-sqrt(e) if e <= c*c else (1-e)/(2*c)


def support():
    c = 3-2*sqrt(2)
    comparisons = strict = 0
    for n in range(1, 81):
        for a in range(n+1):
            for b in range(n+1-a):
                t, w = a/n, b/n
                x, q = w+(t+w)*t, 3-t-3*w
                assert q >= rate(x)-1e-10
                comparisons += 1
                if b == 0:
                    strict += q < 3*(1-x)-1e-10
    for i in range(10001):
        e = i/10000
        t = min(c, sqrt(e))
        use = (1-e)/(1-t*t)
        assert abs(use*(3-t)-rate(e)) < 1e-10
        assert abs(use*t*t+(1-use)-e) < 1e-10
    return comparisons, strict, 10001


def offsets():
    cases = 0
    rng = Random(327)
    for _ in range(500):
        C = rng.randrange(2, 15)
        D = rng.randrange(C, 10*C)
        # Any retained Boolean list has at most one fall per address
        # between two zero keys, even if either endpoint is omitted.
        bits = [rng.randrange(2) for _ in range(2*(D+C+1))]
        keep = [i for i in range(len(bits)) if bits[i]]
        falls = [y for x, y in zip(keep, keep[1:]) if x % 2 == 1 and y % 2 == 0]
        left = [sum(i <= 2*j for i in falls) for j in range(C+1)]
        right = [sum(i <= 2*(D+j) for i in falls) for j in range(C+1)]
        offset = rng.randrange(10*D)
        u = offset+min(left)
        for l in left:
            for r in right:
                assert u <= offset+l and u+D+C >= offset+r
                cases += 1
    return cases


if __name__ == "__main__":
    rng = Random(1226)
    for p, reps in ((2, 250), (3, 65)):
        choices = programs(p)
        print(p, "roles, programs, reported cases", len(choices), check_address(p, choices))
        print("bins and reserves", bin_check(p, choices))
        print("conditional counts at prices 0, 2, 3", conditional_checks(p, choices, rng, reps))
    print("support checks, strict gains, mixtures", support())
    print("rank offset comparisons", offsets())

"""Small diagnostics for reciprocal tilts and conflicts between guard records."""
from itertools import permutations, product
from math import isclose, sqrt
from random import Random


def likelihood():
    n = 4
    words = range(1 << n)
    theta = (3-sqrt(5))/2
    mass = [theta**i.bit_count()*(1-theta)**(n-i.bit_count()) for i in words]
    triples = sorted({sum(1 << i for i in t) for t in permutations(range(n), 3)})
    counts = [0, 0]
    worst = 0
    for a, b, s, p in product(range(n), range(n), triples, triples):
        result = 0
        for x, y in product(words, repeat=2):
            q, r = 0.5*bool(s & x), 0.5*bool(p & y)
            a_ratio = q/theta if y >> a & 1 else (1-q)/(1-theta)
            b_ratio = r/theta if x >> b & 1 else (1-r)/(1-theta)
            result += mass[x]*mass[y]*a_ratio*b_ratio
        reciprocal = bool((s >> b & 1) and (p >> a & 1))
        counts[reciprocal] += 1
        if not reciprocal:
            assert isclose(result, 1, abs_tol=1e-12)
        else:
            worst = max(worst, abs(result-1))
    assert worst > 0.01
    print("nonreciprocal and reciprocal pairs, largest reciprocal error", *counts, round(worst, 8))


def cycles():
    # Opposite proposals reading one another are banned on all slots.
    rng = Random(92851)
    positions = tuple(range(12))
    guards = tuple(range(8))
    base = positions[8:]
    checked = 0
    for a, b, c, d in permutations(guards, 4):
        old = {(0, a, b), (1, b, a)}
        assert any((1-side, y, x) in old for side, x, y in old)
        links = {(0, a, b), (1, b, c), (0, c, d), (1, d, a)}
        assert all((1-side, y, x) not in links for side, x, y in links)
        for j in base:
            # Mandatory links plus the new test avoid every reciprocal ban.
            now = links | {(0, a, j)}
            assert all((1-side, y, x) not in now for side, x, y in now)
            checked += 1
    # Compare projections of full local maps with the guarded equations.
    survivors = stray = 0
    for _ in range(1024):
        tails = [0] + rng.sample(range(1, 16), rng.randrange(1, 3))
        tests = [(w & -w).bit_length()-1 for w in tails[1:]]
        for x in tails:
            matches = []
            for g in range(1 << 8):
                after = 0
                for i, j in enumerate(tests):
                    start = 4*i
                    b = g >> (start+1) & 1
                    d = g >> (start+3) & 1
                    succ_a = (x >> j & 1) & (1-b)
                    succ_c = d
                    after |= (succ_c << (start+1)) | (succ_a << (start+3))
                if after == g:
                    matches.append(g)
            assert matches == ([0] if not x else [])
            survivors += len(matches)
            stray += bool(x)
    print("quartets with test, surviving zero tails, excluded base tails", checked, survivors, stray)


def blocked():
    # Verify the product weight when repeated blockers are possible.
    n = 6
    rng = Random(154)
    tests = 0
    for _ in range(64):
        pairs = {tuple(rng.sample(range(n), 2)) for _ in range(8)}
        degrees = [sum((x, a) in pairs for a in range(n)) for x in range(n)]
        for l in (1, 2, 3):
            count = sum(all((x, a) in pairs for a in choices)
                        for x in range(n) for choices in product(range(n), repeat=l))
            assert count == sum(d**l for d in degrees)
            assert count <= max(degrees)**(l-1)*sum(degrees)
            tests += 1
    print("repeated blocker sums", tests)


if __name__ == "__main__":
    likelihood()
    cycles()
    blocked()

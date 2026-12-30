"""Check ordinary permutahedron payments in eighths and scaled averages."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

D, ETA = 8, 1
rng = Random(45283)
stats = Counter()


def check(m, E, a, S, mask, sigma):
    pos = set(S)
    b = len(S)
    h = len(E)
    d = m*m
    x = [rng.randrange(D+1) for i in range(m)]
    y = [rng.randrange(D+1) for i in range(m)]
    v = [[rng.randint(max(x[i]+y[j]-D, 0), min(x[i], y[j]))
          for j in range(m)] for i in range(m)]
    rank = [sigma[i*m:(i+1)*m] for i in range(m)]
    gap = sum(rank[i][j] for i, j in E)-h*(h+1)//2
    assert gap >= 0
    stats["ties"] += gap == 0
    completed = {(i, j) for i, j in E if i != a}
    def cell(i, j, u):
        return v[i][j] - u*(x[i]+y[j]-D)
    fixed = [rng.randrange(2) for i in range(m)]
    part = sum(cell(a, j, mask[j]) for j in S)
    total = sum(cell(i, j, fixed[i]) for i, j in completed)
    assert min(part, total) >= 0
    value = part+total+D*gap+ETA*h
    if b == h:
        stats["first"] += 1
        r = sigma.index(1)//m
        rel = {z: k+1 for k, z in enumerate(sorted(rank[a]))}
        inner = sum(rel[rank[a][j]] for j in S)-h*(h+1)//2
        assert inner >= 0
        for j in S:
            assert rank[a][j]-rel[rank[a][j]] >= (a != r)
        residual = (gap-h*(a != r))*D+ETA*h
        assert residual >= 0
        choices = [r]
    elif b*D <= 2*ETA*h:
        stats["short"] += 1
        half = 0
        for j in S:
            xs = D-x[a] if mask[j] else x[a]
            ys = D-y[j] if mask[j] else y[j]
            agree = D-x[a]-y[j]+2*v[a][j]
            assert min(xs, ys, agree) >= 0
            half += xs+ys+agree
        assert 2*value == 2*(total+D*gap)+half+2*ETA*h-b*D
        return
    else:
        L = m*((1 << (h//m).bit_length())//2)
        K = min(d, 2*L)
        assert L <= h < 2*L and h <= K
        count = [sum(z <= K for z in row) for row in rank]
        # For these sizes only, use one constant map and 15 injections.
        # Any two distinct rows collide with frequency exactly eta/2.
        winner = max(range(m), key=count.__getitem__)
        choices = [winner]+[a if count[a] else 0]*(2*D-1)
        # Use row zero as default in all buckets with no positive count.
        # When the actual row is zero this rule may return it by accident.
        assert sum(count) == K
        stats["present" if count[a] else "absent"] += 1
        if K < d:
            rest = sum(z-(z > K) for z in (rank[i][j] for i, j in E))
            rest -= h*(h+1)//2
            assert rest >= 0
            stats["layer"] += 1
        else:
            rest = gap
        misses = sum(rank[a][j] > K for j in S)
        outside = sum(rank[a][j] <= K for j in range(m) if j not in pos)
        full = sum(rank[i][j] > K for i, j in completed)
        assert gap == rest+full+misses
        wrong = sum(r != a for r in choices)
        stats["collision"] += bool(wrong and count[a])
        n = len(choices)
        assert 2*D*wrong*count[a] <= ETA*K*n
        costs = [D*n*(rest+full), n*ETA*(h-L), n*ETA*L-D*count[a]*wrong,
                 D*(n-wrong)*misses, D*wrong*outside]
        assert min(costs) >= 0
        residual = sum(costs)
        assert residual == n*(ETA*h+D*gap)-D*b*wrong
    n = len(choices)
    different = sum(a != r for r in choices)
    # Pay the requested cells using a common row choice across all j.
    pay = 2*(n*total+residual)
    dx = n*x[a]-sum(x[r] for r in choices)
    for bit in (0, 1):
        corrected = D*different+(1-2*bit)*dx
        assert corrected >= 0
        pay += corrected*sum(mask[j] == bit for j in S)
    for j in S:
        centered = n*(2*v[a][j]-x[a])-sum(2*v[r][j]-x[r] for r in choices)
        assert D*different+centered >= 0
        pay += D*different+centered+2*sum(cell(r, j, mask[j]) for r in choices)
    assert pay == 2*n*value


def run():
    for m in (2, 12):
        pairs = tuple(product(range(m), repeat=2))
        for trial in range(1 if m == 2 else 4):
            for a in range(m):
                for k in range(m):
                    rows = [(a-i-1) % m for i in range(k)]
                    for b in range(1, m+1):
                        groups = combinations(range(m), b) if m == 2 else [rng.sample(range(m), b)]
                        for S in groups:
                            E = [(i, j) for i, j in pairs if i in rows or (i == a and j in S)]
                            full = E + [e for e in pairs if e not in E]
                            if m == 2:
                                for sigma in permutations(range(1, 5)):
                                    for mask in product((0, 1), repeat=2):
                                        check(m, E, a, S, mask, sigma)
                            else:
                                if trial == 0:
                                    full = rng.sample(E, len(E))+full[len(E):]
                                elif trial == 1:
                                    full = full[::-1]
                                elif trial == 2:
                                    rng.shuffle(full)
                                else:
                                    full.sort(key=lambda e: e[0] == a)
                                rank = {e: i+1 for i, e in enumerate(full)}
                                check(m, E, a, S, [rng.randrange(2) for _ in range(m)],
                                      [rank[e] for e in pairs])
    for key in ("first", "short", "present", "absent", "layer", "collision", "ties"):
        assert stats[key]
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    run()

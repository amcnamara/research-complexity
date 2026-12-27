"""Finite adverse cases for the arithmetic, partial permutations and windows."""
from itertools import permutations, product
from math import isqrt
from random import Random


def reverse():
    count = 0
    for n in range(1, 1025):
        threshold = max(1, (n+1)//2-isqrt(n))
        for u in range(n+1):
            v = n-u
            # What remains when equal ranks of the two lists have been matched.
            pairs = min(u, v)
            excess = (u-pairs)+(v-pairs)
            odd_ranks = len(range(1, excess+1, 2))
            assert (min(u, v) >= threshold) == (pairs > 0 and odd_ranks**2 <= n)
            count += 1
    print("threshold comparisons", count)


def rounding():
    rng = Random(41)
    tested = 0
    for A, P in ((32, 1), (32*53**2, 140), (32*1001**2, 1024)):
        B = 4*3**8*(A*P)**2+1
        for u in list(range(1, 20))+[10**5, 10**30, 10**60]:
            low, high = (u-1)**8+1, u**8
            for m in (low, high, rng.randint(low, high)):
                L = u+1
                assert m+L**7 <= L**8 <= 3**8*m
                # At the largest e allowed by Be^2 <= 4m.
                e = isqrt(4*m//B)
                assert B*e**2 <= 4*m < B*(e+1)**2
                f = P*e
                assert A*L**4*f < m
                assert m*m+L**8*(A*L**3*f) < m*L**8
                tested += 1
    print("volume extremes", tested)


def descent():
    tests = 0
    for a in range(2, 10):
        for R in (a+1, 2*a+3, 199):
            K = 2*R+2*a+4
            for t in range(1, 97):
                h = 2*K*t-K
                assert h-2*R > t
                if t % a:
                    continue
                # Try every position of the first complete block in the interior.
                for pad in range(a):
                    side = (h-2*R-pad)//a
                    assert a*side >= h-K
                    assert side+K >= 2*K*(t//a)
                    tests += 1
    print("border and zoom cases", tests)


def views():
    # A single plane and one external direction. Require the local commutation
    # and copying tests only where needed. Check a wrong origin-only variant too.
    perms = list(permutations(range(4)))
    letters = list(product((0, 1), repeat=4))
    clean = partial = origin_only_errors = 0
    for h, v in product(perms, repeat=2):
        def box(x):
            row = (x, h[x], h[h[x]])
            return row+tuple(v[z] for z in row)+tuple(v[v[z]] for z in row)
        windows = [box(x) for x in range(4)]
        for g in perms:
            commutes = [h[v[x]] == v[h[x]] and h[g[x]] == g[h[x]] and v[g[x]] == g[v[x]]
                        for x in range(4)]
            if not any(commutes):
                continue
            for letter in letters:
                ok = [commutes[x] and letter[g[x]] == letter[x] for x in range(4)]
                for x in range(4):
                    if not ok[x]:
                        continue
                    same = all(letter[p] == letter[q] for p, q in zip(windows[x], windows[g[x]]))
                    if not all(ok[p] for p in windows[x]):
                        origin_only_errors += not same
                        continue
                    assert same
                    for i in range(2):
                        for j in range(2):
                            r = i+3*j
                            assert windows[h[x]][r] == windows[x][r+1] == h[windows[x][r]]
                            assert windows[v[x]][r] == windows[x][r+3] == v[windows[x][r]]
                    clean += 1
                    partial += not all(ok)
    assert partial > 0 and origin_only_errors > 0
    print("clean views", clean, "partial", partial, "origin-only errors", origin_only_errors)


def completions():
    # Each complete product point has four ordered residue pairs as test letters.
    # Delete arbitrary points and reconnect the remaining partial injections.
    rng = Random(87)
    checked = faulty = 0
    for side in (2, 3):
        all_points = list(product(range(side), repeat=8))
        for missing in (1, 2, 3, 8, 17, 40):
            deleted = set(rng.sample(all_points, missing))
            active = set(all_points)-deleted
            inactive = set()
            gens, inv = [], []
            for i in range(8):
                links = {}
                for x in active:
                    y = x[:i]+((x[i]+1) % side,)+x[i+1:]
                    if y in active:
                        links[x] = y
                    else:
                        inactive.add(y)
                    prev = x[:i]+((x[i]-1) % side,)+x[i+1:]
                    if prev in deleted:
                        inactive.add(prev)
                new_sources = sorted(active-links.keys())
                new_targets = sorted(active-set(links.values()))
                rng.shuffle(new_targets)
                assert len(new_sources) == len(new_targets)
                links.update(zip(new_sources, new_targets))
                gens.append(links)
                inv.append({v: k for k, v in links.items()})
                assert len(inv[-1]) == len(active)
            # Include signed steps, long walks, and actual endpoint commutators.
            words = [[(i, s)] for i in range(8) for s in (1, -1)]
            words += [[(rng.randrange(8), rng.choice((-1, 1))) for _ in range(7)]
                      for _ in range(3)]
            failures = set()
            for word in words:
                changed = 0
                for root in active:
                    ideal = list(root)
                    actual = root
                    for i, s in word:
                        actual = (gens if s == 1 else inv)[i][actual]
                        ideal[i] = (ideal[i]+s) % side
                    if actual != tuple(ideal):
                        changed += 1
                        failures.add(root)
                assert changed <= len(word)*len(inactive)
                checked += len(active)
            assert len(failures) <= sum(map(len, words))*len(inactive)
            broken = {x for x in active if any(g[h[x]] != h[g[x]]
                       for i, g in enumerate(gens) for h in gens[:i])}
            assert len(broken) <= 4*28*len(inactive)
            faulty += len(broken)
    assert faulty > 0
    print("signed walk comparisons", checked, "commutator failures", faulty)


if __name__ == "__main__":
    reverse()
    rounding()
    descent()
    views()
    completions()

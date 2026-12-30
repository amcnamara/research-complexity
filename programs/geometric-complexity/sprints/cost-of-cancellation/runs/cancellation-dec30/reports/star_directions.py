"""Exact finite checks for star directions. No third-party dependencies."""
from itertools import combinations, product
from random import Random


def rank(columns):
    """Fraction-free elimination on integer column vectors."""
    pivots = {}
    for column in columns:
        v = list(column)
        for i, a in enumerate(v):
            if not a:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            v[:] = [w[i]*x - a*y for x, y in zip(v, w)]
    return len(pivots)


def star_tests():
    # An exact quotient identifying edge units up to sign. Some singles
    # are sent to those same axes. The two extra lines are fixed in advance.
    n, t, a, m = 64, 2, 1, 2
    h = 832
    ell = (2*t*m - 1).bit_length()
    assert h >= n*(4*t+a+ell)
    rng = Random(9243)
    edges = list(combinations(range(n), 2))
    losses = 0
    survivors = 0
    for _ in range(48):
        rng.shuffle(edges)
        q = {e: (i % h, rng.choice([-1, 1])) for i, e in enumerate(edges)}
        assert len({j for j, _ in q.values()}) == h
        stars = [{i} | {j for e, (j, _) in q.items() if i in e} for i in range(n)]
        picked, span, before = [], set(), []
        for step in range(2*t):
            i = max(set(range(n))-set(picked), key=lambda u: len(stars[u]-span))
            picked.append(i)
            before.append(len(stars[i]-span))
            span |= stars[i]
        assert min(before) >= 2*t+a+ell+1
        internal = {q[tuple(sorted(e))][0] for e in combinations(picked, 2)}
        seen = set(internal)
        after, fresh = [], {}
        for i in picked:
            fresh[i] = stars[i]-seen
            after.append(len(fresh[i]))
            seen |= stars[i]
        spent = sum(before) - sum(after)
        assert 0 <= spent <= len(internal)
        losses += spent
        keep = [i for i in picked if len(fresh[i]) >= a+ell+1][:t]
        assert len(keep) == t
        outside = sorted(set(range(n))-set(picked))
        # Test one common word per trial. Check the last-star condition
        # in the actual quotient, after adding either extra line.
        for _ in range(32):
            bits = {j: rng.randrange(2) for j in outside}
            valid = True
            for i in keep:
                v = [int(j == i) for j in range(h)]
                for j in outside:
                    k, sign = q[tuple(sorted((i, j)))]
                    v[k] += sign * bits[j]
                for line in range(m):
                    valid &= any(v[k] for k in fresh[i]-{line})
            survivors += int(valid)
    print("48 quotients, total rank loss", losses, "successful words", survivors, "/ 1536")


def dense_tests():
    # Exhaust all binary offsets in small dense quotient tests.
    # For every passing word test independence after killing one extra line.
    rng = Random(7781)
    dim, variables = 8, 5
    def col():
        return tuple(rng.randrange(-1, 2) for _ in range(dim))
    count = accepted = 0
    for _ in range(64):
        stars = [[col() for _ in range(variables)] for _ in range(2)]
        offsets = [col(), col()]
        internal = [col()]
        lines = [col(), col()]
        ok = set(product([0, 1], repeat=variables))
        vectors = {x: [tuple(b+sum(l*c for l, c in zip(x, row))
                             for b, row in zip(off, zip(*cols)))
                       for off, cols in zip(offsets, stars)] for x in ok}
        for i in range(2):
            for line in lines:
                prior = internal + [line] + sum(stars[:i], []) + offsets[:i]
                r0 = rank(prior)
                inc = rank(prior+stars[i])-r0
                bad = {x for x, v in vectors.items() if rank(prior+[v[i]]) == r0}
                assert len(bad) <= 2**(variables-inc)
                ok -= bad
                count += len(vectors)
        for x in ok:
            for line in lines:
                base = internal + [line]
                assert rank(base+vectors[x]) == rank(base)+2
        accepted += len(ok)
    print("dense membership tests", count, "joint survivors", accepted, "/ 2048")


def control():
    tests = words = flips = 0
    for n in range(2, 7):
        for face in product([-1, 0, 1], repeat=n):
            free = [i for i in range(n) if face[i] < 0]
            fixed = [i for i in range(n) if face[i] >= 0]
            if not free or not fixed:
                continue
            price = {(i, j): 2*face[j]-1 for i in free for j in fixed}
            for wrong in [None, (free[0], fixed[0])]:
                if wrong is not None:
                    price[wrong] *= -1
                    flips += 1
                s = [2*n*(2*x-1) for x in face]
                for i in free:
                    s[i] = -sum(face[j]*price[i, j] for j in fixed)
                    gap = s[i] + sum(max(0, price[i, j]) for j in fixed)
                    assert gap == int(wrong is not None and i == wrong[0])
                optimum = sum(s[i]*face[i] for i in fixed)
                for x in product([0, 1], repeat=n):
                    score = sum(p*y for p, y in zip(s, x))
                    score += sum(x[i]*x[j]*p for (i, j), p in price.items())
                    assert score <= optimum
                    assert (score == optimum) == all(x[j] == face[j] for j in fixed)
                    words += 1
                tests += 1
    print("control prices", tests, "scores", words, "one-sign flips", flips)


if __name__ == "__main__":
    star_tests()
    dense_tests()
    control()

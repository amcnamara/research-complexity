"""One-swap rank comparison, posterior reserves and uniform union sweeps."""
from itertools import combinations, permutations
from math import comb
from random import Random


def union_sweep():
    # Tiny unrestricted cell, with one reserved position already removed.
    rng = Random(173)
    cases = marks = 0
    for d in range(3, 9):
        perms = list(permutations(range(d), 3))
        sets = [[sum(1 << i for i in c) for c in combinations(range(d), t)]
                for t in range(d+1)]
        for _ in range(24):
            terms = [rng.randrange(1, 1 << d) for _ in range(rng.randint(1, 8))]
            u = [sum(x & t == t for t in terms) for x in range(1 << d)]
            total = 0
            for t in range(d-2):
                n = inc = 0
                for en, y, z in perms:
                    for fill in sets[t]:
                        if fill & ((1 << en) | (1 << y) | (1 << z)):
                            continue
                        start = fill | (1 << y)
                        end = fill | (1 << z) | (1 << en)
                        lift = u[start | end] - u[start]
                        assert lift >= max(0, u[end]-u[start])
                        inc += lift
                        marks += u[end] > u[start]
                        n += 1
                assert n == len(perms) * comb(d-3, t)
                assert (inc == sum(u[x] for x in sets[t+3]) * (n // comb(d, t+3))
                        - sum(u[x] for x in sets[t+1]) * (n // comb(d, t+1)))
                total += inc*(40320//n)
                assert 40320 % n == 0
                cases += 1
            assert total <= 2*40320*(u[-1]-u[0])
    return cases, marks


def bit(x):
    return 1 << x


def trial():
    # g = projection of role 1. The swap is role 1 to role 2.
    # The first (previous) block already forces the full trigger.
    rng = Random(101)
    ok = missed = coll = pivots = 0
    H = 6
    for p in (7, 8, 11):
        for a in (1, 2, 4):
            b = a*p**3
            for k in (b//4, b//6, b//8):
                d = (b+k-1)//k

                def bin_id(x):
                    return d*x//b

                bins = [tuple(x for x in range(b) if bin_id(x) == i) for i in range(d)]
                assert max(map(len, bins)) <= k and min(map(len, bins)) >= k//2
                masks = [sum(map(bit, ids)) for ids in bins]
                for _ in range(120):
                    codes = [tuple(p*c+rng.randrange(p)
                                   for c in rng.sample(range(b//p), p)) for _ in range(a)]
                    send = bin_id(codes[0][0])
                    reserve = [rng.choice(bins[send])] + [rng.randrange(b) for _ in range(a-1)]
                    if any(r in q for r, q in zip(reserve, codes)):
                        coll += 1
                        continue
                    t = rng.randrange(b-p)
                    words = []
                    for r, q in zip(reserve, codes):
                        blocked = set(q) | {r}
                        sample = rng.sample([x for x in range(b) if x not in blocked], t)
                        words.append(sum(map(bit, sample)) | bit(q[1]))

                    def votes():
                        return any(x & bit(q[0]) and x & bit(q[1]) for x, q in zip(words, codes))

                    def addr():
                        return sum(2*sum(bool(x & bit(j)) for j in q[1:])
                                   + 1 - bool(x & bit(q[1])) for x, q in zip(words, codes))

                    def estimate():
                        return a*(words[0] & masks[send]).bit_count()

                    assert a*H*len(bins[send]) <= a*H*k
                    left, u = addr(), estimate()
                    keys = [(left, votes())]
                    for i, q in enumerate(codes):
                        words[i] |= bit(q[0])
                        assert votes()
                        keys.append((addr(), True))
                        words[i] ^= bit(q[1]) | bit(q[2])
                        assert not votes()
                        keys.append((addr(), False))
                        pivots += 1
                    assert keys == sorted(set(keys))
                    falls = sum(a0[1] > a1[1] for a0, a1 in zip(keys, keys[1:]))
                    assert addr()-left == falls == a
                    same = bin_id(codes[0][1]) == send
                    assert estimate()-u >= a*(1-int(same))
                    if estimate()-u < a:
                        assert same
                        missed += 1
                    else:
                        ok += 1
    return ok, missed, coll, pivots


def posterior():
    # Exhaustive first-cell conditional collision probabilities for unequal bins.
    checked = 0
    for p, b in ((3, 27), (3, 54), (4, 64)):
        for k in range(p+1, b):
            d = (b+k-1)//k
            bins = [[x for x in range(b) if d*x//b == i] for i in range(d)]
            for ids in bins:
                # Ordered pair (actual enable, independent posterior reserve).
                distinct = sum(x//p != y//p for x in ids for y in ids)
                collision = len(ids)*(b-p) + distinct*(p-1)
                assert collision <= len(ids)*(b-p)*p
                # Old slot in bin of actual enable, conditional on a good placement.
                assert distinct*b <= 2*k*len(ids)*(b-p)
                checked += 1
    return checked


if __name__ == "__main__":
    print("sweeps and marked comparisons", union_sweep())
    print("paid, missed, collisions, pivot checks", trial())
    print("posterior bin checks", posterior())

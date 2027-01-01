"""Check the weighted inequalities on fixed known-winner laws with integer weights."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt
from random import Random


def loss(j):
    return 1-j+comb(j, 2)


def data(w, U, D, s):
    assert not U & D
    M = {a for a in w if not a & U and len(a & D) > s}
    T = sum(w[a]*len(a & D) for a in M)
    G = sum(v for a, v in w.items() if len(a & U) >= 3)
    return M, T, G


def budget(w, U, D, s):
    """Compare the block budget to the actual mass and singleton and pair terms."""
    M, T, G = data(w, U, D, s)
    lam = {}
    for a, v in w.items():
        if a & U:
            continue
        opt = sorted(a & D)
        for i in range(0, len(opt), s):
            z = frozenset(opt[i:i+s])
            lam[z] = lam.get(z, 0)+v
    assert all(z and len(z) <= s and z <= D for z in lam)
    c = sum(v*loss(len(a & U)) for a, v in w.items())
    empty = sum(v for a, v in w.items() if not a & U)
    assert c >= empty+G
    assert s*sum(lam.values()) <= s*empty+T
    for i in D:
        assert sum(v for z, v in lam.items() if i in z) >= sum(
            v*(1-len(a & U)) for a, v in w.items() if i in a)
    for i, j in combinations(D, 2):
        assert sum(v for z, v in lam.items() if i in z and j in z) <= sum(
            v for a, v in w.items() if i in a and j in a)
    if T <= s*G:
        assert sum(lam.values()) <= c
        return bool(M)
    return False


def path(w, r, s, cuts, initial=None):
    """Test only prefixes satisfying (2). Shrinking is arbitrary at every step."""
    k = 3*r
    U, D = set(), set(range(k))
    assert all(len(a) == r and a <= D and w[a] > 0 for a in w)
    if initial is not None:
        assert set(initial) <= D
        D = set(initial)
    charges, born, left = {}, {}, {}
    paid = free = 0
    M, T, G = data(w, U, D, s)
    while T > s*G:
        P = sum(c for a, c in charges.items() if len(a & U) < 3)
        R = sum(c for a, c in charges.items() if len(a & U) >= 3)
        assert paid == P+R and free <= P+2*R
        assert R*T <= k*G and s*G < T
        out = {a: c for a, c in charges.items() if len(a & U) < 3}
        assert all(a & U for a in out)
        load = {i: sum(c for a, c in out.items() if i in a) for i in D}
        assert max(load.values()) <= 2
        tally = 0
        for a in out:
            assert len(born[a]) > s
            for i in born[a]:
                assert i in D or a in left[i]
                tally += out[a]
        assert (s+1)*P <= tally <= 2*k
        assert len(U) == paid+free <= 2*P+3*R
        assert s*len(U) < 7*k

        i = max(sorted(D), key=load.get)
        step = int(load[i] < 1)
        new = {}
        if step:
            incidence = {j: sum(w[a] for a in M if j in a) for j in D}
            i = max(sorted(D), key=incidence.get)
            L = incidence[i]
            assert k*L >= T
            new = {a: Q(w[a], L) for a in M if i in a}
            assert not new.keys() & charges.keys() and sum(new.values()) == 1
        updated = out | new
        gone = {i} | (D & cuts[len(U)])
        for j in gone:
            left[j] = {a for a in updated if j in a}
            assert sum(updated[a] for a in left[j]) <= 2
        for a in new:
            born[a] = a & D
        charges.update(new)
        D -= gone
        U.add(i)
        M1, T1, G1 = data(w, U, D, s)
        assert M1 <= M and T1 <= T and G1 >= G
        if T1 <= s*G1:
            # Only count edges whose destination also satisfies (2).
            break
        paid += step
        free += 1-step
        M, T, G = M1, T1, G1
    return paid, free


def small():
    r = 3
    masks = list(map(frozenset, combinations(range(9), r)))
    w = {a: 10**70 if i == 0 else i+1 for i, a in enumerate(masks)}
    successful = total = 0
    for parts in product(range(3), repeat=9):
        U, D = ({i for i, p in enumerate(parts) if p == v} for v in (1, 2))
        for s in (1, 2):
            successful += budget(w, U, D, s)
            total += 1
    assert successful
    # A boundary case T=sG. One missed trace has two blocks, one
    # three-hit mask covers its excess. A third mask has one hit.
    w = {masks[0]: 3, frozenset((3, 4, 5)): 2, frozenset((1, 4, 8)): 10**60}
    U, D = set(range(3)), set(range(3, 9))
    assert data(w, U, D, 2)[1:] == (6, 3)
    assert budget(w, U, D, 2)
    print("budget cases, including sufficient with oversized traces", total, successful)


def sizes():
    rng = Random(226)
    count = fresh = loaded = 0
    longest = 0
    for r in (3, 6, 10, 16, 32, 64, 100):
        k = 3*r
        s = isqrt(r)
        core = list(range(r-s-1))
        outside = list(range(len(core), k))
        laws = [{frozenset(rng.sample(range(k), r)): 1 for _ in range(17)},
                {frozenset(range(i, i+r)): 1 for i in (0, r, 2*r)}]
        for support in (3, 19, 53):
            w = {frozenset(core + rng.sample(outside, s+1)): 10**(j % 31)
                 for j in range(support)}
            laws.append(w)
            laws.append({a: 1 for a in w})
        # Disjoint blocks of s+1 after deletion of the whole common core.
        disjoint = {frozenset(core+outside[i:i+s+1]): 10**(len(outside)-i)
                    for i in range(0, len(outside)-s, s+1)}
        laws.append(disjoint)
        for w in laws:
            for size in (0, 1, s, k//4):
                for initial in (None, outside):
                    cuts = [set(rng.sample(range(k), size)) for _ in range(k)]
                    a, b = path(w, r, s, cuts, initial)
                    longest = max(longest, a+b)
                    count += 1
                    fresh += a
                    loaded += b
        # All traces have size just over s. Test equal weights and a law
        # dropping the rest of each selected block on the first hit.
        law = {a: 1 for a in disjoint}
        skip = [set(a)-set(core) for a in law]
        for cuts in ([set() for _ in range(k)], skip, [set()]+skip):
            a, b = path(law, r, s, cuts, outside)
            count += 1
            longest = max(longest, a+b)
            fresh += a
            loaded += b
    assert min(fresh, loaded, longest) > 1
    print("paths, fresh, outstanding, max failed edges", count, fresh, loaded, longest)


if __name__ == "__main__":
    small()
    sizes()

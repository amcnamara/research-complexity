"""Finite checks of the projection, simultaneous cover and hidden-bit calculations."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, prod


def projection_controls():
    # Uniform at every order through k, then deterministic at the last site.
    tested = 0
    for m, k in ((2, 2), (3, 3), (4, 4), (6, 3), (7, 3)):
        rows = [(*x, -sum(x) % m) for x in product(range(m), repeat=k)]
        for j in range(k+1):
            for idx in combinations(range(k+1), j):
                counts = Counter(tuple(x[i] for i in idx) for x in rows)
                assert len(counts) == m**j
                assert set(counts.values()) == {m**(k-j)}
                tested += len(counts)
        # Stress a single forbidden pattern in the table at the last position.
        for x in rows:
            last = {u[k] for u in rows if u[:k] == x[:k]}
            assert last == {x[k]}
            assert {v >> x[k] & 1 for v in range(1 << m) if not v >> x[k] & 1} == {0}
    print("projected patterns", tested)


def cover_controls():
    # Two live rows, four columns and a third row and fifth column outside.
    # At each live row the four columns decode the same two fresh bits,
    # up to permutation. Retain an old bit, fixed at 1.
    rects = [(x, y) for x in range(8) for y in range(32)]
    stats = Counter()
    for a, b in product(rects, repeat=2):
        def has(rect, x, y):
            return bool(rect[0] >> x & 1 and rect[1] >> y & 1)
        if not all(has(a, x, y) or has(b, x, y) for x in range(2) for y in range(4)):
            continue
        stats["covers"] += 1
        stats["overlap"] += any(has(a,x,y) and has(b,x,y)
                                for x in range(2) for y in range(4))
        stats["enlargement"] += any(has(r,x,y) for r in (a,b)
                                    for x in range(3) for y in range(5) if x == 2 or y == 4)
        for x in range(2):
            stats["both needed"] += all(not all(has(r,x,y) for y in range(4)) for r in (a,b))
            for u, v in product(range(8), repeat=2):
                # Omit the memory of a child with no such row.
                union = 4 | (u if a[0] >> x & 1 else 0) | (v if b[0] >> x & 1 else 0)
                branches = {z & union for z in range(4,8)}
                cells = []
                for word in branches:
                    y = (word & 3) ^ x
                    target, mask = (a, u) if has(a,x,y) else (b, v)
                    assert has(target,x,y) and not mask & ~union
                    cells.append((mask, (4 | (x ^ y)) & mask))
                for z in range(4,8):
                    assert any(z & mask == val for mask,val in cells)
                stats["states"] += 1
    assert min(stats.values()) > 0
    print("binary transitions", dict(stats))


def align(n, B):
    # Choose one missing signed pattern per unsupported mask, including supersets.
    cube = range(1 << n)
    demands = {}
    for s in cube:
        vals = {y & s for y in B}
        if len(vals) < 1 << s.bit_count():
            demands[s] = next(v for v in cube if v & s == v and v not in vals)

    def missed():
        return tuple(y for y in cube if all(y & s != v for s,v in demands.items()))
    rows = missed()
    assert set(B) <= set(rows)
    for i in range(n):
        demands = {s: v | (s & (1 << i)) for s,v in demands.items()}
        new = missed()
        assert len(new) >= len(rows)
        rows = new
    assert all(v == s for s,v in demands.items())
    return rows, tuple(demands)


def subs(s):
    start = s
    while s:
        yield s
        s = (s-1) & start


def prefixes(n, avoid, family, stats):
    # J=3, rank four, p=1/24, alpha=zeta=1/8. A common denominator
    # of 384 per cell covers the true, comparison and fair experiments.
    size = 1 << n
    bits = [1 << i for i in range(n)]
    den = len(avoid)*384**n
    assert all(s.bit_count() <= 4 for s in family)

    @cache
    def profile(j, M):
        def wt(y, noisy):
            def factor(b):
                v = (15 if y & b else 1) if noisy else (16 if y & b else 0)
                return v if M & b else 384-j*v
            return prod(factor(b) for b in bits)
        true = sum(wt(y, False) for y in avoid)
        comp = [wt(y, True) for y in avoid]
        total = sum(comp)
        flags = sum(b for b in bits if not M & b and
                    8*sum(w for y,w in zip(avoid,comp) if y & b) < total)
        fair = 8**M.bit_count() * (384-8*j)**(n-M.bit_count())
        assert true <= size*fair
        return true, total, flags, fair, comp

    final = defaultdict(lambda: [0,0,0])
    for j in (1,2,3):
        tv2 = tm = cm = bad = 0
        codes = defaultdict(set)
        for times in product(range(j+1), repeat=n):
            rounds = tuple(sum(b for b,v in zip(bits,times) if v == i) for i in range(1,j+1))
            M = sum(rounds)
            P, R, flags, fair, wt = profile(j,M)
            tm += P
            cm += R
            tv2 += abs(P-R)
            bad += P if P > 2*R else 0
            if j == 3:
                past = 0
                for u, W in enumerate(rounds,1):
                    past |= W
                    first = profile(u,past)[2]
                    for b in bits:
                        if not first & b or any(profile(v,sum(rounds[:v]))[2] & b
                                                for v in range(1,u)):
                            continue
                        cell = final[b,rounds[:u]]
                        cell[0] += R
                        cell[1] += sum(w for y,w in zip(avoid,wt) if y & b)
                        cell[2] += R if not M & b else 0
            if not P:
                continue
            current, h = set(family), 4
            for u, W in enumerate(rounds,1):
                carry = set()
                for S in current:
                    residual = S & ~W
                    T = min((v for v in subs(residual) if any(not s & ~(W | v) for s in current)),
                            key=lambda v: (v.bit_count(),v))
                    assert T and not T & W and not T & ~S
                    z = T.bit_count()
                    if 2*z <= h:
                        carry.add(T)
                    elif u == j:
                        Q = W | T
                        witness = min(s for s in current if not s & ~Q)
                        assert not T & ~witness
                        key = (rounds[:-1],Q,z)
                        codes[key].add((W,T))
                        assert len(codes[key]) <= comb(h,z)
                        _, R1, _, fair1, _ = profile(j,M | T)
                        assert fair1*(48-j)**z == fair
                        if not T & flags:
                            # Jensen bound R1/R >= (15^(1/8)/384)^z.
                            assert (R1*384**z)**8 >= R**8*15**z
                            stats["unflagged"] += 1
                        stats["marks"] += 1
                current, h = carry, h//2
            if j == 3:
                assert not current
            stats["prefixes"] += 1
        assert tm == cm == den and bad <= tv2
        # Pinsker with the divergence in nats rounded up by a bit count.
        d = n-(len(avoid).bit_length()-1)
        assert 2*(24-j)*8*tv2**2 <= j*d*(2*den)**2
        stats["distinct pairs"] += sum(map(len,codes.values()))
    for mass, ones, unmarked in final.values():
        assert 8*ones < mass and 4*unmarked >= 3*mass
        stats["first flags"] += 1
    stats["families"] += 1


def marking_controls():
    stats = Counter()
    seen = set()
    for index in range(1,256):
        B = [i for i in range(8) if index >> i & 1]
        key = align(3, B)
        if key not in seen:
            prefixes(3, *key, stats)
            seen.add(key)
    for B in (range(15), [0,1,2,4,8,10,12], [0,3,5,6,9,10,12,15], [0,4,8]):
        prefixes(4, *align(4,B), stats)
    assert min(stats.values()) > 0
    print("marking controls", dict(stats))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    projection_controls()
    cover_controls()
    marking_controls()

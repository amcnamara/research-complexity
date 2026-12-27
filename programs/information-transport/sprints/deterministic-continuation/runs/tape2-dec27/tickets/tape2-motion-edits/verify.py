"""Integer budgets, cut geometry, edit accounting and the spacing control."""
from itertools import combinations, product
from math import isqrt


def ceildiv(x, y):
    return (x+y-1)//y


def budgets():
    # Exact S for mu = 1/inv, n divisible by inv. To get nonvacuous tests at
    # moderate n use the alternative filter i G <= n j^2 in checks.md.
    C = 1024
    cases = indices = reads = 0
    for inv, lg in ((9, 384), (9, 640), (12, 512), (16, 384)):
        n = lg*inv
        B = 1 << (n-1)
        d, Z = 4*inv, lg << lg
        Q = 1 << ((Z.bit_length()-1)//2 - 8)
        maximum = isqrt(Q*Q//n)
        for t in (C**13, (3*C)**13-1, (4*C)**13, maximum//2, maximum):
            assert t <= maximum
            H = Q*(Q//t)
            assert Q*Q <= 2*t*H and t*H <= Q*Q and n*t <= 2*H
            lost, price, conflicts = (n+1)*H, 128*n, 1
            fresh = H - d*(H//Q)**2
            m = ceildiv(32*Z, H)
            assert 32*Z <= m*H <= 33*Z
            for i in range(1, n+1):
                j = C*i
                G = (1 << (2*i+10))*j
                if j**13 > t or i*G > n*j**2:
                    break
                indices += 1
                R, M = B*t//j**12, ceildiv(B, j**2)
                L, u, h = H//(n*j**3), ceildiv(32*H, j**3), H//(G*j**4)
                max_v = loss = width = 0
                for p in sorted({0, B-1, B, 2*B-1, 2*B, 4*B, R//2, R-1, R}):
                    reads += 1
                    assert p <= R
                    a = 1 + p//B
                    ell = (2*a-1).bit_length()
                    W = j**4 * a * H
                    V, band = j**3*W, W//j**2
                    s, b = H//(j**4*ell), G*j**8*a
                    assert min(s, h, L, band) >= 2
                    assert V*j**5 <= 2*t*H and p*j**4*H <= B*W
                    assert i*b*j**2 <= 4*H and G*(W//b+h) <= 2*H//j**4
                    assert u <= W and M*(band//2)*u >= V*(B*H//j**10)
                    assert W <= 2*s*j**8*a*ell
                    assert 2*i*W + 256*n*(1+V//Q) <= V//16
                    assert 7*V//8 - d*(V//Q)**2//2 >= 3*V//4
                    X = 4*p//W
                    central = ceildiv(4*((2*band+2)*B+H*p), W)
                    heavy = 256*(Z+Q*(1+X+ceildiv(B, V)))
                    regular = 2*V + ceildiv(V*(1+X), L) + ceildiv(2*V*p, band*L)
                    loss = max(loss, central + heavy + regular + M + V)
                    # A conservative allowance for ports, exact exceptions,
                    # prefix ranks and both exterior tags per block.
                    bits = (256*n*(2+2*L) + 64*i*(1+2*u) + 16*i*b
                            + s*(i+ceildiv(3*W, s).bit_length())
                            + 8*G*(W//b+h))
                    width = max(width, bits)
                    max_v = max(max_v, V)
                lost += loss
                price += width
                conflicts += max_v//H
                fresh -= 3*d*(H//Q)*(max_v//Q)
            assert 4*fresh >= 3*H and B//(2*H) >= m*conflicts
            assert 2*lost < B and 16*price <= H
            cases += 1
    print("schedules, indices, observed loads", cases, indices, reads)


def geometry():
    cases = single = partial = regular = few = 0
    for w, b in ((9, 2), (11, 3), (12, 4)):
        inside = set(range(1, w))
        full = [range(x, x+b) for x in range(1, w-b, b)]
        for bitmap in range(1 << (w-1)):
            high = {e for e in inside if bitmap >> (e-1) & 1}
            low = sorted(inside-high)
            extreme = {low[0], low[-1]} if low else set()
            middle = set(range(low[0], low[-1])) if low else set()
            single += len(low) == 1
            raw = {0, w-1} | (set(range(w)) - set().union(*full))
            exterior = []
            for block in full:
                incident = set(range(block.start, block.stop+1))
                if incident & extreme:
                    raw.update(block)
                    partial += 0 < len(middle.intersection(block)) < b
                elif not middle.issuperset(block):
                    assert not middle.intersection(block)
                    assert incident <= high
                    exterior.append(block)
            # Start and local stop can add at most two raw blocks.
            for x, y in ((0, w-1), (1, 2), (w//3, w-3), (-1, w), (3, 3)):
                copies = raw.copy()
                for block in exterior:
                    if x in block or y in block:
                        copies.update(block)
                    else:
                        regular += 1
                assert len(copies-middle) <= 7*b+2
                cases += 1
            # Actual read crossings above threshold are a strict minority
            # of a band in total under the regularity condition.
            band = w//3
            if len(high) < band//2:
                for size in range((band+1)//2):
                    for busy in combinations(inside, size):
                        good = inside - high - set(busy)
                        left, right = min(good), max(good)
                        assert left <= band and right >= w-band
                        assert set(range(band, w-band)) <= set(range(left, right))
                        few += 1
    assert min(cases, single, partial, regular, few) > 0
    print("endpoints, lone low edges, block splits, coded blocks, paired bands",
          cases, single, partial, regular, few)


def counts():
    cases = 0
    for b, ell in product(range(1, 5), range(1, 6)):
        options = list(product(range(b+1), repeat=2))
        for blocks in product(options, repeat=3):
            total = sum(min(e, ell*d) for e, d in blocks)
            active = [(e, d) for e, d in blocks if e*d]
            assert total <= b * len(active)
            assert total <= sum(e for e, _ in active)
            assert total <= ell * sum(min(d, e) for e, d in active)
            cases += 1
    print("block lists", cases)


def spacing():
    cases = 0
    for T, k in product((1, 2, 4, 8), range(1, 10)):
        period = 2*k
        marks = {}
        for j in range(T):
            marks[j*period] = {"data"}
            marks[j*period+k] = {"scratch"}
            marks.setdefault((j+1)*period-1, set()).add("advance")
        marks[T*period] = {"sentinel"}
        for suffix in product((0, 1), repeat=T):
            if 1 not in suffix:
                continue  # This would be another power boundary.
            changed, writable, advances = [], [], []
            i = x = 0
            while "sentinel" not in marks.get(x, ()):
                if "data" in marks.get(x, ()) and suffix[i]:
                    changed.append(x)
                if "scratch" in marks.get(x, ()):
                    writable.append(x)
                if "advance" in marks.get(x, ()):
                    advances.append(x)
                    i += 1
                x += 1
            assert i == T and x == period*T and advances[-1] == x-1
            assert len(writable) == T
            assert min(abs(u-v) for u in changed for v in writable+[x+1]) == k
            for j, v in enumerate(writable):
                u = v-1
                while "data" not in marks.get(u, ()):
                    u -= 1
                assert (u in changed) == bool(suffix[j])
            cases += 1
    print("nonzero scans", cases)


if __name__ == "__main__":
    geometry()
    counts()
    spacing()
    budgets()

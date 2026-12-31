"""Exact replay for the restricted raw-table test. Python 3.12+, no LP code."""
from collections import Counter
from itertools import combinations, product
from replay import features

counts = Counter()


def canonical():
    # Four words, two slots. Include all ordered word pairs (even
    # duplicates) and violate the unique pair gate to test malformed slots.
    start, f = features(2)
    N = len(f[0])
    scale = 8*N
    for S in combinations(range(4), 2):
        y = [f[i] for i in S]
        unused = {j for j in range(start, N) if not any(a[j] for a in y)}
        indicators = [j for j in range(start, N, 3)]
        for e in ([0]*N, [1]*N, [-1]*N, [(i % 3)-1 for i in range(N)]):
            c = max(sum(a*b for a, b in zip(row, e)) for row in y)
            T = max(abs(e[j]-scale*(j in unused)) for j in range(start, N))
            assert 2*T >= scale
            for pair in product(range(4), repeat=2):
                for bad in (False, True):
                    z = [f[i][:] for i in pair]
                    if bad:
                        z[0][2] ^= 1
                    mismatches = {(i, j) for i in range(2) for j in range(N)
                                  if z[i][j] != y[i][j]}
                    for idx, x in enumerate(f):
                        loss = scale*sum(x[j] for j in unused)
                        total = loss + c - sum(a*b for a, b in zip(e, x))
                        total += 2*T*len(mismatches)
                        if bad:
                            assert z[0][2] != z[0][0]*z[0][1]
                            debit = next((0, j) for j in range(3) if (0, j) in mismatches)
                            counts["broken gate"] += 1
                        elif idx in pair:
                            i = pair.index(idx)
                            base = c - sum(a*b for a, b in zip(e, y[i]))
                            assert base >= 0
                            rest = 0
                            for l, j in mismatches:
                                term = 2*T + (l == i)*e[j]*(y[l][j]-z[l][j])
                                assert term >= 0
                                rest += term
                            assert loss + base + rest == total
                            counts["matched slot"] += 1
                            continue
                        else:
                            j = next(j for j in indicators if x[j] and all(not a[j] for a in z))
                            if j in unused:
                                assert loss >= scale
                                debit = None
                                counts["unused bucket"] += 1
                            else:
                                debit = (next(i for i in range(2) if y[i][j]), j)
                                counts["occupied bucket"] += 1
                        if debit is not None:
                            assert debit in mismatches
                        left = loss - scale*(debit is None)
                        margin = 2*T*len(mismatches) - scale*(debit is not None)
                        first = scale + c - sum(max(0, a) for a in e)
                        lit = sum(max(0, a)*(1-b)+max(0, -a)*b for a, b in zip(e, x))
                        assert min(left, margin, first, lit) >= 0
                        assert left + margin + first + lit == total


def pivot():
    # Negative interval endpoints and both perturbation extremes.
    for n in range(2, 6):
        mu = 4*n
        for A, x, z in product(range(1 << n), repeat=3):
            if not A:
                continue
            r = A.bit_count()
            t = (A & x).bit_count()
            p = (z & x) & -(z & x)
            null = int(not p)
            a, b, c, d = [[(s >> i) & 1 for i in range(n)] for s in (A, x, z, p)]
            paid = null + sum((1-u)*v for u, v in zip(a, d))
            for i in range(n):
                assert 1-c[i]-null*b[i] >= 0
                paid += a[i]*(1-c[i]-null*b[i])
                for j in range(n):
                    if i != j:
                        assert c[j]-d[j]*b[i] >= 0
                        paid += a[i]*(1-a[j])*(c[j]-d[j]*b[i])
                    if i < j:
                        paid += a[i]*a[j]*b[i]*b[j]*(2-d[i]-d[j])
            reserve = (A & ~z).bit_count() + r*(z & ~A).bit_count()
            assert paid == (1-t)**2 + reserve
            for noise in (-2*n, 0, 2*n):
                price = [2*(mu*((n+1)*u-r)+noise) for u in a]
                full = sum(max(0, q)-q*v for q, v in zip(price, c))
                extra = sum((q-mu)*(1-v) if u else (-q-mu*r)*v
                            for q, u, v in zip(price, a, c))
                assert all(q >= mu if u else -q >= mu*r for q, u in zip(price, a))
                assert mu*paid + extra == mu*(1-t)**2 + full
                counts["perturbed pivot"] += 1


def pinned():
    for n in range(3, 11):
        r = n.bit_length()-1
        d = n-r-1
        for A in range(1, 1 << d):
            for B in range(1 << d):
                t = (A & B).bit_count()
                assert 1-(t-t*(t-1)) == (1-t)**2
                assert 1-(-t*(t-1)) >= 1
                counts["pin cells"] += 1
        # A fixed hit, anchor one and every assignment on the spare bits.
        for A in range(1, 1 << d):
            labels = {1 + 2*(A & -A) + (s << (d+1)) for s in range(1 << r)}
            assert len(labels) == 1 << r and max(labels) < 1 << n
            assert all((x & 1) and ((x >> 1) & A).bit_count() == 1 for x in labels)
            counts["pin lists"] += 1


def segment():
    # Evaluate the incidences from the actual pair coefficients.
    for n in range(4, 10):
        for pin in range(n):
            for mask in range(1 << n):
                s = mask.bit_count()
                if mask >> pin & 1 or s < 3:
                    continue
                raw = [0]*n
                total = 0
                for i, j in combinations(range(n), 2):
                    u, v = mask >> i & 1, mask >> j & 1
                    price = (i == pin)*v + (j == pin)*u - 2*u*v
                    raw[i] += price
                    raw[j] += price
                    total += price
                assert total == -s*(s-2)
                for i in range(n):
                    reading = total - n*raw[i]
                    assert reading >= 1 if mask >> i & 1 else reading <= -s
                    counts["pair segment readings"] += 1


def balanced():
    # Spare bits do not occur in the price. Exhaust all other bits.
    for m in range(1, 6):
        pin, a, b, c, d = range(m, m+5)
        L = 1 + m*m
        for mask in range(1, 1 << m):
            A = [j for j in range(m) if mask >> j & 1]
            edges = Counter()

            def term(i, j, u, v, weight):
                for l, h, s in ((i, j, 1), (i, u, -1), (j, v, -1), (u, v, 1)):
                    assert l != h
                    edges[tuple(sorted((l, h)))] += s*weight

            term(a, b, d, c, L)
            for j in A:
                term(pin, j, a, b, 1)
            for i, j in combinations(A, 2):
                term(i, j, a, b, -2)
            for i in range(m+5):
                assert not sum(w for edge, w in edges.items() if i in edge)
            for x in product(range(2), repeat=m+5):
                val = sum(w*x[i]*x[j] for (i, j), w in edges.items())
                good = x[a] == x[b] == 1-x[c] == 1-x[d]
                t = sum(x[i] ^ x[a] for i in A)
                if good:
                    assert val == L + (x[pin] ^ x[a])*t - t*(t-1)
                else:
                    assert val < L+1
                assert (val == L+1) == (good and x[pin] != x[a] and t == 1)
                counts["balanced scores"] += 1


if __name__ == "__main__":
    canonical()
    pivot()
    pinned()
    segment()
    balanced()
    print(dict(counts))

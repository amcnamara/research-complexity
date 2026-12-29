"""Independent exact-integer checks for the uniform estimates and direct selector."""
from itertools import product
from math import isqrt


def up(x, y):
    return -(-x // y)


def root(n):
    return 1 + isqrt(n-1)


def scales():
    samples = 0
    for power in (256, 257, 384, 511, 512, 1024, 2048):
        for n in [(1 << power)+z for z in range(-2, 3)]:
            u = (n+1).bit_length()
            for g in {1, 2, 16, u, root(n)-1, root(n), root(n)+1, n-1, n}:
                s = 1 << (max(g, root(n))-1).bit_length()
                p = s << 64
                H = p.bit_length()-1
                N = 4*s*up(n+8*s+1, 4*s)
                B = s*s//(256*p*(H+1))
                K, F = up(8*p, B) | 1, up(16*n, B) | 1
                f = 2*root(48*u)
                d = 2*f+6
                q0 = g+d+2*f+6
                q = q0+(4*q0-1).bit_length()
                assert 64*q < (1 << (q-q0+7))
                assert q+d-g <= 100*root(u)+g.bit_length()
                assert 2**H == p and g <= s <= 2*n and n <= s*s
                assert N <= 26*n and (n-1)//s*s + 9*s <= N
                assert B >= 8 and 256*B*(H+1)*p <= s*s
                assert K*B >= 8*p and p*(K+2*H) <= n*n
                assert F*B >= 16*n and F*p <= (1 << 145)*n*u
                ordinary = n*n*(s+up(n, s))
                renewal = up(n, s)*n*s*s
                total = F*p*(ordinary+renewal) + n*n + F*p*p + F*F
                # Square to compare against an exact half-integral power.
                assert total**2 <= ((1 << 152)*u*(1+g))**2 * n**7
                samples += 1
    print('large integer budgets', samples)


def additions():
    # A bit of a Python integer is one instance of a binary gate.
    # Run every ordered pair of input subsets in parallel.
    for k in range(4):
        gates = 0

        def binary(a, b, join):
            nonlocal gates
            gates += 1
            return a | b if join else a & b

        def combine(left, right, flip, join):
            return tuple(binary(left[b], right[b ^ flip], join) for b in range(2))

        def forms(entries):
            if len(entries) == 1:
                return [(entries[0], 0)]
            h = len(entries)//2
            lo, hi = forms(entries[:h]), forms(entries[h:])
            return [combine(a, b, c, True) for c in range(2) for a, b in zip(lo, hi)]

        def words(pairs):
            if len(pairs) == 1:
                return [pairs[0][0]]
            h = len(pairs)//2
            return [z for d in range(2) for z in words(
                [combine(a, b, d, False) for a, b in zip(pairs[:h], pairs[h:])])]

        m = 1 << k
        count = 1 << (2*m)
        ones = (1 << count)-1
        # Alternating runs of 2^i zeros and ones.
        cells = [(ones // ((1 << (1 << i))+1)) << (1 << i) for i in range(2*m)]
        values = []
        for a, b in zip(forms(cells[:m]), forms(cells[m:])):
            values.append(tuple(binary(binary(a[0], b[v], False),
                                       binary(a[1], b[v ^ 1], False), True)
                                for v in range(2)))
        out = words(values)
        assert gates == 6*(k+1)*m
        for sample in range(count):
            a = [i for i in range(m) if sample >> i & 1]
            b = [i for i in range(m) if sample >> (m+i) & 1]
            hull = set()
            if a and b:
                hull = {a[0] ^ b[0]}
                for subset in (a, b):
                    for x in subset[1:]:
                        hull |= {y ^ x ^ subset[0] for y in hull}
            assert hull == {i for i in range(m) if (out[i] >> sample) & 1}
        print('bits, ordered subset pairs, binary gates', k, count, gates)


def leaves():
    cases = masks = 0
    for P in range(16, 1025, 16):
        # Parallel bit x is the input with the first x raw permissions true.
        full = (1 << (P+1))-1
        thresholds = [full]+[0]*P
        binary = 0
        for i in range(1, P+1):
            raw = full ^ ((1 << i)-1)
            for j in range(i, 0, -1):
                thresholds[j] |= raw & thresholds[j-1]
                binary += 2
        assert binary == P*(P+1)
        for k in range(P.bit_length()+3):
            w = 1+(P >> k)
            D = 1+P//w
            assert 1 <= w <= 2*P
            depth = (D-1).bit_length()
            assert depth <= k
            live = [full]
            other = neg = 0
            for i in range(depth):
                right = []
                used = 0
                for j, parent in enumerate(live):
                    cut = (2*j+1) * (1 << (depth-1-i)) * w
                    hit = parent & (thresholds[cut] if cut <= P else 0)
                    right.append(hit)
                    used |= hit
                left = full ^ used
                neg += 1
                other += 3*len(live)-1
                live = [child for parent, hit in zip(live, right)
                        for child in (parent & left, hit)]
            assert sum(live) == full and not any(live[D:])
            assert neg == depth
            cumulative = [live[0]]
            for hit in live[1:D]:
                cumulative.append(cumulative[-1] | hit)
                other += 1
            assert other + neg <= 7*D
            pads = [cumulative[(P-i)//w] for i in range(1, P+1)]
            for x in range(P+1):
                j = x//w
                assert (live[j] >> x) & 1
                # Compare just the two endpoints as the padding is nested.
                cut = P-j*w
                assert not cut or (pads[cut-1] >> x) & 1
                assert cut == P or not (pads[cut] >> x) & 1
                assert P <= x+cut == P+x%w < P+w
            cases += 1
            masks += P+1
    print('trees, weights', cases, masks)


def guards():
    # Small unrestricted upper envelope. Permit every genuine preimage at
    # a feasible rank, even after merging histories. Use M = identity, d = 1
    # and the full two-coordinate boundary with zero padding.
    checks = spurious = 0
    for A in product(range(4), repeat=3):
        for X in range(8):
            total = X.bit_count()
            for a, g in product(range(4), range(1, 4)):
                if not a <= total < a+g:
                    continue
                states = {(0, 0)}
                span = {0}
                count = 0
                for i, column in enumerate(A):
                    enabled = (X >> i) & 1
                    nxt = set(states)
                    if enabled:
                        nxt.update((w+1, r+1) for w, r in states)
                        if column in span:
                            nxt.update((w+1, r) for w, r in states)
                        span |= {y ^ column for y in span}
                        count += 1
                    rank = len(span).bit_length()-1
                    assert len({(w % (g+1), r % (g+3)) for w, r in nxt}) == len(nxt)
                    states = {(w, r) for w, r in nxt if w <= count and
                              a-w <= total-count and r <= rank+1}
                    assert (count, rank) in states
                    assert all(0 <= count-w < g and rank <= r+count-w
                               for w, r in states)
                for v in range(4):
                    for w, r in states:
                        projected = {y for y in span if not ((y ^ v) & ((1 << r)-1))}
                        spurious += bool(projected) and v not in span
                        assert (v in projected) == (v in span)
                        checks += 1
    assert spurious
    print('merged tests, spurious with projection alone', checks, spurious)


if __name__ == '__main__':
    guards()
    additions()
    scales()
    leaves()

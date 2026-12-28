"""Independent exact controls for conditional sampling and the return polynomial."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, isqrt, prod


def samples():
    tests = deep = 0
    for p in range(2, 12):
        h = p//2
        for v in product((0, 1), repeat=p+1):
            if any(v[:-t] == v[t:] for t in range(1, h+1)):
                continue
            for mask in range(1, 1 << h):
                current = [i for i in range(h) if mask >> i & 1]
                depth, max_depth = 0, len(current).bit_length()-1
                while len(current) > 1:
                    a, b = current[0], current[-1]
                    z = next(i for i in range(b, a+p+1) if v[i-a] != v[i-b])
                    parts = [[i for i in current if v[z-i] == c] for c in (0, 1)]
                    assert all(parts)
                    current = min(parts, key=len)
                    depth += 1
                assert depth <= max_depth
                deep = max(depth, deep)
                tests += 1
    return tests, deep


def full_support():
    # Full words supply positive observations. Retain a single bit at each
    # split. A later condition can remove the last possible hit in an old band.
    checks = shrunk = 0
    for v in product("01", repeat=5):
        if any(v[:-t] == v[t:] for t in (1, 2)):
            continue
        v = "".join(v)
        masks = [f"{i:010b}" for i in range(1024)]
        for stride in (1, 2, 3, 5, 11, 19, 31):
            for residue in range(stride):
                support = masks[residue::stride]
                for j in (0, 2, 4):
                    hits = [i for i in (j, j+1) if any(x.startswith(v, i) for x in support)]
                    if len(hits) == 2:
                        z = next(k for k in range(j+1, j+5) if v[k-j] != v[k-j-1])
                        support = [x for x in support if x[z] == v[z-j]]
                        assert support and any(x.startswith(v, j) for x in support)
                        shrunk += 1
                    for old in range(0, j+1, 2):
                        assert sum(any(x.startswith(v, i) for x in support)
                                   for i in (old, old+1)) <= 1
                    checks += 1
    return checks, shrunk


def envelope():
    tests = sums = 0
    for n in (17, 29, 48, 63, 129, 191, 256, 511, 1024):
        T = (8*n-1).bit_length()
        for h in (1, 2, 3, 5, 8, 13, 21):
            if h*T >= n:
                continue
            r = 1 + isqrt((4*n-1)//(h*T))
            assert (r-1)**2*h*T < 4*n <= r*r*h*T
            total = 0
            for t in range(h*T+1, n+1):
                # Maximum over absent or present integer roots, allowing
                # both passes the same first admissible offset independently.
                g = prod(max(1, Q(t, j*h+1)-1)**2 for j in range(T))
                x = Q(h*T, t)
                assert g*x**(2*T) <= n**2*16**T
                z = 1 - Q(2*t, n)
                prev, curr = 0, 1
                for _ in range(1, r):
                    prev, curr = curr, 2+2*z*curr-prev
                k = Q(curr, r*r)
                assert 4*abs(k) <= x
                assert n*g*k**(4*T) < 1
                # Keep a common denominator to avoid repeated fraction reduction.
                total += ceil(g*k**(4*T)*10**12)
                tests += 1
            assert total < 10**12
            sums += 1
    return tests, sums


def counter():
    tests = wraps = 0
    for r in range(1, 11):
        n = 1 << r
        for reverse in (False, True):
            state, seen = 0, set()
            for i in (reversed(range(n)) if reverse else range(n)):
                # Complete sweep during stationary steps. Independent delays
                # before and after a move do not add moving switch readings.
                x = state
                for j in range(r):
                    x ^= 1 << j
                    if bool(x & (1 << j)) != reverse:
                        break
                state = x
                for hold in range((3*i+int(reverse)) % 5+1):
                    mover = hold == (3*i+int(reverse)) % 5
                    if not mover:
                        continue
                    value = sum(2**j for j in range(r) if state >> j & 1)
                    assert value == (i if reverse else (i+1) % n)
                    assert value not in seen
                    seen.add(value)
                    wraps += value == 0
                    tests += 1
            assert len(seen) == n and state == 0
    return tests, wraps


if __name__ == "__main__":
    print("viable sets / max probes", samples())
    print("positive refinements / splits", full_support())
    print("tail terms / sums", envelope())
    print("moving switches / zeros", counter())

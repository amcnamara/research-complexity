"""Exact local tests for both ways of paying for repeated encodings."""
from fractions import Fraction as Q
from itertools import product


def trace(a, b, w):
    carry = 0
    data = []
    for j in range(w):
        u, v = (a >> j) & 1, (b >> j) & 1
        residual = u - v - carry
        out = residual % 2
        assert out == ((a-b) >> j) & 1
        assert (carry << j) == ((a-b) % (1 << j)) - a % (1 << j) + b % (1 << j)
        data.append((u, v, carry))
        carry = int(residual < 0)
    assert carry == (a < b)
    return data


def ham(u, v):
    return sum(i != j for i, j in zip(u, v))


def split(w):
    words = list(product(range(1 << w), repeat=2))
    traces = {u: trace(*u, w) for u in words}
    for x in words:
        if x[0] < x[1]:
            continue
        for y in words:
            primary = guard = 0
            for j, (p, q) in enumerate(zip(traces[x], traces[y])):
                d = ham(p[:2], q[:2])
                c = p[-1] != q[-1]
                n = (p[0]-p[1]-p[2] < 0) != (q[0]-q[1]-q[2] < 0)
                u = sum(p) % 2 != sum(q) % 2
                term = w*d + (w-j)*c - u - (w-j-1)*n
                assert min(term, d+c-n) >= 0
                primary += term
                guard += d+c-n
            h = sum((a ^ b).bit_count() for a, b in zip(x, y))
            k = ((x[0]-x[1]) ^ ((y[0]-y[1]) % (1 << w))).bit_count()
            assert primary == w*h-k and guard == h-(y[0] < y[1])
    for x in range(1 << w):
        for y in range(1 << w):
            for p in traces[x,y]:
                for t in product(range(2), repeat=3):
                    assert (p == t) == (sum(p)%2 == sum(t)%2)*(1-Q(ham(p,t), 2))
    return len(words)*(len(words)+(1 << w))//2


def switch_response(x, y, w, guard=False):
    """Prefix is from y. Every term is tabulated against its state at the cut."""
    h = 0
    a, b = x
    for j, side in product(range(w), range(2)):
        if ((x[side] ^ y[side]) >> j) & 1:
            old = a-b
            if side:
                b ^= 1 << j
            else:
                a ^= 1 << j
            new = a-b
            if guard:
                h += int(old < 0) - int(new < 0)
            else:
                h += ((x[0]-x[1]) & (old % (1 << w))).bit_count()
                h -= ((x[0]-x[1]) & (new % (1 << w))).bit_count()
    assert (a,b) == y
    return h


def routing(w):
    names = list(product(range(1 << w), repeat=2))
    pos = [p for p in names if p[0] >= p[1]]
    stats = {}
    for x in pos:
        for y in names:
            expect = 1 if y[0] < y[1] else ((x[0]-x[1]) ^ (y[0]-y[1])).bit_count()
            paid = switch_response(y, x, w, y[0] < y[1])
            if y[0] >= y[1]:
                paid += switch_response(x, y, w)
            assert paid == expect
            z = (x[0]-x[1], y[0]-y[1])
            assert stats.setdefault(z, paid) == paid
    # Reconstruct local responses from the prefix state alone.
    observed = {}
    for y in names:
        for x in names:
            if x[0] < x[1]:
                continue
            a, b = y
            for j, side in product(range(w), range(2)):
                if (x[side] ^ y[side]) >> j & 1:
                    old = a-b
                    if side:
                        b ^= 1 << j
                    else:
                        a ^= 1 << j
                    new = a-b
                    if y[0] < y[1]:
                        diff = int(old < 0) - int(new < 0)
                    else:
                        diff = ((y[0]-y[1]) & (old % (1 << w))).bit_count()
                        diff -= ((y[0]-y[1]) & (new % (1 << w))).bit_count()
                    state = (trace(*x, w)[j][-1], (x[0] >> j & 1) if side else None)
                    tag = j, side, y, state
                    assert observed.setdefault(tag, diff) == diff
    return len(pos)*len(names), len(stats), len(observed)


def odd_probes(w):
    """Linear constraints on an additive digit function f(a) + g(b)."""
    count = 0
    for t in range(1, 2**(w-1), 2):
        # Generate arbitrary allowed increments and test the forced slope.
        f0, g0 = 7, -11
        weights = [f0]
        for j in range(1, w):
            weights.append(sum(weights) - g0)

        def f(a):
            return sum(v * (a >> k & 1) for k, v in enumerate(weights))

        for j in range(1, w):
            a = 2**(w-1) if j == w-1 else 2**(w-1) + 2**j
            b = a-t
            assert 0 < b < 2**w and b % 2 == 1 and (a & -a) == 2**j
            assert f(a)-f(a-1) == -g0
        for z in range(1, 1 << w, 2):
            assert f(z) == f0 + (z//2)*(f0-g0)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    for width in range(1, 5):
        print(width, "pairs", split(width), "routed pairs, fibers, states", routing(width))
    print("Odd affine comparisons", sum(odd_probes(w) for w in range(2, 10)))

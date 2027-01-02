"""Exact controls for the supervisor's two fixed singleton values."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, lcm
from pathlib import Path
from runpy import run_path

model = run_path(str(Path(__file__).resolve().parents[3] / "controls.py"))


def shifts(n):
    """Two powers whose difference is a positive multiple of n."""
    seen = {}
    for j in range(n+1):
        v = 1 << j
        if v % n in seen:
            return v, seen[v % n]
        seen[v % n] = v
    raise AssertionError("pigeonhole")


def scales(r):
    a, b = shifts(r)
    c, d = shifts(r-1)
    return a*c+b*d, a*d+b*c


def image(r, C, plus, minus):
    """Unsigned output fields. The two supplied dictionaries use ordered keys i < j."""
    k, R = 3*r, 2*r-1
    t = k+r-1
    assert t+R-1 == 3*R
    A = r*r*C
    pos, neg = scales(r)
    f, rem = divmod(pos-neg, r*(r-1))
    assert f and not rem

    def half(y):
        M = 2*f*sum(y.values())
        b = [f*r*sum(v for e, v in y.items() if i in e) for i in range(k)]
        return M, b + [M]*(r-1)

    def fields(y, v, own, other):
        m, b = own
        _, opp = other
        out = {}
        for i, j in combinations(range(3*R), 2):
            if j < k:
                value = pos*y[i, j] + neg*v[i, j]
            elif j < t:
                value = b[i]
            elif i < t:
                # A M - b_i, with the sign of the second term reversed.
                value = A*m + opp[i]
            else:
                value = (t*A-R)*m
            out[i, j] = value
        return out

    a, b = half(plus), half(minus)
    return fields(plus, minus, a, b), fields(minus, plus, b, a)


def decode(fields):
    a, b = fields
    return {ij: x-b[ij] for ij, x in a.items()}


def raw_control():
    r = 3
    w = model["field_size"](r)
    W = model["field_size"](2*r-1)
    C = 1 << w
    edges = list(combinations(range(3*r), 2))
    high = dict.fromkeys(edges, C-1)
    low = dict.fromkeys(edges, 0)
    pos, neg = scales(r)
    for a, b in ((high, high), (high, low), (low, high)):
        big = image(r, C, a, b)
        assert all(0 <= v and v.bit_length() <= W for half in big for v in half.values())
        z = decode(big)
        for e in edges:
            assert big[0][e] == pos*a[e]+neg*b[e] and big[1][e] == pos*b[e]+neg*a[e]
        if a == b:
            assert not any(z.values())
        else:
            assert (min(z.values()) < 0) == (b == high)
    return w, W


def cut_control(r, y, C, tests):
    R, t = 2*r-1, 4*r-1
    A = r*r*C
    L = t*A-R+1
    z = decode(image(r, C, y, dict.fromkeys(y, 0)))
    assert z == decode(image(r, C, {e:v+7 for e,v in y.items()}, dict.fromkeys(y, 7)))
    pos, neg = scales(r)
    f = (pos-neg)//(r*(r-1))
    M = 2*f*sum(y.values())
    assert min(z.values()) >= 0 and sum(z.values()) == comb(R, 2)*L*M
    h = [Q(sum(v for e,v in z.items() if j in e), R-1) for j in range(3*R)]
    assert h == [A*M]*t + [(L-1)*M]*(R-1)
    for (i,j), value in z.items():
        center = Q(0) if j < t else Q(1,t) if i < t else Q(1)
        assert abs(Q(value,L*M) - center) < Q(1,C)
    count = 0
    for D in tests:
        H = f*r*sum(v*len(set(e) & D) for e,v in y.items())
        E = (pos-neg)*sum(v for e,v in y.items() if set(e) <= D)
        for c in range(r):
            T = D | set(range(3*r, 3*r+c))
            selected_weight = A*M*len(T) - (H+c*M)
            active = M - (H+c*M) + E + c*H + comb(c, 2)*M
            for a in range(R):
                S = T | set(range(t, t+a))
                observed = L*M - sum(h[i] for i in S) + model["internal"](z, S)
                base = ((L-1)*M-selected_weight)*model["g"](a)
                base += selected_weight*model["g"](a+1)
                assert observed == base + active
                if a == 1 and c <= 2:
                    for s, bit in ((0, 0), (0, 1), (1, 0), (1, 1)):
                        if c == s+1-bit:
                            assert observed == bit*(1-s)*M + (s-bit)*H + E
                if c or M-H+E >= 0:
                    assert observed >= 0
                count += 1
    return count


def checks():
    # Reduced field sizes for the remaining arithmetic. The r=3 free example
    # comes from tp-check-grid. Enumerate subsets modulo the two pool symmetries.
    edges = list(combinations(range(9), 2))
    free = {e:int(e[1] < 5 or e == (5, 6)) for e in edges}
    mixed = {e:3*int(e[1] < 3)+int(set(e) <= {0, 4, 8}) for e in edges}
    subsets = [{i for i in range(9) if x >> i & 1} for x in range(512)]
    count = sum(cut_control(3, y, 1 << 12, subsets) for y in (free, mixed))
    # Include a strictly forbidden input beyond 2048 bits of precision.
    block = model["block_pairs"]
    for t, depth in ((Q(2), 0), (Q(5,2), 0), (Q(3,2), 0), (Q(3,2), 2048)):
        weights = [v+(u-v)/2**depth for u,v in zip(block(t),block(Q(2)))]
        mult = lcm(*(v.denominator for v in weights))
        y = {e:int(mult*weights[sum(i>=5 for i in e)]) for e in combinations(range(15),2)}
        count += cut_control(5, y, 1 << (depth+16), [set(range(5))])
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions")
    print("Registered source and destination field widths", *raw_control())
    print("Cut readings with repetitions", checks())

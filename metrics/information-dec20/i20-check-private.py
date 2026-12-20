"""Independent replay of the four-label table. Only the data file is shared.
All decisions use integers or fractions. No calls to the author's verifier.
"""
from fractions import Fraction as F
from functools import cache
from pathlib import Path

BITS = 44
S = 1 << BITS
D = 10**6
ONE = 1 << 160


@cache
def lg(n, d):
    """Return floor(2^BITS log2(n/d)), by interval repeated squaring."""
    assert n > 0 and d > 0
    shift = n.bit_length() - d.bit_length()
    n <<= max(-shift, 0)
    d <<= max(shift, 0)
    if n < d:
        n *= 2
        shift -= 1
    assert d <= n < 2*d
    lo, hi = ONE*n//d, -(-ONE*n//d)
    for _ in range(BITS):
        lo, hi = lo*lo//ONE, -(-hi*hi//ONE)
        shift *= 2
        if lo >= 2*ONE:
            shift += 1
            lo, hi = lo//2, -(-hi//2)
        else:
            assert hi < 2*ONE
    return shift


def ln_interval(x):
    """Natural log of 1..3 by an exact rational atanh series."""
    assert 1 <= x <= 3
    u = (x-1)/(x+1)
    terms = 60
    low = sum(2*u**(2*i+1)/(2*i+1) for i in range(terms))
    return (low, low + 2*u**(2*terms+1)/((2*terms+1)*(1-u*u)))


L = lg(3, 1)
lambda_lo = F(L-S, S)
lambda_hi = lambda_lo + F(1, S)
ln2_hi = ln_interval(F(2))[1]


def moments(a, b):
    """Exact rational coefficients (constant, log(b/a)) for two primitives."""
    za, zb = (1-a)/(2*a), (1-b)/(2*b)
    first = [(b-a, 0)]
    second = [((b*b-a*a)/2, 0)]
    for k in range(1, 50):
        for order, table in enumerate((first, second), start=1):
            if k == order:
                if k == 1:
                    table.append(((a-b)/2, F(1, 2)))
                else:
                    table.append((((b*b-a*a)/2 - 2*(b-a))/4, F(1, 4)))
            else:
                edge = b**order * zb**k - a**order * za**k
                c, e = table[-1]
                table.append(((edge+k*c/2)/(order-k), F(k, 2*(order-k))*e))
    return first, second


def integrate(a, b, left, right, upper):
    """Bound integral of the linear weight times 1-z^k. k=0 means 1."""
    slope = (right-left)/(b-a)
    intercept = left-a*slope
    low, high = ln_interval(b/a)
    first, second = moments(a, b)
    mass = (b-a)*(left+right)/2
    out = [mass]
    for k in range(1, 50):
        c, e = first[k]
        f, g = second[k]
        p = mass - intercept*c - slope*f
        q = -intercept*e-slope*g
        out.append(p+q*(high if (q >= 0) == upper else low))
    return out


def global_checks(data):
    assert len({k for k, *_ in data}) == len(data)
    assert sum(m for _, m, *_ in data) >= 200*D
    assert sum(b+f for _, _, _, b, _, f in data) == 0
    weighted = [F(0)]*50
    for k, m, a, b, e, f in data:
        assert 3*k > 200 and k < 200 and min(m, a, e) >= 0
        assert min(b, f) >= 0 if k < 100 else max(b, f) <= 0
        upper = integrate(F(k, 200), F(k+1, 200), F(a, D), F(e, D), True)
        weighted = [x+y for x, y in zip(weighted, upper)]
    unweighted = integrate(F(1, 3), F(1), F(1), F(1), False)
    gaps = [2*lambda_lo*y-x for x, y in zip(weighted, unweighted)]
    gaps.append(2*lambda_lo*(F(2, 3)-F(1, 200))-weighted[0])
    assert min(gaps) > 0
    print("global mass excess in 1/200000000 units", sum(m for _, m, *_ in data)-200*D)
    print("moment slack at least", min(gaps)*10**9//1, "parts per billion")


def point_and_full(k, m, a, b):
    """One or three input letters. Use the endpoint Schur inequalities."""
    t = F(k, 200)
    r = F(1, 3)
    u = r/t
    M, A, B = (F(x, D) for x in (m, a, b))
    # Point V. Enforce equalization, nonpositive slope and concavity.
    assert B <= M*r/ln2_hi
    assert 3*B <= 4*M*r*u/ln2_hi
    assert B >= M*r*F(lg(200, 2*(3*k-200))+1, S)
    # Full V. Test lower bound after minimizing over the reveal vector.
    cost = F(-200*(lg(200, 3*k)+1)-(3*k-200)*(lg(3*k-200, 3*k)+1), 600*S)
    c = F(4, 3)/ln2_hi
    offset = F(L, S)+F(2, 3)*(A-2*lambda_hi)+B/6-M*(F(L+1,S)-r-cost)
    v2 = M*c*(1-2*r+r*u) - A + 2*lambda_hi
    w2 = M*c*r*u-B
    cross = M*c*r*(1-u)
    assert offset >= 0 and w2 > 0
    assert (3*offset+2*v2)*w2 >= 2*cross**2


def paired_masks():
    '''Enumerate three other masks with all spectral levels present.'''
    r = F(1, 3)
    masks = range(8)
    # A kernel chosen to depend asymmetrically on the actual reveals.
    kernel = []
    for i in masks:
        row = [1+(i**(k+1)+3*k) % 11 for k in range(4)]
        kernel.append([F(x, sum(row)) for x in row])

    def mass(i, n, t):
        return t**i.bit_count()*(1-t)**(n-i.bit_count())

    levels = [F(0)]*4
    for subset in masks:
        k = subset.bit_count()
        # (a-r) is (2/3) at a reveal and (-1/3) at an erasure.
        for col in zip(*kernel):
            proj = sum(value*mass(i, 3, r)*mass(i & subset, k, 2*r)
                       * (-1)**((subset & ~i).bit_count()) for i, value in enumerate(col))
            levels[k] += proj**2/(r*(1-r))**k
    assert min(levels) > 0 and sum(levels) < 1
    for t in [r, F(2,5), F(1,2), F(9,10), F(1)]:
        direct = F(0)
        for e in masks:
            for col in zip(*kernel):
                mean = sum(value*mass(i, e.bit_count(), r/t)
                           for i, value in enumerate(col) if not i & ~e)
                direct += mass(e, 3, t)*mean**2
        assert direct == sum(v*((1-t)/(2*t))**k for k, v in enumerate(levels))
    print("direct thinning agrees at 5 densities with 4 nonzero spectral levels")


def load_rows():
    path = Path(__file__).with_name("i20-coins-private-weights.txt")
    return [tuple(map(int, s.split())) for s in path.read_text().splitlines()]


def binary(k, m, a, b):
    """Product of a line segment and a simplex. Subdivide each in turn."""
    H = 1 << 18
    weight = a*S - 2*D*(L+1-S)
    d = 3*k
    cost = -200*(lg(200, d)+1) - (d-200)*(lg(d-200, d)+1)
    cap = (600*D*(L-S)+m*(200*S+cost))*H*H
    simplex = ((H,0,0), (0,H,0), (0,0,H))
    stack = [(0, H//2, simplex, H)]
    cells = leaves = depth = 0
    while stack:
        start, end, vs, leg = stack.pop()
        cells += 1
        depth = max(depth, 19-min(leg, end-start).bit_length())
        # Tangent costs from exact centroid coordinates, rounded upward.
        p = (start+end, 2*H-start-end, 0)
        small = [-lg(x, 2*H) for x in p[:2]]
        mid = tuple(map(sum, zip(*vs)))
        mix = [-lg(3*(d-200)*x + 400*y, 6*d*H) for x, y in zip(p, mid)]
        coeff = [m*H*((600-d)*s+(d-200)*z) for s, z in zip(small, mix)]
        # Common scale 600 D S H^2. Use the less favorable lambda bound
        # separately for the constant term and the impurity term.
        def vtest(x):
            return x*coeff[0] + (H-x)*coeff[1] - 1200*weight*x*(H-x)
        def ltest(y):
            return (200*m*H*sum(i*j for i, j in zip(y,mix)) +
                    600*b*S*(sum(i*i for i in y)-H*H//2))
        bound = max(vtest(start), vtest(end)) + max(map(ltest, vs))
        bound += 300*max(-weight,0)*(end-start)**2
        bound += 400*max(-b,0)*S*leg**2
        if bound <= cap:
            leaves += 1
        elif 2*(end-start) >= leg:
            assert (end-start) % 2 == 0
            split = (start+end)//2
            stack.extend([(start,split,vs,leg), (split,end,vs,leg)])
        else:
            assert leg % 2 == 0
            center = [tuple((i+j)//2 for i,j in zip(vs[h-1],vs[h-2])) for h in range(3)]
            stack.append((start,end,center,leg//2))
            for i in range(3):
                stack.append((start,end,(vs[i],center[i-1],center[i-2]),leg//2))
    return cells, leaves, depth


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    paired_masks()
    rows = load_rows()
    global_checks(rows)
    for k, m, a, b, e, f in rows:
        point_and_full(k, m, a, b)
        point_and_full(k+1, m, e, f)
    print(len(rows)*2, "point and full support controls")
    counts = []
    for k, m, a, b, e, f in rows:
        counts.extend((binary(k, m, a, b), binary(k+1, m, e, f)))
    print(sum(x for x, _, _ in counts), "binary cells,", sum(y for _, y, _ in counts),
          f"leaves, smallest side 2^-{max(z for _, _, z in counts)}")

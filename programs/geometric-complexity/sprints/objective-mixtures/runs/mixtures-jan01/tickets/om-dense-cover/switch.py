"""Exact fixed-observation fixture for switch.md. No optimization oracle."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import ceil

N = 2048
n = N // 2
p = N * (N - 1) // 2
r = p // 2
# ln N = 22 sum_{j>=0} 3^{-2j-1}/(2j+1). Bound the omitted geometric tail.
terms = 12
partial = sum(Fraction(1, (2*j+1) * 3**(2*j+1)) for j in range(terms))
factor = 50*N*22
K = ceil(factor*partial)
assert K == ceil(factor*(partial + Fraction(9, 8*3**(2*terms+1))))
assert K < r

# All physical masses are integers in units of 1/unit.
alpha = 20*n*1024*p
delta = N**6 * alpha
unit = 2048*delta
q = 2*unit - delta//n
assert q*n + delta == N*unit and q % 20 == 0
J = (40, 100)
f = (0, 2, 4)


def edge(i, j):
    assert i != j
    return (i, j) if i < j else (j, i)


def matched(i):
    return 2*i, 2*i+1


def entries(arcs, spokes, z):
    """All nonzero entries outside G, including ties."""
    out = Counter(spokes)

    def atom(triple, weight):
        assert weight > 0
        for i, j in combinations(triple, 2):
            out[edge(i, j)] += weight

    for (i, k), x in arcs.items():
        assert 0 < 8*x < unit
        atom((*matched(i), k), x)
    atom((0, *J), delta//4)
    atom(f, 3*delta//4-z)
    return out


def degrees(out):
    vals = [0]*N
    for (a, b), val in out.items():
        vals[a] += val
        vals[b] += val
    return vals


initial = {(i, k): q//20 for i in range(n) for t in range(1, 11)
           for k in matched((i+t) % n)}
base = entries(initial, {}, 0)
fixed = degrees(base)
assert all(2998*2*unit <= 1000*d <= 3002*2*unit for d in fixed)
assert sum(fixed) == 6*N*unit
assert base[J] == delta//4
# Each free pair uses the same hub 0. Count the incident free pairs first.
use = [0]*N
for i, j in combinations(range(6, N), 2):
    if (i, j) not in base:
        use[i] += 1
        use[j] += 1
assert min(use[6:]) >= 2
g = sum(use)//2
high = set(base) | {(0, i) for i in range(6, N)}
h = len(high)
u = h+g
assert h < K < r < r+1 < u < p and 10*g > 9*p


def mass(i, gap):
    if i < r:
        return 11*alpha//8 + r-i
    if i == r:
        return 5*alpha//4
    if i == r+1:
        return 5*alpha//4-gap
    return 17*alpha//16 + r-i


def geometric(c, a, b, size):
    """Sum (c-i) 2^(size-i) from a to b."""
    return ((c-a-1) << (size-a+1)) - ((c-b-2) << (size-b))


for a in range(1, 13):
    for b in range(a, 13):
        assert geometric(55, a, b, 12) == sum((55-i) << (12-i)
                                               for i in range(a, b+1))

# Common dyadic numerator outside the median. All ranks after u are zero.
tail = geometric(11*alpha//8+r, K+1, r-1, p)
tail += geometric(17*alpha//16+r, r+2, u, p)
assert tail > 0


def endpoint(gap, shift, backwards):
    # Unit-step slopes within each long block give a strict order.
    for i in (h+1, r-1, r, r+1, r+2, u-1):
        assert 3*alpha > 2*mass(i, gap) > 2*mass(i+1, gap) > 2*alpha
    loads = [0]*N
    z = idx = 0
    for i, j in combinations(range(6, N), 2):
        if (i, j) in base:
            continue
        rank = h+1 + (shift + (-idx if backwards else idx)) % g
        x = mass(rank, gap)
        idx += 1
        loads[i] += x
        loads[j] += x
        z += x
    assert idx == g and z < delta//2
    spokes = {(0, i): loads[i] for i in range(6, N)}
    loads[0] = z
    demand = [(z if i in f else 0) - loads[i] for i in range(N)]
    assert sum(demand) == 0
    arcs = initial.copy()
    flow = 0
    for i in range(n):
        a, b = matched(i)
        src = (i-1) % n
        flow -= demand[a]+demand[b]
        assert abs(flow) <= 3*z
        arcs[src, b] += demand[b]
        arcs[src, a] -= demand[b]+flow
        arcs[src, (a+2) % N] += flow
    assert flow == 0
    out = entries(arcs, spokes, z)
    assert set(out) == high and 2*min(out.values()) > 3*alpha
    assert out[J] == base[J]
    assert all(out[matched(i)] == q for i in range(n))
    assert all(v < unit for (i, j), v in out.items() if i//2 != j//2)
    assert sum(out.values()) + z == 3*N*unit
    deg = degrees(out)
    for i in range(6, N):
        deg[i] += loads[i]   # incidence on G itself
    assert deg == fixed
    # Multiply support difference by unit*128p*N^15*2^p.
    return 128*p*tail + (((mass(r, gap)-128*p*gap)*N**15) << p)


def run():
    small, large = alpha//(256*p), alpha//8
    for shift, backwards in ((0, False), (0, True), (g//3, False)):
        pos = endpoint(small, shift, backwards)
        neg = endpoint(large, shift, backwards)
        assert neg < 0 < pos
        den = pos-neg
        # The mass at r is fixed and the gap interpolates with coefficient pos/den.
        num_gap = (-neg)*small + pos*large
        assert small*den < num_gap < large*den
        # Use the equivalent affine identity to avoid multiplying huge dense ints.
        assert den == ((128*p*(large-small)*N**15) << p)
        constant = 128*p*tail + ((mass(r, small)*N**15) << p)
        assert num_gap == constant*(large-small)
    print("labels, slots, cutoff, median:", N, p, K, r)
    print("high, free, zero:", h, g, p-u)
    print("fixed readings, two signs and interior tie verified in 3 orders")


if __name__ == "__main__":
    run()

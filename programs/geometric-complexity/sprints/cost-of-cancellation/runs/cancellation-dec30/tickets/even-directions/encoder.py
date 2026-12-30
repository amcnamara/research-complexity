"""Small exact checks of the label embedding and the top corrections.

The finite embedding uses d=3 and L=17 to fit the disjoint blocks.
Parameter checks below also use d=L=128 and larger, without constructing
those large spaces. The existence proof for the sample is analytical.
"""

from itertools import product
from random import Random

from operators import H, act


def embedding(d, L):
    words = list(product(range(3), repeat=d))
    indices = {x: i for i, x in enumerate(words)}
    u = len(words)
    m = H*u
    N = m*m
    K = N//(2*L)+1
    assert m <= K <= H*u*(u+1)//2
    # Column supports of the upper triangular invertible matrix.
    cols = [[i] for i in range(m)]
    left = K-m
    for i in range(m):
        take = min(left, i % u)
        cols[i] += list(range(i-take, i))
        left -= take
    assert left == 0
    shifts = [(0, 1, None), (1, -1, None), (2, 1, None), (-1, -1, None)]
    shifts.extend((3+i, 1, i) for i in range(5))
    shifts.extend((8+i, -1, i) for i in range(5))
    supports, base, union = [], set(), set()
    for shift, sign, generator in shifts:
        support = set()
        for i in range(m):
            b, v = divmod(i, u)
            x = words[v]
            factor, y = (1, x) if generator is None else act(x, generator)
            target = ((b+shift) % H)*u + indices[y]
            for row in cols[target]:
                p = row*m+i
                support.add(p)
                if sign*factor < 0:
                    base.add(p)
        assert len(support) == K and not union & support
        union.update(support)
        supports.append(support)
    spare = next(p for p in range(N) if p not in union)
    families = []
    for offset in (set(), {spare}):
        labels = [base ^ support ^ offset for support in supports]
        assert len({len(x) % 2 for x in labels}) == 1
        for i, a in enumerate(labels):
            for j, b in enumerate(labels):
                if i != j:
                    assert len(a ^ b) == 2*K
                    assert a ^ b == supports[i] ^ supports[j]
        families.append(labels)
    assert len(families[0][0]) % 2 != len(families[1][0]) % 2

    rng = Random(17)
    pivots = [min(x) for x in supports[1:]]
    for _ in range(30):
        g = set(rng.sample(range(N), 80))
        fixed = g.copy()
        for f, p in zip(supports[1:], pivots):
            if (len(g & f) + len(g & supports[0])) % 2:
                fixed ^= {p}
        for labels in families:
            assert len({len(fixed & a) % 2 for a in labels}) == 1
    # Coefficients of (12) select the corresponding disjoint supports
    # and include the reference support precisely at odd weight.
    weights = [(v.bit_count() + v.bit_count() % 2)*K for v in range(1, 2**13)]
    assert min(weights) == 2*K and 2*K*L > N
    print(f"d={d}, L={L}, K={K}, {len(weights)} nonzero combinations, "
          "364 ordered off-diagonal pairs, 30 corrected forms")


def budgets():
    assert 2**34*4**120 < 5**120
    assert 2**5*4**32 < 5**32
    for d in (128, 129, 256, 1024):
        m = H*3**d
        c = d*(m*m//(2*d)+1)
        assert 2*c > m*m
        assert (2*c-m*m)*420000*d*d < 2*3**d
        assert 18*d*(4*d+1)+2*d+1 <= 100*d*d
    print("Integer capacity and moment comparisons passed")


if __name__ == "__main__":
    embedding(3, 17)
    budgets()

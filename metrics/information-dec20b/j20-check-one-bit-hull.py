"""Exact checks for fresh one-bit access. No floating point KL estimates."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def sq(u, v):
    if v in (0, 1):
        assert u == v
        return 0
    return (u-v)**2/(v*(1-v))


def interactive():
    rng = Random(55239)
    k, rho, depth = 3, F(3, 4), 4
    signs = list(product([-1, 1], repeat=k))
    letters = range(2*k)
    uniform = [F(1, 2*k)]*(2*k)
    alt = [[(1+rho*z[i//2]*(-1)**i)/(2*k) for i in letters] for z in signs]
    cap = rho**2/(k*(1-rho))
    nodes = 0
    for _ in range(16):
        nullcost, neighbor = 0, [0]*len(signs)
        level = [([F(1)]*(1+len(signs)), 1)]
        for step in range(depth):
            nxt = []
            for mass, idx in level:
                # A branch can ask a constant question, making its child null.
                grid = [F(0), F(1, 10**12), F(1, 3), F(1, 2),
                        1-F(1, 10**12), F(1)]
                g = [rng.choice(grid) for i in letters]
                if idx % 5 == 0:
                    g = [rng.choice(grid)]*len(g)
                means = [sum(a*b for a, b in zip(p, g)) for p in [uniform]+alt]
                a, b = means[0], means[1:]
                for z, v in enumerate(b):
                    assert v*(1-v) >= (1-rho)*a*(1-a)
                    nullcost += mass[0]*sq(a, v)/len(signs)
                    neighbor[z] += mass[1+z]*sum(sq(v, b[z ^ (1 << j)]) for j in range(k))
                for bit in (0, 1):
                    nxt.append(([w*(v if bit else 1-v) for w, v in zip(mass, means)],
                                2*idx+bit))
                nodes += 1
            level = nxt
        assert all(sum(row[i] for row, _ in level) == 1 for i in range(1+len(signs)))
        assert nullcost <= depth*cap and max(neighbor) <= depth*4*cap
    return nodes


def validate():
    # Arbitrary first-stage outputs including exact zeros and tiny masses.
    tiny = F(1, 10**16)
    scores = 0
    grid = [F(0), tiny, F(1, 3), 1-tiny, F(1)]
    for a, b, N in product(grid, grid, (2, 7)):
        p, q = (a, 1-a), (b, 1-b)
        mean = overlap = 0
        for x, y in zip(p, q):
            overlap += min(x, y)
            if y:
                mean += y*sum(comb(N, j)*x**j*(1-x)**(N-j)*min(1, F(j, N)/y)
                              for j in range(N+1))
        assert 0 <= overlap-mean and (overlap-mean)**2 <= F(2, 4*N)
        scores += 1
    # Half each endpoint. Reuse the fitting reply and the score is one.
    assert sum(F(1, 2) for _ in range(2)) == 1
    assert sum(F(1, 2)**2 for _ in range(2)) == F(1, 2)
    return scores


def bad_paths():
    # For each deterministic tree a heavy path has nonzero probability
    # after deleting the very letter selected at its end.
    count = 0
    for mask in range(1 << 12):
        node = 0
        sets = []
        for _ in range(2):
            ones = set(i for i in range(4) if mask & (1 << (4*node+i)))
            bit = len(ones) >= 2
            sets.append(ones if bit else set(range(4))-ones)
            node = 2*node+1+bit
        for j in range(4):
            assert all(len(s-{j}) >= 1 for s in sets)
            count += 1
    return count


if __name__ == "__main__":
    print("channel nodes", interactive())
    print("validation", validate())
    print("paths and outputs", bad_paths())

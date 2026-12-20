"""Exact arithmetic replay of both remote ends. Run from the repository root."""
from collections import Counter
from itertools import product
from runpy import run_path
from pathlib import Path

mul = run_path(str(Path(__file__).with_name("i20-timing.py")))["mul"]
Z = ((1, 0), (0, -1))
X = ((0, 1), (1, 0))
# Right CHSH observables multiplied by sqrt(2).
B = (((1, 1), (1, -1)), ((1, -1), (-1, -1)))
bits = range(2)


def bell(f, g):
    # Integer coefficient matrix of (Z^f tensor H^g)|Phi+>, before normalization.
    return tuple(tuple((-1)**(f*i) * (B[0][i][j] if g else int(i == j))
                       for j in bits) for i in bits)


def check_state():
    for f, g in product(bits, repeat=2):
        state = bell(f, g)
        norm = sum(t*t for row in state for t in row)
        for i, j in product(bits, repeat=2):
            # Both partial traces, including off-diagonals.
            assert 2*sum(state[i][k]*state[j][k] for k in bits) == norm*(i == j)
            assert 2*sum(state[k][i]*state[k][j] for k in bits) == norm*(i == j)
        for x, y in product(bits, repeat=2):
            value = sum(state[i][j]*state[k][l]*(Z, X)[x][i][k]*B[y][j][l]
                        for i, j, k, l in product(bits, repeat=4))
            assert value == norm*(-1)**(x*y + x*f + y*g)
    # A uniform coherent center controlling all four choices, keeping its word.
    # Matrix elements on one sent half and the entire center reference.
    # The physical center word trace kills cross terms between unequal words.
    for side in (0, 1):
        for a, b, i, j in product(range(4), range(4), bits, bits):
            u, v = (bell(z//2, z % 2) for z in (a, b))
            entry = (a == b)*sum(u[i][k]*v[j][k] if side == 0 else u[k][i]*v[k][j]
                                  for k in bits)
            assert 2*entry == (a == b)*(i == j)*sum(t*t for row in u for t in row)


def check_field(h, modulus):
    size = 1 << h
    end = 1 << (h-1)
    offset = end + 3
    cubes = [mul(mul(i, i, modulus), i, modulus) for i in range(size)]
    center = range(0, end, 2)
    counts = Counter()
    for a in range(size):
        def score(x, z, y):
            return (a & cubes[offset ^ x ^ z ^ (end*y)]).bit_count() & 1

        def polar(x, y):
            return (a & (cubes[x] ^ cubes[y] ^ cubes[x ^ y])).bit_count() & 1

        c = polar(1, end)
        f = {z: polar(1, z) for z in center}
        g = {z: polar(end, z) for z in center}
        assert sum(f.values()) in (0, len(center)//2)
        assert sum(g.values()) in (0, len(center)//2)
        counts[c, bool(sum(f.values())), bool(sum(g.values()))] += 1
        for x, z, y in product(bits, center, bits):
            local = score(0, z, 0) ^ score(x, 0, 0) ^ score(0, 0, y)
            assert score(x, z, y) == local ^ (x*f[z]) ^ (y*g[z]) ^ (c*x*y)
    assert sum(v for (c, _, _), v in counts.items() if c) == size//2
    assert sum(v for (_, f, _), v in counts.items() if not f) == 4
    assert sum(v for (_, _, g), v in counts.items() if not g) == 4
    # Threshold = (N0 + N1/sqrt(2) + N2/2)/size.
    num = [0, 0, 0]
    for (c, f, g), v in counts.items():
        num[1 if c else f + g] += v
    print(h, size**2, 'mask-input checks, threshold counts', num)


if __name__ == '__main__':
    check_state()
    for pair in [(3, 0b1011), (4, 0b10011), (5, 0b100101),
                 (6, 0b1000011), (7, 0b10000011), (8, 0x11b)]:
        check_field(*pair)

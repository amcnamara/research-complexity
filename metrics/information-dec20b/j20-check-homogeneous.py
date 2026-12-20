"""Exact cylinder and singular terminal checks for the homogeneous source."""
from fractions import Fraction as F
from itertools import product

D, f, b = 2, 2, 2
q = (3, 5, 2)
tag = 3


def matrix(unit, rows):
    V = [[[F(0), F(0)] for _ in range(f*D)] for _ in rows]
    for a, pairs in enumerate(rows):
        for j, x, y in pairs:
            V[a][j] = [F(x, unit), F(y, unit)]
    for i, j in product(range(D), repeat=2):
        assert sum(row[i]*row[j] for A in V for row in A) == (i == j)
    return V


def cores():
    x, y = [(0, 1, 1)], [(1, 1, -1), (2, -1, 1)]
    A = matrix(2, [x, x, y])
    z = [(j, 1, (-1)**j) for j in range(4)]
    B = matrix(4, [z, z, z[:2], z[:3], z[1:]])
    C = matrix(2, [[(0, 1, 1), (2, 1, -1)], [(0, -1, 1), (2, 1, 1)]])
    return (A, B, C)


def program(a, mat):
    ops = list(format(a, "03b"))
    for j in range(b):
        ops.append("h")
        for row in mat:
            for c in row:
                v = int(c*2**b)
                assert c*2**b == v
                ops += [("+" if v > 0 else "-") if abs(v) & (1 << j) else "0", "x"]
            ops.append("y")
    return "".join(ops)+"r"


def run(ops, x, flag):
    y = [F(0)]*(f*D)
    for op in ops:
        if op == "x":
            x = x[1:]+x[:1]
        elif op == "y":
            y = y[1:]+y[:1]
        elif op == "h":
            y = [c/2 for c in y]
        elif op in "+-":
            y[0] += (x[0] if op == "+" else -x[0])/2
        elif op == "r":
            return y[flag*D:(flag+1)*D]
        else:
            assert op in "01"
    raise AssertionError("missing read")


def direct(V, x, flag):
    return [sum(c*z for c, z in zip(row, x)) for row in V[D*flag:D*(flag+1)]]


def cylinder():
    V = cores()
    code = [[program(a, A) for a, A in enumerate(v)] for v in V]
    L = tag+b*(1+f*D*(2*D+1))+1
    assert all(len(set(c)) == size for c, size in zip(code, q))
    assert all(len(w) == L for c in code for w in c)
    assert code[0][0][tag:] == code[0][1][tag:]
    assert code[1][0][tag:] == code[1][1][tag:]
    # gamma = 1/32. Initial pure vectors need not be coordinate states.
    h = D*(1+f)
    assert 2*h*(8*h+F(f*D, 4)+F(3, 2)) < 32**2
    total = F(0)
    cells = aliases = 0
    for word in product(*map(range, q)):
        prob = F(0)
        amp = []
        for flags in product(range(f), repeat=3):
            x = z = [F(1), F(0)]
            for t, (a, j) in enumerate(zip(word, flags)):
                z = direct(V[t][a], z, j)
                x = run(code[t][a], x, j)
                assert x == z
            assert x[1] == 0
            amp.append(x[0])
            prob += x[0]**2
        aliases += (sum(amp)**2 != prob)
        for v in ([1, 0, 0, 0, 0, 0], [0, 1, -2, 3, -4, 5], [3, 4, 5, 6, 7, 8]):
            # Direct reset index sum, input normalized by its squared norm.
            assert sum((c*a)**2 for c in v for a in amp)/sum(c*c for c in v) == prob
        total += prob
        cells += 1
    ell = 2+3*L
    assert total == 1 and aliases > 0
    assert total*F(1, 32)**(2*ell) == F(1, 2**(10*ell))
    return ell, cells, aliases, 10*ell


def gram():
    # Singular future map, two identical prefix coordinates can cancel.
    directions = [(1, 1j), (1j, -1)]
    tests = zeros = 0
    for i, j, k, l in product(range(-2, 3), repeat=4):
        x = [complex(i, j), complex(k, l)]
        words = [sum(a*b for a, b in zip(r, x)) for r in directions]
        g = [[sum(r[a].conjugate()*r[b] for r in directions)
              for b in range(2)] for a in range(2)]
        quadratic = sum(x[a].conjugate()*g[a][b]*x[b]
                        for a, b in product(range(2), repeat=2))
        assert quadratic == sum(z.conjugate()*z for z in words)
        assert quadratic == 2*words[0].conjugate()*words[0]
        tests += 1
        zeros += quadratic == 0
    return tests, zeros


if __name__ == "__main__":
    print("length, cells, coherent errors, negative log2 mass", cylinder())
    print("terminal tests and zeros", gram())
    assert 432*(8*216+F(144, 4)+F(3, 2)) == 762696 < 1024**2

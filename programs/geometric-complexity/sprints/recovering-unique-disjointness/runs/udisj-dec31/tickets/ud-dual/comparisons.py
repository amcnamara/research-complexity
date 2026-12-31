"""Finite exact tests of the surviving summand and the incident comparisons."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

# Inputs +e1,-e1,+e2,-e2. Each comparator computes r=(a-b)_+,
# then subtracts r on its low wire and adds r on its high wire.
INPUTS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
COMPARATORS = [(0, 1), (2, 3), (0, 2), (1, 3), (1, 2)]
G = len(COMPARATORS)
D = F(1, 4)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def compile_rows():
    """Collect readout and earlier-gate coefficients as in survival.md."""
    wires = [list(v) + [0]*G for v in INPUTS]
    vec, rows = [], [[0]*G for _ in range(G)]
    for gate, (i, j) in enumerate(COMPARATORS):
        diff = [x-y for x, y in zip(wires[i], wires[j], strict=True)]
        vec.append(diff[:2])
        for h in range(gate):
            rows[h][gate] = diff[2+h]
        wires[i][2+gate] -= 1
        wires[j][2+gate] += 1
    readout = [dot(range(4), col) for col in zip(*wires)]
    return vec, rows, readout[:2], readout[2:]


V, A, V0, L = compile_rows()


def padded():
    c, bound = [0]*G, [0]*G
    for i in reversed(range(G)):
        b = dot(map(abs, A[i]), bound)
        c[i] = (2*b + abs(L[i]) + 1) / D
        bound[i] = c[i] + 2*b + abs(L[i])
    return c


C = padded()


def corners(c):
    for bits in product((0, 1), repeat=G):
        z = [0]*G
        for i in reversed(range(G)):
            width = c[i] + dot(A[i], z)
            assert width > 0
            z[i] = bits[i]*width
        yield z


def project(z):
    return tuple(dot(z, col) for col in zip(*V))


def target(w):
    return sum(max(dot(w, v), dot(w, u)) for u, v in combinations(INPUTS, 2))


def supports(points, w):
    return max(dot(w, p) for p in points)


def fpoints(points, w):
    h = supports(points, w)
    return [p for p in points if dot(w, p) == h]


def scales_and_points(a, b):
    # Vary the split of a fixed common contribution (a+b)/2.
    for s, r in [(D, D), (2*D, 0), (3*D, -D)]:
        pair = []
        for t, delta in ((s, r), (1-s, -r)):
            z = [(t+delta)*u/2 + (t-delta)*v/2 for u, v in zip(a, b)]
            assert all(0 <= z[i] <= t*C[i] + dot(A[i], z) for i in range(G))
            pair.append((t, z))
        assert all(pair[0][1][i]+pair[1][1][i] == (a[i]+b[i])/2 for i in range(G))
        yield pair


def slices(a, b, face):
    count = 0
    cols = list(scales_and_points(a, b))
    for side in range(2):
        samples = [col[side] for col in cols]
        lo = [min(z[i] for _, z in samples) for i in range(G)]
        hi = [min(s*C[i]+dot(A[i], z)-z[i] for s, z in samples) for i in range(G)]
        for t, z in samples:
            if t - D < D:
                continue
            # Translate by the lower minima, then enumerate the two
            # independent sets of 32 endpoints in the support identity.
            cap = [t*C[i]+dot(A[i], lo)-lo[i]-hi[i] for i in range(G)]
            pts = [project(y) for y in corners(cap)]
            alt = [project(y) for y in corners([cap[i]-L[i] for i in range(G)])]
            point = project([z[i]-lo[i] for i in range(G)])
            assert dot(face, point) == supports(pts, face)
            exposed = fpoints(pts, face)
            other = fpoints(alt, face)
            for w in product(range(-2, 3), repeat=2):
                # Check equality before and after restriction to the face.
                assert supports(pts, w)-supports(alt, w)+dot(w, V0) == target(w)
                val = sum(supports(fpoints([v, u], face), w)
                          for u, v in combinations(INPUTS, 2))
                assert supports(exposed, w)-supports(other, w)+dot(w, V0) == val
                count += 1
            # The segment between +e1 and +e2 is tied at each tested face.
            r = (1, -1)
            assert (supports(exposed, r)-dot(r, point)
                    + supports(exposed, (-1, 1))-dot((-1, 1), point)) >= 2
    return count


def networks():
    vertices = list(corners(C))
    tests = 0
    for normal in ((0, 0), (1, 1)):
        winners = [z for z in vertices if dot(normal, project(z)) ==
                   max(dot(normal, project(y)) for y in vertices)]
        assert len(winners) > 1
        for j in range(min(5, len(winners))):
            tests += slices(winners[j], winners[-j-1], normal)
    print("network price checks, each with and without exposure", tests)


def copies(k):
    """Mixed differences with complemented bits and a fixed outside pin."""
    labels = set(range(k))
    layer = [set(x) for x in combinations(labels, k//2+1)]
    assert len(layer) == comb(k, k//2+1)
    pairs = list(combinations(range(k+1), 2))

    def column(word):
        return word + tuple(word[i]*word[j] for i, j in pairs)

    count = 0
    for bits in product((0, 1), repeat=k+1):
        def point(S):
            return column(tuple(x ^ int(i in S) for i, x in enumerate(bits)))
        empty = point(set())
        for i, j in combinations(labels, 2):
            sign = 1 if bits[i] == bits[j] else -1
            diff = [d-b-c+a for a, b, c, d in zip(
                empty, point({i}), point({j}), point({i, j}))]
            assert diff[k+1+pairs.index((i, j))] == sign
            assert sum(map(abs, diff)) == 1

        for a, b in combinations(layer, 2):
            seen = set()
            for i, j, h in product(a & b, a - b, b - a):
                dirs = []
                for r in (j, h):
                    sign = 1 if bits[i] == bits[r] else -1
                    dirs.append((r, sign))
                seen.add((i, frozenset(dirs)))

                def price(A, r):
                    return -2 * (i in A) * (r in A) * (-1)**(bits[i]+bits[r])
                slopes = [sum((-1)**(1-u)*price(A, r)*s
                              for u, (r, s) in enumerate(dirs)) for A in (a, b)]
                assert slopes == [2, -2]
                count += 1
            assert len(seen) == len(a & b)*len(a-b)*len(b-a) > 0
    return count


if __name__ == "__main__":
    networks()
    print("opposite signed comparisons", sum(copies(k) for k in range(3, 7)))

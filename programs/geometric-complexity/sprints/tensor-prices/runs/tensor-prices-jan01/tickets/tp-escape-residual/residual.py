"""Exact small fixtures for local.md, grid.md, colors.md, cut.md and rigidity.md."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def sign(x):
    return int(x > 0) - int(x < 0)


def simplex():
    count = 0
    for size in range(1, 5):
        rows = list(product((-2, 0, 3), repeat=size))
        cols = list(product((F(-1), F(1, 3), F(1)), repeat=size))
        for u in rows:
            base = 12*size - sum(u)
            row = [base] + [base + 2*size*x for x in u]
            assert min(row) >= 0
            for v, direction in product(cols, (-1, 1)):
                tail = [(1+direction*y)/(2*size) for y in v]
                col = [1-sum(tail), *tail]
                assert min(col) >= 0 and sum(col) == 1
                assert dot(row, col) == 12*size + direction*dot(u, v)
                count += 1
    return count


def bits():
    count = duplicates = 0
    # The same integer has many encodings as a difference of two strings.
    for n in (1, 2, 3, 4):
        seen = set()
        for i, j in product(range(1 << n), repeat=2):
            duplicates += i-j in seen
            seen.add(i-j)
            for q in (F(-5), F(-3, 5), F(0), F(2)):
                total = 0
                for field, orientation in ((i, 1), (j, -1)):
                    for pos in range(n):
                        b = (field >> pos) & 1
                        lo = max(-5*b, q-2*(1-b))
                        hi = min(2*b, q+5*(1-b))
                        assert lo == hi == b*q
                        total += orientation*(1 << pos)*hi
                        count += 1
                assert total == (i-j)*q
    return count, duplicates


def grid():
    # Three-mask layer, one pair common to all three masks. These are
    # prescribed exact endpoint recurrences, not a simulation of rounding.
    k, r = 9, 3
    pairs = list(combinations(range(k), 2))
    masks = [set((0, 1, i)) for i in (2, 3, 4)]
    pure = [tuple(int(i in a and j in a) for i, j in pairs) for a in masks]
    def sub(a, b):
        return tuple(x-y for x, y in zip(a, b, strict=True))
    def norm(z):
        return max(map(abs, z))
    d = len(pairs)
    h = 2*d*(k+2)**2
    radix = 1 << (4*h+2).bit_length()
    words = []
    for choose, mode in product(product((0, 1), repeat=k), (-1, 0, 1)):
        # r(r-1) times the direct word loss, using incident and total sums.
        words.append(tuple(2*(mode == -1) + r*mode*(choose[i]+choose[j])
                           + r*(r-1)*choose[i]*choose[j] for i, j in pairs))
    cases = [pure[:1], pure[:2], pure, [pure[0], (1,)*d],
             [pure[0], pure[1], (1,)*d]]
    # The final negative pair changes exactly after the two live legal levels.
    outside = list(pure[1])
    outside[-1] = -1
    cases.append([pure[0], pure[1], tuple(outside)])
    tests = zeros = negatives = ties = active = 0
    for points in cases:
        vectors = [points[0]] + [sub(b, a) for a, b in zip(points, points[1:])]
        y = [sum(z[j]*radix**(d-i-1) for i, z in enumerate(vectors)) for j in range(d)]
        for base in (4*h, 1 << 144):
            scales = [base**i for i in reversed(range(len(vectors)))]
            actual = tuple(sum(s*z[j] for s, z in zip(scales, vectors)) for j in range(d))
            rest = actual
            for s, z in zip(scales, vectors):
                assert norm(rest) == s
                ties += sum(abs(val) == s for val in rest) > 1
                rest = sub(rest, [s*t for t in z])
                assert 4*h*norm(rest) <= s
            assert not any(rest)
            for form in words:
                first = next((dot(v, form) for v in vectors if dot(v, form)), 0)
                assert sign(dot(y, form)) == sign(dot(actual, form)) == sign(first)
                tests += 1
                zeros += not first
                negatives += first < 0
            # Earlier endpoints at different scales impose the same bits.
            for s in scales:
                for t in (0, s):
                    a = scales[-1]
                    lo, hi = max(0, a-s+t), min(a, t)
                    assert lo == hi == (a if t else 0)
                    active += 1
    assert negatives and zeros and ties
    return tests, zeros, negatives, ties, active


# A six-mask face at r=3. Keep the first label, choose two among the
# next four, and forbid the remaining four labels. Pair readings give
# all six probabilities on this face. A sorted simplex fan replaces
# the old summand only in this finite test of the added patch.
D, M = 6, 3
EPS = F(1, 192)
DELTA = F(1, 32)
CODES = list(product((-1, 1), repeat=M))


def unit(j):
    return tuple(F(i == j) for i in range(D))


def change(x):
    return int(x[0] != x[1] or x[2] > 0)


def price(tau):
    return tuple(sum(tau[j]/(j+1) for j in range(i, D)) for i in range(D))


def coords(w):
    return tuple((i+1)*(w[i] - (w[i+1] if i+1 < D else 0)) for i in range(D))


def order(w):
    return tuple(sorted(range(D), key=lambda i: -w[i]))


def corner(perm, j):
    return tuple(F(i in perm[:j+1], j+1) for i in range(D))


def sample(zero, r):
    second = (1-zero-sum(r))/(D-1)
    tau = (zero, second, *(second+t for t in r))
    assert min(tau) > 2*EPS and sum(tau) == 1
    return price(tau)


def data(w):
    theta = coords(w)
    r = tuple(t-theta[1] for t in theta[2:])
    x = tuple(1 if t >= 0 else -1 for t in r)
    alpha = coords(sorted(w, reverse=True))
    g = sum(map(abs, r))
    b = min(*theta, *map(abs, r))
    f, d = max(g, g-b), g-b
    hinges = [-t for t in theta] + [s*t-EPS for t in r for s in (1, -1)] + [theta[0]-F(1, D)]
    return theta, alpha, r, x, g, f, d, hinges


def column(exposure):
    theta, _, r, signs, _, f, d, hinges = data(exposure)
    perm = order(exposure)
    # D keeps every term except the minimum. F equals G if active.
    potentials = [*theta, *map(abs, r)]
    pick = potentials.index(min(potentials))
    coeff = unit(pick) if pick < D else tuple(
        signs[pick-D]*(a-b) for a, b in zip(unit(pick-D+2), unit(1)))
    linear = coeff if f > d else (F(0),)*D
    p = change(signs[:M])
    denom = 1+DELTA*p*(linear[0]-linear[1])
    assert denom > 0 and linear[0] >= 0
    old = [corner(perm, j) for j in range(D)]
    edge = [a-b for a, b in zip(old[0], old[1])]
    new = [tuple(a-DELTA*p*linear[j]*b/denom for a, b in zip(old[j], edge))
           for j in range(D)]
    assert all(sum(z) == 1 and min(z) >= 0 for z in new)
    return perm, signs, coeff, f > d, [v > 0 for v in hinges], old, new, linear, edge, denom


def patch():
    interior = [(sample(F(1, D), [*(EPS*z for z in x), EPS]), x) for x in CODES]
    columns = [(column(sample(F(1, D)-EPS/8, [*(EPS*z*3/4 for z in y), EPS/2])), y)
               for y in CODES]
    extra = [unit(i) for i in range(D)]
    extra += [tuple(F((i+j) % D+1, comb(D+1, 2)) for i in range(D)) for j in range(D)]
    extra += [tuple(F(1, D) for _ in range(D)), sample(F(1, D), (F(0),)*4)]
    # Include active branches from theta caps, including the pure corner cap.
    extra += [price([F(1, 100), F(39, 100), F(15, 100), F(15, 100), F(15, 100), F(15, 100)]),
              price([F(4, 10), F(1, 100), F(2, 10), F(2, 10), F(1, 10), F(9, 100)])]
    columns += [(column(w), None) for w in extra]
    cases = contacts = crossings = exterior = 0
    for w, x in interior + [(w, None) for w in extra]:
        theta, alpha, r, code, g, f, d, hinges = data(w)
        psi = f-d
        fx = change(code[:M])
        beta = [t+DELTA*fx*psi*((i == 0)-(i == 1)) for i, t in enumerate(alpha)]
        assert min(beta) >= 0 and sum(beta) == 1
        for (perm, signs, coeff, active, used, old, new, linear, edge, denom), y in columns:
            # Original sorting support, the three new bodies and all hinges.
            sort_gap = sum(j*(w[perm[j]]-sorted(w, reverse=True)[j]) for j in range(D))
            g_gap = g-dot(r, signs)
            score_d = dot(r, signs)-dot(theta, coeff)
            d_gap = d-score_d
            f_gap = f-(dot(r, signs) if active else score_d)
            hinge_gaps = [max(0, v)-b*v for b, v in zip(used, hinges)]
            assert min(sort_gap, g_gap, d_gap, f_gap, *hinge_gaps) >= 0
            total = sort_gap + g_gap + d_gap + f_gap + sum(hinge_gaps)
            # Peeling psi times the full Hamming table leaves actual
            # nonnegative oriented payments, including aligned zeros.
            tail = sum(2*(abs(r[j])-(psi if j < M else 0)) for j in range(M+1)
                       if signs[j] != code[j])
            hamming = sum(a != b for a, b in zip(code[:M], signs[:M]))
            assert tail >= 0 and g_gap == tail+2*psi*hamming
            z = change(signs[:M])
            ext = dot(linear, [a-b for a, b in zip(theta, alpha)])
            if ext:
                first = next(i for i, t in enumerate(theta) if t < 0)
                assert hinge_gaps[first] > 0
                exterior += 1
            delta = (fx-z)*psi + z*(f_gap-d_gap+ext)
            for j in range(D):
                before = dot(alpha, [p[j] for p in old])
                after = dot(beta, [p[j] for p in new])
                assert after-before == DELTA*edge[j]*delta/denom
                if not total:
                    assert before == after == w[j]
                if x is not None and y is not None:
                    assert before == w[j] and total == 6*EPS*hamming
                    if j == 0 and change(x) and not change(y):
                        assert after-before == DELTA*EPS/2
                        crossings += 1
            cases += 1
            contacts += not total
    assert contacts and crossings and exterior
    return cases, contacts, crossings, exterior


def colors():
    # Conical simplex coordinates on the same face, with any number of
    # positive blocks of equal values and a trailing block of zeros.
    # The prescribed recurrences need not occur in a specific offset list.
    count = negative = inactive = ties = late = 0
    base, radix = 1 << 144, 1 << 152
    for n in range(1, D+1):
        for cut in product((0, 1), repeat=n-1):
            stops = [0] + [j+1 for j, yes in enumerate(cut) if yes] + [n]
            length = len(stops)-1
            for qs in ((1,)*length, (3, 2, 6, 1, 5, 4)[:length]):
                scales = [base**(length-i-1) for i in range(length)]
                inputs = [tuple(q*int(stops[i] <= j < stops[i+1]) for j in range(D))
                          for i, q in enumerate(qs)]
                current = (F(0),)*D
                for q, s, v in reversed(list(zip(qs, scales, inputs))):
                    current = tuple((x+s*t)/q for x, t in zip(current, v))
                    assert max(map(abs, current)) == s
                    ties += current.count(s) > 1
                alpha = coords(current)
                assert min(alpha) >= 0
                partial = (0,)*D
                output = [F(0)]*D
                for i in range(D):
                    if i >= length:
                        # (5) with zero activation forces every component to zero.
                        inactive += 1
                        continue
                    s = scales[i]
                    weight = radix**(D-i-1)
                    new = tuple(x+weight*t for x, t in zip(partial, inputs[i]))
                    assert min(coords(new)) >= 0
                    for j, (a, b) in enumerate(zip(coords(new), coords(partial))):
                        e = F(s*(a-b), weight)
                        negative += e < 0
                        bound = max(2*abs(a), 2*abs(b))+1
                        for q, oldscale in zip(qs[:i+1], scales[:i+1]):
                            total = 0
                            for bit in range(3):
                                digit = (q >> bit) & 1
                                z = s*digit
                                assert max(0, s-(1-digit)*oldscale) == min(s, digit*oldscale) == z
                                value = e/q
                                low = max(-bound*z, value-bound*(s-z))
                                high = min(bound*z, value+bound*(s-z))
                                assert low == high == value*digit
                                total += low*(1 << bit)
                            assert total == e
                            e /= q
                        output[j] += e
                    partial = new
                assert tuple(output) == alpha
                # An arbitrarily late nonendpoint permits a common deactivation.
                for i in range(length):
                    margin = F(scales[i], 1 << 191)
                    c = max(max(scales), max(alpha))/margin
                    assert all(s-c*margin <= 0 for s in scales)
                    assert max(alpha) <= c*margin
                    late += i > 0
                count += 1
    assert negative and inactive and ties and late
    return count, negative, inactive, ties, late


def rigidity():
    # All flags of the six-mask face. Its probability coordinates,
    # the six variable-label pairs, have sum one on the face.
    delta = F(1, 8192)
    centroids = set()
    seams = {}
    changes = tied = adverse = 0
    neutral = [F(1, D)]*D
    for index, perm in enumerate(permutations(range(D))):
        old = [corner(perm, j) for j in range(D)]
        edge = [a-b for a, b in zip(old[0], old[1])]
        mark = delta*((index*7) % 8)/8
        center = tuple(sum(row)/D for row in zip(*old))
        centroids.add(center)
        for j in range(D):
            # All possible minima, including the pure corner. Every map
            # must reconstruct the same price from the common row weights.
            scale = mark/(1+mark*((j == 0)-(j == 1)))
            new = old.copy()
            new[j] = tuple(x-scale*y for x, y in zip(old[j], edge))
            assert sum(new[j]) == 1 and min(new[j]) >= 0
            changes += bool(scale)
            wall = [F(i != j, D-1) for i in range(D)]
            inside = [F(1 if i == j else 2, 2*D-1) for i in range(D)]
            for alpha in (neutral, wall, inside):
                w = tuple(dot(row, alpha) for row in zip(*old))
                assert coords(sorted(w, reverse=True)) == tuple(alpha)
                beta = list(alpha)
                beta[0] += mark*min(alpha)
                beta[1] -= mark*min(alpha)
                assert sum(beta) == 1 and [x > 0 for x in alpha] == [x > 0 for x in beta]
                assert tuple(dot(row, beta) for row in zip(*new)) == w
                if alpha == wall:
                    assert beta == seams.setdefault(w, beta)
                if alpha == neutral:
                    assert w == center and D*beta[0]-1 == mark
                    tied += 1
                    # A different normalized output cannot meet the
                    # inequalities for even one sign at the true height.
                    error = [x*delta for x in edge]
                    for orientation in (-1, 1):
                        for gap in (0, -delta):
                            block = [gap+orientation*x for x in error]
                            assert sum(block) == D*gap and min(block) < 0
                            adverse += 1
    assert len(centroids) == 720
    return len(centroids), changes, tied, len(seams), adverse


if __name__ == "__main__":
    print("Simplex identities", simplex())
    print("Bit constraints, repeated codes", bits())
    print("Grid readings, zeros, negatives, norm ties, bit rescalings", grid())
    print("Patch pairs, contacts, cut pairs, exterior differences", patch())
    print("Color cases, negative increments, inactive stages, norm ties, late margins", colors())
    print("Centroids, changed corners, minimum ties, walls, excluded outputs", rigidity())

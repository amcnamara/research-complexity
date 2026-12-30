"""Check actual prices, signs, and the spectral clipping estimate exactly."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from cells import words, closed_rectangles


def guard():
    # Each (scaled) bit of a guard ranges from zero to one.
    checks = 0
    for p in range(1, 6):
        d = p*p
        rho = Q(1, p*d)
        for entries in product((0, Q(1, 3), 1), repeat=p+1):
            v = entries[0] - sum(entries[1:])
            for t in (-rho, rho/2, rho):
                dual = (rho+t)/2*(p+v)+(rho-t)/2*(p-v)
                assert p+v >= 0 and p-v >= 0
                assert dual == Q(1, d)+t*v >= 0
                checks += 1
        # Largest radius witness with all X words equal to ones.
        s = int(p > 1)
        pair = Q(1, p-1) if p > 1 else 0
        first = 1-p*s + p*(p-1)*pair
        v = (1-s) - p*s
        assert 0 <= pair <= 1 and first == 1
        assert first == rho*d*abs(v)
    return checks


def exact_cells(p, m):
    d = m*m
    cols = list(product(range(p), words(m), words(m)))
    rows = []
    for j, a, b, uv in product(range(p), range(m), range(m), [(1, 1), (0, 1), (1, 0)]):
        positive = sum(uv) == 2
        mask = 0
        for i, (k, x, y) in enumerate(cols):
            q = int((j != k) == positive)
            slope = (x[a]-q)*y[b] if uv != (1, 0) else x[a]*(y[b]-q)
            keep = slope == (1 if positive else -1)
            assert keep == (k == j and (x[a], y[b]) == uv)
            mask |= keep << i
        rows.append(mask)
    rects = list(closed_rectangles(rows, len(cols)))
    area = max(len(I)*mask.bit_count() for I, mask in rects)
    assert 3*p*d*area == sum(row.bit_count() for row in rows)
    return len(rects)


def payment():
    m, p = 2, 2
    d = m*m
    checks = 0
    for rho in (Q(1, m), Q(1, p*d), Q(1, 91)):
        for test in product(list(product(range(2), words(m))), repeat=p):
            for side, q in test:
                paid = 0
                for x, y in product(words(m), repeat=2):
                    principal = sum(i != j for i, j in zip((x, y)[side], q))
                    dual = (1-m*rho)*principal
                    target = principal
                    for a, b in product(range(m), repeat=2):
                        bit, other = (y[b], x[a]) if side else (x[a], y[b])
                        z = q[b if side else a]
                        t = (-1)**(a+b)*rho
                        v = (1-2*z)*other
                        coeff = (bit != z)*(rho+t*v)
                        assert coeff >= 0
                        target += t*(bit-z)*other
                        dual += coeff
                        paid += (bit != z)*rho*abs(v)
                    assert dual == target
                    checks += 1
                assert paid == rho*d*4**m/4
    return checks


def clip():
    count = 0
    for a, b in product([Q(i, 7) for i in range(36)], repeat=2):
        L = min(a, 1/b) if b else 0
        assert L*b == min(1, a*b)
        if b:
            assert (1/b)*b*b == b
        count += 1
    return count


def spectrum():
    # Independent arbitrary signs per (a,b,j) multiply the spectral test.
    # Both the profile coordinates and the atom weights can be very uneven.
    rng = Random(2230)
    p = m = 2
    d = m*m
    rows = list(product(range(m), range(m), words(p*m)))
    cols = list(product(range(p), words(m), words(m)))
    checks = 0
    for tilt in (1, 3):
        weights = [tilt**sum(y) for _, _, y in cols]
        norm = len(rows)*sum(weights)
        for _ in range(64):
            c = [rng.choice([-1, 1]) for _ in range(d*p)]
            f = [rng.choice([-8, -3, 0, 1, 2, 4]) for _ in rows]
            g = [rng.choice([0, 1, 2, 6, 31]) for _ in cols]
            # Products in units of 1/4, centered y in units 1/(1+tilt).
            corr = mass = sig = 0
            for (a, b, q), u in zip(rows, f):
                for (j, x, y), v, w in zip(cols, g, weights):
                    eta, chi = 1-2*q[j*m+a], 2*x[a]-1
                    G = eta*chi*((1+tilt)*y[b]-tilt)
                    factor = u*v
                    mass += abs(factor)*w
                    corr += G*c[(a*m+b)*p+j]*min(4, max(-4, factor))*w
                    sig += G*abs((x[a]-q[j*m+a])*y[b])*w
            assert corr**2*p*d <= 4*tilt*mass*norm
            assert sig*2*(1+tilt) == norm*tilt
            checks += 1
    return checks


if __name__ == "__main__":
    print("guard terms", guard())
    print("three-cell rectangles", sum(exact_cells(*size) for size in [(2, 2), (3, 3)]))
    print("payments", payment())
    print("intervals", clip())
    print("signed spectral estimates", spectrum())

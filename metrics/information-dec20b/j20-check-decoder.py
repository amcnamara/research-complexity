"""Exact stress cases for the one-sibling decoder interfaces."""
from fractions import Fraction as F
from itertools import product


def fit(x, eta):
    # Lz=(z1,0), d=eta*infinity. Each minimizer can set z2=delta/eta.
    # Choose the sign discontinuously by the second input coordinate.
    a, b = x
    z1 = a/(1+eta)
    delta = max(eta*abs(z1), abs(b))
    z2 = (delta if b >= 0 else -delta)/eta
    assert max(eta*max(abs(z1), abs(z2)), abs(a-z1), abs(b)) == delta
    # B(z) has local norm sum max(|z1|, eta |z2|).
    return ((z1+eta*z2)/2, (z1-eta*z2)/2), delta


def hidden(k):
    eta = F(1, 2**k)
    t = eta**2
    pos, _ = fit((F(1), t), eta)
    neg, _ = fit((F(1), -t), eta)
    jump = sum(abs(u-v) for u, v in zip(pos, neg))
    assert jump == 2*eta/(1+eta) > 2*t
    # Opposite input pairs with second input zero incur the same hidden bias.
    x = [(F(1), F(0)), (-F(1), F(0)), (t, t), (-t, -t)]
    fits = [fit(u, eta) for u in x]
    assert all(sum(col) == 0 for col in zip(*x))
    aggregate = sum(abs(sum(col)) for col in zip(*(b for b, _ in fits)))
    assert 0 < aggregate <= sum(d for _, d in fits)
    print("hidden jump, relation", k, "ok")


def selection(k):
    t = F(1, 2**k)
    h = 1+t
    # Absent left word 2 has denominator zero. Positive words have norms 1,t.
    atoms = [(F(1, 2), 2, F(0))]
    for a, x in enumerate((1, t)):
        for p, multiplier in ((1-t*t, 1-t), (t*t, 1-t+1/t)):
            atoms.append((x*p/(2*h), a, 2*h*(x*multiplier)/x))
    assert sum(p for p, _, _ in atoms) == 1
    assert sum(p*w*w for p, _, w in atoms) == 2*h*h*(2-t*t)
    for copies in (2, 3):
        means = [F(0)]*3
        second = F(0)
        for particles in product(atoms, repeat=copies):
            prob = F(1)
            for p, _, _ in particles:
                prob *= p
            total = sum(w for _, _, w in particles)
            if not total:
                continue
            avg = total/copies
            second += prob*avg**2
            for _, a, w in particles:
                means[a] += prob*(w/total)*avg
        assert means == [1, t, 0]
        assert second == h*h*(1+(3-2*t*t)/copies)
    # Exact check of the worst moment coefficient under the signed manuscript cap.
    assert F(4*65**2, 2**15) < 1
    print("rare weight, zero branch, selection", k, "ok")


if __name__ == "__main__":
    for k in (2, 7, 57, 511, 2048):
        hidden(k)
        selection(k)

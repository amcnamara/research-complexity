"""Exact finite joint tables, floating entropy evaluation, no random sampling."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import fsum, log2


def binary(p):
    return ((0, 1 - p), (1, p))


def entropy(tab, *coords):
    masses = defaultdict(F)
    for row, weight in tab.items():
        masses[tuple(row[i] for i in coords)] += weight
    return fsum(-float(p) * log2(p) for p in masses.values() if p)


def cmi(tab, i, j, *given):
    return (entropy(tab, i, *given) + entropy(tab, j, *given)
            - entropy(tab, i, j, *given) - entropy(tab, *given))


def h(p):
    return fsum(-float(v) * log2(v) for _, v in binary(p) if v)


def check_bands(depth):
    t = F(1, 2**depth)
    nested = []
    deficits = []
    previous = 0
    for j in range(1, depth + 1):
        b = F(1, 2**j)
        q = 2*b/3
        w = t/b
        u = q/2 if j < depth else F(0)
        d = (q-u)/(1-2*u)
        tab = defaultdict(F)
        for (s, ps), (a, pa), (z, pz), (r, pr), (e, pe) in product(
                binary(F(1, 2)), binary(u), binary(d), binary(w), binary(b)):
            nxt = s ^ a
            x = nxt ^ z
            tab[s, nxt, x, s if r else 2, s*r, 2 if e else s] += ps*pa*pz*pr*pe
        assert sum(tab.values()) == 1
        assert sum(m for (s, _, x, *_), m in tab.items() if s != x) == q
        gap = w*(h(q)-h(u))
        assert abs(cmi(tab, 0, 3)-w) < 1e-12
        assert abs(cmi(tab, 0, 3, 5)-t) < 1e-12
        assert abs(cmi(tab, 0, 3, 2)-w*h(q)) < 1e-12
        assert abs(cmi(tab, 3, 1, 2)-gap) < 1e-12
        assert cmi(tab, 4, 1, 2) >= gap/2 - 1e-12
        assert gap >= t*j/3 - 1e-13
        nested.append((w-previous)*h(q))
        deficits.append(gap)
        previous = w
    assert abs(fsum(nested)-fsum(deficits)) < 1e-13
    assert fsum(nested) >= t*depth*(depth+1)/6 - 1e-13


def check_selection():
    # Fixed weight. A public mask reveals a random subset of four bits.
    # Accept only successful matches with the erasure law and a private tilt.
    full = defaultdict(F)
    target = defaultdict(F)
    selected = defaultdict(F)
    for s in product(range(2), repeat=4):
        if sum(s) != 2:
            continue
        for mask, a, z in product(product(range(2), repeat=4), repeat=3):
            pn = F(1, 6*16)*F(5**(4-sum(a)), 6**4)*F(3**(4-sum(z)), 4**4)
            y = tuple(v ^ u for v, u in zip(s, a))
            x = tuple(v ^ u for v, u in zip(y, z))
            out = tuple(v if keep else 2 for v, keep in zip(s, mask))
            target[s, y, x, out] += pn
            message = (mask, out)
            prob = F(1 + int(x[0] == s[0]), 2) if sum(mask) in (2, 4) else F(0)
            selected[s, y, x, out] += pn*prob
            for flag, pf in binary(prob):
                full[s, y, x, out, message, flag] += pf*pn
    beta = sum(selected.values())
    assert sum(full.values()) == sum(target.values()) == 1
    assert beta == F(35, 96)
    assert all(selected[k] <= v for k, v in target.items())
    for tab in (target, selected):
        for (s, y, x, out), p in list(tab.items()):
            # Holding s,x,out fixed, retention does not involve the hidden y.
            assert p <= target[s, y, x, out]
            assert p*target[s, s, x, out] == tab[s, s, x, out]*target[s, y, x, out]
    retained = {row: p/beta for row, p in selected.items()}
    assert beta*cmi(retained, 1, 3, 2) <= cmi(full, 1, 4, 2)+1+1e-12
    assert abs(cmi(full, 4, 1, 2) + cmi(full, 4, 0, 1)
               - cmi(full, 4, 0, 2)) < 1e-12
    return len(target), beta


if __name__ == "__main__":
    for depth in range(1, 33):
        check_bands(depth)
    count, accepted = check_selection()
    print(f"528 dyadic comparisons, {count} fixed-weight atoms, selected mass {accepted}")

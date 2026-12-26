"""Exact controls for the local gate obstruction in density.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

from rise import weights


def masks(k, r):
    return [sum(1 << i for i in xs) for xs in combinations(range(k), r)]


def kernel(m, k, h, t, a=2, b=3):
    # Independent uniform m-letter coordinates versus a (k-1)-wise law.
    assert 2*(h+t) <= k-1
    words = list(product(range(m), repeat=k))
    selected = {}
    count = Counter()
    for x in words:
        # Event is existence of h distinct nonzero letters for the ternary
        # test, and at least h ones for the binary tests. Use a fixed order.
        if m == 2:
            cs = [u for u in masks(k, h) if all(v or not ((u >> j) & 1)
                                                 for j, v in enumerate(x))]
        else:
            cs = [u for u in masks(k, h)
                  if len({v for j, v in enumerate(x) if v and (u >> j) & 1}) == h]
        if cs:
            selected[x] = cs[0]
    source = [x for x in words if sum(x) % m == 0]
    law = [(x, selected[x]) for x in source if x in selected]
    delta = Q(len(law), len(source))
    marked = set(c for _, c in law)
    lookup = {}
    for match, c in product(range(1 << k), marked):
        # K is scaled by b^t. Direct formula and coefficient expansion.
        if match & c != c:
            value = 0
        else:
            value = sum(a**r * b**(t-r) * sum(
                (m-1)**(s & match).bit_count() * (-1)**(s & ~match).bit_count()
                for s in masks(k, r) if not s & c)
                        for r in range(t+1)) * m**c.bit_count()
        expanded = Q()
        for s in range(1 << k):
            r = s.bit_count()
            j = (s & c).bit_count()
            coeff = sum(comb(j, l)*sum((-1)**(l-i)*comb(l, i)*Q(b, a)**i
                                      for i in range(l+1) if r-i <= t)
                        for l in range(j+1))
            expanded += (Q(a, b)**r * coeff * (m-1)**(s & match).bit_count()
                         * (-1)**(s & ~match).bit_count())
        assert expanded * b**t == value
        count['expansions'] += 1
        lookup[match, c] = value
    values = []
    for z in words:
        total = 0
        for x, c in law:
            match = sum(1 << j for j in range(k) if x[j] == z[j])
            total += lookup[match, c]
            count['pairs'] += 1
        assert not total or z in selected
        values.append(Q(total, b**t * len(source)))
    assert sum(values) == len(words)*delta
    second = sum(v*v for v in values) / len(words)
    assert delta**2 <= Q(len(selected), len(words))*second
    for j in range(h+1):
        # Direct Bessel/Cauchy bound by subset count, for the whole
        # coefficient vector. Use the kernel pair moment on the iid space.
        trials = [(x, masks_in) for x, c in law
                  if (masks_in := [u for u in masks(k, j) if c & u == u])]
        energy = 0
        for (x, one), (y, two) in product(trials, repeat=2):
            match = sum(1 << i for i in range(k) if x[i] == y[i])
            for r in range(j, h+t+1):
                for s in masks(k, r):
                    xcount = sum(s & u == u for u in one)
                    ycount = sum(s & u == u for u in two)
                    energy += (xcount*ycount*(m-1)**(s & match).bit_count()
                               * (-1)**(s & ~match).bit_count())
        assert 0 <= Q(energy, len(source)**2) <= comb(t+h, j)*comb(h, j)*delta
        count['energies'] += 1
    print('kernel', m, k, h, t, dict(count))


def erase():
    count = Counter()
    # All monotone width-two DNFs on four bits, allowing constants.
    terms = [u for u in range(16) if u.bit_count() <= 2]
    tables = {tuple(any(s & u == u for u in d) for s in range(16))
              for i in range(len(terms)+1) for d in combinations(terms, i)}
    for d in tables:
        for a, b in [(1, 1), (1, 3), (4, 1)]:
            w = weights(4, a, b)
            base = sum(w[x] for x in range(16) if d[x])
            for groups in ((1, 2, 4, 8), (3, 4, 8), (1, 2, 12)):
                gain = sum(w[x] for x in range(16) if d[x] and not all(x & g for g in groups))
                z = max(g.bit_count() for g in groups)
                assert gain * len(groups)*(a+b)**z >= base*b**z
                count['checked'] += 1
    print('erasures', len(tables), dict(count))


if __name__ == '__main__':
    kernel(3, 5, 1, 1)
    kernel(2, 7, 1, 2)
    kernel(2, 7, 2, 1)
    erase()

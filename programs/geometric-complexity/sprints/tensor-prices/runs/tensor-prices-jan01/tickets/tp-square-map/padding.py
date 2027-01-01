"""Pinning, factor cuts, and the arbitrary addressed readout on a small table."""
from itertools import product


def bits(n):
    return list(product((0, 1), repeat=n))


def norm(v):
    return sum(z*z for z in v)


def core(word, base):
    x, u, a, c, d = word
    g = 2**(x+a+c+d)
    target = (1-u)*((1-a)*base[x]**2+a) + u*(1+g*g)
    z = ((1-u)*(1-a)*base[x], (1-u)*a, u, u*g)
    assert norm(z) == target
    if (u, a) == (0, 0):
        assert z[0] == base[x]
    return z


def proper_products(tab):
    n = len(next(iter(tab)))
    anchor = next(x for x, v in tab.items() if v)
    for mask in bits(n):
        if not mask[0] or all(mask):
            continue
        def split(x, left):
            return tuple(b if j == left else a for b, j, a in zip(x, mask, anchor))
        if all(z*tab[anchor] == tab[split(x, 1)]*tab[split(x, 0)] for x, z in tab.items()):
            yield mask


def check():
    pairs = bits(2)
    # A basis of the annihilator of the nonzero support indicator.
    kernels = [(1, 0, 0, 0), (0, 1, -1, 0), (0, 1, 0, -1)]
    payload_checks = cancellation_checks = 0
    for base in [(0, 0), (0, 3), (2, -3)]:
        W = {w: core(w, base) for w in bits(5)}
        assert not list(proper_products({x: norm(z) for x, z in W.items()}))
        # A nonlinear map can choose each scalar readout independently as a
        # function of the core and selected bit. Use formal basis coordinates.
        full = {}
        for w, z in W.items():
            at = 2*w[-2]+w[-1]
            vals = {}
            for i, l in enumerate(pairs):
                for j, r in enumerate(pairs):
                    y = l+r
                    full[w+y] = norm(z)*int(any(l) and any(r))
                    b = y[at]
                    vals[i, j] = [int(b == h and any(l) and any(r)) for h in (0, 1)]
                    assert norm(z)*norm(vals[i, j]) == full[w+y]
                    payload_checks += 1
            for a, b in product(kernels, repeat=2):
                for h in (0, 1):
                    assert sum(a[i]*b[j]*v[h] for (i, j), v in vals.items()) == 0
                    cancellation_checks += 1
        cuts = list(proper_products(full))
        assert len(cuts) == 3
        assert all(len(set(c[:5])) == 1 and c[5] == c[6] and c[7] == c[8] for c in cuts)
    print("Core cases: 3. Addressed entries:", payload_checks,
          "formal coefficient cancellations:", cancellation_checks)


if __name__ == "__main__":
    check()

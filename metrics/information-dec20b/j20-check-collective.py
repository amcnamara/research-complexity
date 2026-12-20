"""Integer Walsh controls with rho=24/25 (square roots 7/5 and 1/5)."""
from fractions import Fraction as F
from math import comb, prod


def transform(values):
    out = list(values)
    half = 1
    while half < len(out):
        for i in range(0, len(out), half * 2):
            for j in range(i, i + half):
                out[j], out[j+half] = out[j] + out[j+half], out[j] - out[j+half]
        half *= 2
    return out


def root(block):
    h = ((block & 1) - ((block >> 1) & 1)) * (-1)**(block >> 2).bit_count()
    return {0: 5, 1: 7, -1: 1}[h]


def slice_test(m):
    n = 5 * m
    center = n // 2
    exponent = (n - center)**4
    roots = [0] * (n + 1)
    mass = [0] * (n + 1)
    raw, diff = [], []
    for x in range(1 << n):
        k = x.bit_count()
        f = prod(root((x >> (5*i)) & 31) for i in range(m))
        roots[k] += f
        mass[k] += f*f
        raw.append(f*f - 25**m)
        diff.append(raw[-1] << (exponent - (k-center)**4))
    coef = transform(diff)
    old = transform(raw)
    tilted = [comb(n, k) << (exponent - (k-center)**4) for k in range(n+1)]
    denominator = 25**m * sum(tilted)
    means = []
    for k in range(n+1):
        assert mass[k] == 25**m * comb(n, k)
        # Uniform-on-count rival. Squared full affinity differs by count mass.
        conditional_sq = F(roots[k]**2, 25**m * comb(n, k)**2)
        mode = F(comb(n, k) * k**k * (n-k)**(n-k), n**n)
        full_sq = F(roots[k]**2 * k**k * (n-k)**(n-k), 25**m * n**n * comb(n, k))
        assert mode >= F(1, n+1) and full_sq == mode * conditional_sq
        assert (conditional_sq == 1) == (k == 0 or k == n)
        signs = [F(1), F(n-2*k, n)]
        for j in range(1, n):
            signs.append(((n-2*k)*signs[j] - j*signs[j-1]) / (n-j))
        for j in range(1, n+1):
            assert (n-j+1)*abs(signs[j]) <= abs(n-2*k)+j-1
        means.append(signs)
    assert coef[0] == 0
    checked = changed = 0
    for s in range(1, 1 << n):
        if s.bit_count() > 3:
            continue
        checked += 1
        assert old[s] == 0
        changed += bool(coef[s])
        # Expand h_i in the two signed characters on each touched block.
        terms = {s: F(1)}
        for i in range(m):
            if not (s >> (5*i)) & 31:
                continue
            for code, w in list(terms.items()):
                terms[code ^ (30 << (5*i))] = w * F(12, 25)
                terms[code ^ (29 << (5*i))] = -w * F(12, 25)
        del terms[s]
        assert 0 not in terms
        predicted = sum(w * sum(a * row[code.bit_count()] for a, row in zip(tilted, means))
                        for code, w in terms.items())
        assert predicted * 25**m == coef[s]
    pair = F(coef[5], denominator)
    assert pair > 0
    return checked, changed, float(n * pair)


if __name__ == "__main__":
    for m in (1, 2, 3):
        print(5*m, "sites, characters, changed, scaled pair gap", slice_test(m))

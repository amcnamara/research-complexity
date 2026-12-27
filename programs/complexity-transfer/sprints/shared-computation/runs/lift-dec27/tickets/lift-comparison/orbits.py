"""Small exact comparison checks. No external dependencies."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, prod


def orbit_check():
    checks = 0
    for ns in ((10,), (5, 4), (2, 4, 3)):
        n = sum(ns)
        q = prod(m+1 for m in ns)
        for ks in product(*(range(m+1) for m in ns)):
            ds = [abs(m-2*k) for m, k in zip(ns, ks)]
            uniform = prod(F(comb(m, k), 2**m) for m, k in zip(ns, ks))
            for ts in product(*(range(d+1) for d in ds)):
                checks += 1
                ratio = prod(F(2**t * comb(max(k, m-k), t), comb(m, t))
                             for m, k, t in zip(ns, ks, ts))
                assert float(ratio) >= exp(sum(ts)**2 / (4*n))
                if sum(ts) == sum(ds):
                    assert uniform*ratio*q >= 1
    print(checks, "count-type pattern ratios")


def character(s, x):
    return (-1)**((x & s).bit_count())


def compress(n, k):
    # Caratheodory reduction of the uniform middle layer by exact dependencies.
    xs = [x for x in range(1 << n) if x.bit_count() == n//2]
    sets = [s for s in range(1 << n) if s.bit_count() <= k]
    weights = {x: F(1, len(xs)) for x in xs}
    original = weights.copy()
    while True:
        basis = {}
        for x in weights:
            col = [F(character(s, x)) for s in sets]
            recipe = {x: F(1)}
            for j in range(len(sets)):
                if col[j] == 0:
                    continue
                if j not in basis:
                    basis[j] = col, recipe
                    break
                g, transformed = basis[j]
                a = col[j]/g[j]
                col = [r-a*v for r, v in zip(col, g)]
                for z, b in transformed.items():
                    recipe[z] = recipe.get(z, F(0)) - a*b
            else:
                assert sum(recipe.values()) == 0
                factor = min(weights[z]/t for z, t in recipe.items() if t > 0)
                for z, t in recipe.items():
                    weights[z] -= t*factor
                    if weights[z] == 0:
                        del weights[z]
                break
        else:
            break
    def moment(law, s):
        return sum(p*character(s, x) for x, p in law.items())
    assert all(moment(original, s) == moment(weights, s) for s in sets)
    assert len(weights) < min(len(original), len(sets)+1)
    assert all(moment(weights, s) == F(-1, n-1) for s in sets if s.bit_count() == 2)
    assert sum(weights.values()) == 1 and min(weights.values()) > 0
    print(len(original), "balanced words compressed to", len(weights),
          "preserving", len(sets), "moments")
    return weights


def comparison(n, law):
    # All singleton indicators on rows and every star mask of size one.
    # Flat cutoff two. Sum exact signed acceptance over the true support shadow.
    full = (1 << n)-1
    accepted = total = masks = 0
    signed = signed_total = F(0)
    energy = 0
    for erased in range(n):
        live = full ^ (1 << erased)
        sets = [s for s in range(1 << n) if s & ~live == 0 and s.bit_count() <= 2]
        offered = {x & live for x in law}
        for y in range(1 << n):
            if y & ~live:
                continue
            total += 1
            accepted += y in offered
            t = F(0)
            for x, p in law.items():
                z = x ^ y
                zval = sum(character(s, z) for s in sets)
                t += p*zval
                for i in range(n):
                    if live & z & (1 << i):
                        masks += 1
                        tail = sum(character(s, z) for s in sets
                                   if s.bit_count() == 2 and not s & (1 << i))
                        assert zval == tail
            signed_total += t
            energy += t*t
            if y in offered:
                signed += t
    assert signed_total == total
    assert signed != accepted
    assert signed**2 <= energy*accepted
    print(masks, "rail cancellations. Ordinary acceptance", F(accepted, total),
          "signed acceptance", signed/total)


if __name__ == "__main__":
    orbit_check()
    comparison(6, compress(6, 2))

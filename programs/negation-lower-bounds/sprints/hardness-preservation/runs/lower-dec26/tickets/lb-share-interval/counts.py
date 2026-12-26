"""Finite arithmetic and order checks for two classes. No table search."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def weight(a, b, i, l):
    return comb(a, i) * comb(b, l)


def observations(a, b, cells):
    m, x, y = 0, 0, 0
    for (i, l), number in cells.items():
        m += weight(a, b, i, l) * number
        if i:
            x += comb(a - 1, i - 1) * comb(b, l) * number
        if l:
            y += comb(a, i) * comb(b - 1, l - 1) * number
    return m, x, y


def transport(a, b, cells):
    table = cells.copy()
    for i, l in sorted(table, key=sum, reverse=True):
        if i + l <= 1:
            continue
        if i * l:
            targets = [(i - 1, l, 1), (i, l - 1, 1), (i - 1, l - 1, -1)]
        elif i:
            targets = [(i - 1, 0, 2), (i - 2, 0, -1)]
        else:
            targets = [(0, l - 1, 2), (0, l - 2, -1)]
        frac = table[i, l] % 1
        table[i, l] -= frac
        for j, k, coeff in targets:
            ratio = F(weight(a, b, i, l), weight(a, b, j, k))
            table[j, k] += coeff * frac * ratio
    return table


def rounding():
    rng = Random(594)
    cases = changed = 0
    for w in (4, 5, 6, 7, 10, 11, 31, 32, 101, 102):
        q = comb(w, 2)
        a, b = q // 2, q - q // 2
        for size in range(2, min(a, 21) + 1):
            base = 10**8 * q**size
            table = {(i, s - i): base + F(rng.randrange(1, 73), 73)
                     for s in range(size + 1) for i in range(s + 1)}
            # Make the three observations integral using the unimodular corner.
            m, x, y = observations(a, b, table)
            table[1, 0] -= x % 1
            table[0, 1] -= y % 1
            table[0, 0] += a * (x % 1) + b * (y % 1) - m % 1
            target = observations(a, b, table)
            assert all(t.denominator == 1 for t in target)
            result = transport(a, b, table)
            assert observations(a, b, result) == target
            for pair, value in result.items():
                assert value.denominator == 1 and value >= 0
                assert abs(value - table[pair]) <= 1 + 2 * len(table) * q**2
                changed += value != table[pair]
            cases += 1
    return cases, changed


def law(a, h):
    return [F(weight(a, a, i, h - i), comb(2 * a, h)) for i in range(h + 1)]


def quantile(a, h, mass):
    assert 0 < mass < 1
    probs = law(a, h)
    values = [F(0)] * (h + 1)
    for i in reversed(range(h + 1)):
        values[i] = min(F(1), mass / probs[i])
        mass -= values[i] * probs[i]
    assert mass == 0
    return values


def drift(a, h, mass):
    values = quantile(a, h, mass) + [F(1)]
    return sum(x * y for x, y in zip(values, law(a, h + 1), strict=True))


def quantiles():
    cases = entries = 0
    for w in range(5, 15):
        q = comb(w, 2)
        a, b = q // 2, q - q // 2
        for start in (F(1, 87), F(1, 5), F(2, 3)):
            table = {}
            # Synthetic means. Check a zero prefix, the quantile regime and
            # entry into the constant regime at or above the amplitude.
            amplitude = F(1, 4 * w)
            ratio = start
            for s in range(min(a, 18) + 1):
                def response(h, k):
                    if s == 0:
                        return F(0)
                    if ratio >= 1:
                        return amplitude * ratio
                    g = quantile(a, h, ratio)
                    return amplitude * (g[k] + g[h-k]) / 2

                for i in range(s + 1):
                    l = s - i
                    value = response(s, i)
                    if b > a and l:
                        value += F(l, b) * (response(s-1, i) - value)
                    assert 0 <= value <= 1
                    assert not i or table[i - 1, l] <= value
                    assert not l or table[i, l - 1] <= value
                    table[i, l] = value
                    entries += 1
                layer = {(i, s-i): table[i, s-i] for i in range(s+1)}
                mass = comb(q, s) * (amplitude * ratio if s else 0)
                assert observations(a, b, layer) == (mass, mass*s/q, mass*s/q)
                if s and s < a and ratio < 1:
                    shifts = [drift(a, s, ratio)]
                    if b > a:
                        shifts.append(drift(a, s - 1, ratio))
                    ratio = max(shifts) + F(1, 31)
            cases += 1
    # Keeping a small mass constant need not pass the finite test (18).
    assert drift(7, 3, F(1, 20)) > F(1, 20)
    return cases, entries


def shadow_checks():
    families = comparisons = 0
    for r in range(1, 6):
        layers = [[x for x in reversed(range(1 << r)) if x.bit_count() == h]
                  for h in range(r + 1)]
        for h, layer in enumerate(layers):
            for n in range(1, len(layer) + 1):
                boundary = layer[n - 1]
                for y in range(1 << r):
                    # Binary comparison from the low bit toward the high bit.
                    comp = True
                    for pos in range(r):
                        bit = bool(y & (1 << pos))
                        comp = (bit and comp) if boundary & (1 << pos) else (bit or comp)
                    assert comp == (y >= boundary)
                    test = y.bit_count() >= h and comp
                    assert test == any(y & x == x for x in layer[:n])
                    comparisons += 1
            if h == r:
                continue
            upper = layers[h + 1]

            def shadow(family):
                return [y for y in upper if any(y & x == x for x in family)]

            bounds = [shadow(layer[:n]) for n in range(len(layer) + 1)]
            assert all(t == upper[:len(t)] for t in bounds)
            for mask in range(1 << len(layer)):
                chosen = [x for j, x in enumerate(layer) if mask & (1 << j)]
                assert len(shadow(chosen)) >= len(bounds[len(chosen)])
                families += 1
    return families, comparisons


def padded():
    rng = Random(731)
    words = 0
    for w in (3, 4, 5):
        q, r, suffix = comb(w, 2), 4, 2
        a, b = q // 2, q - q // 2
        atoms = [(rng.randrange(1, 1 << r), rng.randint(0, a), rng.randint(0, b))
                 for _ in range(12)]

        def original(y, i, l):
            return any(y & z == z and i >= j and l >= k for z, j, k in atoms)

        last = {}
        for i, l in product(range(a+1), range(b+1)):
            for h in range(r+1):
                layer = [y for y in reversed(range(1 << r)) if y.bit_count() == h]
                x = sum(original(y, i, l) for y in layer)
                if x:
                    last[h, i, l] = layer[x-1]

        def circuit(y, i, l):
            return any(y.bit_count() >= h and y >= line and i >= j and l >= k
                       for (h, j, k), line in last.items())

        n = r + q + suffix
        totals = [[0] * (n+1) for _ in range(1 + 2*q)]
        for y, z, padding in product(range(1 << r), range(1 << q), range(1 << suffix)):
            i, l = (z % (1 << a)).bit_count(), (z >> a).bit_count()
            v = y.bit_count() + i + l + padding.bit_count()
            delta = original(y, i, l) - circuit(y, i, l)
            totals[0][v] += delta
            for e in range(q):
                totals[1 + 2*e + ((z >> e) & 1)][v] += delta
            words += 1
        assert all(all(t == 0 for t in row) for row in totals)
    return words


if __name__ == "__main__":
    print("integer passes, changed entries", rounding())
    print("synthetic quantile profiles, entries", quantiles())
    print("families, containment comparisons", shadow_checks())
    print("padded words with both pin values tallied", padded())

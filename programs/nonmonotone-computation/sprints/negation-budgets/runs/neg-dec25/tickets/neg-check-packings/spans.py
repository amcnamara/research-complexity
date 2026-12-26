"""Finite exact tests of generated word spaces and the character argument."""

from itertools import product

P = 7


def digit(x, j):
    return (x >> j) & 1


def dictionaries(k, t, j, sign):
    # Use negative markers, zero delimiter, positive letter 1 + alpha.
    alphabet = [a for a in range(1 << t) if digit(a, j) == sign]
    marks = tuple(range(1-k, 0))

    def cycle(mask):
        return tuple(z for letter in [0] + [1 + (a ^ mask) for a in alphabet]
                     for z in (*marks, letter))

    period = len(cycle(0))
    levels = [{()}] + [set() for _ in range(2 * period)]
    for mask in range(1 << t):
        if digit(mask, j):
            continue
        w = cycle(mask) * 3
        stop = period if sign or mask else 2 * period + 1
        for length in range(1, stop):
            levels[length].update(w[i:i+length] for i in range(period))
    for layer in levels[1:]:
        for w in layer:
            assert w[1:] in levels[len(w)-1] and w[:-1] in levels[len(w)-1]
    return alphabet, period, levels


def reduce_space(rows):
    """Sparse row basis of a space of homogeneous polynomials over F_7."""
    pivots = {}
    for row in rows:
        v = {i: x % P for i, x in row.items() if x % P}
        while v:
            i = min(v)
            c = v[i]
            if i not in pivots:
                # Normalize using the multiplication table of the seven-element field.
                unit = next(a for a in range(1, P) if (a * c) % P == 1)
                pivots[i] = {k: (a * unit) % P for k, a in v.items()}
                break
            for k, a in pivots[i].items():
                n = (v.get(k, 0) - c * a) % P
                if n:
                    v[k] = n
                else:
                    v.pop(k, None)
    return list(pivots.values())


def dimensions(data, t, beta=None, missing=None):
    # Independent idempotents let us work in one projected factor at a time.
    alphabet, _, levels = data
    generators = [{w: 1} for w in levels[1] if w[0] <= 0 and w[0] != missing]
    if beta is None:
        generators.append({(a+1,): 1 for a in alphabet})
    for i in range(t):
        b = 0 if beta is None else digit(beta, i)
        generators.append({(a+1,): digit(a, i) - b for a in alphabet})
    letters = reduce_space(generators)
    rows = [{(): 1}]
    ranks = [1]
    for layer in levels[1:]:
        rows = reduce_space({u+v: x*y for u, x in row.items()
                             for v, y in letter.items() if u+v in layer}
                            for row in rows for letter in letters)
        ranks.append(len(rows))
    return ranks


def spaces():
    tests = comparisons = deletions = tail = 0
    for k in (1, 2, 3):
        for t in range(1, 4):
            for j in range(t):
                plus, minus = [dictionaries(k, t, j, s) for s in (0, 1)]
                n = plus[1]
                long = [len(layer) for layer in plus[2][n:]]
                full = dimensions(plus, t)
                assert full[n:] == long
                baseline = None
                for beta in range(1 << t):
                    pos = dimensions(plus, t, beta)
                    neg = dimensions(minus, t, beta)
                    pair = [a+b for a, b in zip(pos[:n], neg[:n])]
                    if baseline is None:
                        baseline = pair
                    assert baseline == pair
                    if digit(beta, j):
                        assert pos == full
                    else:
                        assert not any(pos[n:])
                    assert not any(neg[n:])
                    comparisons += 1
                for missing in range(1-k, 0):
                    for data in (plus, minus):
                        ranks = dimensions(data, t, missing=missing)
                        assert not any(ranks[k:]) and sum(ranks) <= 1 + k*(k-1)*(t+2)
                        deletions += 1
                tail += sum(long)
                tests += 1
    # Omitting the opposite short alphabet already changes the baseline.
    one = dictionaries(1, 1, 0, 0)
    assert dimensions(one, 1, 0)[:2] == [1, 1]
    assert dimensions(one, 1, 1)[:2] == [1, 2]
    print("dictionary pairs, hyperplanes, marker deletions, unrestricted long directions",
          tests, comparisons, deletions, tail)


def shears():
    # The noncommutative word algebra with basis 1, X, Y, XY.
    # Left multiplication by a+bX+cY maps Y to aY+bXY and X to aX.
    def depth(row):
        if row[0]:
            return 0
        if row[1] or row[2]:
            return 1
        return 2 if row[3] else 3

    tested = 0
    for w in product(range(P), repeat=4):
        t = depth(w)
        if t not in (1, 2):
            continue
        num = 0
        for a, b, c in product(range(P), repeat=3):
            dual = ((a*w[0] + b*w[1] + c*w[2]) % P, a*w[1] % P,
                    (a*w[2] + b*w[3]) % P, a*w[3] % P)
            assert depth(dual) >= t - 1
            num += depth(dual) == t - 1
        assert num == 6 * P**2
        tested += 1
    print("positive finite depths, lowering directions per character", tested, 6 * P**2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    spaces()
    shears()

"""Small controls on the NOT transcript, active promise and scale calculation."""

from itertools import combinations, product


def cut_checks():
    tests = 0
    later_unreliable = 0
    for branch in range(4):
        transcripts = {}
        for x in product((0, 1), repeat=8):
            def simulate(guesses=None):
                a = (any(x), all(x), any(x[i] and x[i+1] for i in range(0, 8, 2)), x[0])[branch]
                na = not (a if guesses is None else guesses[0])
                # Reuse the original producer a even after its NOT is cut.
                b = (a and x[1]) or (na and x[2])
                nb = not (b if guesses is None else guesses[1])
                c = (a and nb and x[3]) or (na and b) or (nb and x[4])
                nc = not (c if guesses is None else guesses[2])
                out = (c and x[5]) or (nc and b) or (nb and a) or (na and x[6])
                return (a, b, c), out

            actual, out = simulate()
            transcripts[x] = actual
            if branch == 3:
                assert actual[1] == (x[1] if x[0] else x[2])
            for guess in product((0, 1), repeat=3):
                reading, z = simulate(guess)
                if reading != actual:
                    later_unreliable += 1
                for g, t in reversed(list(zip(guess, reading))):
                    z = (t and z) if g else (t or z)
                assert z == (out if actual == guess else actual > guess)
                tests += 1
        for x, a in transcripts.items():
            for i, v in enumerate(x):
                if not v:
                    assert a <= transcripts[x[:i] + (1,) + x[i+1:]]
    assert later_unreliable
    print("guard comparisons, cases with unreliable cut inputs", tests, later_unreliable)


def common_tables():
    # K5, first core-style charge at 4. Active vertices 0, 1, 2.
    # Vary all internal assignments. Edges 3--4 and 0--3 absorb the defect.
    edges = list(combinations(range(5), 2))
    inner = [e for e in edges if e[1] < 3]
    outer = [e for e in edges if e not in inner]
    stars = [[e for e in edges if v in e] for v in range(5)]
    fixed = {e: (e[0] + e[1]) % 2 for e in outer}

    def tuples(addr):
        return [tuple(addr[e] for e in star) for star in stars]

    def defect(v, t, tables):
        return ((v == 4) + sum(tables[e][a] for e, a in zip(stars[v], t))) % 2

    equal = {e: (int(e in [(3, 4), (0, 3)]),) * 2 for e in outer}
    full = set(product((0, 1), repeat=4))
    count = 0
    for z in product(tuple(product((0, 1), repeat=2)), repeat=3):
        tables = equal | dict(zip(inner, z))
        bob = [{t for t in full if not defect(v, t, tables)} for v in range(5)]
        assert bob[3] == bob[4] == full
        neg = [{t for t in bob[v] if all(e in inner or fixed[e] == a
                for e, a in zip(stars[v], t))} for v in range(3)]
        for y in product((0, 1), repeat=3):
            addr = fixed | dict(zip(inner, y))
            row = tuples(addr)
            saved = [{row[3]}, full]
            left = [{t} for t in row[:3]] + saved
            right = neg + saved
            assert all(row[v] in left[v] and right[v] <= bob[v] for v in range(5))
            differences = {v for v in range(5) if left[v] - right[v]}
            induced = {v for v in range(3) if ((v == 0) +
                       sum(tables[e][addr[e]] for e in inner if v in e)) % 2}
            assert differences == induced and len(differences) % 2 == 1
            count += 1
    print("active address and table pairs", count)


def adverse():
    # An inactive zero block cannot contain any coherent tuple at the site.
    # One neutral row and the saturated block miss a different positive row.
    full = set(product((0, 1), repeat=4))
    base = {(0, 0, 0, 0)}
    other = {(1, 0, 0, 0)}
    f = lambda allowed: (0, 0, 0, 0) in allowed
    assert f(base) and f(full) and not f(other)
    # The other row comes from changing the same address at both endpoints.
    edges = list(combinations(range(5), 2))
    incident = [[i for i, e in enumerate(edges) if v in e] for v in range(5)]
    words = [set(), full, full, full, full]
    def covers(x):
        return all(tuple(x[i] for i in star) in allowed
                   for star, allowed in zip(incident, words))
    assert not any(covers(x) for x in product((0, 1), repeat=len(edges)))
    # Toggling each input alone at 111 leaves majority unchanged.
    assert all(sum(x) >= 2 for x in [(1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)])
    assert sum((0, 0, 1)) < 2


def capacity():
    # Dyadic P. Compute the ceiling for j by integer arithmetic.
    n = 0
    for h in (3, 4, 7, 11):
        for m in (6, 7, 12, 15):
            for shift in (-1, 0, 1):
                ell = 2**m + shift
                P = 1 << ell
                j = (ell**h - 1).bit_length()
                assert 2**(j-1) < ell**h <= 2**j
                pieces = P // (37 * ell**h)
                if pieces:
                    assert 74 * pieces * 2**j >= P
                    n += 1
    print("nonempty ceiling checks", n)


if __name__ == "__main__":
    cut_checks()
    common_tables()
    adverse()
    capacity()

"""Small exact checks on the comparison relation in cycles.md."""
from collections import Counter, defaultdict
from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def price_tables():
    checked = 0
    for length in range(1, 6):
        for weight in range(length + 1):
            words = [x for x in range(1 << length) if x.bit_count() == weight]
            for x, a in product(words, repeat=2):
                mismatch = (x & a).bit_count() != a.bit_count()
                assert mismatch == (x != a)
                checked += 1
    return checked


def check_sum(players, base, digits, chunk):
    modulus = base**digits
    words = [
        tuple(x // base**i % base for i in range(digits)) for x in range(modulus)
    ]
    projections = [set() for _ in combinations(range(players), 2)]
    terms = defaultdict(set)
    checked = 0
    for xs in product(range(modulus), repeat=players):
        rows = [words[x] for x in xs]
        matches = []
        for high in product(range(players), repeat=digits):
            carry = (0,) + high
            target = [base * high[i] - carry[i] for i in range(digits)]
            values = []
            valid = True
            for start in range(0, digits, chunk):
                t = target[start:start + chunk]
                v = [row[start:start + chunk] for row in rows]
                unary = tuple(dot(w, w) - 2 * dot(w, t) for w in v)
                pairs = tuple(2 * dot(a, b) for a, b in combinations(v, 2))
                zero = sum(unary) + sum(pairs) + dot(t, t)
                assert zero == sum((sum(col) - z)**2 for col, z in zip(zip(*v), t))
                valid &= zero == 0
                weights = tuple(sum(x.bit_count() for x in w) for w in v)
                values.append((unary, pairs, weights))
            checked += 1
            if valid:
                assert sum(xs) == modulus * high[-1]
                matches.append((high, tuple(values)))
        assert len(matches) == int(sum(xs) % modulus == 0)
        if matches:
            terms[matches[0]].add(xs)
            for proj, pair in zip(projections, combinations(xs, 2)):
                proj.add(pair)
    assert all(len(proj) == modulus**2 for proj in projections)
    for term in terms.values():
        edges = list(combinations(range(players), 2))
        allowed = [{(x[i], x[j]) for x in term} for i, j in edges]
        choices = [set(vals) for vals in zip(*term)]
        for xs in product(*choices):
            if all((xs[i], xs[j]) in a for (i, j), a in zip(edges, allowed)):
                assert xs in term
    return checked


def check_offsets():
    # One representative side per register. The offset lists can differ.
    pi = [(x, y, (-x-y) % 4) for x, y in product(range(4), repeat=2)]
    checked = 0
    for side in product((0, 1), repeat=3):
        if len(set(side)) == 1:
            continue
        for offset in product(range(4), repeat=3):
            totals = Counter()
            for draws in product(pi, repeat=2):
                totals[sum(draws[j][i] ^ offset[i] for i, j in enumerate(side)) % 4] += 1
            assert totals == Counter({z: 64 for z in range(4)})
            checked += 1
    return checked


def check_markers():
    checked = 0
    for bits in range(1, 8):
        words = range(2**bits)
        answers = [tuple(not (x & (1 << i)) for i in range(bits)) for x in words]
        assert len(set(answers)) == 2**bits
        for y in words:
            accepted = [answers[x] for x in words if not (x & y)]
            assert len(set(accepted)) == len(accepted) == 2**(bits - y.bit_count())
            checked += 1
    return checked


if __name__ == "__main__":
    checks = [(3, 2, 3, 2), (4, 2, 2, 2), (3, 4, 2, 2)]
    print("mismatches", price_tables(), "tuple and carry choices",
          sum(check_sum(*spec) for spec in checks),
          "splits and offsets", check_offsets(), "marker columns", check_markers())

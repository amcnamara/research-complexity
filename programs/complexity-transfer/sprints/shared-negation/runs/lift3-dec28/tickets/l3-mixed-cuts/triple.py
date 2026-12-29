"""Finite four-bit splice, exact local star circuit and removal controls."""

from itertools import combinations, product
from collections import Counter

X = range(16)
J = range(4)
FULL = 65535


def bit(x, j):
    return x >> j & 1


def subcube(t):
    return sum(1 << x for x in X if all(t[j] >> bit(x, j) & 1 for j in J))


def splice():
    count = 0
    for triple in combinations(X, 3):
        a, b, c = triple
        y = a & b | b & c | a & c
        x1, x2 = [x for x in triple if x != y][:2]
        d = next(d for d in range(1, 16) if (d & (x1 ^ x2)).bit_count() % 2 == 0
                 and (d & (x1 ^ y)).bit_count() % 2 == 1)
        keep = [{x1, x2}] + [{x for x in triple if bit(x, j) == bit(y, j)} for j in J]
        assert all(len(row) >= 2 for row in keep)
        assert all(s & t for s, t in product(keep, repeat=2))
        assert (d & (x2 ^ y)).bit_count() % 2 == 1
        count += 1
    print('triple splices:', count)


# Local inputs A_x (port numbers 0..15) and B_j,t (16..23).
def clauses():
    for j in J:
        yield [16+2*j, 17+2*j]
    for t in product((1, 2, 3), repeat=4):
        yield [x for x in X if subcube(t) >> x & 1] + [
            16+2*j+b for j in J for b in range(2) if not t[j] >> b & 1]


def inputs(a, b):
    return a | sum(u << (16+2*j) for j, u in enumerate(b))


def match(x):
    return inputs(1 << x, [1 << bit(x, j) for j in J])


def holds(c, w):
    return any(w >> j & 1 for j in c)


def irredundant(cs):
    literals = 0
    for c in cs:
        for j in c:
            assert any([i for i in c if match(x) >> i & 1] == [j] for x in X)
            literals += 1
    for i, t in enumerate(product((1, 2, 3), repeat=4), 4):
        mask = sum(1 << j for j in J if t[j] != 3)
        tag = next(x for x in X if subcube(t) >> x & 1)
        a = sum(1 << x for x in X if (mask & (x ^ tag)).bit_count() % 2)
        w = inputs(a, t)
        assert [k for k, c in enumerate(cs) if not holds(c, w)] == [i]
    for j in J:
        w = inputs(FULL, [3 if h != j else 0 for h in J])
        assert [k for k, c in enumerate(cs) if not holds(c, w)] == [j]
    print('essential clauses, literal occurrences:', len(cs), literals)


def realization(cs, pair):
    # Each clause starts with a true literal from each endpoint.
    order = []
    for c in cs:
        seed = [next(j for j in c if match(x) >> j & 1) for x in pair]
        order.append(list(dict.fromkeys(seed+c)))
    def mixed(x):
        w = match(x)
        bits = []
        for c in order:
            rows = set()
            on = 0
            for j in c:
                rows.add(0 if j < 16 else 1+(j-16)//2)
                on |= w >> j & 1
                if len(rows) > 1:
                    bits.append(on)
            assert on
        return tuple(bits)
    a, b = pair
    assert all(mixed(a)) and mixed(a) == mixed(b)
    profile = Counter(mixed(x) for x in X)
    assert max(profile.values()) == 2
    # Clause outputs and the final conjunction are always one on matches.
    return sum(len(c)-1 for c in order) + len(order)-1


def exact(cs):
    # All center inputs in parallel, loop over all 4^4 neighbor lists.
    ones = (1 << 65536)-1
    ports = [ones // ((1 << (1 << x))+1) << (1 << x) for x in X]
    words = 0
    for t in product(range(4), repeat=4):
        actual = ones
        for c in cs:
            term = 0
            for j in c:
                term |= ports[j] if j < 16 else ones if t[(j-16)//2] >> (j%2) & 1 else 0
            actual &= term
        ref = 0
        for x in X:
            if subcube(t) >> x & 1:
                ref |= ports[x]
        assert actual == ref
        words += 65536
    print('local inputs:', words)


def prices():
    cases = 0
    for e in range(20, 180):
        for v in (2**e-1, 2**e, 2**e+1, 3*2**(e-1)):
            for width, saving in ((4, 16), (7, 17)):
                cap = 1 << ((16*v-1).bit_length()-saving)
                assert v//1200 <= width*cap
                cases += 1
    print('cap boundaries:', cases)


if __name__ == '__main__':
    splice()
    rows = list(clauses())
    irredundant(rows)
    exact(rows)
    counts = Counter(realization(rows, pair) for pair in combinations(X, 2))
    print('gates per fixed hanging assignment and pair counts:', dict(counts))
    prices()

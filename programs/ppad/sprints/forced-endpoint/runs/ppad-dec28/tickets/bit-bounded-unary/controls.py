"""Finite adverse checks for the support argument and the scope of the promise."""
from collections import Counter
from itertools import combinations, permutations, product

from instances import Model, ZERO, changed, encode, value


def move(names, x):
    return sum(((x >> name) & 1) << i
               for i, name in enumerate(names) if name is not None)


def census(m):
    """All essential unary maps with at most one joint use and a valid source."""
    counts = Counter()
    for k in range(m+1):
        for sites in combinations(range(2*m), k):
            for inputs in permutations(range(m), k):
                reads = dict(zip(sites, inputs))
                f, g = ([reads.get(i+j) for i in range(m)] for j in (0, m))
                fv = [move(f, x) for x in range(1 << m)]
                gv = [move(g, x) for x in range(1 << m)]
                tails = {x for x, y in enumerate(fv) if gv[y] == x}
                for u in range(1, 1 << m):
                    if gv[u]:
                        continue
                    s = [u ^ a for a in fv]
                    assert tails == {x for x, y in enumerate(s) if gv[y] == x}
                    heads = {x for x, y in enumerate(gv) if s[y] == x}
                    assert heads == {s[x] for x in tails}
                    assert all(s[x] & u == u for x in tails)
                    assert tails & heads <= {u}
                    sink = s[u] if u in tails else u
                    assert sink in heads - tails
                    ans = (heads ^ tails) - {0}
                    assert len(ans) == 2*len(tails) - 1 - 2*(u in tails)
                    if len(ans) == 1:
                        assert tails <= {0, u}
                        counts["unique"] += 1
                        counts["blue to red"] += (sink & 1) > (u & 1)
                    elif len({x & 1 for x in ans}) == 1:
                        assert sink & 1 == u & 1
                        counts["multiple common"] += 1
                        counts["multiple red"] += u & 1
                    else:
                        counts["mixed"] += 1
    print("width", m, dict(counts))


def set_colour(model):
    """A new constant blue coordinate. Align all w names, including offset zero."""
    s, p = model.records(align=True)
    k, m = len(model.beta), len(s)
    perm = list(range(m))
    perm[0], perm[k-1] = k-1, m

    def translate(table):
        t = [ZERO]*(m+1)
        for j, (a, c) in enumerate(table):
            t[perm[j]] = (None if a is None else perm[a], c)
        return t

    return translate(s), translate(p)


def answers(s, p, full):
    u = value(s, 0)
    assert u and value(p, 0) == value(p, u) == 0
    if full:
        vs = range(1 << len(s))
    else:
        # Generate the whole image of the composition, which contains all tails.
        inputs = {s[i][0] for i, _ in p if i is not None and s[i][0] is not None}
        vs = {value(p, value(s, sum(b << j for b, j in zip(bits, inputs))))
              for bits in product(range(2), repeat=len(inputs))}
    edges = {x: value(s, x) for x in vs if value(p, value(s, x)) == x}
    return (set(edges) ^ set(edges.values())) - {0}


def two_blocks(n):
    even, odd = [[b for b in range(2*n) if b.bit_count() % 2 == j] for j in range(2)]
    half = n//2
    beta = [None]*(2*n)
    for i in range(n):
        step = (i // half)*half + (i+1) % half
        beta[even[i]], beta[odd[i]] = 2*step, 2*i+1
    x = Model(2, (0,)*n, tuple(beta), tuple(even))

    def inspect(a):
        s, p = set_colour(a)
        reads = [j for j, _ in s+p if j is not None]
        assert len(set(reads)) == len(reads) == 4*n
        ans = answers(s, p, n == 2)
        assert all(v % 2 == 0 for v in ans)
        return encode(s, p), ans

    base, five = inspect(x)
    assert len(five) == 5
    changed_bits = set()
    choices = [set(), set()]
    for i, b in enumerate(even):
        for j in range(n.bit_length()):
            y = x._replace(gamma=changed(x.gamma, i, b ^ (1 << j)))
            code, three = inspect(y)
            assert len(three) == 3
            choices[i//half].add(frozenset(three))
            diff = [k for k, (a, c) in enumerate(zip(base, code)) if a != c]
            assert len(diff) == 1
            changed_bits.update(diff)
    assert len(changed_bits) == n*n.bit_length()
    assert all(len(family) == 1 for family in choices)
    a, b = (next(iter(family)) for family in choices)
    assert (len(five & a), len(five & b), len(a & b)) == (2, 2, 1)
    assert not five & a & b
    assert min(sum(v not in kept for kept in (a, b)) for v in five) == 1
    print("two halves", n, "pairwise overlaps 2 2 1, triple 0, forced printed bits",
          half*n.bit_length(), "of", len(base))


def boundaries():
    # One extra reader makes a red first step compatible with a blue answer.
    s = [1 ^ (v & 1) | ((v & 1) << 1) for v in range(4)]
    p = [v >> 1 for v in range(4)]
    assert {x: y for x, y in enumerate(s) if p[y] == x} == {0: 1, 1: 2}
    # For the same pair of cycles without a new colour coordinate, answers mix.
    x = Model(2, (0, 0), (0, 2, 1, 3), (0, 1))
    ans = answers(*x.records(), True)
    assert len(ans) == 5 and {v & 1 for v in ans} == {0, 1}
    # Three answers of either colour, with the same ordered arities.
    for sign in (0, 1):
        s = [(None, sign), (0 if sign else 2, 0), ZERO, ZERO, (None, 1)]
        p = [(1 if sign else 3, 0), ZERO, (3 if sign else 1, 0), ZERO, ZERO]
        ans = answers(s, p, True)
        assert len(ans) == 3 and {v & 1 for v in ans} == {sign}
    print("two-use reversal, mixed five and both colours at three checked")


if __name__ == "__main__":
    for width in range(1, 5):
        census(width)
    boundaries()
    for size in (2, 4, 8):
        two_blocks(size)

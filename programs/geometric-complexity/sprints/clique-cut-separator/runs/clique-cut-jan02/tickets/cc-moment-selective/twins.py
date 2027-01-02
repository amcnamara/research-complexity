"""Small exact checks for twins.md. A pattern is a bitset of nonfiller labels."""
from itertools import combinations, product
from math import comb


def bits(x):
    while x:
        yield (x & -x).bit_length()-1
        x &= x-1


def vector(x, n):
    out = 1 | (x << 1)
    for i, j in combinations(bits(x), 2):
        out |= 1 << (1+n+comb(j, 2)+i)
    return out


def binary_rank(rows):
    pivots = {}
    for v in rows:
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def tight(values):
    for m in range(1, 1 << len(values)):
        if m.bit_count() > 3:
            continue
        a = [values[i] for i in bits(m)]
        lights = [v for v in a if v]
        if (len(a) == 1 and not lights or len(a) == 2 and len(lights) < 2 or
                any(-v in lights for v in lights)):
            yield m


def patterns(values, b):
    h = len(values)
    initial = sum(1 << (j*h) for j in range(b))
    menu = list(tight(values))
    out = {initial}
    for i, j in combinations(range(b), 2):
        base = initial ^ (1 << (i*h)) ^ (1 << (j*h))
        for p, q in product(menu, repeat=2):
            out.add(base | (p << (i*h)) | (q << (j*h)))
    return out


def ranks():
    vals = [0, 0, 1, -1, 2, -2, 1]
    b = 4
    n = len(vals)*b
    data = patterns(vals, b)
    below = data | {x ^ (1 << i) for x in data for i in bits(x)}
    a = binary_rank(vector(x, n) for x in data)
    d = binary_rank(vector(x, n) for x in below)
    assert d == 1+n+comb(n, 2) and a == d-4*b
    return len(data), a, d


def zeros():
    vals = [0, 0, 1, -1, 2, -2, 1]
    h = len(vals)
    menu = patterns(vals, 2)
    actual = {s for s in range(1 << (2*h))
              if all(1 <= (s & v).bit_count() <= 2 for v in menu)}
    expected = set()
    for i in range(2):
        for a, b in product([0, 1], repeat=2):
            scores = {0: 1, 1: a, -1: 1-a, 2: b, -2: 1-b}
            expected.add(sum(scores[c] << (i*h+j) for j, c in enumerate(vals)))
    assert actual == expected
    return 1 << (2*h), len(actual)


def block_test():
    # Two markers, two reserve axes, and two pairs of special positions.
    vals = [0, 0, 1, -1, 2, -2, 0, 1, 1, 2]
    h, p = len(vals), 2
    n = h*2*p
    row = [[0]*n for _ in range(n)]

    def add(mask, w):
        for i, j in combinations(sorted(mask), 2):
            row[i][j] += w
            row[j][i] += w

    for mask in patterns(vals, 2*p):
        add(bits(mask), 1)

    def fill(target):
        # Each bank uses a tight completion with only reserve labels added.
        q = set()
        for i in range(2*p):
            chosen = {v % h for v in target if v//h == i}
            mask = next(a for a in tight(vals) if chosen <= set(bits(a))
                        and set(bits(a))-chosen <= set(range(6)))
            q.update(v+h*i for v in bits(mask))
        return q

    blocks = []
    changes = 0
    for group in range(p):
        for s, t in [(6, 7), (8, 9)]:
            i, j = 2*h*group+s, 2*h*group+t
            diff = row[i][j]-row[i][j+h]
            if diff:
                mask = fill([i, j+h if diff > 0 else j])
                add(mask, abs(diff))
                add([(v+h if (v//h) % 2 == 0 else v-h)
                     if v//(2*h) == group else v for v in mask], abs(diff))
                changes += 1
            assert len({row[i+a][j+b] for a, b in product([0, h], repeat=2)}) == 1
            blocks.append((i, j))

    def observe(word, named):
        a = [[16*val for val in r] for r in row]
        for (i, j), bit in zip(blocks, word):
            for v, w in product(range(2), repeat=2):
                sign = (2*bit-1) * (1 if v == w else -1)
                a[i+v*h][j+w*h] += sign
                a[j+w*h][i+v*h] += sign
        # Give the observer the entire touched pair of banks.
        colors = [i if i//(2*h) == named else (i//(2*h))*2*h + i % h
                  for i in range(n)]
        return tuple(tuple(sorted((colors[j], a[i][j])
                                  for j in range(n) if i != j)) for i in range(n))

    all_zero = (0,)*len(blocks)
    trials = 0
    for word in product([0, 1], repeat=len(blocks)):
        assert observe(word, None) == observe(all_zero, None)
        for group in range(p):
            only = tuple(v if j//2 == group else 0 for j, v in enumerate(word))
            assert observe(word, group) == observe(only, group)
            trials += 1
    return changes, trials


def polynomial():
    trials = 0
    for r in [3, 4, 7]:
        for u, v, x, y in product([0, 1], repeat=4):
            terms = [(2, 1, 1), (-2, u, 1), (-2, v, 1), (2, u, v)]
            for bit in [x, y]:
                terms += [(r, u, bit), (r, v, bit), (-r, 1, bit)]
            terms += [(r*(r-1), x, y)]
            for a, b in product(range(8), repeat=2):
                z = sum(c*s*t*(1 << l)*((2*((a >> l) & 1)-1) -
                                        (2*((b >> l) & 1)-1))
                        for c, s, t in terms for l in range(3))
                assert z == 2*(a-b)*(2*(1-u-v+u*v)+r*(u+v-1)*(x+y)+r*(r-1)*x*y)
                trials += 1
    return trials


if __name__ == "__main__":
    print("Patterns, rank at center, rank after deletion", ranks())
    print("Nonfiller assignments, tight assignments", zeros())
    print("Equalizations, transcript comparisons", block_test())
    print("Signed edge substitutions", polynomial())

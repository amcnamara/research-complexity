"""Small exhaustive controls for the two lifts. Uses no asymptotic code assumption."""
from collections import Counter
from itertools import combinations, product

DATA = range(4)
WORDS = range(1 << 12)
MASK = (1 << 4) - 1
PARTS = [tuple(a for a in DATA if m >> a & 1) for m in range(16)]
COLORS = [set((a & b).bit_count() % 2 for a, b in combinations(p, 2))
          for p in PARTS]


def sub(x, y):
    return x & y == x


def closure(f):
    return sum(1 << x for x in DATA if any(f >> u & 1 and sub(u, x) for u in DATA))


UP = [f for f in range(16) if closure(f) == f]


def multiply(a, b):
    # F4 in a basis 1,z with z^2 = z+1.
    return (a if b & 1 else 0) ^ ((a << 1) ^ (7 if a & 2 else 0) if b & 2 else 0)


def color(i, a, b):
    v = multiply(a, b)
    return (v & 1) | (((i + 1) << 1) if v & 2 else 0)


def reverse_level(y):
    # A fixed bubble sorting network. Save the forward comparator inputs,
    # then use only positive gates and constants for the reverse pass.
    wires = [y >> i & 1 for i in range(12)]
    trail = []
    for length in range(12, 1, -1):
        for i in range(length - 1):
            a, b = wires[i:i + 2]
            trail.append((i, a, b))
            wires[i:i + 2] = a | b, a & b
    assert wires == [int(i < y.bit_count()) for i in range(12)]
    neg = [int(i >= y.bit_count()) for i in range(12)]
    for i, a, b in reversed(trail):
        u, v = neg[i:i + 2]
        neg[i:i + 2] = u | (b & v), u | (a & v)
    assert all(bit == 1 - (y >> i & 1) for i, bit in enumerate(neg))


def banks():
    P, level, address, score = [], [], [], []
    for y in WORDS:
        reverse_level(y)
        labels = [(y >> (4 * i)) & 15 for i in range(3)]
        # A toy code of four repetition words, used only for support semantics.
        pure = all(m.bit_count() == 1 for m in labels)
        P.append(bool(all(labels) and (not pure or len(set(labels)) == 1)))
        choices = [COLORS[m] for m in labels]
        odd = {s for s in range(1, 4) for indices in combinations(range(3), s)
               if any(sum(z) % 2 for z in product(*(choices[i] for i in indices)))}
        level.append(sum(1 << x for x in DATA if any(3 - j in odd
                                                      for j in range(x.bit_count() + 1))))
        # Two changed positions above occupancy. All colors on any two
        # positions are tested separately in square().
        w = 0
        for i, m in enumerate(labels):
            if m.bit_count() == 2:
                w ^= color(i, *PARTS[m])
        score.append(w)
        address.append(sum(1 << x for x in DATA if y.bit_count() > 5 or
                           (y.bit_count() == 5 and w & 1 and sub(w >> 1, x))))
    assert all(value in UP for value in level + address)
    for y in WORDS:
        for i in range(12):
            z = y | (1 << i)
            assert P[y] <= P[z] and sub(level[y], level[z]) and sub(address[y], address[z])
    return P, level, address, score


def truth(P, bonuses):
    count = controls = total = 0
    for a, b, g in product(UP, repeat=3):
        f = a | (b & ~g)
        if not sub(a, b) or f not in UP:
            continue
        count += 1
        # An exact disjunction with one complete proof per B-true support.
        languages = [k for k in range(16) if sub(k, b) and a | closure(k) == f]
        assert b & ~g in languages
        controls += len(languages)
        js = set(map(closure, languages))
        for w in bonuses:
            for y in WORDS:
                A, B = (b & (a | w[y]), b) if P[y] else (0, 0)
                G = g & B
                F = A | (B & ~G)
                assert F == ((f | (b & w[y])) if P[y] else 0)
                assert F in UP and F & ~G == B & ~G and sub(F, B)
                # The two possible pointwise producer answers.
                assert ((MASK ^ G) & ~B) == (MASK ^ B)
                for j in js:
                    assert A | (j if P[y] else 0) == F
                if P[y] and y.bit_count() == 3:
                    assert (A, B, F) == (a, b, f)
                    # Every surviving proof of an exact B-hat producer needs
                    # the entire bank. Check all strict one-bit removals.
                    assert all(not P[y ^ (1 << i)] for i in range(12) if y >> i & 1)
                total += len(DATA)
    print("sources, languages, full inputs over both lifts", count, controls, total)


def tight(P, level, address, score):
    hits = Counter()
    for y in WORDS:
        widths = [((y >> i) & 15).bit_count() for i in (0, 4, 8)]
        if not P[y] or max(widths) > 2:
            continue
        for x in DATA:
            for name, w in [("strict", level), ("address", address)]:
                if name == "strict":
                    if widths.count(2) != 3 - x.bit_count() or not (level[y] >> x & 1):
                        continue
                elif y.bit_count() != 5 or score[y] != 2 * x + 1:
                    continue
                assert w[y] >> x & 1
                assert all(not (w[y] >> u & 1) for u in DATA if sub(u, x) and u != x)
                for i in range(12):
                    if y >> i & 1:
                        z = y ^ (1 << i)
                        assert not P[z] or not (w[z] >> x & 1)
                hits[name, x] += 1
    assert len(hits) == 8 and min(hits.values()) > 0
    # Failure if all thresholds equal 2. B=G=1 and A=f=0. A splice with
    # one old label may be true already after deleting that label.
    y = 0b0001_0011_1010  # odd (1,3), even (0,1), singleton
    assert P[y] and (level[y] & 2) and not (level[y] & 1)
    constant = MASK if level[y] & 2 else 0
    assert constant & 2 and constant & 1
    print("forced bank supports per data support", dict(sorted(hits.items())))


def square():
    symbols = list(product(DATA, repeat=2))
    counts = []
    for i, j in combinations(range(3), 2):
        rows = []
        colors = Counter()
        for a, b in symbols:
            row = []
            for c, d in symbols:
                w = color(i, a, c) ^ color(j, b, d)
                if a != c and b != d:
                    colors[w] += 1
                row.append(1 - 2 * (w & 1))
            rows.append(row)
        assert len(colors) == 8
        for a, b in product(range(16), repeat=2):
            assert sum(x * y for x, y in zip(rows[a], rows[b])) == (16 if a == b else 0)
        for mask in range(1, 8):
            effective = sum(any((mask & color(h, a, b)).bit_count() % 2
                                for a, b in product(DATA, repeat=2)) for h in (i, j))
            assert effective >= 1
            sign_sum = sum(v * (-1) ** (w & mask).bit_count() for w, v in colors.items())
            assert abs(sign_sum) <= 16 * 3**effective * 5**(2-effective)
        counts.append([colors[w] for w in range(8)])
    print("complete squares, counts by color", counts)


def margins():
    q = 1 << 256
    for t in range(3, 129):
        M = (1 << (2 * t)) * 3**(16*t) * 4**t
        assert M <= 1 << (30*t)
        k = t - t//4
        noise = q**t * ((1 << 128) + 1)**k * (q + 1)**(t-k)
        assert noise <= 1 << (417*t)
        assert (1 << (t+1+16*t)) < q**((t+3)//4)
        e = q**(2*t) // ((1 << (4*t-1)) * M**2)
        assert e >= 1 << (448*t)
        assert (e >> (t+1)) - noise >= 1 << (447*t-2)
        assert (1 << (447*t-2)) - (1 << t)*q**t >= 1 << (447*t-3)
        M0 = (1 << (2*t)) * 3**(32*t) * 4**t
        assert M0 <= 1 << (56*t)
        assert q**(2*t) // ((1 << (4*t-1))*M0**2) >= 1 << (396*t)
        assert q**t * ((1 << 128)+1)**t <= 1 << (385*t)
    print("integer margins for both lifts", 126)


if __name__ == "__main__":
    p, l, a, s = banks()
    truth(p, (l, a))
    tight(p, l, a, s)
    square()
    margins()

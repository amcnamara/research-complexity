"""Finite adverse controls. Standard library only. Run with python3 -B."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb
from random import Random


def submasks(x):
    y = x
    while True:
        yield y
        if not y:
            break
        y = (y - 1) & x


def mixture():
    # Every nonempty label set is given a different point-mass component.
    # Extremal for the extent to which endpoint weights can overlap.
    checked = 0
    for k in range(1, 5):
        words = 2**k
        for r in range(1, words + 1):
            w = (Fraction(1, 2**words) + Fraction(1, words * comb(words, r))) / 2
            assert w * 2 >= max(Fraction(1, 2**words), Fraction(1, words * comb(words, r)))
        labels = range(words)
        weight = 0
        for r in range(1, words + 1):
            for chosen in combinations(labels, r):
                w = (Fraction(1, 2**words) + Fraction(1, words * comb(words, r))) / 2
                weight += w
                path = chosen[::-1]
                assert all(i > j for i, j in zip(path, path[1:]))
                checked += 1
        assert 1 - weight == Fraction(1, 2**(words + 1))
    return checked


# Three consecutive vertices of the square of a cycle form a triangle.
# Crossing addresses are zero. The 4 usable stars per vertex have masks
# in consecutive nibbles, with other internal ports always disabled.
rows = tuple((1 << (x & 3)) | (16 << (x >> 1)) |
             (256 << ((x & 1) + 2 * (x >> 2))) for x in range(8))


@lru_cache(None)
def event(mask):
    return sum(1 << i for i, r in enumerate(rows) if mask & r == r)


@lru_cache(None)
def hull(mask):
    # Three different points in a binary square already span it.
    out = 0
    for j in (0, 4, 8):
        loc = (mask >> j) & 15
        out |= (15 if loc.bit_count() >= 3 else loc) << j
    return event(out)


def star_encoding():
    # Use a real 4-regular host for the exterior data and opposite signs.
    v = 100
    edges = [(i, (i+j) % v) for i in range(v) for j in (1, 2)]
    adj = [[e for e in edges if i in e] for i in range(v)]
    assert all(len(a) == 4 for a in adj)
    ext = [e for e in edges if min(e) >= 3]
    digits = 48 + 2 + 6
    assert len(ext) >= digits and 16 * v >= 32 * 48
    assert set(e for e in edges if max(e) < 3) == {(0, 1), (1, 2), (0, 2)}
    pairs = 0
    for code in range(64, 192):
        index, mode = code % 64, code // 64
        word = (index << 50) + (mode << 48) + (code**5 % 2**48)
        ones = {ext[i] for i in range(digits) if word >> i & 1}
        stars = [{e for e in a if e in ones} for a in adj]
        assert all((edge in stars[i]) == (edge in stars[j])
                   for edge in edges for i, j in [edge])
        for neg in (False, True):
            if neg:
                stars[0].add((0, 1))
            decoded = sum(1 << i for i, e in enumerate(ext[:digits]) if e in stars[e[0]])
            assert decoded == word
            assert (decoded >> 48 & 3) * 64 + (decoded >> 50) == code
            # A path from the charge to vertex zero supplies table offsets.
            # The only slope-one edge is (0,1) on the negative.
            covered = all(int((0, 1) in star) == int(i == 0)
                          for i, star in enumerate(stars))
            assert covered == neg
        pairs += 1
    return pairs


def affine():
    # All reference masks with a row, all submasks. The finite list used
    # for each top is every free pattern except the all-ones triple.
    # Every affine flat of codimension at most two is hit.
    tested = close = ignored = 0
    for z in range(4096):
        if not event(z):
            continue
        field = hull(z)
        assert field.bit_count() in (1, 2, 4, 8)
        hits = field & 127 if field.bit_count() == 8 else field
        for x in submasks(z):
            tested += 1
            loss = z.bit_count() - x.bit_count()
            assert hull(x) & ~field == 0
            if event(x):
                assert hull(x).bit_count() * 2**loss >= field.bit_count()
                if loss <= 2:
                    close += 1
                    assert hits & hull(x)
                elif not (hits & hull(x)):
                    ignored += 1
            if not hull(x):
                assert not hits & hull(x)
    assert ignored
    return tested, close, ignored


def concentrated():
    # Arbitrary correlations, atoms and ties. Iterate only over unions
    # of supported rows. Stripping other ports strictly improves (5).
    candidates = sorted({sum_set(t) for t in range(1, 256)})
    examples = list(product(range(2), repeat=8))[1:]
    examples += [(10**8, 1, 1, 1, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1, 1, 10**8)]
    rng = Random(4317)
    examples += [tuple(rng.randrange(16) for _ in rows) for _ in range(64)]
    compared = traps = 0
    for weights in examples:
        masses = [sum(w for i, w in enumerate(weights) if v >> i & 1)
                  for v in range(256)]
        for q in (1, 2, 4, 8):
            def score(x):
                return masses[event(x)]**q << (12 - x.bit_count())
            top = max(candidates, key=score)
            num = masses[event(top)]
            assert num**q << 12 >= sum(weights)**q
            for y in submasks(top):
                loss = top.bit_count() - y.bit_count()
                m = masses[event(y)]
                assert m**q << loss <= num**q
                compared += 1
                # Mode 00. All near positives have exactly the same word.
                if m:
                    hits = hull(top) & 127 if hull(top).bit_count() == 8 else hull(top)
                    if not hits & hull(y):
                        assert loss >= 3 and (m**q << 3) <= num**q
                        traps += 1
    assert traps
    return len(examples), len(candidates), compared, traps


def sum_set(t):
    out = 0
    for i, r in enumerate(rows):
        if t >> i & 1:
            out |= r
    return out


def grid():
    # Cell tests allow extra fictitious cells with either or both signs.
    # The upper estimates on levels must tolerate all those additions.
    rng = Random(9171)
    n, v, ports, local = 4, 16, 256, 8
    count = splits = 0
    for width in range(1, 8*n+1):
        for _ in range(12):
            table = {(i, v): 3 for i in range(n, 3*n)}
            for _ in range(37):
                p, w = rng.randrange(5*n), rng.randrange(ports+1)
                kind = rng.randrange(1, 4) if w >= v else 2
                table[p, w] = table.get((p, w), 0) | kind
            bottom = (rng.randrange(n), v + rng.randrange(local+1))
            root, top = (4*n, ports-local), (3*n, v+local)
            near = (3*n, v+local-2)
            for key, sign in [(bottom, 2), (root, 2), (top, 1), (near, 1)]:
                table[key] = table.get(key, 0) | sign
            level = {}
            for j, w in sorted(table):
                ans = 0
                for (i, t), prev in level.items():
                    if i > j or t > w:
                        continue
                    fee = 0
                    if table[i, t] & 1:
                        if table[j, w] & 2 and i < j:
                            fee = 1
                        if table[j, w] & 1:
                            fee = max(fee, width*w//ports - width*t//ports)
                    ans = max(ans, prev+fee)
                level[j, w] = ans
                assert ans <= j + max(0, width*w//ports - width*v//ports)
            last = max(level[z] for z in table if table[z] & 2)
            assert last < 16*n
            pad = (1 << last.bit_length()) - 1

            def label(z):
                return level[z] if level[z] < last else pad
            assert label(bottom) < label(near) <= label(top) < label(root)
            splits += label(near) < label(top)
            count += 1
    assert splits  # A plain drop can be possible despite (7).
    return count, splits


def online():
    # Abstract sampler test. Each context forbids exactly one of eight
    # row IDs. Enumerate all traces, including those chosen after seeing
    # the lists. A repeated ID in a list can cause a real miss.
    allowed = ((0, 0), (1, 3), (4, 0), (5, 6))
    schedules = wins = misses = 0
    for order in permutations(range(4)):
        for times in product(range(5), repeat=3):
            state = 0
            possible = list(product(*allowed))
            for i, block in enumerate(order):
                ext = sum(1 << j for j, time in enumerate(times) if time > i)
                forbidden = (ext + state + block) % 8
                pick = next((x for x in allowed[block] if x != forbidden), None)
                if pick is None:
                    misses += 1
                    assert block == 0
                    continue
                new = [v for v in possible if v[block] == pick]
                assert len(new)*2 >= len(possible)
                possible = new
                old = state
                state += pick + 1
                assert old < state
                wins += 1
            assert len(possible) >= 1
            schedules += 1
    return schedules, wins, misses


if __name__ == '__main__':
    for test in (mixture, star_encoding, affine, concentrated, grid, online):
        print(test.__name__, test())

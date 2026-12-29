"""Small truth tables and counts for one permission band. No external inputs."""

from itertools import combinations, product
from math import comb


def selection():
    count = 0
    for v in range(1, 11):
        p = 16 * v
        # A formal supply of interior padding with both margins.
        a, base, capacity = 5*p, p, 7*p
        for w in range(1, p+1):
            ranks = (p-v)//w + 1
            k = (ranks-1).bit_length()
            size = 1 << k
            always = a-base-v-w*(size-1)
            assert 0 <= always <= a-base-v <= capacity
            for weight in range(p+1):
                flags = [True]
                ones = always
                binary = p*(p+1) + 1
                digits = []
                for i in reversed(range(k)):
                    starts = [(2*j+1) << i for j in range(len(flags))]
                    digit = any(f and weight >= v+w*r and r < ranks
                                for f, r in zip(flags, starts))
                    inv = not digit
                    digits.append(digit)
                    ones += w*(1 << i)*inv
                    binary += 4*len(flags)-1
                    flags = [f and sign for f in flags for sign in (inv, digit)]
                    assert sum(flags) == 1
                assert binary <= p*(p+1)+1+4*(size-1)
                if weight >= v:
                    assert flags.index(True) == (weight-v)//w
                    assert base + weight + ones == a + ((weight-v) % w)
                else:
                    assert not any(digits)
                count += 1
    print("selector cases including below guard", count)


def affine_cycle():
    # Four binary sockets ordered left, right. All affine lists in F_2^2.
    lists = [i for i in range(16) if i.bit_count() != 3]
    odds = [i for i in range(16) if i.bit_count() % 2]
    rows = {tuple(1 << (x[j-1] + 2*x[j]) for j in range(4))
            for x in product(range(2), repeat=4)}
    matched = set()
    for co in product(odds, repeat=4):
        if all((co[j-1] & 12).bit_count() % 2 == (co[j] & 10).bit_count() % 2
               for j in range(4)):
            matched.add(co)

    def contains(word, family):
        return any(all(a & b == b for a, b in zip(word, support))
                   for support in family)

    count = 0
    for word in product(lists, repeat=4):
        assert contains(word, rows) == contains(word, matched)
        count += 1
    # The last socket may have a non-affine list. The used path imposes
    # parity one at the middle socket and has two permission leaves.
    projected = 0
    for x, y, pad in product(range(2), range(2), range(8)):
        word = (1+4*x, 6, 1+2*y, 1+2*pad)
        assert contains(word, matched) == bool(x or y)
        assert sum(m.bit_count() for m in word) == 5+x+y+pad.bit_count()
        projected += 1
    print("affine lists", count, "odd supports", len(matched), "free padding", projected)


def clipped():
    # Monotone truth tables on three bits. Use the full signed truth-table DNF
    # at each cleared-set state so that both signs genuinely occur.
    n = 3
    cube = range(1 << n)
    bits = [1 << i for i in range(n)]
    cases = tables = 0
    for desc in range(1 << (1 << n)):
        ok = {i for i in cube if (desc >> i) & 1}
        if any((i | b) not in ok for i in ok for b in bits):
            continue
        tables += 1
        for a in range(n+1):
            for c in range(a, n+1):
                for x in cube:
                    states = {}
                    for j in reversed(range(c-a+1)):
                        for clear_set in combinations(bits, j):
                            clear = sum(clear_set)
                            free = [i for i in bits if not i & clear]
                            w = (x & ~clear).bit_count()
                            upper = c-j
                            neg = {i: ((x & ~(clear | i)).bit_count() >= a
                                       if a == upper else states[clear | i])
                                   for i in free}
                            if a == upper and w == a:
                                assert all(neg[i] == (not (x & i)) for i in free)
                            on = any(not z & clear and
                                     all((x & i) if z & i else neg[i] for i in free)
                                     for z in ok)
                            states[clear] = w > upper or (w >= a and on)
                            assert states[clear] == (w > upper or
                                                     (w >= a and (x & ~clear) in ok))
                    cases += 1
    print("monotone tables", tables, "interval-input cases", cases)


def threshold(bits, d, spare, path):
    # Physical OR choices at the missing-position recurrence.
    p = len(bits)
    val = {(0, j): True for j in range(d+2)}
    for i in range(1, p+1):
        for j in range(d+2):
            val[i, j] = ((bits[i-1] and val[i-1, j]) or val.get((i-1, j-1), False))
    output = val[p, d] or (spare and val[p, d+1] and path)
    if sum(bits) == p-d and not spare:
        j = d
        deviations, required = set(), set()
        assert val[p, d]
        for i in range(p, 0, -1):
            if bits[i-1] and val[i-1, j]:
                required.add(i-1)
            else:
                deviations.add((i, j))
                j -= 1
                assert val[i-1, j]
        assert j == 0 and len(deviations) == d
        assert required == {i for i, b in enumerate(bits) if b}
        return output, frozenset(deviations)
    return output, None


def paths():
    legal = swaps = counts = patterns = 0
    for d, h in product(range(1, 4), (2, 3)):
        p = (d+1)*h
        groups = [range(i*h, (i+1)*h) for i in range(d+1)]
        cuts = list(product(*groups))
        g = d+2
        assert p >= g
        assert all(sum(i in cut for cut in cuts) == h**d for i in range(p))
        codes = set()
        for bits in product((False, True), repeat=p):
            path = any(all(bits[i] for i in group) for group in groups)
            assert path == all(any(bits[i] for i in cut) for cut in cuts)
            for spare in (False, True):
                out, code = threshold(bits, d, spare, path)
                assert out == (path and sum(bits) + spare >= p-d)
                if code is not None:
                    codes.add(code)
                for extra in (0, g):
                    gap = p - sum(bits) - spare - extra
                    if 0 <= gap <= d:
                        assert out == (extra == 0 and path)
                        legal += 1
            counts += 1
        assert len(codes) == comb(p, d)
        patterns += len(codes)
        for cut in cuts:
            for i in cut:
                before = [b == i or b not in cut for b in range(p)]
                after = [b not in cut for b in range(p)]
                assert sum(before) == 1 + sum(after) == p-d
                assert threshold(before, d, False, True)[0]
                assert not threshold(after, d, True, False)[0]
                swaps += 1
    print("path words", counts, "legal cases", legal, "swaps", swaps,
          "distinct deviation sets", patterns)


def counts():
    checked = 0
    for p in range(2, 10):
        for d in range(1, p):
            for u in range(1, d+1):
                for g in range(d+1, p+1):
                    upper = comb(g-1, u)*comb(p-u, d-u)
                    for size in range(g):
                        actual = sum(sum(i < size for i in req) >= u
                                     for req in combinations(range(p), d))
                        assert actual <= upper
                        if size == g-1 and u == d:
                            assert actual == upper
                        checked += 1
    print("partial cover counts", checked)


def whole_projection():
    # Two paths of two positions each, a spare and two unrelated padding bits.
    # Binary data predicate (x0 and x1) or x2. Try all nonempty intervals.
    checked = 0
    m, q = 3, 7
    for start in range(m+q+1):
        for end in range(start, m+q+1):
            allowed = [(l, max(0, start-l), min(m, end-l))
                       for l in range(q+1) if max(0, start-l) <= min(m, end-l)]
            assert len(allowed) <= m + end - start + 1
            for x in range(1 << m):
                data = (x & 3 == 3) or bool(x & 4)
                for y in range(1 << q):
                    j = y.bit_count()
                    if not start <= x.bit_count() + j <= end:
                        continue
                    path = (y & 3 == 3) or (y & 12 == 12)
                    mapped = any(j >= l and (x.bit_count() > hi or
                                             (x.bit_count() >= lo and data))
                                 for l, lo, hi in allowed)
                    assert (path and mapped) == (path and data)
                    checked += 1
    print("whole projection cases", checked)


if __name__ == "__main__":
    selection()
    affine_cycle()
    clipped()
    paths()
    counts()
    whole_projection()

"""Finite checks of the variable-rate reader, with exhaustive inverse images.

Small parameters use a chosen dilation. Tables can be arbitrary here.
All payloads of each parity have the same effect. The oracle for the
source uses positions, not the chosen target row or the gap equations.
"""
from collections import Counter
from itertools import combinations, product
from random import Random


def pack(late, L, threshold):
    b = len(late)
    assert len(set(late)) == b
    assert all(r // L < b for r in late)
    free = set(range(b))
    image, shift = {}, {}
    turns = 0
    for residue in range(L):
        waiting = {x for x, r in enumerate(late) if r % L == residue}
        while len(waiting) > threshold:
            def hits(h):
                return {x for x in waiting if (late[x] // L + h) % b in free}
            h = max(range(b), key=lambda i: len(hits(i)))
            chosen = hits(h)
            assert len(chosen)*b >= len(waiting)*len(free)
            for x in chosen:
                place = (late[x] // L + h) % b
                free.remove(place)
                image[x] = place
                shift[x] = place - late[x] // L
                assert shift[x] in (h, h-b)
            waiting -= chosen
            turns += 1
    assert len(free) <= L * threshold
    image.update(zip(sorted(set(range(b))-image.keys()), sorted(free)))
    assert set(image.values()) == set(range(b))
    return image, shift, turns


def limits():
    # One positive and two negatives. A label can see either column only.
    old = (1, 0, 1)
    check = (0, 0, 1)
    target = (1, 0, 0)
    tests = {tuple(f[i] for i in v)
             for f in product(range(2), repeat=2) for v in (old, check)}
    def risk(starts):
        return max(sum(op[i] != bit for op in starts)
                   for i, bit in enumerate(target))
    assert all(sum(a != b for a, b in zip(op, target)) >= 1 for op in tests)
    assert [min(map(risk, product(tests, repeat=s))) for s in (3, 4)] == [1, 2]
    print("one observation", len(tests), "distinct responses")


def trial(m, c, L, red, late, seed, adjacent=False):
    gen = Random(seed)
    N = 5*m+4*c
    margin = (N+L-1)//L
    answer = [[gen.randrange(2) for _ in range(c)] for _ in range(m)]
    # Changing column zero on the red rows creates a direct branch.
    new = [row.copy() for row in answer]
    for row in new[:red]:
        row[0] ^= 1
    early = [(u, cp) for u in range(2*c) for cp in range(2)
             if not (u < 2*late and cp == 1)]
    gen.shuffle(early)
    labels = list(range(2*m))
    gen.shuffle(labels)
    if adjacent:
        rest = [x for x in labels for _ in range(2)] + [None]*m
    else:
        rest = labels*2 + [None]*m
        gen.shuffle(rest)
    col = early + [None]*len(rest) + [(u, 1) for u in range(2*late)]
    positions = {x: tuple(i+len(early) for i, y in enumerate(rest) if y == x)
                 for x in labels}
    def ok(table, row, signed):
        return table[row//2][signed//2] == ((row & 1) ^ (signed & 1))
    def after(signed):
        return 1 + col.index((signed, 1)) if signed < 2*late else (
            1 + max(col.index((signed, 0)), col.index((signed, 1))))
    def source(signed):
        # All accepting row positions for this column with payload zero.
        return {pr for row, pr in positions.items() if ok(answer, row, signed)}
    positives = [source(s) for s in range(2*c)]
    blue = sorted(range(2*red, 2*m), key=positions.get)
    b = len(blue)
    image, shift, turns = pack([positions[x][1] for x in blue], L, 1)
    out = Counter(turns=turns, layouts=1, unpacked=b-len(shift))
    for J, row in enumerate(list(range(2*red)) + blue):
        j = J-2*red
        t = image[j] if j >= 0 else None
        T = 2*red + t if j >= 0 else J
        p, r = positions[row]
        direct = (j not in shift or j >= b-margin or
                  t < margin or t >= b-margin)
        if not direct:
            out['timed rows'] += 1
        for u, par in product(range(2*c), range(2)):
            s = u ^ par
            want = ok(new, row, s)
            real = (2*m-1-J+u, 2*c-1-u+T, 2*m-1-T)
            expected = {real} if want else set()
            out["prefixes"] += 1
            if direct:
                assert ok(new, row, s) == want
                continue
            if after(s) > p:
                out["late stored"] += 1
                if not want:
                    continue
                s = next(v for v in range(2*c)
                         if after(v) <= p and ok(answer, row, v))
            P, h, rho = after(s), shift[j], r % L
            common = (L*(2*c-1-u+2*red+h)+p+1-rho, L*(b-1-h)-N+1+rho)
            sets = []
            for rate in range(L, L+4):
                scales = (rate, L, L)
                excess = (rate*(b-1-j+u)-p+P, *common)
                # D and R depend only on first-hit data.
                skip = tuple(-(-x//d) for x, d in zip(excess, scales))
                rem = tuple(-x % d for x, d in zip(excess, scales))
                assert min(skip) >= 0
                def simulation(gaps):
                    if any(x < y for x, y in zip(gaps, skip)):
                        return False
                    a, e, f = [d*(g-D)+R for d, g, D, R
                               in zip(scales, gaps, skip, rem)]
                    first = P+a
                    last = first+1+e
                    return last+1+f == N and (first, last) in positives[s]
                assert simulation(real) == want
                # Invert every possible accepting source word of weight four.
                accepted = set()
                for x, y in positives[s]:
                    required = (x-P, y-x-1, N-y-1)
                    if min(required) < 0:
                        continue
                    if any(v % d != R for v, d, R in zip(required, scales, rem)):
                        continue
                    g = tuple(v//d+D for v, d, D in zip(required, scales, skip))
                    assert simulation(g)
                    accepted.add(g)
                assert expected <= accepted
                sets.append(accepted)
                out['false positives'] += len(accepted-expected)
                out['wrong length'] += sum(sum(g) != sum(real) for g in accepted)
                out['accepting triples'] += len(accepted)
                for i in range(3):
                    for ds in (-1, 1, 7, 10**30):
                        changed = list(real)
                        changed[i] += ds
                        if changed[i] >= 0:
                            assert simulation(changed) == (tuple(changed) in accepted)
                            out['mutations'] += 1
            for a, bset in combinations(sets, 2):
                assert a & bset == expected
                out['intersections'] += 1
    return out


if __name__ == "__main__":
    limits()
    counts = Counter()
    for seed in range(24):
        counts.update(trial(32, 4, 11, seed % 5, seed % 2, seed, seed % 4 == 0))
        counts.update(trial(80, 4, 8, 4, seed % 2, seed+100, seed % 4 == 1))
    assert all(counts[field] for field in (
        "timed rows", "unpacked", "late stored", "wrong length", "intersections"))
    print(dict(counts))

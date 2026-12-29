"""Two steps per preparation. Adapted from l3-shared-amplification/trace.py.
The rank and span in the driver are for fault injection and assertions only.
The operations on stored data use no truth vectors.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations

# The base tape is a,b,a+b,a,b,a+b,a,b.
cols = (109, 109, 182, 182, 109, 182)
target = 219
names = (0,) + tuple(1 << i for i in range(8))
extra = (1, 2, 4)
P = tuple(permutations(extra))
forms = (1, 2, 3, 1, 2, 3)
aux = 1 << 12
stripes = 15 << 8
cnt = Counter()


def zone(r, k=0):
    return ((1 << (r+2+k))-1) & ~((1 << max(0, r-2))-1)


def store(j, r, k, y):
    bits = sum((((y >> (2*i)) & forms[j]).bit_count() % 2) << (8+i) for i in range(4))
    return y & zone(r, k) | bits


def truth(j, r, k, W):
    projection = sum(P[j][:r])
    return {(e, h): frozenset(store(j, r, k, y) | aux*z
                              for y in W for z in (0, 1) if not ((y ^ e*z ^ h) & projection))
            for e in extra for h in names}


def label(j, r, row):
    # Two consecutive tape coordinates suffice on this fixture.
    v = ((row >> r) & 3) | (4 if row & aux else 0)
    return sum(a for i, a in enumerate(P[j]) if v & (1 << i))


@lru_cache(None)
def add(x, y):
    return frozenset(u ^ v for u in x for v in y)


@lru_cache(None)
def affine(x, y):
    pts = add(x, y)
    if not pts:
        return pts
    # Positive form tests for membership in the affine hull.
    required = tuple({(w & a).bit_count() % 2 for w in pts} for a in range(16))
    return frozenset(w for w in range(16) if all((w & a).bit_count() % 2 in values
                                                 for a, values in enumerate(required)))


def lookup(tab, e, rhs, op=add):
    rows = tab[e, 0]
    for bit in names[1:]:
        if bit & rhs:
            rows = op(rows, tab[e, bit])
    return rows


def member(tab, r, value):
    return any(row & (zone(r) | aux) == value & zone(r)
               for e in extra for row in lookup(tab, e, value))


@lru_cache(None)
def recover(answers, coord):
    out = 0
    for x in range(4):
        if sum(bool(ans & (1 << ((f & x).bit_count() % 2)))
               for f, ans in zip(forms, answers)) >= 5:
            out |= 1 << (x >> coord & 1)
    return out


def project(states, j, w, r, block, inactive, incomplete):
    if (w, r) not in states or inactive:
        cnt["no slot"] += 1
        return None

    def flags(rows):
        for row in rows:
            # Missing a coordinate of the full record suppresses both flags.
            # Use a different deletion pattern per sender and label.
            key = label(j, r, row)
            if incomplete and key % 2 == j % 2:
                cnt["incomplete"] += 1
                continue
            yield key*2 + ((row >> (8+block)) & 1)

    return {idx: frozenset(flags(rows)) for idx, rows in states[w, r].items()}


def prepare(banks, dest, w, r, fault, wrong, op):
    old = banks[dest][w, r]
    first, phase = divmod(r+2, 2)
    if phase:
        cnt["unaligned"] += 1
    tables = {(j, b): project(states, j, w, r, first+b,
                              wrong and j == (fault+1) % 6, wrong and j == (fault+2) % 6)
              for j, states in enumerate(banks) if j != fault for b in range(2)}

    @lru_cache(None)
    def ask(q, edge, b):
        answers = []
        for j in range(6):
            if j == fault:
                answers.append(3)
                continue
            tab = tables[j, b]
            flags = wrong_flags = 0
            if tab is not None:
                key = label(j, r, edge)  # sender, with zero auxiliary
                for e in extra:
                    for word in lookup(tab, e, q, op):
                        if word >> 1 == key:
                            flags |= 1 << (word & 1)
                        if word >> 1 == label(dest, r, edge) != key:
                            cnt["wrong-key contributions"] += 1
                            wrong_flags |= 1 << (word & 1)
            if not wrong:
                assert flags in (1, 2)
                if wrong_flags & ~flags:
                    cnt["wrong value at true state"] += 1
            answers.append(flags)
        cnt["group reads"] += 1
        return tuple(recover(tuple(answers), c) for c in (0, 1))

    out = {}
    for (e, h), rows in old.items():
        extended = set()
        for row in rows:
            edge = row & zone(r)
            q = ((h ^ (e if row & aux else 0)) & ~zone(r)) | edge
            both = ask(q, edge, 0) + ask(q, edge, 1)
            pair = both[phase:phase+2]
            assert 3 not in pair
            if all(pair):
                extended.add(row | ((pair[0] >> 1) << (r+2)) | ((pair[1] >> 1) << (r+3)))
            else:
                assert wrong
                cnt["incomplete strips"] += 1
        out[e, h] = frozenset(extended)
    return out


def move(tab, j, r, k, column):
    new = {(e, h): set() for e in extra for h in names}
    for e in extra:
        for z in (0, 1):
            for bit in (0, 1):
                for old in extra:
                    correction = lookup(tab, old, bit*column ^ e*z)
                    for h in names:
                        for row in add(tab[old, h], correction):
                            if row & aux:
                                continue
                            if (row ^ bit*column ^ e*z ^ h) & P[j][r]:
                                continue
                            updated = (row ^ store(j, r+1, k-1, bit*column)) & (zone(r+1, k-1) | stripes)
                            new[e, h].add(updated | z*aux)
    return new


def check_table(j, r, k, tab, W, required):
    ideal = truth(j, r, k, W)
    for key, rows in ideal.items():
        assert len({label(j, r, row) for row in rows}) == len(rows)
        assert tab[key] <= rows
    if required:
        assert tab == ideal
    cnt["table checks"] += 1


def replay(mask, fault, op):
    banks = [{(0, 0): truth(j, 0, 0, {0})} if j != fault else {} for j in range(6)]
    W, x, rho = {0}, 0, 0
    for i, column in enumerate(cols):
        k = 2-(i % 2)
        if k == 2:
            fresh = []
            for j, states in enumerate(banks):
                new = {}
                for w, r in states:
                    required = (w, r) == (x, rho)
                    ext = prepare(banks, j, w, r, fault, not required, op)
                    check_table(j, r, k, ext, W, required)
                    new[w, r] = ext
                fresh.append(new)
            banks = fresh
        bit = (mask >> i) & 1
        x += bit
        tail = (mask >> (i+1)).bit_count()
        if bit:
            W |= {y ^ column for y in W}
        rho = len(W).bit_length()-1

        def live(w):
            return w <= x and tail >= 2-w

        next_banks = []
        for j, states in enumerate(banks):
            new = {}
            next_banks.append(new)
            if j == fault:
                continue

            def join(key, tab):
                dst = new.setdefault(key, {h: set() for h in tab})
                for h in tab:
                    dst[h].update(tab[h])

            for (w, r), tab in states.items():
                shrunk = {h: {y & (zone(r, k-1) | stripes | aux) for y in rows}
                          for h, rows in tab.items()}
                if live(w):
                    join((w, r), shrunk)
                if bit and live(w+1):
                    if member(tab, r, column):
                        join((w+1, r), shrunk)
                    join((w+1, r+1), move(tab, j, r, k, column))
            for (w, r), raw in list(new.items()):
                if not any(all(raw[e, h] for h in names) for e in extra):
                    del new[w, r]
                    cnt["blocked"] += 1
                    continue
                tab = {h: frozenset(v) for h, v in raw.items()}
                new[w, r] = tab
                assert 0 <= x-w < 2 and rho <= r+x-w and r <= rho+1
                check_table(j, r, k-1, tab, W, (w, r) == (x, rho))
                if r != rho:
                    cnt["rank low" if r < rho else "rank high"] += 1
            assert (x, rho) in new
        banks = next_banks
    for j, states in enumerate(banks):
        if j != fault:
            assert any(member(tab, r, target) for (_, r), tab in states.items()) == (target in W)
    cnt["hits" if target in W else "misses"] += 1


for operation in (add, affine):
    cnt.clear()
    for word in range(64):
        if word.bit_count() in (2, 3):
            for bad in range(6):
                replay(word, bad, operation)
    print(operation.__name__, dict(cnt), flush=True)
    assert all(cnt[key] for key in ("rank low", "rank high", "blocked", "incomplete strips",
                                     "wrong value at true state", "unaligned", "hits", "misses"))

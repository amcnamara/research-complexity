"""Finite adverse checks of the three ways of moving a coded observation.

The instance has one early equation, two changing equations, a four-bit
boundary and two auxiliary bits. Label compression and omissions coexist.
Hidden vectors occur only in the fixture, comparisons and fault injection.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

counts = Counter()
NAMES = (0, 1, 2, 4, 8, 16, 32, 64, 128)
# Bits 1 through 4 are the boundary, bit 5 is the fresh bit.
BASIS = (7, 11, 13, 14)
PAIRS = tuple(combinations(BASIS, 2))
CODE = (1, 3, 2, 2, 3, 1)


def dot(x, y):
    return (x & y).bit_count() & 1


def evaluate(forms, x):
    return sum(dot(a, x) << i for i, a in enumerate(forms))


def window(z):
    return (z >> 1) & 15


def checks(pair, z):
    return (z & 1) | (evaluate(pair, window(z)) << 1)


def image(x):
    return evaluate((1, 2, 4, 8, 14, 11, 14, 7), x)


def symbol(sender, z):
    return dot(CODE[sender], z >> 4)


@lru_cache(None)
def setup(pair):
    # Dense fixed bases, chosen for coverage on the rank-three case.
    for a, b in combinations([i for i in range(256) if i.bit_count() >= 5], 2):
        extra = (0, a, b, a ^ b)
        if len({checks(pair, image(x) ^ c) for x in range(8) for c in extra}) == 8:
            break
    else:
        raise AssertionError
    ker = [window(image(x)) | (z << 4) for x in range(16) for z in range(4)
           if not checks(pair, image(x) ^ extra[z])]
    for forms in combinations([i for i in range(64) if i.bit_count() >= 3], 3):
        if len(set(evaluate(forms, v) for v in ker)) == len(ker) == 8:
            return extra, tuple(evaluate(forms, v) for v in range(64))
    raise AssertionError


def fixture(pair, rank):
    extra, addr = setup(pair)
    ideal = {n: {} for n in NAMES}
    for n in NAMES:
        for x in range(1 << rank):
            y = image(x)
            for z in range(4):
                if not checks(pair, y ^ extra[z] ^ n):
                    short = window(y) | (z << 4)
                    assert addr[short] not in ideal[n]
                    ideal[n][addr[short]] = (short, y)
    return ideal


def observe(ideal, sender, mode):
    def keep(n, k, v, y):
        if mode == 'thin':
            if n == 0:
                return k == 0
            return (n + 5*k + 3*v + y + sender) % 4 != 0
        if mode == 'silent':
            return False
        return True
    return {n: frozenset((k, v | (symbol(sender, y) << 6))
                         for k, (v, y) in cells.items() if keep(n, k, v, y))
            for n, cells in ideal.items()}


@lru_cache(None)
def hull(words, width):
    # Every homogeneous linear test must permit the candidate's value.
    forms = range(1 << width)
    rules = [(m, {dot(m, w) for w in words}) for m in forms]
    return frozenset(w for w in forms if all(dot(m, w) in vals for m, vals in rules))


@lru_cache(None)
def add(a, b, affine):
    sums = frozenset((k ^ l, v ^ w) for k, v in a for l, w in b)
    if not affine:
        return sums
    present = hull(frozenset(k for k, _ in sums), 3)
    fields = [hull(frozenset(k + (((v >> i) & 1) << 3) for k, v in sums), 4)
              for i in range(7)]
    for field in fields:
        assert len(field) == len(present) and {w & 7 for w in field} == present
    result = frozenset((k, sum(((k | 8) in field) << i for i, field in enumerate(fields)))
                       for k in present)
    assert sums <= result
    counts['hull_strict'] += int(sums != result)
    return result


def dense(tab, rhs, affine):
    row = tab[0]
    for u in NAMES[1:]:
        if u & rhs:
            row = add(row, tab[u], affine)
    return row


def path(src, dst):
    # A fixed detour makes even a self request change systems.
    now = set(src)
    for end in (set(PAIRS[(PAIRS.index(src) + 3) % 6]), set(dst)):
        if now == end:
            yield tuple(sorted(now))
        for out, new in zip(sorted(now - end), sorted(end - now)):
            now = (now - {out}) | {new}
            yield tuple(sorted(now))


@lru_cache(None)
def routes(old, new):
    # Fixed over all names, guesses, ranks and omissions. This is a test
    # fixture for the conditional separation guarantee, not a tail estimate.
    past, future = setup(old)[1], setup(new)[1]
    diffs = [window(image(x)) for x in range(1, 16)
             if not checks(old, image(x)) and not checks(new, image(x))]
    good, bad = [], []
    for forms in product(range(1, 8), repeat=3):
        mix = tuple(evaluate(forms, u) for u in range(8))
        if len(set(mix)) < 8:
            continue
        # Old numbering stays fixed. Replace the low digits first.
        merges = any((past[v] & (7 ^ mask)) == (mix[future[v]] & mask)
                     for mask in (1, 3) for v in diffs)
        (bad if merges else good).append(mix)
    return good[0], good[-1], (bad or good)[0]


@lru_cache(None)
def route(branch, mix):
    # Each cell has ten positive pairs, seven data and three carried digits.
    cells = {}
    for source, target, data in branch:
        assert source not in cells
        value = data | (mix[target] << 7)
        cells[source] = value | ((1023 ^ value) << 10)
    for digit in range(3):
        nxt = {}
        for key, flags in cells.items():
            for bit in (0, 1):
                if flags & (1 << (7 + digit + 10 * (1 - bit))):
                    dest = (key & ~(1 << digit)) | (bit << digit)
                    nxt[dest] = nxt.get(dest, 0) | flags
        cells = nxt
    return tuple(cells.get(k, 0) for k in mix)


def protected(branch, old, new):
    if not branch:
        return set()
    result = set()
    branch = frozenset(branch)
    for label, (a, b, c) in enumerate(zip(*(route(branch, m) for m in routes(old, new)))):
        # Forget the differently mixed digits before comparing.
        mask = 127 | (127 << 10)
        assert a & mask == b & mask
        flags = (a & b) | (a & c) | (b & c)
        counts['damaged_cells'] += (a & mask) != (c & mask)
        if flags:
            assert (flags & 127) ^ ((flags >> 10) & 127) == 127
            result.add((label, flags & 127))
    assert result == {(k, v) for _, k, v in branch}
    return result


def translate(tab, old, new, affine):
    e, addr = setup(new)
    result = {n: set() for n in NAMES}
    if old == new:
        added, u = 0, 0
    else:
        added, = set(new) - set(old)
        dropped, = set(old) - set(new)
        common, = set(old) & set(new)
        u = next(i for i in range(16) if dot(dropped, i) and not dot(common, i)) << 1
    for c in range(4):
        for tweak in ((0, u) if u else (0,)):
            correction = dense(tab, e[c] ^ tweak, affine)
            for n in NAMES:
                branch = []
                for i, v in add(tab[n], correction, affine):
                    if v & 48 or dot(added, (v & 15) ^ window(e[c] ^ n)):
                        continue
                    w = v | (c << 4)
                    branch.append((i, addr[w & 63], w))
                if affine:
                    result[n].update(protected(branch, old, new))
                else:
                    result[n].update((k, v) for _, k, v in branch)
    return {n: frozenset(cells) for n, cells in result.items()}


def direct(tab, extra, name, val):
    z, edge = val >> 4, val & 15
    row = tab[name]
    for i in (1, 2):
        if i & z:
            row = add(row, dense(tab, extra[i], False), False)
    patch = (window(extra[z] ^ name) ^ edge) << 1
    for unit in NAMES[1:]:
        if unit & patch:
            row = add(row, tab[unit], False)
    # Count contradictions if the sender's auxiliary test is suppressed.
    reduced = {v >> 6 for _, v in row if (v & 15) == edge}
    answer = {v >> 6 for _, v in row if (v & 63) == edge}
    return answer, reduced


def audit(rank, mode):
    exact = mode == 'full' and rank == 3
    ideals = [fixture(pair, rank) for pair in PAIRS]
    for r, dst in enumerate(PAIRS):
        extra, _ = setup(dst)
        queries = {(n, k): (v, y) for n, row in ideals[r].items()
                   for k, (v, y) in row.items()}
        responses = {key: [[], [], []] for key in queries}
        for sender, src in enumerate(PAIRS):
            flavor = 'silent' if mode == 'thin' and sender == (r + 1) % 6 else mode
            original = observe(ideals[sender], sender, flavor)
            converted = []
            for affine in [False, True]:
                tab, prev = original, src
                for pair in path(src, dst):
                    tab = translate(tab, prev, pair, affine)
                    prev = pair
                    allowed = observe(ideals[PAIRS.index(pair)], sender, 'full')
                    for name in NAMES:
                        assert tab[name] <= allowed[name]
                        if exact:
                            assert tab[name] == allowed[name]
                        counts['stage_tables'] += 1
                converted.append(tab)
            for (n, k), (v, y) in queries.items():
                word = {symbol(sender, y)}
                scalar, lax = direct(original, extra, n, v)
                counts['bad_aux_omissions'] += bool(lax - word)
                counts['wrong_old_address'] += any(i == k and (w >> 6) not in word
                                                  for i, w in original[n])
                ans = [scalar, *({w >> 6 for i, w in t[n] if i == k} for t in converted)]
                for channel, reply in enumerate(ans):
                    counts['responses'] += 1
                    assert reply <= word and (not exact or reply == word)
                    counts['silent'] += not reply
                    responses[n, k][channel].append(reply)
        for key, channels in responses.items():
            y = queries[key][1]
            for replies in channels:
                assert len(replies) == 6
                for i in range(6):
                    for fault in [set(), {0}, {1}, {0, 1}]:
                        damaged = list(replies)
                        damaged[i] = fault
                        recovered = {x for x in range(4)
                                     if sum(dot(c, x) in w for c, w in zip(CODE, damaged)) >= 5}
                        truth = {(y >> 4) & 3}
                        assert recovered <= truth and (not exact or recovered == truth)
                        counts['decoder_trials'] += 1
                        counts['decoder_empty'] += not recovered


if __name__ == '__main__':
    for size in (2, 3, 4):
        for state in ('full', 'thin'):
            audit(size, state)
    for key in ('hull_strict', 'damaged_cells', 'bad_aux_omissions', 'wrong_old_address', 'decoder_empty'):
        assert counts[key] > 0, (key, counts)
    print('Cross-projection controls', dict(sorted(counts.items())))

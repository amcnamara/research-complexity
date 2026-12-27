"""Finite controls for the penultimate cut. Run with Python 3 and assertions."""
from itertools import combinations, groupby, product
from math import prod


def ceil_log(n):
    return (n - 1).bit_length()


def cube_root(n):
    x = 0
    for i in reversed(range((n.bit_length() + 2) // 3)):
        value = x + (1 << i)
        if value**3 <= n:
            x = value
    return x


def budgets():
    """Stress rounding near jumps, without constructing exponential tables."""
    checks = active = 0
    for e, d in product((12, 15, 20, 25, 32, 45, 64, 512, 4096), (-1, 0, 1)):
        n = (1 << e) + d
        ell = ceil_log(n)
        lo, hi = 256 * n * ell, n * n
        start, stop = cube_root(ell), cube_root(n // 256)
        tests = {lo, hi}
        for k in (start + 1, 16, (start + stop) // 2, stop):
            tests.update(256 * n * k**3 + j for j in (-1, 0, 1))
        for size in tests:
            if not lo <= size <= hi:
                continue
            k = cube_root(size // (256 * n))
            assert 256 * n * k**3 <= size < 256 * n * (k + 1)**3
            f, j = ceil_log((n*k + ell - 1) // ell), ceil_log(k * ell)
            a, q, t = 1 << f, 1 << j, 1 << (f+j)
            assert ell <= 2*f <= 4*ell and j <= 2*ell and n - f - j > j
            assert n*k*k <= t < 4*n*k*k
            assert n*k <= 2*f*a and f*k <= 2*j*q
            w = (ell+1)//2
            groups = (q+w-1)//w
            gates = (14*(n*f + f*j) + 2*(t+q) + f + 2*j + 2
                     + (groups << w) + t*(groups+2))
            assert 2*gates < size and gates + n + 3 <= size
            checks += 1
            if k >= 16:
                h = (k//8)*t//2
                assert 65536*h >= size
                active += 1
    print(f"Budget samples {checks}, including {active} with k >= 16")


def mul(x, y, polynomial):
    high = 1 << (polynomial.bit_length() - 1)
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        if x & high:
            x ^= polynomial
        y >>= 1
    return z


def projection(u, x, y):
    v = (u & 7) ^ mul(u >> 3, x, 0b1011)
    return (v & 3) ^ mul(v >> 2, y, 0b111)


def small_fields():
    """Independent toy instance over GF(8), GF(4), outside the size regime."""
    chunks = [{(x, y, projection(u, x, y)) for x in range(8) for y in range(4)}
              for u in range(64)]
    overlap = max(len(a & b) for a, b in combinations(chunks, 2))
    minimum = min(len(a | b | c) for a, b, c in combinations(chunks, 3))
    last = (7, 3, projection(63, 7, 3))
    copies = sum(last in a for a in chunks[:-1])
    assert overlap <= 4 + 7 and minimum >= 96 - 3*overlap and copies == 15
    print(f"Toy fields: maximum pair overlap {overlap}, minimum triple union "
          f"{minimum}, earlier copies of last {copies}")


# A toy language. Source words repeat a six-bit seed, then a guard and a
# duplicate of bit zero. YES also permits the opposite last bit.
M = 6
GUARD = 2*M
SEEDS = list(product((0, 1), repeat=M))
SOURCE = {s+s+(0, s[0]) for s in SEEDS}
YES = SOURCE | {x[:-1]+(1-x[-1],) for x in SOURCE}


def sweep(word, erase=True):
    """Only the prefix. The control uses flags on the current cell.
    A cell contains static left/right flags and background, plus two tracks.
    A lookahead writes on one cell before advancing on its right neighbor.
    """
    initial = {i: (i == -1, i == GUARD-1, i % 2, i % 2, 0)
               for i in range(-3, GUARD)}
    tape = initial.copy()
    state, pos, cur = 'look', -1, 0
    trace = []
    while state != 'cut':
        bit = word[cur]
        old = tape[pos]
        left, right, base, data, preview = old
        start = state, pos, cur
        site = pos
        if state == 'look':
            preview = bit
            state, pos = 'put', pos+1
        elif state == 'put' and bit:
            state = 'delay'
        elif state in ('put', 'delay'):
            data = base ^ bit
            state, cur = ('return' if right else 'look'), cur+1
        else:
            assert state == 'return'
            if erase:
                data, preview = base, 0
            pos -= 1
            if left:
                state, cur = 'cut', cur+1
        tape[site] = left, right, base, data, preview
        end = state, pos, cur
        trace.append((start, end, old, tape[site]))
    assert cur == len(word)-1 and pos == -2
    assert sum(a[1] != b[1] for a, b, _, _ in trace) == 2*GUARD+1
    if erase:
        assert tape == initial
    visits = [(region, tuple(steps)) for region, steps in
              groupby(trace, key=lambda step: step[0][1]//3)]
    return word, visits, tape


def record(run, region, *, letters=True, endpoint=True):
    word, visits, tape = run

    def port(p):
        return (*p, word[p[2]]) if letters else p

    ports = tuple((port(v[0][0]), port(v[-1][1])) for i, v in visits if i == region)
    final = tuple(tape[i] for i in range(3*region, 3*region+3)) if endpoint else ()
    return word[-1], ports, final


def splice(ref, donors):
    word, visits, _ = ref
    # All test paths have the same order of tiles, with variable step counts.
    steps = [step for k, (region, _) in enumerate(visits)
             for step in donors.get(region, ref)[1][k][1]]
    mixed = tuple(donors.get(a[1]//3, ref)[0][a[2]]
                  for a, b, _, _ in steps if b[2] > a[2]) + (word[-1],)
    return mixed, steps


def flatten(run):
    return [step for _, visit in run[1] for step in visit]


def exchanges():
    runs = [sweep(x) for x in sorted(SOURCE)]
    trials = varied = conflicts = 0
    for ref in runs:
        regions = range(GUARD//3)
        choices = []
        for region in regions:
            tag = record(ref, region)
            by_data = {run[0][3*region:3*region+3]: run for run in runs
                       if record(run, region) == tag}
            choices.append(list(by_data.values()))
        distinct = set()
        for selected in product(*choices):
            mixed, steps = splice(ref, dict(zip(regions, selected)))
            flipped = mixed[:-1] + (1-mixed[-1],)
            replay = sweep(flipped)
            assert steps == flatten(replay) and replay[2] == ref[2]
            assert flipped not in SOURCE
            conflicts += flipped not in YES
            varied += len(steps) != len(flatten(ref))
            trials += 1
            distinct.add(mixed)
        assert len(distinct) == prod(map(len, choices))
    assert varied and conflicts
    print(f"Restoring sweep: {trials} exchanges, {varied} changed durations, "
          f"{conflicts} NO completions with signal zero")


def omissions():
    x = (0,) * (GUARD+2)
    for erase, field, i in ((True, 'letters', 3), (False, 'endpoint', 4)):
        y = tuple(int(j in (i, i+M)) for j in range(GUARD+2))
        assert x in SOURCE and y in SOURCE
        ref, donor = sweep(x, erase), sweep(y, erase)
        assert record(ref, 1) != record(donor, 1)
        assert record(ref, 1, **{field: False}) == record(donor, 1, **{field: False})
        mixed, steps = splice(ref, {1: donor})
        actual = sweep(mixed, erase)
        if erase:
            assert steps != flatten(actual)  # invalid preview on the left of the cut
        else:
            assert steps == flatten(actual) and ref[2] != actual[2]
    print("Omitting a held bit breaks replay. Omitting an exit tape breaks restoration.")


def branches():
    count = [0, 0, 0]
    for word in product((0, 1), repeat=GUARD+2):
        stationary = word in SOURCE
        fallback = word[:M] == word[M:GUARD] and word[GUARD] == 0
        assert not stationary or word in YES
        assert (stationary or fallback) == (word in YES)
        count[0 if stationary else 1 if fallback else 2] += 1
    print("Marker branch, fallback only, neither:", *count)


if __name__ == "__main__":
    budgets()
    small_fields()
    exchanges()
    omissions()
    branches()

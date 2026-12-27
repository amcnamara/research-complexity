"""Finite falsification tests for the pre-final cut. Run with python3 -B replay.py."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product


def gf4(x, y):
    z = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
    return z ^ 7 if z & 4 else z


def source():
    # Widths 4 and 2 in the two evaluations, with two outer coefficients.
    # Build the binary linear map explicitly, with x^4 + x + 1 reduction.
    def gf16(x, y):
        z = 0
        for _ in range(4):
            if y & 1:
                z ^= x
            x <<= 1
            if x & 16:
                x ^= 19
            y >>= 1
        return z

    def coordinate(u, x, y):
        v = (u & 15) ^ gf16(u >> 4, x)
        return 4 * (4 * x + y) + ((v & 3) ^ gf4(v >> 2, y))

    chunks = [tuple(coordinate(u, x, y) for x in range(16) for y in range(4))
              for u in range(256)]
    assert all(len(set(c)) == 64 for c in chunks)
    overlap = max(len(set(a) & set(b)) for a, b in combinations(chunks, 2))
    assert overlap <= 4 + 15
    pairs = [u for u, c in enumerate(chunks) if c[-1] == chunks[-1][-1]]
    assert len(pairs) == 64
    # p lies at the end of an earlier chunk. Even if p is itself replaced,
    # it agrees with beta. Exhaust all seeds varying selected coordinates.
    mapping = sum(chunks, ())
    p = 64 * pairs[0] + 63
    selected = [mapping[p], mapping[0], mapping[1], mapping[2]]
    words = []
    for values in product(range(2), repeat=len(selected)):
        seed = dict(zip(selected, values))
        words.append(bytes(seed.get(coord, 0) for coord in mapping))
    assert len(set(words)) == len(words)
    classes = [[] for _ in range(256)]
    for index, key in enumerate(mapping):
        classes[key].append(index)

    def member(word):
        return all(all(word[i] == word[row[0]] for i in row) for row in classes)

    assert all(map(member, words))
    mixed = conflict = 0
    for base, donor in product(words, repeat=2):
        if donor[-1] != base[-1]:
            continue
        for cut in (p, p + 1, len(base) // 2, len(base) - 1):
            z = donor[:cut] + base[cut:]
            assert z[p] == z[-1] == base[-1]
            assert not member(z[:-1] + bytes([1 - z[-1]]))
            conflict += not member(z)
            mixed += 1
    assert conflict
    print("Projection test: max overlap, prior copies, flips, failed unflipped signals",
          overlap, len(pairs) - 1, mixed, conflict)


# Suffix transducer. At the cut every prefix symbol has its own work cell.
# The head sits on a right sentinel. Two passes mark and restore all occurrences
# of b. The first such mark consumes the held final bit; in its absence the
# left sentinel does. Pauses on the restoring pass depend on the data.
LEFT, RIGHT = 4, 5
STATES = tuple(product((-1, 1), range(3), (False, True), (False, True)))


def step(state, x, b):
    direction, residue, held, pause = state
    if x == LEFT:
        return (1, residue, False, False), x, 1
    if x == RIGHT:
        assert direction == -1 and held
        return state, x, -1
    if direction < 0 and x == b:
        return (-1, (residue + 1) % (2 + b), False, False), b + 2, -1
    if direction == 1 and x == b + 2:
        return (1, residue, held, False), b, 1
    if direction == 1 and x != b and not pause:
        return (1, residue, held, True), x, 0
    return (direction, residue, held, False), x, direction


@cache
def gap(data, b):
    """Full exit behavior, without the length or the number of pauses."""
    if not data:
        return ()
    answer = []
    for i, q in product((0, len(data) - 1), STATES):
        seen = set()
        while 0 <= i < len(data):
            if (i, q) in seen:
                answer.append("loop")
                break
            seen.add((i, q))
            q, written, move = step(q, data[i], b)
            if written != data[i]:
                answer.append("edit")
                break
            i += move
        else:
            answer.append((i < 0, q))
    return tuple(answer)


@cache
def execute(word, b):
    cells = [LEFT, *word, RIGHT]
    initial = cells.copy()
    q = (-1, 0, True, False)
    x = len(word) + 1
    edits = Counter()
    trace = []
    while x != len(word) + 1 or q[0] < 0:
        before = q
        q, y, step_size = step(q, cells[x], b)
        edits[x] += y != cells[x]
        cells[x] = y
        trace.append((x, x + step_size, before, q))
        x += step_size
        assert len(trace) < 4 * len(cells)
    assert cells == initial and not q[2]
    assert q[1] == word.count(b) % (2 + b)
    changed = frozenset(x - 1 for x, count in edits.items() if count)
    assert all(edits[x + 1] == 2 for x in changed)
    return q[1] != 1 + b, tuple(trace), changed


def terminal(word, b, a, r, mode):
    ok, trace, edited = execute(word, b)
    assert ok
    if mode == "gaps":
        start = a
        summary = []
        for i in sorted(edited):
            if a <= i < r:
                summary.append((gap(word[start:i], b), word[i]))
                start = i + 1
        return tuple(summary), gap(word[start:r], b)
    # Include both outside flanks exactly. Endpoints of the middle are
    # cell indices [i,j) in the word, shifted by one on the work tape.
    trim = int(mode == "trim")
    i, j = a + trim, r - trim
    ports = []
    for old, new, _, after in trace:
        if (i < old <= j) != (i < new <= j):
            ports.append((new > old, min(new, old) == i, after))
    return word[a:i], word[j:r], tuple(ports)


def products():
    # Two disjoint half-tiles, all branch assignments and all
    # combinations of full exterior ports, trimmed ports and gap profiles.
    # For the prefix run only the cut contents vary. Its advancing sweeps
    # have the same state and position at each join, with the next letter
    # frozen. The tile itself may not know the visit lengths of the donor.
    modes = ("gaps", "full", "trim")
    tiles = ((0, 5), (5, 10))
    positives = [z for z in product((0, 1), repeat=10)
                 if all(execute(z, b)[0] for b in (0, 1))]
    pools = defaultdict(set)
    records = {}
    for z, b, (a, r), mode in product(positives, (0, 1), tiles, modes):
        signature = a, r, b, mode, z[a], z[r:r+1], terminal(z, b, a, r, mode)
        pools[signature].add(z[a:r])
        records[z, b, a, mode] = signature
    cases = Counter()
    for z, bits, formats in product(positives, product((0, 1), repeat=2),
                                    product(modes, repeat=2)):
        for b in set(bits):
            options = [pools[records[z, b, a, mode]] if b == label else {z[a:r]}
                       for (a, r), label, mode in zip(tiles, bits, formats)]
            for left, right in product(*options):
                y = left + right
                verdict, trace, edited = execute(y, b)
                assert verdict
                cases["products"] += 1
                if y == z:
                    continue
                cases["changed"] += 1
                cases["duration"] += len(trace) != len(execute(z, b)[1])
                cases["other-fails"] += not execute(y, 1-b)[0]
                for (a, r), label, mode in zip(tiles, bits, formats):
                    if label == b and mode == "gaps":
                        before = execute(z, b)[2]
                        cases["moved edits"] += any(i in (before ^ edited) for i in range(a, r))
    assert all(cases[k] for k in ("duration", "moved edits", "changed", "other-fails"))
    print("Local continuation tests:", len(positives), "common positives,", dict(cases))


def scale_test():
    # Every pair of subsets of the seven internal edges. Outer boundaries
    # can cost the full width. The active-site and difference prices are
    # suppressed to focus on the most favorable case for expensive tiles.
    span = 8
    charged = defect = 0
    failures = 0
    shifts = 0
    for masks in product(range(1 << (span - 1)), repeat=2):
        low = [{e for e in range(1, span) if mask >> (e - 1) & 1} for mask in masks]
        # At one width each bit can have expensive edges only near a
        # different end. Test a common interval instead of two totals.
        if not low[0] and not low[1]:
            continue
        if len(low[0]) < 5 and len(low[1]) < 5 and len(low[0] | low[1]) == span - 1:
            failures += 1
        bills = defaultdict(list)
        for width in (2, 4, 8):
            # Choose an offset with the most defective expensive width.
            candidates = []
            for shift in range(width):
                shifts += 1
                batch = []
                for start in range(shift, span - width + 1, width):
                    end = start + width
                    options = []
                    cheap = False
                    for b in (0, 1):
                        edges = sorted(e for e in low[b] if start <= e <= end)
                        cost = width if not edges else width - (edges[-1] - edges[0])
                        cheap |= 2 * cost < width
                        inside = [e for e in edges if start < e < end]
                        if inside:
                            i, j = inside[0], inside[-1]
                            if i - start >= end - j:
                                a = max([0] + [e for e in low[b] if e < i])
                                options.append((b, a, i, "right"))
                            else:
                                r = min([span] + [e for e in low[b] if e > j])
                                options.append((b, j, r, "left"))
                    if not cheap and options:
                        defect += 1
                        for _, a, r, _ in options:
                            # lambda = 1/2 and low prices are zero
                            assert width <= 4 * (r - a)
                        batch.append(options[0])
                candidates.append(batch)
            for label in max(candidates, key=len):
                assert width not in bills[label]
                bills[label].append(width)
                charged += 1
        for (_, a, r, _), widths in bills.items():
            assert sum(widths) < 8 * (r - a)
    assert failures and charged and defect
    print("Geometric test: offsets, defective tiles, charges, separate-count failures",
          shifts, defect, charged, failures)


if __name__ == "__main__":
    source()
    products()
    scale_test()

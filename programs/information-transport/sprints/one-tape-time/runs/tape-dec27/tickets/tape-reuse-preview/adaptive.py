"""Exercise the directed proof on genuine finite paths of a bounded machine.

The tested size is two blocks of side two. All cursor-dependent rules
have finitely many cases. Only the observer sees offsets, labels and positions.
"""
from collections import Counter, defaultdict
from itertools import product
from math import prod
from diagonal import destinations

W, N = 4, 5
SIZE = 1 << (2*N)
FREE = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1))


def format_grid(q, selectors):
    stream, cuts, site = [], set(), {}
    for block, b in enumerate(selectors):
        def add(v, j):
            site[block, v, j] = len(stream)
            stream.append((block, v, j))
        for v in range(4):
            for j in range(5):
                add(v, j)
            if v+1 == q:
                cuts.add(len(stream))
                add(0, 6)
        for v in range(4):
            add(v, 5)
    loc = [site[i, v, j] for j in (0, 5) for i, v in FREE]
    fixed = [selectors[i] if j == 6 else (1+i+v+j) % 2 for i, v, j in stream]
    terms = [(site[i, v, j], site[i, destinations(2, v)[j], 5])
             for i, b in enumerate(selectors) for v in range(4)
             for j in (0, 1+2*b, 2+2*b)]
    return stream, cuts, loc, fixed, terms


def trace(stream, cuts, loc, bits, offset):
    cells = defaultdict(int)
    split, pop = Counter(), Counter()
    counts = defaultdict(lambda: [0]*W)
    labels, log = [], []
    pos = mode = carry = 0
    tile = lambda x: (x-offset)//W
    for i, ((block, v, j), bit) in enumerate(zip(stream, bits)):
        a = tile(pos)
        owner = a, split[a]
        labels.append(owner)
        if j == 0:
            pop[a] += 1
        if i == 0:
            carry = bit
        if block == v == 0 and j == 5:
            if carry != bit:
                return None  # infinite hold on the impossible branch
            carry = 0
        if j == 6:
            mode = bit
        old = cells[pos]
        cells[pos] ^= bit
        # The next work position depends on the current symbol, the
        # old cell and the selector seen so far. All advances take one step.
        if j == 0:
            step = (bit ^ old) if v < 2 else 0
        elif j == 5:
            step = -int(v > 1 or mode != bit)
        else:
            step = int(j == 1 or (j == 6 and bit))
        if step:
            counts[owner][max(pos, pos+step) % W] += 1
        pos += step
        crossing, cut = a != tile(pos), i+1 in cuts
        symbol = bits[i+1] if i+1 < len(bits) else 2
        if crossing:
            log.append(("cross", i+1, mode, carry, symbol, step))
        if cut:
            h = min(pop, key=lambda t: (-pop[t], t))
            snapshot = ()
            if 2*pop[h] > sum(pop.values()):
                snapshot = tuple(cells[offset+W*h+v] for v in range(W))
                split[h] += 1
            pop.clear()
            log.append(("cut", i+1, mode, carry, symbol, crossing,
                        (pos-offset) % W, snapshot))
    # One marker step reads the current cell and answers without moving.
    return (tuple(log), cells[pos]), tuple(labels[i] for i in loc), counts


def choose(counts):
    i = 0 if sum(counts[:2]) <= sum(counts[2:]) else 2
    return i + int(counts[i] > counts[i+1])


def refine(counts, left, offset):
    out = []
    for side in (True, False):
        v = [sum(a[i] for label, a in counts.items() if (label in left) == side)
             for i in range(W)]
        j = 2*(offset//2)
        out.extend((sum(v), v[0]+v[1], v[2]+v[3], v[j], v[j+1]))
    return tuple(out)


def orient(labels, q):
    # Restrict the tested list to free early identities and their targets.
    pairs = [i for i, (_, v) in enumerate(FREE)
             if v < q and labels[i] != labels[i+N]]
    labs = sorted(set(labels))
    def keep(left):
        return [j for j in pairs if labels[j] in left and labels[j+N] not in left]
    sets = ({a for i, a in enumerate(labs) if mask >> i & 1}
            for mask in range(1 << len(labs)))
    left = max(sets, key=lambda s: len(keep(s)))
    assert 4*len(keep(left)) >= len(pairs)
    return left, keep(left)


def likelihood(x):
    # Given a noisy flag, true density is this numerator over 32.
    # Bit zero is independent of the flag. Truncation deletes 35/32.
    u = 32+(-1)**((x >> 1 & 3).bit_count())+2*(-1)**((x >> 3 & 3).bit_count())
    return u if u <= 33 else 0


def sign_check(rect, positions, totals):
    xmask = sum(1 << j for j in positions)
    ymask = xmask << N
    slices = defaultdict(dict)
    for z, counts, cost, choice, sign in rect:
        x, y = z & xmask, (z & ymask) >> N
        value = sign * likelihood(z) * likelihood(z >> N)
        slices[z & ~(xmask | ymask)][x, y] = value
    for table in slices.values():
        xs, ys = {x for x, y in table}, {y for x, y in table}
        assert len(xs)*len(ys) == len(table)
        n = 1 << len(positions)
        assert sum(table.values())**2 <= n**3 * 33**4
        # Remove the inner product sign. What remains must factor,
        # even for the clipped weights with missing atoms.
        a = {(x, y): v*(-1)**(x & y).bit_count() for (x, y), v in table.items()}
        active = [(x, y) for (x, y), v in a.items() if v]
        if active:
            s, t = active[0]
            for x, y in a:
                assert a[x, y]*a[s, t] == a[s, y]*a[x, t]
            if len({x for x, y in active}) > 1 and len({y for x, y in active}) > 1:
                totals["two-sided weighted slices"] += 1
        totals["endpoint slices"] += 1


def test(q, selectors, offset, totals):
    stream, cuts, loc, bits, terms = format_grid(q, selectors)
    files, owners, costs = defaultdict(list), {}, []
    for z in range(SIZE):
        for i, at in enumerate(loc):
            bits[at] = z >> i & 1
        path = trace(stream, cuts, loc, bits, offset)
        if path is None:
            assert (z ^ (z >> N)) & 1
            totals["looping"] += 1
            continue
        record, labels, counts = path
        assert owners.setdefault(record, labels) == labels
        a = [sum(v[i] for v in counts.values()) for i in range(W)]
        sign = (-1)**(record[1]+sum(bits[x]*bits[y] for x, y in terms))
        files[record].append((z, counts, sum(a), choose(a), sign))
        costs.append(sum(a))
    assert len(costs) == SIZE//2
    totals["halting"] += len(costs)
    totals["distinct ownership lists across settings"] += len(set(owners.values()))
    cap = sorted(costs)[len(costs)//2]
    for record, rows in files.items():
        labels = owners[record]
        masks = [sum(1 << j for j, x in enumerate(labels) if x == lab)
                 for lab in set(labels)]
        assert prod(len({z & mask for z, *_ in rows}) for mask in masks) == len(rows)
        totals["products"] += 1
        left, positions = orient(labels, q)
        lhs = sum(1 << j for j, x in enumerate(labels) if x in left)
        refined = defaultdict(list)
        side = {}
        for row in rows:
            z, counts, cost, choice, sign = row
            key = refine(counts, left, offset)
            for which, mask in enumerate((lhs, ~lhs)):
                part = key[5*which:5*which+5]
                assert side.setdefault((which, z & mask), part) == part
            refined[key].append(row)
        for rect in refined.values():
            assert len({(c, o == offset) for _, _, c, o, _ in rect}) == 1
            assert len({z & lhs for z, *_ in rect})*len({z & ~lhs for z, *_ in rect}) == len(rect)
            if rect[0][2] <= cap and rect[0][3] == offset:
                totals["retained rectangles"] += 1
                sign_check(rect, positions, totals)


if __name__ == "__main__":
    totals = Counter()
    for q, b, offset in product((2, 4), product((0, 1), repeat=2), range(W)):
        test(q, b, offset, totals)
    print(dict(totals))
    assert totals["distinct ownership lists across settings"] > 32
    assert totals["two-sided weighted slices"] > 0

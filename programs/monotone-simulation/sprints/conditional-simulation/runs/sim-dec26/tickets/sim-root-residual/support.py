"""Support pruning with nonuniform masses, exact labels and finite cuts."""
from itertools import combinations, product

# One chosen bit per block on each low. A high adds dummy bit 8.
# Primary low and high words have opposite parity and distinct marginals.
bags = tuple(range(5)) + (5,)   # index 5 is the empty bag
scopes = [(i,) for i in bags] + list(combinations(bags, 2))
masses = {}
for values in product((1, 2), repeat=5):
    is_low = values.count(2) % 2 == 1
    word = values if is_low else tuple(x | 8 for x in values)
    masses[word] = 1024 * (3 if (values[0] == 1) == is_low else 1)
masses[1, 4, 1, 1, 1] = 1
masses[9, 9, 12, 9, 9] = 1
X = [w for w in masses if not w[0] & 8]
Y = [w for w in masses if w[0] & 8]
total = sum(map(masses.get, X))
assert total == sum(map(masses.get, Y)) == 32769


def proj(w, scope):
    return tuple((i, w[i] if i < 5 else 0) for i in scope)


def entries(w):
    return {proj(w, scope) for scope in scopes}


def offered(e, w):
    return all(i == 5 or w[i] & b == b for i, b in e)


def closure(e, w):
    single = {s[0] for s in e if len(s) == 1 and offered(s, w)}
    while True:
        nxt = {a for a in single if all(
            i == a[0] or any(b[0] == i and tuple(sorted((a, b))) in e
                              for b in single) for i in bags)}
        if nxt == single:
            break
        single = nxt
    if {a[0] for a in single} != set(bags):
        return set()
    return {u for u in e if all(a in single for a in u)}


def near(group, z):
    # K = e = 1. Constant weight makes a radius-one ball exact.
    # The tolerance is one unit of unnormalized mass.
    outside = [i for i in range(5) if i not in dict(z)]
    res = {tuple(w[i] for i in outside) for w in group if masses[w] > 1}
    if len(res) > 1:
        return None
    if not res:
        return lambda w: False
    center = res.pop()
    low_side = not next(iter(group))[0] & 8
    if low_side:
        return lambda w: all(w[i] & c == c for i, c in zip(outside, center))
    return lambda w: all(w[i] & c == w[i] for i, c in zip(outside, center))


def rectangle(xs, ys, reverse):
    e = set.union(*map(entries, xs))
    first_n = len(e)
    responses = {w: [] for w in masses}
    live = {w: closure(e, w) for w in masses}
    start = {w: bool(live[w]) for w in masses}
    while True:
        xp = {x for x in xs if entries(x) <= e}
        yp = {y for y in ys if live[y]}
        removed = False
        for z in sorted(e, reverse=reverse):
            low = near({x for x in xp if z in entries(x)}, z)
            high = near({y for y in yp if z in live[y]}, z)
            if low is None and high is None:
                continue
            e.remove(z)
            for w in masses:
                a = z in live[w] and (low(w) if low is not None else not high(w))
                live[w] = closure(e, w)
                responses[w].append((a, bool(live[w])))
            removed = True
            break
        if not removed:
            break

    def answer(w, last):
        for accept, active in reversed(responses[w]):
            last = accept or (active and last)
        return start[w] and last

    bits = {(w, b): answer(w, b) for w in masses for b in (False, True)}
    for x in xs:
        assert masses[x] == 1 or (bits[x, True] and (x in xp or bits[x, False]))
    for y in ys:
        assert masses[y] == 1 or (not bits[y, False] and (y in yp or not bits[y, True]))
    return xp, yp, bits, first_n, e


def cuts():
    cells = list(product((1, 2), repeat=2))
    left = {}
    right = {}
    table = {}
    count = 0
    for i, j in cells:
        xs = [x for x in X if x[0] == i]
        ys = [y for y in Y if y[0] == j+8]
        a, b, answers, n, e = rectangle(xs, ys, False)
        alt = rectangle(xs, ys, True)
        assert (a, b, e) == (alt[0], alt[1], alt[-1])
        assert len(a) == len(b) == (8 if i == j else 0)
        left[i, j] = sum(1 << X.index(w) for w in a)
        right[i, j] = b
        table[i, j] = answers
        count += n

    # Enumerate all 16 hardwirings and then every subset of the low support.
    paid = {}
    for choices in product((False, True), repeat=4):
        pick = dict(zip(cells, choices))
        def circuit(w):
            return any(all(table[i, j][w, pick[i, j]] for j in (1, 2)) for i in (1, 2))
        gains = [sum(masses[w] for w in side if circuit(w)) for side in (X, Y)]
        neighborhood = set().union(*(right[cell] for cell in cells if pick[cell]))
        paid[choices] = gains[0] - gains[1], sum(masses[y] for y in neighborhood)
    weights = [0]*(1 << len(X))
    worst = 0
    for mask in range(len(weights)):
        if mask:
            atom = mask & -mask
            weights[mask] = weights[mask-atom]+masses[X[atom.bit_length()-1]]
        choices = tuple(bool(mask & left[c]) for c in cells)
        gain, covered = paid[choices]
        deficiency = weights[mask]-covered
        assert gain >= deficiency-2*count
        worst = max(worst, deficiency)
    assert worst == 16385
    print("entries, cuts, mass units, worst deficiency", count, len(weights), total, worst)


if __name__ == "__main__":
    cuts()

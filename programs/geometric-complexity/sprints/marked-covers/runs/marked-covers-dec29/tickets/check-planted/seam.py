"""Trace the shifted return and test the inverse on all output tuples at fixed seam.

Use PYTHONPATH pointing at the pinned one-filling printer as in review.md.
"""

from functools import cache
from io import StringIO
from itertools import groupby, product
import json

from fibers import D, P, Z, conjugate, filled, inv, m, mul, orbit, torus, unit
from filling import emit


def scan(row, word, cuts=()):
    """Trace physical names and multiply locally corrected underpass factors."""
    colors = list(row)
    names = list(range(len(row)))
    paths = [unit] * len(row)
    marks = {}
    for step, k in enumerate(word, 1):
        i = abs(k) - 1
        u = i + int(k < 0)
        v = 2 * i + 1 - u
        x, y = colors[u], colors[v]
        # For involutions the downward factor is x*y for all signs.
        paths[names[u]] = mul[paths[names[u]]][mul[x][y]]
        colors[u] = mul[mul[y][x]][y]
        colors[u], colors[v] = colors[v], colors[u]
        names[u], names[v] = names[v], names[u]
        if step in cuts:
            marks[step] = (tuple(colors), tuple(names), tuple(paths))
    return (tuple(colors), tuple(names), tuple(paths)), marks


def top(seed):
    return tuple(a for g in seed for a in (g, g))


def tour(state, anchor, shifted=False):
    """Test actual bottom caps, then begin at an interior seam with either orientation."""
    row, names, paths = state
    width = len(row)
    offset = int(shifted)
    bottom = [((i - offset) % width ^ 1) for i in range(width)]
    mate = [(k + offset) % width for k in bottom]
    if any(row[i] != row[j] for i, j in enumerate(mate)):
        return None
    start, before = anchor
    current = start
    travel = []
    while current not in travel:
        up = names[mate[names.index(current)]]
        travel.extend((current, up))
        current = up ^ 1
    assert current == start and len(set(travel)) == width
    # Begin partway down start, then traverse the other strands and finish the prefix.
    factors = [mul[inv[before]][paths[start]]]
    factors.extend(inv[paths[k]] if i % 2 else paths[k]
                   for i, k in enumerate(travel[1:], 1))
    factors.append(before)
    value = unit
    for f in factors:
        value = mul[value][f]
    # Start upwards instead, recomputing the itinerary from the opposite cap.
    reverse = inv[before]
    last = start
    for _ in range(width // 2):
        down = last ^ 1
        reverse = mul[reverse][paths[down]]
        last = names[mate[names.index(down)]]
        reverse = mul[reverse][inv[paths[last]]]
    assert last == start and mul[reverse][before] == inv[value]
    return value


@cache
def replacement(n):
    """Check each signed run of the printed braid on all ordered pairs."""
    e = (n + 30) % 60 - 30
    assert abs(e) <= 1
    literal = [1 if n > 0 else -1] * abs(n)
    for pair in product(D, repeat=2):
        assert scan(pair, literal) == scan(pair, [e] if e else [])
    return e


def diagram(q, beta, source, seam):
    ports = list(range(2 * q))
    for k in source[:seam]:
        i = abs(k) - 1
        ports[i], ports[i + 1] = ports[i + 1], ports[i]
    b = max(q + 2, 4)
    stream = StringIO()
    emit(dict(strands=2 * q + 4, crossings=source,
              start_down=1 + ports[-2]), 60, stream)
    data = json.loads(stream.getvalue())
    assert data["slope"] == [1, 15] and data["strands"] == 2 * b
    literal = data["crossings"]
    assert len(source) == len(beta) + 2 * q - 1 + 30
    reduced = []
    cuts = [0]
    for letter, run in groupby(literal):
        n = sum(1 for _ in run)
        e = replacement(n if letter > 0 else -n)
        if e:
            reduced.append(abs(letter) * e)
    assert reduced == source + ([6] if q == 1 else [])
    for k in reduced:
        cuts.append(cuts[-1] + 240 * (2 * b - 1) + (1 if k > 0 else -1))
    assert len(literal) <= 1440 * b * (len(reduced) + b)
    return b, literal, reduced, cuts


def input_pairs(q, beta):
    """Shifted closure and ordinary three-strand closure, joined only at m."""
    cap = list(torus(3, 5))
    for old in product(D, repeat=q):
        state, _ = scan(top(old), beta)
        row, names, paths = state
        if row[-1] != m:
            continue
        start = names[-1]
        lon = tour(state, (start, paths[start]), shifted=True)
        if lon is None:
            continue
        assert lon in (unit, m)
        for pad, other in cap:
            if filled(other, lon):
                yield old + pad[1:]


def check(q, beta, expected):
    s = 2 * q
    rotation = list(range(1, s))
    seam = len(beta) + len(rotation)
    pad = [1 - s, s, s - 1, -s - 1, s + 2, s + 1] * 5
    source = beta + rotation + pad
    b, literal, reduced, cuts = diagram(q, beta, source, seam)
    pairs = set(input_pairs(q, beta))
    # Construct the forced right stabilization directly from the old diagram.
    mapped = set()
    for seed in pairs:
        bottom, _ = scan(top(seed), source)
        mapped.add(seed + ((bottom[0][-1],) if b > len(seed) else ()))

    # Enumerate OUTPUT possibilities first, imposing only the fixed seam value.
    # The pair checks in replacement certify contraction on every possible top.
    accepted = set()
    tried = 0
    for old in product(D, repeat=q):
        old_seam, _ = scan(top(old), reduced[:seam])
        if old_seam[0][-2] != m:
            continue
        for extra in product(D, repeat=b - q):
            tried += 1
            seed = old + extra
            state, ports = scan(top(seed), reduced, {seam})
            row, names, paths = ports[seam]
            assert row[s - 2] == m
            start = names[s - 2]
            lon = tour(state, (start, paths[start]))
            if lon is not None and filled(lon, unit):
                accepted.add(seed)
    assert accepted == mapped and len(accepted) == len(pairs)
    assert {seed[:q + 2] for seed in accepted} == pairs
    classes = {orbit(seed) for seed in accepted}
    assert len(classes) == expected and len(accepted) == 8 * len(classes)
    assert sum(len(set(seed[:q])) == 1 for seed in classes) == 1
    if beta == [-2, 1, 3]:
        assert sum(m not in seed[:q] for seed in accepted) == 32
    for seed in classes:
        assert all(conjugate(g, seed) in accepted for g in Z)
        bits = ''.join(f'{x:07b}' for x in seed)
        assert len(bits) == 7 * b and all(x < len(P) for x in seed)
        assert tuple(int(bits[i:i + 7], 2) for i in range(0, len(bits), 7)) == seed
    # Independently read every literal crossing for one representative per class.
    for seed in classes | {(unit,) * b}:
        short, marks = scan(top(seed), reduced, set(range(1, len(reduced) + 1)))
        long, obs = scan(top(seed), literal, set(cuts[1:]))
        assert short == long and all(marks[i] == obs[cuts[i]] for i in marks)
        shifted, prior = scan(top(seed[:q]), beta, set(range(1, len(beta) + 1)))
        assert all(prior[i][0] == obs[cuts[i]][0][:s] for i in prior)
        row, names, paths = obs[cuts[seam]]
        old = shifted[0]
        assert row[:s] == old[1:] + old[:1]
        start = names[s - 2]
        assert tour(long, (start, paths[start])) == row[s - 2]
    print("pairs", q, "input length", len(beta), "crossings", len(literal),
          "tested", tried, "filled at m", len(accepted), "classes", len(classes))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    check(1, [], 1)
    check(1, [-1, -1, 1], 1)
    check(2, [-2, 1, 3], 5)
    check(2, [2] * 15 + [-3, -2, -1], 13)
    small = [2] * 3 + [4] * 5 + [4, 3, 5, 4, 2, 2]
    check(3, small + [-5, -4, -3, -2, -1], 2)

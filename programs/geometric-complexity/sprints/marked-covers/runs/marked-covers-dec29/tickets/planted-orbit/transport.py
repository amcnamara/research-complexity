"""Literal degree-five transport of *supplied* actions on the two test families.

Python 3, standard library. All permutations are one-line, one-based, as in
trace_check.py. Ports in the implementation are zero-based. Letter i > 0
takes the strand in port i over port i-1. No search for actions.
"""

from array import array
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import combinations, product

from trace_check import GROUP, SHEETS, conj, inv, mul, order_of_image, relabel, trace

times = cache(mul)
inverse = cache(inv)
ONE = SHEETS
M = (2, 1, 4, 3, 5)
Q = (3, 4, 2, 5, 1)
J = (-1, 2, 1, -3, 4, 3) * 5
P = 60


def power(g, n):
    result = ONE
    for _ in range(n % 60):
        result = times(result, g)
    return result


def reverse(word):
    return tuple(-e for e in reversed(word))


def evaluate(top, word):
    result = ONE
    for e in word:
        g = top[abs(e) - 1]
        result = times(result, g if e > 0 else inverse(g))
    return result


def ports(top):
    return tuple(h for g in top for h in (g, inverse(g)))


def step(values, letter):
    j = abs(letter) - 1
    u, v = (j, j + 1) if letter > 0 else (j + 1, j)
    d = values[v] if letter > 0 else inverse(values[v])
    values[u] = times(times(inverse(d), values[u]), d)
    values[u], values[v] = values[v], values[u]
    return u, v, d


def propagate(top, word):
    values = list(ports(top))
    for e in word:
        step(values, e)
    return tuple(values)


def append_cap(q, shifted):
    """Input has 2q ports and final matching (2,3), ..., (2q,1)."""
    rotated = tuple(shifted) + tuple(range(1, 2 * q))
    extra = tuple(e + (2 * q - 2) * (1 if e > 0 else -1) for e in J)
    return rotated + extra, len(rotated)


def cap(x, p):
    """Images of the closed torus triple with product p and first color x."""
    return x, conj(power(p, -2), x), conj(p, x)


def join(q, shifted, old_top, p):
    """Insert a given torus action, retaining all old top colors."""
    assert len(old_top) == q
    h = propagate(old_top, shifted)
    rotated = h[1:] + h[:1]
    assert all(times(a, b) == ONE for a, b in zip(rotated[::2], rotated[1::2]))
    x = h[-1]
    assert power(times(power(p, 2), inverse(x)), 3) == power(p, 5)
    return old_top + cap(x, p)[1:]


def split(q, shifted, top):
    """Read the old top and the cap product at the seam."""
    x = propagate(top[:q], shifted)[-1]
    return top[:q], times(times(x, top[q]), top[q + 1])


def expand(b, word, period=P):
    """Reflect the prefix, exactly as in one-filling/proof.md. No stabilized tests."""
    assert b >= 4 and period % 2 == 0 and period > 0
    even, odd = tuple(range(2, 2*b, 2)), tuple(range(1, 2*b, 2))
    out = array("i")
    cuts = [0]

    def box(i, count):
        out.extend(array("i", [i if count > 0 else -i]) * abs(count))

    for e in word:
        for row in (even, odd):
            for i in row:
                box(i, 4 * period + ((1 if e > 0 else -1) if abs(e) == i else 0))
        cuts.append(len(out))
    for k in range(4 * b - 1):
        for i in (even if k % 2 == 0 else odd):
            box(i, (-4 if k == 2 * b - 1 else -2) * period)
    for e in reversed(word):
        for row in (odd, even):
            for i in row:
                residue = (1 if e > 0 else -1) if abs(e) == i else 0
                box(i, (2 * residue - 4) * period)
    w = sum(1 if e > 0 else -1 for e in word)
    assert len(out) == 4 * period * (2*b - 1) * (2*len(word) + b) + (1 - 2*period) * w
    return out, cuts


@dataclass(frozen=True)
class Action:
    top: tuple
    retained: tuple
    bottom: tuple
    meridian: tuple
    longitude: tuple
    writhe: int


def tour(top, word, cuts, cut, port, *, filled=True):
    """Direct verification of monodromy, including the raw path on each strand."""
    slots = len(top) * 2
    at = list(range(slots))
    anchor = port if cut == 0 else None
    for pos, e in enumerate(word, 1):
        j = abs(e) - 1
        at[j], at[j+1] = at[j+1], at[j]
        if pos == cuts[cut]:
            anchor = at[port]
    assert anchor is not None
    exit_port = [None] * slots
    for j, start in enumerate(at):
        exit_port[start] = j
    travel, signs = [], [0] * slots
    s = anchor
    while not signs[s]:
        back = at[exit_port[s] ^ 1]
        assert not signs[back] and s != back
        signs[s], signs[back] = 1, -1
        travel.append((s, back))
        s = back ^ 1
    assert s == anchor and all(signs)

    values = list(ports(top))
    at = list(range(slots))
    raw = [ONE] * slots
    prefix = ONE
    writhe = 0
    retained = [tuple(values)]
    for pos, e in enumerate(word, 1):
        u, v, factor = step(values, e)
        strand = at[u]
        raw[strand] = times(raw[strand], factor)
        writhe += signs[strand] * signs[at[v]] * (1 if e > 0 else -1)
        at[u], at[v] = at[v], at[u]
        if len(retained) < len(cuts) and pos == cuts[len(retained)]:
            if len(retained) == cut:
                prefix = raw[anchor]
            retained.append(tuple(values))
    assert len(retained) == len(cuts)
    assert all(times(a, b) == ONE for a, b in zip(values[::2], values[1::2]))
    full = ONE
    for down, up in travel:
        full = times(times(full, raw[down]), inverse(raw[up]))
    m = retained[cut][port]
    assert m == conj(inverse(prefix), retained[0][anchor])
    lon = times(power(m, -writhe), conj(inverse(prefix), full))
    if filled:
        assert times(m, power(lon, 15)) == ONE
    return Action(top, tuple(retained), tuple(values), m, lon, writhe)


def round_trip(word, expanded, top, cut=0, port=0):
    source_cuts = range(len(word) + 1)
    old = tour(top, word, source_cuts, cut, port)
    target = tour(old.top, *expanded, cut, port)
    assert old.retained == target.retained and old.bottom == target.bottom
    assert old.meridian == target.meridian and old.longitude == target.longitude
    assert (old.writhe - target.writhe) % P == 0
    assert tour(target.top, word, source_cuts, cut, port) == old
    assert order_of_image(top) == 60
    return target


def example():
    q = 3
    shifted = (-3, 4, 3, -1, 2, 1) * 5 + (1, 3, 5) + (-5, -4, -3, -2, -1)
    constant = (M,) * q
    active = ((4, 5, 3, 1, 2), (1, 3, 2, 5, 4), M)
    return q, shifted, constant, active


def planted():
    q, shifted, constant, active = example()
    word, seam = append_cap(q, shifted)
    output = expand(q + 2, word)
    plant = join(q, shifted, constant, Q)
    other = join(q, shifted, active, M)
    assert plant == (M, M, M, (4, 2, 5, 1, 3), (1, 5, 4, 3, 2))
    assert other not in {relabel(g, plant) for g in GROUP}
    for label, top, expected in (("plant", plant, (constant, Q)),
                                 ("alternative", other, (active, M))):
        result = round_trip(word, output, top, seam, 2*q - 2)
        assert result.meridian == result.longitude == M
        assert split(q, shifted, result.top) == expected
        for g in GROUP:
            moved = relabel(g, result.top)
            old_top, p = split(q, shifted, moved)
            assert old_top == relabel(g, expected[0]) and p == conj(g, expected[1])
            assert join(q, shifted, old_top, p) == moved
        # One odd sheet change traced all the way through the expanded diagram.
        swap = (5, 2, 3, 4, 1)
        moved = round_trip(word, output, relabel(swap, top), seam, 2*q - 2)
        assert moved.retained == tuple(relabel(swap, a) for a in result.retained)
        assert moved.longitude == conj(swap, result.longitude)
        print(label, "top", top, "crossings", len(word), len(output[0]),
              "writhe", result.writhe)
    # An altered last top pair is forced back by bottom closure or rejected.
    tampered = plant[:-1] + (M,)
    bottom = propagate(tampered, output[0])
    assert propagate(tampered, word) == bottom
    assert any(times(a, b) != ONE for a, b in zip(bottom[::2], bottom[1::2]))


def score_case(n):
    """Literal based words as in based-plat/source.md, rebuilt here."""
    braid, path, local = [], (), []
    for i in range(n + 1):
        braid.extend(e + (4*i if e > 0 else -4*i) for e in J)
        triple = (2*i + 1, 2*i + 2, 2*i + 3)
        local.append(path + triple * 5 + reverse(path) + (-1,) * 15)
        path += reverse(triple)
    probes = local[:n] + [a + reverse(b) for a, b in combinations(local[:n], 2)]
    return braid, probes


def response_top(bits):
    top = (M,)
    h = ONE
    for active in bits + (1 - sum(bits) % 2,):
        p = Q if active else M
        x, y, z = relabel(inverse(h), cap(M, p))
        assert top[-1] == x
        top += (y, z)
        h = times(inverse(p), h)
    return top


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def moved(g):
    return Fraction(5 - trace(g), 4)


def scores():
    braid, probes = score_case(2)
    assert sum(map(len, probes)) == 132
    output = expand(7, braid)
    readings = {}
    for bits in product((0, 1), repeat=2):
        top = response_top(bits)
        result = round_trip(braid, output, top)
        assert result.meridian == result.longitude == M
        values = tuple(evaluate(result.top, w) for w in probes)
        assert values == tuple(evaluate(top, w) for w in probes)
        readings[bits] = tuple(map(trace, values))
        x, y, difference = map(moved, values)
        assert (x, y) == bits and (x + y - difference) / 2 == x*y
        if bits == (1, 1):
            bad = conj((5, 2, 3, 4, 1), values[1])
            assert trace(bad) == trace(values[1])
            bad_difference = moved(times(values[0], inverse(bad)))
            assert (x + y - bad_difference) / 2 == Fraction(5, 8)
    print("signed tests, crossings", len(braid), len(output[0]), "traces", readings)
    for a, b, c in [(-1, 1, 1), (-1, -1, 2), (0, 0, 0)]:
        weights = (2*a + c, 2*b + c, -c)
        expected = {(x, y): a*x + b*y + c*x*y for x, y in readings}
        actual = {xy: 5*sum(weights) - dot(weights, tr) for xy, tr in readings.items()}
        assert all(actual[xy] == 8*expected[xy] for xy in readings)
        tied = [xy for xy in actual if actual[xy] == max(actual.values())]
        assert tied == [xy for xy in expected if expected[xy] == max(expected.values())]
        print((a, b, c), "tied responses", tied)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the assertions")
    planted()
    scores()

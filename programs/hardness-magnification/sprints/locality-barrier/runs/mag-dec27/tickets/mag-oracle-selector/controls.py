"""Finite checks of the selector arguments. No external dependencies."""

from itertools import combinations_with_replacement, permutations, product
from operator import and_, or_


def changing_selector():
    """Three copies, pattern alphabet 0,1,2, alternatives 1 and 2 to base 0."""
    cases = 0
    changed = 0
    for code in range(1 << 9):
        def select(x, i):
            j, k = (x[h] for h in range(3) if h != i)
            return (code >> (3 * j + k)) & 1

        for order in permutations(range(3)):
            outcomes = set()
            for mask in product(range(2), repeat=3):
                x = [0] * 3
                for i in order:
                    if not mask[i]:
                        continue
                    assert x[i] == 0
                    z = select(x, i)
                    changed += z != select([0] * 3, i)
                    x[i] = z + 1
                    assert select(x, i) == z
                assert tuple(int(b != 0) for b in x) == mask
                outcomes.add(tuple(x))
                cases += 1
            assert len(outcomes) == 8
    assert changed
    print("adaptive replacements", cases, "changed settings", changed)


def crossed_cones():
    """Two raw inputs, then three binary gates. All admissible output lists
    are covered by testing the maximal cone for each block and pair of stops.
    The graph assertions do not require semantic independence of the stops.
    """
    cases = shared = raw = 0
    pin_choices = [list(combinations_with_replacement(range(i), 2))
                   for i in range(2, 5)]
    for wiring in product(*pin_choices):
        for stops in product(range(5), repeat=2):
            marks, first = [], []
            for i, own in enumerate(stops):
                cone = {i, own}
                active = {i} - set(stops)
                boundary = ({i} & set(stops)) - {own}
                for v, pins in enumerate(wiring, 2):
                    if v == own or not set(pins) <= cone:
                        continue
                    cone.add(v)
                    if set(pins) & active:
                        (boundary if v in stops else active).add(v)
                marks.append(active - {i})
                first.append(boundary)
            assert marks[0].isdisjoint(marks[1])
            assert first[0].isdisjoint(first[1])
            assert len(first[0] | first[1]) <= len(set(stops))
            shared += bool((first[0] | first[1]) - {0, 1})
            raw += bool((first[0] | first[1]) & {0, 1})
            cases += 1
    print("stopped graphs", cases, "foreign gate stops", shared, "raw stops", raw)


def pair_observations():
    """All two-data-bit, one-terminal pairs of observations."""
    count = 0
    lanes = list(product(range(2), repeat=4))
    for f, g in product(lanes, repeat=2):
        if len(set(zip(f, g))) == 4:
            count += 1
            assert all(f.count(f[i]) > 1 and g.count(g[i]) > 1 for i in range(4))
    assert count == 24
    print("two-bit bijections without singleton fibers", count)

    # A small control for (7). Adjacent parities identify seven-bit inputs
    # up to complementation, hence are injective through weight three.
    def payload(x, y, z):
        u = x ^ (y if z else 0)
        return (u ^ (u >> 1)) & 63

    def both(x, y):
        return payload(x, y, 0), payload(x, y, 1)

    observed = set()
    for x, y in product(range(128), repeat=2):
        if x.bit_count() + y.bit_count() <= 3:
            pair = both(x, y)
            assert pair not in observed
            observed.add(pair)
    assert both(0, 0)[0] == both(0, 1)[0]
    assert both(0, 0)[1] == both(1, 1)[1]
    print("shared parity control, radius three", len(observed))


def first_meeting():
    unary = list(product(range(2), repeat=2))
    cases = valid = 0
    for op in (and_, or_):
        for f0, g0, h0, f1, g1, h1 in product(unary, repeat=6):
            pairs = {(h0[op(f0[x], g0[y])], h1[op(f1[x], g1[y])])
                     for x, y in product(range(2), repeat=2)}
            cases += 1
            if len(pairs) != 4:
                continue
            valid += 1
            a, b, c, d = [f[0] != f[1] for f in (f0, g0, f1, g1)]
            assert a != b and c != d and a != c and b != d
    assert valid
    print("two-lane meeting tables", cases, "bijective", valid)


def glue():
    """U = vertices 0 and 1, R = vertex 2, dummy = vertex 3."""
    def subsets(edges):
        for flags in product(range(2), repeat=len(edges)):
            yield [e for flag, e in zip(flags, edges) if flag]

    def endpoints(edges):
        return {i for e in edges for i in e}

    def valid(edges):
        v = endpoints(edges)
        return 2 * len(edges) <= len(v & {0, 1}) + 2 * (2 in v)

    cases = passing = copies = 0
    edges = tuple(combinations_with_replacement(range(4), 2))
    for size in range(5):
        for graph in combinations_with_replacement(edges, size):
            cases += 1
            if not all(valid(s) for s in subsets(graph)):
                continue
            passing += 1
            other = tuple(tuple(4 if v == 2 else v for v in edge) for edge in graph)
            for s in subsets(graph + other):
                assert len(s) <= len(endpoints(s))
                copies += 1
    print("multigraphs", cases, "passing", passing, "doubled subsets", copies)


def finite_face():
    """Check (4) at the smallest permitted boundary size for each sample."""
    narrow = wide = positive_loss = nontrivial = 0
    for m in (4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44):
        B = 1 << m
        for t in (1, m, 1 << (m // 2), 1 << (3 * m // 4), B):
            for D in (0, m, 1 << (m // 2), B // 50):
                for gap in (1, B // 16, B // 4, B // 2, B, 2 * B, 3 * B):
                    delta_B = min(gap, B)
                    ell = (64 * m * B + delta_B - 1) // delta_B
                    K = t // (12 * ell)
                    if delta_B >= 100 * (D + t + 1):
                        narrow += 1
                        k = max(0, K - 1)
                        positive_loss += K > 0
                    else:
                        wide += 1
                        k = 0
                    cost = 300 * (D + t + 1) * t + 2340 * (k + 2) * B * m
                    assert gap * t <= cost
                    nontrivial += cost < 3 * B * t
    assert min(narrow, wide, positive_loss, nontrivial) > 0
    print("face tests narrow/wide", narrow, wide, "positive loss", positive_loss,
          "positive lower bound", nontrivial)


def paired_redesign():
    """Inspect all gadget vertices as possible taps and stops.
    The local data bit is 0, its outside partner is 1.
    """
    pins = ((), (), (0,), (1,), (0, 1), (0, 3), (2, 1), (4, 5), (4, 6))

    def values(x, y):
        p, q, r = x & y, x & (1 - y), (1 - x) & y
        assert (p | q, p | r) == (x, y)
        return x, y, 1 - x, 1 - y, p, q, r, p | q, p | r

    for local in (0, 1):
        def changed(v):
            if local == 0:
                return any(values(0, y)[v] != values(1, y)[v] for y in (0, 1))
            return any(values(x, 0)[v] != values(x, 1)[v] for x in (0, 1))

        outside = 1 - local
        candidates = [v for v in range(len(pins)) if not changed(v)]
        for flags in product(range(2), repeat=len(candidates)):
            stops = {v for v, keep in zip(candidates, flags) if keep}
            cone = stops | {local}
            for v in range(2, len(pins)):
                if set(pins[v]) <= cone:
                    cone.add(v)
            for v in cone:
                if changed(v) and v not in {local, local + 2}:
                    assert stops & {outside, outside + 2}
    print("paired redesign, both orientations and all complement stops passed")


if __name__ == "__main__":
    changing_selector()
    crossed_cones()
    pair_observations()
    first_meeting()
    glue()
    finite_face()
    paired_redesign()

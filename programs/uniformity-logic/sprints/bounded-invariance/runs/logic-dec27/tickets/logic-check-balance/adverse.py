"""Adverse controls for the unpadded half case. Run with python3 -B."""
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import sys

parent = Path(__file__).resolve().parent.parent / "logic-symmetry-balance"
for filename, digest in {
    "layout.py": "fe3b95b8f532d30343150eff76494071b0cee68d321ea69f428ae3033d2ecf06",
    "stars.py": "3a73b9c25c120a77f2c4f1de7df69580ead10585064355fbbd593f1e466192ed",
}.items():
    assert sha256((parent / filename).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(parent))
from layout import generate, link, parses, primary
from stars import anchor


def two_rows():
    """Single-cell trace, one side bit. Exhaust every free table in fixed roles."""
    roles = tuple(frozenset((2*i, 2*i+1)) for i in range(6))
    rows, _, left, _, right, _ = roles

    def matrix(g, i, j, code):
        for x, y in product(roles[i], roles[j]):
            if code >> (2*(x % 2) + y % 2) & 1:
                link(g, x, y)

    def flags(g, x, letters):
        # On a two-row chain the front must precede the rear in both orders.
        front = (letters >> x) & 1
        return all((g[x] & side < g[1-x] & side) if front
                   else (g[x] & side > g[1-x] & side) for side in (left, right))

    local = {}
    for b, c, letters in product(range(16), range(16), range(4)):
        g = [set() for _ in range(12)]
        matrix(g, 0, 2, b)
        matrix(g, 0, 4, c)
        local[b, c, letters] = sum(1 << x for x in rows | left | right
                                    if primary(g, roles, 2, x)
                                    and (x not in rows or flags(g, x, letters)))
    private = {}
    for triple in product(range(16), repeat=3):
        g = [set() for _ in range(12)]
        for i, mat in zip((0, 2, 4), triple):
            matrix(g, i, i+1, mat)
        private[triple] = sum(1 << x for i in (0, 2, 4) for x in roles[i]
                              if anchor(g, roles[i:i+2], x) == x)

    # The two tests consult disjoint free tables. Intersect voter sets.
    hits = set()
    histogram = [0]*7
    for spec, passing in local.items():
        for triple, valid in private.items():
            lost = 6 - (passing & valid).bit_count()
            histogram[lost] += 1
            if lost == 0:
                hits.add(spec + triple)

    # Generate admissible encodings from ranks and permutations alone.
    orders = list(permutations(range(2)))

    def cuts(a, b):
        return sum(1 << (2*x+y) for i, x in enumerate(a) for y in b[:i+1])

    def matching(pi):
        return sum(1 << (2*x+y) for x, y in enumerate(pi))

    expected = {(cuts(a, b), cuts(a, c), 1 << a[0], matching(u), matching(v), matching(w))
                for a, b, c, u, v, w in product(orders, repeat=6)}
    assert hits == expected and len(hits) == 64
    assert sum(histogram) == 2**22
    # Dropping partner privacy would accept both primaries sharing vertex 2.
    collision = [{2}, {2}, {0, 1}, set()]
    assert all(len(collision[x]) == 1 and anchor(collision, roles[:2], x) is None
               for x in rows)
    print("two rows by number of missing votes", histogram)


def toggle(g, x, y):
    g[x] ^= {y}
    g[y] ^= {x}


def copy_graph(g):
    return [v.copy() for v in g]


def check_starts():
    """Full pointed layouts, including independent changes in several roles."""
    tested = starts = 0

    def score(g, r, known, accept_row=lambda x: True):
        nonlocal tested, starts
        tested += 1
        starts += len(g)
        readings = list(parses(g, 2, r, False))
        assert len(readings) == len(g) and all(p == readings[0] for p in readings)
        if readings[0] is None:
            assert not known
            return len(g)
        assert known
        center, arms, roles = readings[0]
        slots = [center] + [x for a in arms for x in a]
        assert len(slots) % 2 == 0
        yes = set(slots[:len(slots)//2])
        covered = set(slots)
        for i in (0, 2, 4):
            for x in roles[i]:
                if (anchor(g, roles[i:i+2], x) == x and primary(g, roles, 2, x)
                        and (i or accept_row(x))):
                    yes.add(x)
                    y, = g[x] & roles[i+1]
                    assert not covered & {x, y}
                    covered.update((x, y))
        assert len(g) - 2*len(yes) == len(set(range(len(g))) - covered)
        return len(g) - 2*len(yes)

    for n in range(1, 5):
        edges = list(combinations(range(n), 2))
        for bits in product((0, 1), repeat=len(edges)):
            g = [set() for _ in range(n)]
            for (x, y), bit in zip(edges, bits):
                if bit:
                    link(g, x, y)
            assert score(g, 1, False) > 0

    base, (center, arms, roles) = generate(2, 1, 3, None)
    assert score(base, 1, True) == 0
    for v in (center, arms[0][0], arms[-1][-1], *map(min, roles)):
        h = copy_graph(base) + [set()]
        for x in base[v]:
            link(h, x, len(base))
        assert score(h, 1, any(v in role for role in roles)) > 0
    extra = [{x+len(base) for x in a} for a in base]
    for h in (base + [set(), set()], base + extra):
        assert score(h, 1, False) == len(h)

    # Shift one vertex between two partner roles, leaving the total unchanged.
    x = min(roles[1])
    a, = base[x] & roles[0]
    h = copy_graph(base)
    toggle(h, x, a)
    toggle(h, x, arms[1][0])
    toggle(h, x, arms[3][0])
    assert score(h, 1, True) == 2
    link(h, x, min(roles[2]))
    assert score(h, 1, True) == 4
    # Exchange both sets of column roles together with their mates.
    h = copy_graph(base)
    for i in range(2, 6):
        for x in roles[i]:
            toggle(h, x, arms[i][0])
            toggle(h, x, arms[i+2 if i < 4 else i-2][0])
    assert score(h, 1, True) == 0

    # One step, three columns. Transition letters follow a fixed 12-event path.
    # This tests the trace interface separately from the positive-input timer.
    g, (center, arms, roles) = generate(2, 4, 12, None)
    a, b, c = roles[0], roles[2], roles[4]
    rows = sorted(a, key=lambda x: len(g[x] & b))
    cols = sorted(c)
    front = [0, 1, 2, 3, 5, 7]
    rear = [4, 6, 8, 9, 10, 11]
    merged = [i for pair in zip(front, rear) for i in pair]
    bits = [arm[0] for arm in arms[6:10]]
    for i, x in enumerate(rows):
        for rank, y in enumerate(cols):
            if (rank <= merged.index(i)) != (y in g[x]):
                toggle(g, x, y)
        for k, y in enumerate(bits):
            if bool(i >> k & 1) != (y in g[x]):
                toggle(g, x, y)
    assert len(g) == 1 + sum(map(len, arms)) + 12*2*3

    def check_trace(h):
        def letter(x):
            return sum(1 << k for k, y in enumerate(bits) if y in h[x])

        def local(x):
            i = letter(x)
            if i >= 12:
                return False
            for side, order in ((b, list(range(12))), (c, merged)):
                before = {z for z in a if h[z] & side < h[x] & side}
                after = {z for z in a if h[x] & side < h[z] & side}
                nxt = {z for z in after if all(h[z] & side <= h[w] & side for w in after)}
                k = order.index(i)
                if bool(before) != (k > 0) or bool(after) != (k < 11):
                    return False
                if sorted(map(letter, nxt)) != order[k+1:k+2]:
                    return False
            return True

        return score(h, 4, True, local)

    assert check_trace(g) == 0
    for x, y in product(rows, bits):
        h = copy_graph(g)
        toggle(h, x, y)
        assert check_trace(h) > 0
    # Remove a partner and compact the labels, then duplicate a different mate.
    v = min(roles[5])
    h = [{y - (y > v) for y in adj if y != v} for i, adj in enumerate(g) if i != v]
    assert score(h, 4, True) == 1
    w = min(roles[5] - {v})
    h.append(set())
    for y in h[w - (w > v)]:
        link(h, y, len(h)-1)
    assert len(h) == len(g) and score(h, 4, True) == 4
    print("whole graphs", tested, "pointed readings", starts)


def reverse():
    """The actual input graph stays fixed while the auxiliary order varies."""
    def truth(g, order):
        if not order or any(x == y or x not in g[y] for x in order for y in g[x]):
            return False
        # theta asserts that the first vertex has a neighbor.
        u = [x for x in order if g[x]]
        v = [x for x in order if not g[x]]
        if not u or not v:
            return False
        succ = dict(list(zip(u, u[1:])) + list(zip(v, v[1:])))
        pairs = set()
        while True:
            step = {(u[0], v[0])} | {(succ[x], succ[y]) for x, y in pairs
                                     if x in succ and y in succ}
            if step == pairs:
                break
            pairs = step
        assert pairs == set(zip(u, v))
        return (u[-1], v[-1]) in pairs and order[0] in u

    assert not truth([], ())
    for invalid in ([{0}, set()], [{1}, set()]):
        assert not any(truth(invalid, p) for p in permutations(range(2)))
    trials = balanced = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for bits in product((0, 1), repeat=len(edges)):
            g = [set() for _ in range(n)]
            for (x, y), bit in zip(edges, bits):
                if bit:
                    link(g, x, y)
            answers = {truth(g, order) for order in permutations(range(n))}
            assert (len(answers) == 2) == (2*sum(map(bool, g)) == n)
            trials += 1
            balanced += len(answers) == 2
    assert balanced == 6  # single edges on four labelled vertices
    print("reverse simple graphs", trials, "balanced", balanced)


def signals():
    """Count simultaneous moves and same-tick propagation at the delimiters."""
    tested = 0
    for j, d in product(range(1, 10), range(1, 5)):
        clock = 0
        head = 0
        for move in [1] + [1]*j + [-1] + [-1]*j + [0]:
            head += move
            clock += 1
        assert head == 0
        pos, direction = [0]*d, [1]*d
        while True:
            clock += 1
            for i in range(d):
                nxt = pos[i]+direction[i]
                if 0 <= nxt <= j+1:
                    pos[i] = nxt
                    break
                direction[i] *= -1
            else:
                break
        assert clock == 2*j+3+(j+2)**d
        tested += 1
    print("timer traces", tested)


if __name__ == "__main__":
    two_rows()
    check_starts()
    reverse()
    signals()

"""Independent finite controls for the two low-nullity predicates (Python 3).

A wire is a packed truth table, one bit per input graph. The circuit routines
use & and | on wires. The structural checks, family selection and truth tables
are external to that circuit and may inspect individual graphs freely.
"""
from itertools import combinations_with_replacement, permutations
from random import Random


def indices(bits):
    while bits:
        lo = bits & -bits
        yield lo.bit_length()-1
        bits -= lo


def scopes(n):
    return [sum(1 << (i*n+j) for j in range(n)) for i in range(n)] + [
        sum(1 << (i*n+j) for i in range(n)) for j in range(n)]


def stats(n, graph):
    # Count components by vertex-set mergers, retaining isolated vertices.
    parts = [{i} for i in range(2*n)]
    for e in indices(graph):
        u, v = divmod(e, n)
        part = parts[u] | parts[n+v]
        for w in part:
            parts[w] = part
    groups = [group for i, group in enumerate(parts) if i == min(group)]
    d = graph.bit_count() - 2*n + len(groups)
    return d, all(len(group) % 2 == 0 for group in groups)


def peel(edges, rows):
    while True:
        prior = edges
        for row in rows:
            piece = edges & row
            if piece and not (piece & (piece-1)):
                edges ^= piece
        if prior == edges:
            return edges


def potential(n, core, rows):
    # When the core has no leaves, each nontrivial component contains a cycle.
    d, _ = stats(n, core)
    components = d - core.bit_count() + sum(bool(core & row) for row in rows)
    return d, 2*d - components


def check_steps(n, cores, rows):
    scores = {g: potential(n, g, rows) for g in cores}
    tested = bridges = 0
    for g, (d, h) in scores.items():
        assert h <= max(0, 2*d-1)
        for e in indices(g):
            rest = peel(g ^ (1 << e), rows)
            dd, hh = scores[rest]
            assert hh < h and d-dd in (0, 1)
            if d == dd:
                bridges += 1
                assert h-hh == 1
            tested += 1
    return tested, bridges


def chain(k, width):
    # k disjoint even cycles, joined in sequence by bridges. Removing
    # every bridge first attains 2k-1 pivots regardless of cycle length.
    n = k * width
    rows = scopes(n)
    cycles = cuts = 0
    for j in range(k):
        start = j*width
        for i in range(width):
            for z in [i, (i+1) % width]:
                cycles |= 1 << ((start+i)*n + start+z)
        if j:
            cuts |= 1 << ((start-1)*n + start)
    g = cycles | cuts
    assert peel(g, rows) == g and potential(n, g, rows) == (k, 2*k-1)
    for e in [*indices(cuts), *(i*width*(n+1) for i in range(k))]:
        _, before = potential(n, g, rows)
        assert g >> e & 1
        g = peel(g ^ (1 << e), rows)
        assert potential(n, g, rows)[1] == before-1
    assert not g


def good(core, rows, tests):
    # The order is fixed for this list. A pivot must hit exactly one
    # as-yet unknown edge. Previously settled positions are irrelevant.
    for test in tests:
        if not core:
            break
        hits = test & core
        if hits.bit_count() != 1:
            return False
        core = peel(core ^ hits, rows)
    return not core


def schedules(n, D, cores, rows):
    h, m = max(0, 2*D-1), n*n
    if not D:
        assert cores == {0}
        return [()]
    rng = Random(431*n + D)
    size = (m-1).bit_length()
    pending = set(cores)
    selected = []
    # Instantiate the dyadic construction and keep the first schedule
    # covering each core. This is a finite nonuniform sample only.
    for _ in range(64):
        labels = [[rng.getrandbits(size) for _ in range(m)] for _ in range(h)]
        pools = [[sum(1 << e for e, u in enumerate(row) if u < (1 << (size-j)))
                  for j in range(size+1)] for row in labels]
        for chain_scales in combinations_with_replacement(range(size+1), h):
            tests = tuple(pool[j] for pool, j in zip(pools, reversed(chain_scales)))
            newly = {g for g in pending if good(g, rows, tests)}
            if newly:
                selected.append(tests)
                pending -= newly
            if not pending:
                return selected
    raise AssertionError(len(pending))


class Circuit:
    """Generate disjunctions over outcomes, then conjoin the lists."""
    def __init__(self, n):
        self.m = n*n
        self.one = (1 << (1 << self.m)) - 1
        self.x = [(self.one // (1 + (1 << (1 << j)))) << (1 << j)
                  for j in range(self.m)]
        self.rows = [tuple(indices(r)) for r in scopes(n)]

    def branch(self, tests, pattern, matching):
        # A domain is a pair of permission bits for zero and one.
        dom = [(self.one, x) for x in self.x]
        constraints = [(row, matching, 1) for row in self.rows]
        constraints += [(tuple(indices(t)), False, (pattern >> i) & 1)
                        for i, t in enumerate(tests)]
        answer = self.one
        for _ in range(2*self.m+1):
            update = dom.copy()
            for row, exact, want in constraints:
                # Summaries are either exact counts 0 and 1, or even and odd.
                def join(a, b):
                    z = a[0] & b[0]
                    if not exact:
                        z |= a[1] & b[1]
                    return z, (a[0] & b[1]) | (a[1] & b[0])
                prefix = [(self.one, 0)]
                for e in row:
                    prefix.append(join(prefix[-1], dom[e]))
                answer &= prefix[-1][want]
                suffix = (self.one, 0)
                for j in reversed(range(len(row))):
                    e = row[j]
                    other = join(prefix[j], suffix)
                    a, b = update[e]
                    update[e] = a & other[want], b & other[1-want]
                    suffix = join(dom[e], suffix)
            dom = update
        for a, b in dom:
            answer &= a | b
        return answer

    def run(self, lists, matching):
        result = self.one
        for tests in lists:
            accepts = 0
            for pattern in range(1 << len(tests)):
                accepts |= self.branch(tests, pattern, matching)
            result &= accepts
        return result


def packed(data):
    buf = bytearray()
    for g, x in enumerate(data):
        if g % 8 == 0:
            buf.append(0)
        if x:
            buf[-1] |= 1 << (g % 8)
    return int.from_bytes(buf, "little")


def verify(n, caps):
    rows = scopes(n)
    graphs = range(1 << (n*n))
    classifiers = list(map(lambda g: stats(n, g), graphs))
    cores = [peel(g, rows) for g in graphs]
    distinct = set(cores)
    by_core = {c: potential(n, c, rows)[0] for c in distinct}
    assert all(d == by_core[c] for (d, _), c in zip(classifiers, cores))
    tested, bridges = check_steps(n, distinct, rows)
    perms = [sum(1 << (i*n+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    yes = [packed(even for _, even in classifiers),
           packed(any(g & p == p for p in perms) for g in graphs)]
    assert not (yes[1] & ~yes[0])
    print(f"side {n}: graphs={len(graphs)} cores={len(distinct)} pivots={tested}"
          f" bridges={bridges} EVEN-only={(yes[0] & ~yes[1]).bit_count()}", flush=True)
    circuit = Circuit(n)
    for D in caps:
        wanted = {c for c, d in by_core.items() if d <= D}
        lists = schedules(n, D, wanted, rows)
        assert all(any(good(c, rows, seq) for seq in lists) for c in wanted)
        clipped = packed(d <= D for d, _ in classifiers)
        extra = []
        for matching in (False, True):
            got = circuit.run(lists, matching)
            target = yes[matching]
            assert not (target & ~got)  # includes unrestricted high-nullity yes graphs
            assert not (clipped & got & ~target)
            extra.append((got & ~target).bit_count())
        print(f"  D={D} under={clipped.bit_count()} lists={len(lists)}"
              f" words/list={1 << len(lists[0])} above-cap extras={extra}", flush=True)


if __name__ == "__main__":
    for k in (1, 2, 3, 6, 11):
        for width in (2, 3, 7, 17):
            chain(k, width)
    for n, caps in [(1, (0, 1)), (2, (0, 1, 2)), (3, (0, 1, 2, 3, 4)), (4, (0, 1, 2))]:
        verify(n, caps)

"""Finite controls. Use only published, deterministic siblings."""
import importlib.util
from itertools import product
from pathlib import Path
from random import Random

path = Path(__file__).resolve().parents[1] / "l3-certified-windows" / "fork.py"
spec = importlib.util.spec_from_file_location("fork", path)
fork = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fork)


def activation():
    parts = [tuple((u,) for u in range(12)),
             ((0, 1), (2, 9), (10, 6), (4, 7), (8, 3), (5, 11))]
    for _ in range(12):
        vertices = list(range(12))
        fork.RANDOM.shuffle(vertices)
        parts.append(tuple(zip(vertices[::2], vertices[1::2])))
    parts.append(((2, 6, 9), (1, 3), (0, 4), (5, 7), (8, 10), (11,)))
    loss = live = witness = total = probes = 0
    for part in parts:
        for bits in range(512):
            stars = fork.lists(bits)
            for pos, start in enumerate(fork.BRANCH):
                root = next(g for g in part if start in g)
                unit = next(i for i in range(2)
                            if start+(i+1) not in root)
                obs = 1 << (5 + 2*pos + unit)
                active = any(z & obs for z in fork.group_hull(stars, root))
                rank, projected = fork.ranks(stars, part, start, False)
                _, free = fork.ranks(stars, part, start, True)
                assert not active or projected == free
                yes = bool((bits & 7) == 7 if pos == 0 else bits >> 3 == 63)
                assert not yes or active
                witness += yes
                loss += free - projected
                live += active
                total += 1
                for a, z in [(rank, rank), (rank-2, rank), (rank+1, rank+2),
                             (rank-4, rank-3), (-50, -49), (70, 75)]:
                    A, c, n = 12, 3, 24
                    Z = A+z-a
                    j = max(0, min(n, rank-projected+A-a-c))
                    got = free+c+j
                    if active:
                        assert rank < a or got >= A
                        assert rank > z or got <= Z
                    probes += 1
    assert loss == 256
    print("rank comparisons, live, witnessed, inactive losses, shifts",
          total, live, witness, loss, probes)


def spans(allcols):
    out = {0}
    for x in allcols:
        out |= {z ^ x for z in out}
    return out


def tree_trial():
    # At each end use separate zero and one marginal coordinates.
    # A group can be disconnected. Local feasibility uses the full
    # homogeneous span and no global demand. The final bit transports
    # the total from the first socket only.
    n = 7
    edges = [(0, 1), (0, 2), (2, 3), (2, 4), (4, 5), (4, 6)]
    demand = 1 << (2*len(edges))
    incidences = [[i for i, e in enumerate(edges) if u in e] for u in range(n)]
    ranges = [range(1 << len(inc)) for inc in incidences]
    columns = [[sum(1 << (2*i + (z >> j & 1)) for j, i in enumerate(inc))
                | (demand if u == 0 else 0) for z in ranges[u]]
               for u, inc in enumerate(incidences)]
    groups = [tuple((i,) for i in range(n)), ((0, 2), (3, 4, 6), (1, 5)),
              ((0, 1, 4, 5), (2, 3, 6)), ((0, 1, 2, 3, 4, 5), (6,))]
    cases = 0
    for part in groups:
        base = None
        for bits in range(1 << n):
            enabled = [[v for j, v in enumerate(row)
                        if j.bit_count() % 2 == (bits >> u & 1)]
                       for u, row in enumerate(columns)]
            allcols = sum(enabled, [])
            assert (demand in spans(allcols)) == (bits.bit_count() % 2 == 0)
            ranks = []
            for group in part:
                internal = sum(3 << (2*i) for i, (u, v) in enumerate(edges)
                               if u in group and v in group)
                hull = spans(sum((enabled[u] for u in group), []))
                proj = {x & ~demand for x in hull if x & internal == 0}
                ranks.append(len(proj).bit_length()-1)
            if base is None:
                base = ranks
            assert base == ranks
            cases += 1
    print("logical parity cubes, assignments times partitions", cases)


def delayed():
    # One column controls the first permission of a path of length six.
    # A middle socket may belong to the same group as the initial one.
    diffs = 0
    for group in range(1, 63, 2):
        intern = sum(3 << (2*i) for i in range(5) if group >> i & 3 == 3)
        core = [1]
        for j in range(1, 6):
            if group >> j & 1:
                for a in (1, 2):
                    core.append(a << (2*j-2) | ((a << (2*j)) if j < 5 else 0))
        def image(cols):
            return {v for v in spans(cols) if v & intern == 0}
        assert len(image(core+[2])) == 2 * len(image(core))
        diffs += 1
    print("delayed leaf rank increments", diffs)


def code(counts, b):
    high = int(2*sum(counts[:3]) >= 3*b)
    t = high
    for x in counts:
        t = 2*t + int(8*x >= (5 if high else 3)*b)
    return t


def compare(counts, b, c):
    t = int(2*sum(counts[:3]) >= 3*b)
    for x in counts:
        t = 2*t + int(8*x >= (5 if c >= 64 else 3)*b)
    return t > c


def clipping():
    rng = Random(86281)
    trials = active = full = 0
    b = 32
    for c in range(128):
        old = [2 if c >> i & 1 else 30 for i in reversed(range(6))]
        true, replay = [], []
        for _ in range(160):
            j = rng.randrange(6)
            raw = [rng.randrange(33) for _ in range(6)]
            raw[j] = max(0, min(b, old[j]+rng.randrange(-8, 9)))
            # Earlier replies may feed a different count.
            k = (j+1) % 6
            def query(past):
                z = raw.copy()
                z[k] = min(b, z[k]+sum(past[-8:]))
                return z
            p = code(query(true), b)
            assert p != c
            true.append(p > c or p == c and bool(rng.randrange(2)))
            replay.append(compare(query(replay), b, c))
            assert true == replay
            active += int(p >= 64)
            full += true[-1]
            trials += 1
        for v in range(6):
            for z in range(b+1):
                raw = list(old)
                raw[v] = z
                assert compare(raw, b, c) == (code(raw, b) > c)
    print("adaptive calls, high first bit, true answers", trials, active, full)


def influence():
    tests = 0
    n = 6
    for a in product((-1, 0, 1), repeat=n):
        values = [sum(x for i, x in enumerate(a) if bits >> i & 1)
                  for bits in range(1 << n)]
        for k in range(-6, 8):
            flip = sum((s >= k) != (values[x ^ (1 << i)] >= k)
                       for x, s in enumerate(values) for i in range(n))
            assert flip**2 <= n * (1 << n)**2
            tests += 1
    print("linear thresholds including reversed and repeated signs", tests)


def rectangles():
    # The fourth ordered pair contributes no dimension in a full square.
    # The extra total coordinate can record an internal demand.
    perms = [1 << i | 1 << (2+j) | 16 for i in range(2) for j in range(2)]
    cases = 0
    for word in range(16):
        menu = [v for i, v in enumerate(perms) if word >> i & 1]
        base = spans(menu)
        assert any(spans([w for w in menu if w != v]) == base for v in perms)
        if menu:
            assert any(spans(menu+[v]) == base for v in perms)
        cases += 1
    for n in range(1, 30):
        orders = set()
        for length in range(n+1):
            orders.add(tuple(2*int(length >= j)-1 for j in range(1, n+1)))
        assert len(orders) == n+1
    print("corner restrictions, consecutive reversals", cases, sum(range(30)))


if __name__ == "__main__":
    activation()
    tree_trial()
    delayed()
    clipping()
    influence()
    rectangles()

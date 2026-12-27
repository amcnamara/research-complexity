"""Three-branch parity, projected coordinates and obstructions. Run in this directory."""
from itertools import product
from operator import xor
from functools import reduce
from random import Random
from pair import bit, degree, spaces, span


def preferred(e, x, y):
    """Allowed values for A, B, A+B on the plane. 2 means either bit."""
    return tuple(b if u in e else 2 for u, b in [(1, x), (2, y), (3, x ^ y)])


def possible(profiles):
    return [(u, b) for u in range(3) for b in range(2)
            if all(v[u] in (b, 2) for v in profiles)]


def planes():
    states = [(e, r) for e in spaces(2)
              for r in sorted({preferred(e, x, y) for x, y in product(range(2), repeat=2)})]
    assert len(states) == 11
    counts = []
    failures = [0]*5
    for k in [2, 3, 4]:
        tested = trivial = bad = 0
        for data in product(states, repeat=k):
            rows, votes = zip(*data)
            if len(frozenset.intersection(*rows)) != 1:
                continue
            tested += 1
            if not possible(votes):
                assert k == 4
                bad += 1
                failures[sum(len(w) == 4 for w in rows)] += 1
            if any(all(u not in e for e in rows) for u in (1, 2, 3)):
                trivial += 1
        counts.append((k, tested, trivial, bad))
    print("four-branch failures by number of full planes", failures)
    assert failures == [0, 96, 720, 96, 0]
    print("branches, zero common, unused direction, no common cut", counts)


def assign(rows, x):
    return sum(bit(m, x) << i for i, m in enumerate(rows))


def sample(rng, n, c):
    """One cut with c shared bits, n other bits, arbitrary offsets on shared bits."""
    basis = spaces(n)
    candidates = list(basis)
    while True:
        rows = [rng.choice(candidates) for _ in range(3)]
        if len(frozenset.intersection(*rows)) == 1:
            break
    domain = range(1 << (c+n))
    low = (1 << n) - 1
    rank = rng.randrange(1, min(2, n) + 1)
    while True:
        a = rng.randrange(1, low + 1)
        b = rng.randrange(low + 1)
        if len(span([a, b])) == 1 << rank:
            break
    ports, tables, votes = [], [], []
    for w in rows:
        labels = [(x >> n, assign(basis[w], x & low)) for x in domain]
        names = sorted(set(labels))
        accepted = {name for name in names if rng.getrandbits(1)}
        if len(accepted) % 2 == 0:
            accepted.symmetric_difference_update([names[0]])
        tables.append([int(v in accepted) for v in labels])
        # Functions of the shared bits need not be affine.
        u, v = [[rng.getrandbits(1) for _ in range(1 << c)] for _ in range(2)]
        p, q = ([bit(m, x) ^ offset[x >> n] for x in domain]
                for m, offset in ((a, u), (b, v)))
        ports.append((p, q))
        lifts = [labels.index(name) for name in accepted]
        va = reduce(xor, (p[x] for x in lifts))
        vb = reduce(xor, (q[x] for x in lifts))
        pref = tuple(z if m in w else 2 for m, z in ((a, va), (b, vb), (a ^ b, va ^ vb)))
        votes.append(pref)
    if rank == 2:
        cut, value = rng.choice(possible(votes))
        vals = [value] * 3
    else:
        cut = 0
        vals = [p[0] if p[0] != 2 else rng.randrange(2) for p in votes]
    u = [a, b, a ^ b][cut]
    direction = u & -u
    bases = [v for v in range(1 << n) if not bit(u, v)]
    # The columns of the inclusion of ker u are obtained by solving for
    # the pivot bit on the unit inputs of the remaining coordinates.
    cols = [t ^ (direction if bit(u, t) else 0)
            for t in (1 << j for j in range(n)) if t != direction]
    assert span(cols) == set(bases)
    projected = []
    shifted = nonlinear = False
    for w, val, (p, q), tab in zip(rows, vals, ports, tables):
        new = frozenset(assign(cols, v) for v in w)
        assert len(new) << (u in w) == len(w)
        projected.append(new)
        selected = [p, q, [i ^ j for i, j in zip(p, q)]][cut]
        sliced = {}
        offsets = [selected[z << n] ^ val for z in range(1 << c)]
        nonlinear |= degree(offsets) > 1
        shifted |= any(offsets)
        for z, idx in product(range(1 << c), range(1 << (n-1))):
            v = reduce(xor, (t for i, t in enumerate(cols) if idx >> i & 1), 0)
            x = (z << n) | (v ^ (direction * offsets[z]))
            assert selected[x] == val
            label = (z, tuple(bit(t, idx) for t in sorted(new)))
            assert sliced.setdefault(label, tab[x]) == tab[x]
            if rank == 1:
                # The two port values are independent of every surviving private bit.
                y = (z << n) | (direction * offsets[z])
                assert (p[x], q[x]) == (p[y], q[y])
            else:
                linear = (val & q[x], val & p[x], (1 ^ val) & p[x])[cut]
                assert p[x] & q[x] == linear
        assert len(sliced) == len(new) << c
        assert sum(sliced.values()) & 1
    before = span(frozenset.union(*rows))
    after = span(frozenset.union(*projected))
    assert len(after) << (u in before) == len(before)
    grown = len(frozenset.intersection(*projected)) > 1
    return rank == 1, rank == 2, shifted, nonlinear, grown, vals[0] != vals[1] or vals[1] != vals[2]


def reaching():
    """A circuit whose data cuts reach a blocked unmodified step."""
    tags = [(0, 0), (1, 0), (0, 1)]
    for (s, t), data in product(tags, range(512)):
        x, y, z = [[data >> (3*i + j) & 1 for i in range(3)] for j in range(3)]
        def mux(v):
            return v[0] ^ (s & (v[0] ^ v[1])) ^ (t & (v[0] ^ v[2]))
        # 00,10,01 are the only promised addresses, so s*t = 0.
        u, v = mux(x), mux(y)
        common = (u & v) ^ ((1 ^ t) & v) ^ ((1 ^ s) & u) ^ 1 ^ s ^ t
        k = s + 2*t
        assert common & mux(z) == (1 ^ x[k] ^ t) & (1 ^ y[k] ^ s) & z[k]
    # After the first four cuts x0=x1=x2, y0=y1=y2. Each original branch
    # accepts exactly the projected point x=t, y=s, z_k=1. First product inputs on
    # those points are (t,s), independent of the unused z coordinates.
    points = [(t, s) for s, t in tags]
    w = span([1, 2])
    pref = [preferred(w, *p) for p in points]
    assert not possible(pref)
    # Exhaust every data equation including all remaining z's and arbitrary
    # selector-dependent right sides. Affineness requires equal directional
    # differences on all three fibers of the restricted gate.
    eligible = 0
    for u in range(1, 32):
        kernel = [x for x in range(32) if not bit(u, x)]
        for rhs in product(range(2), repeat=3):
            slopes = []
            for k, ((s, t), b) in enumerate(zip(tags, rhs)):
                keep = [x for x in range(32) if bit(u, x) == b]
                image = {(x & 1, x >> 1 & 1, x >> (2+k) & 1) for x in keep}
                if (t, s, 1) not in image:
                    break
                def gate(x):
                    return (x & 1) & (x >> 1 & 1)
                slopes.extend(tuple(gate(x) ^ gate(x ^ h) for h in kernel) for x in keep)
            else:
                eligible += 1
                assert len(set(slopes)) > 1
    # A fourth branch with a private coordinate sees no direction of this plane.
    assert not possible(pref + [preferred(span([]), 0, 0)])
    return eligible


if __name__ == "__main__":
    planes()
    print("1536 promised inputs and 248 cuts, preserving all three", reaching())
    rng = Random(122703)
    records = [sample(rng, n, c) for c in range(4) for n in range(1, 5) for _ in range(240)]
    print("rank one, rank two, shifted, nonlinear, shared space grew, unequal constants",
          [sum(col) for col in zip(*records)])

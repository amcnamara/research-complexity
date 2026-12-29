"""Small checks of the field cut and witness rectangles in two.md."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from random import Random


def cut():
    # Six bit positions, each with a support of at most two of four fields.
    # Try every multiset, including omitted bits and point supports.
    supports = [i for i in range(16) if i.bit_count() <= 2]
    cases = Counter()
    for start in combinations_with_replacement(supports, 6):
        # Use 1/2 for a toy threshold so all branches occur. Only the
        # residual-support and second-moment assertions are checked here.
        core, chosen = list(start), 0
        for _ in range(2):
            fields = [1 << i for i in range(4) if not chosen & (1 << i)]
            field = max(fields, key=lambda f: sum(bool(f & s) for s in core))
            keep = [s for s in core if s & field]
            if 2*len(keep) < len(core):
                break
            chosen |= field
            core = keep
        cases[chosen.bit_count()] += 1
        remaining = [v ^ chosen for v in core]
        assert all(chosen & v == chosen for v in core)
        n = len(core)
        degree = [sum((s >> j) & 1 for s in remaining) for j in range(4)]
        assert 2*max(degree) <= n
        usable = [sum(s & other == 0 for s in remaining) for other in range(16)]
        assert 4*sum(usable) >= 16*n
        variance = 16*sum(u*u for u in usable)-sum(usable)**2
        overlap = sum(bool(u & v) for u in remaining for v in remaining)
        assert variance <= 256*overlap <= 256*sum(d*d for d in degree) <= 256*n*n
    return dict(cases)


def bit(word, i):
    return (word >> i) & 1


def views(seed, same):
    # A grid has 4 rows and 4 columns. Each coordinate uses four bits.
    # The three grids have respectively two, one and zero designated names.
    rng = Random(seed)
    u, v = (rng.getrandbits(32) for _ in range(2))
    a, b, e = [rng.sample(range(4), 4) for _ in range(3)]
    ctrl = seed % 2

    def name(perm, cell, mask):
        return mask ^ sum(bit(cell, j) << i for i, j in enumerate(perm))

    def special(i, cell):
        if i == 0:
            return name(a, cell, 0), name(b, cell, 13)
        if i == 1:
            return (name(e, cell, 9),)
        return ()

    def h(i, cell):
        return tuple(bit(z, j) for z, j in zip((u, u if same else v), special(i, cell)))

    # The two primary fields of word zero range over the same ranks even
    # when placed on a single record, in unrelated orders. Word one uses
    # the very same physical ranks in a different record.
    first, second = [set(rng.sample(range(16), 12)) for _ in range(2)]
    domains = []
    for i in range(3):
        assert len({special(i, x) for x in range(16)}) == (16 if i < 2 else 1)
        domains.append({x for x in range(16)
                        if all(j in pool for j, pool in zip(special(i, x), [first, second]))})
    assert len(domains[0]) >= 8

    def records(x):
        # Each active bit appears twice. Residual names mix words 1 and 2.
        # Tables can be on the opposite side of the cut from their names.
        i, j = special(0, x[0])
        k, = special(1, x[1])
        left = 16 | (x[1] & 12) | (x[2] >> 2)
        right = ((x[1] & 3) << 2) | (x[2] & 3)
        tab_left = (x[2] >> 2) | (ctrl << 2) | 8
        tab_right = (x[2] & 3) | (ctrl << 2)
        return ((i, j if same else 31, 6), (k, left, tab_right),
                (right, 30 if same else j, tab_left))

    def printed_view(x):
        return tuple((bit(z, l), bit(z, r), tab)
                     for z, (l, r, tab) in zip([u, u, v], records(x)))

    # Construct one-sided equivalence classes without consulting the
    # record views. Column and row indices of each vector are joined
    # only after forming the two independent classes.
    lefts, rights = defaultdict(list), defaultdict(list)
    for idx in product(range(4), repeat=3):
        code = 4*idx[1]+idx[2]
        lefts[(bit(u, 16+code), idx[2])].append(idx)
        rights[(bit(v, code), idx[2])].append(idx)

    observed = defaultdict(set)
    for x in product(*domains):
        observed[printed_view(x)].add(x)
    for key, actual in observed.items():
        (i, j, _), (k, l, tab_r), (r, p, tab_l) = key
        wanted = ((i, j if same else p), (k,), ())
        rows = lefts[(l, tab_l & 3)]
        cols = rights[(r, tab_r & 3)]
        predicted = set()
        for row, col in product(rows, cols):
            x = tuple(4*y+z for y, z in zip(row, col))
            if all(d in domains[g] and h(g, d) == wanted[g] for g, d in enumerate(x)):
                predicted.add(x)
        assert predicted == actual
    return len(observed), sum(map(len, observed.values()))


if __name__ == "__main__":
    print("designated fields across support multisets", cut())
    for same in [True, False]:
        sizes = [views(seed, same) for seed in range(8)]
        print("same record", same, "classes", sum(n for n, _ in sizes),
              "points", sum(t for _, t in sizes))

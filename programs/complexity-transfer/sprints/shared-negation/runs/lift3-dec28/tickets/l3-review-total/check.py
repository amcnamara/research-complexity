"""Small adversarial checks for the total occurrence argument."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product


# C reuses L, which can reach the same J directly or through K.
# G can require a or b at different occurrences. Only a, b and c are marked.
GATES = {
    'A': ('and', 'a', 'c'), 'B': ('and', 'b', 'c'),
    'G': ('or', 'A', 'B'), 'J': ('and', 'G', 'G'),
    'K': ('and', 'J', 'G'), 'L': ('or', 'J', 'K'),
    'C': ('and', 'L', 'L'), 'out': ('and', 'C', 'free'),
}


@cache
def proofs(wire):
    if wire not in GATES:
        return {(wire,)}
    op, u, v = GATES[wire]
    if op == 'and':
        return {(wire, a, b) for a, b in product(proofs(u), proofs(v))}
    return {(wire, a) for a in proofs(u) | proofs(v)}


def addresses(tree, path=()):
    if isinstance(tree, int):
        yield path, tree, 0
        return
    mass = int(tree[0] in ('a', 'b', 'c'))
    for i, child in enumerate(tree[1:], 1):
        for p, node, m in addresses(child, path + (i,)):
            yield p, node, m
            if len(p) == len(path) + 1:
                mass += m
    yield path, tree, mass


def replace(tree, path, hole):
    if not path:
        return hole
    i = path[0]
    return tree[:i] + (replace(tree[i], path[1:], hole),) + tree[i + 1:]


def split(tree, t):
    pieces = []
    while True:
        cuts = [(p, u, m) for p, u, m in addresses(tree) if m >= t]
        if not cuts:
            break
        path, piece, mass = max(cuts, key=lambda c: len(c[0]))
        assert t <= mass <= 2 * (t - 1) and piece[0] in GATES
        tree = replace(tree, path, len(pieces))
        pieces.append(piece)
    pieces.append(tree)
    names = [None] * (len(pieces) - 1)
    for parent, piece in enumerate(pieces):
        for _, child, _ in addresses(piece):
            if isinstance(child, int):
                assert child < parent and names[child] is None
                names[child] = (parent, pieces[child][0])
    assert None not in names
    return tuple(names), pieces


def fill(piece, done):
    if isinstance(piece, int):
        return done[piece]
    return (piece[0], *(fill(child, done) for child in piece[1:]))


def recombine():
    total = changed = root_holes = mixed = 0
    for root, t in product(('C', 'out'), (2, 3, 4, 5)):
        groups = defaultdict(list)
        for tree in proofs(root):
            # Restrict donors to an even number of a leaves, so a splice
            # can yield a valid proof outside the chosen set of donors.
            if sum(node == ('a',) for _, node, _ in addresses(tree)) % 2:
                continue
            names, parts = split(tree, t)
            groups[names].append(parts)
        for group in groups.values():
            # Take every distinct choice of a donor piece for each number.
            for parts in product(*(set(col) for col in zip(*group))):
                done = []
                for piece in parts:
                    done.append(fill(piece, done))
                proof = done[-1]
                assert proof in proofs(root)
                values = {node[0] for _, node, _ in addresses(proof) if len(node) == 1}
                mixed += {'a', 'b'} <= values
                for gate, (op, u, v) in GATES.items():
                    if (all if op == 'and' else any)(c in values for c in (u, v)):
                        values.add(gate)
                assert root in values
                total += 1
                root_holes += isinstance(parts[-1], int)
                changed += sum(node == ('a',) for _, node, _ in addresses(proof)) % 2
    assert mixed and root_holes and changed
    print('piece choices, both OR branches used, root holes, outside donor set:',
          total, mixed, root_holes, changed)


def subsets(mask):
    sub = mask
    yield sub
    while sub:
        sub = (sub - 1) & mask
        yield sub


def ordinary(w):
    return (w ^ (w >> 4)) & 15


def parity_tests():
    # The two matchings repeat all four edges, with independent data.
    # x and y change only in the first matching. Each selected endpoint
    # supplies one constraint, regardless of the other endpoint's reads.
    counts = [0, 0]
    for center in range(256):
        for f, d in product(range(16), repeat=2):
            if f.bit_count() != d.bit_count() or f == d:
                continue
            x, y = center ^ f, center ^ d
            changes = f ^ d
            hub = x.bit_count() % 2
            assert hub == y.bit_count() % 2
            target = (ordinary(y) & (f & ~d)) | (ordinary(x) & (d & ~f))
            assert target == ordinary(center) & changes
            # Enumerate both choices at every changed information leaf.
            # Other endpoints there have both options, so impose no test.
            options = [x ^ bits for bits in subsets(changes)]
            assert len(set(options)) == 1 << changes.bit_count()
            soluble = [z for z in options if ordinary(z) & changes == target
                       and z.bit_count() % 2 == hub]
            distance = (f & ~d).bit_count()
            assert changes.bit_count() * 2 == 4 * distance
            assert soluble == ([] if distance % 2 else [center ^ (f & d)])
            counts[distance % 2] += 1
    assert all(counts)
    print('distinct donor pairs, even completions and odd contradictions:', *counts)


def families(prefix, pool):
    # All nonempty cliques under the even-difference condition.
    for i, f in enumerate(pool):
        more = prefix + (f,)
        yield more
        yield from families(more, [d for d in pool[i + 1:]
                                   if (f & ~d).bit_count() % 2 == 0])


def distinguishes(family, coords):
    return len({f & coords for f in family}) == len(family)


def projections():
    n = 6
    masks = sorted(range(1 << n), key=int.bit_count)
    count = checked = 0
    for k in range(n + 1):
        for family in families((), [m for m in masks if m.bit_count() == k]):
            count += 1
            best = n
            for s in masks:
                if s.bit_count() > best:
                    break
                if not distinguishes(family, s):
                    continue
                best = s.bit_count()
                assert distinguishes(family, ~s)
                code = {(small == (f & s), small) for f in family
                        for small in [min(f & s, f & ~s, key=int.bit_count)]}
                assert len(code) == len(family)
                assert all(sm.bit_count() <= k // 2 for _, sm in code)
                checked += 1
    # With parity removed, three singletons need two coordinates.
    assert distinguishes((1, 2, 4), 3) and not distinguishes((1, 2, 4), ~3)
    print('uniform families, minimum coordinate sets:', count, checked)


if __name__ == '__main__':
    recombine()
    parity_tests()
    projections()

"""Small structural tests for guard.md and resources.md.  Standard library only."""
from itertools import combinations, permutations, product
from math import comb, prod


def permute(x, order):
    return sum(((x >> i) & 1) << j for i, j in enumerate(order))


def separating_mask(prefixes):
    mask = 0
    for x, y in combinations(sorted(prefixes), 2):
        if not (x ^ y) & mask:
            mask |= (x ^ y) & -(x ^ y)
    return mask


def check_guards():
    h = 4
    perms = list(permutations(range(h)))
    moved = {mask: [[permute(x, order) for x in range(1 << h)]
                    for order in perms if permute(mask, order) == mask
                    and all(i == j or not (mask >> i) & 1
                            for i, j in enumerate(order))]
             for mask in range(1 << h)}
    count = labels = copies = 0
    for prefix in range(1 << h):
        outside = [i for i in range(4 << h) if i >> 2 != prefix]
        for q in range(3):
            for pins in combinations(outside, q):
                mask = separating_mask({i >> 2 for i in pins} | {prefix})
                assert mask.bit_count() <= q
                keys = [((i >> 2) & mask, i % 4) for i in pins]
                assert len(set(keys)) == q
                assert all(pre != prefix & mask for pre, _ in keys)
                targets = {action[prefix] for action in moved[mask]}
                assert len(targets) == comb(h - mask.bit_count(),
                                             (prefix & ~mask).bit_count())
                for action in moved[mask]:
                    assert keys == [(action[i >> 2] & mask, i % 4) for i in pins]
                    assert all(action[i >> 2] not in targets for i in pins)
                for values in product((0, 1), repeat=q):
                    ones = {key for key, value in zip(keys, values) if value}
                    assert tuple(int(k in ones) for k in keys) == values
                    labels += 1
                count += 1
                copies += len(targets)
    print("guard sets, labelings, copies", count, labels, copies)
    h, prefix = 7, 7
    prescriptions = {}
    for order in permutations(range(h)):
        target = permute(prefix, order)
        transported = {permute(1 << i, order): (prefix >> i) & 1 for i in range(h)}
        assert all(transported[1 << j] == (target >> j) & 1 for j in range(h))
        assert prescriptions.setdefault(target, transported) == transported
    assert len(prescriptions) == comb(h, prefix.bit_count())
    for a, b in combinations(prescriptions.values(), 2):
        assert any(a[pin] != b[pin] for pin in a)
    print("incompatible unit prescriptions", len(prescriptions))


def toy_yes(n, t):
    # A small predicate containing the entire ball, with two extra dense words.
    even = sum(1 << i for i in range(0, n, 2))
    return {x for x in range(1 << n) if x.bit_count() <= t} | {
        even, ((1 << n) - 1) ^ even}


def check_feedback():
    n, b, t = 8, 4, 2
    yes = toy_yes(n, t)
    block, active = (1 << b) - 1, (1 << t) - 1
    projections = sorted({x & block for x in yes})
    index = {a: i + 1 for i, a in enumerate(projections)}
    cells = {}
    for x in range(1 << n):
        a, z = x & block, x & ~block
        local = int(bool(a & ~active))
        guard = local | int(bool(z))
        masked = a if guard else 0
        code = index.get(masked, 0)
        decision = bool(code and (projections[code - 1] | z) in yes)
        assert decision == (x in yes)
        trace = (local, guard, code, decision)
        cells.setdefault(trace, set()).add((a, z))
    for pairs in cells.values():
        assert pairs == set(product({x for x, _ in pairs}, {y for _, y in pairs}))
    assert cells[(0, 0, index[0], True)] == {(x, 0) for x in range(1 << t)}
    print("OR inputs, rectangles, common cube size", 1 << n, len(cells), 1 << t)


def build_tree(first, size, children):
    if size == 1:
        return 1 << first
    k = size // 2
    left = build_tree(first, k, children)
    right = build_tree(first + k, size - k, children)
    children[left | right] = (left, right)
    return left | right


def locate(x, root, children):
    left, right = children[root]
    steps = 1
    if x & left:
        node = left
    else:
        steps += 1
        if not x & right:
            return 0, steps
        node = right
    while node in children:
        left, right = children[node]
        node = left if left & x else right
        steps += 1
    return node, steps


def fibers(size, first, taps):
    # Only the root is omitted.  Include the raw leaves.
    assert len(taps) == 2 * size - 2
    words = [0] + [1 << i for i in range(first, first + size)]
    answers = [sum(int(bool(x & tap)) << j for j, tap in enumerate(taps))
               for x in words]
    counts = []
    for subset in range(1 << len(taps)):
        histogram = {}
        for a in answers:
            label = a & subset
            histogram[label] = histogram.get(label, 0) + 1
        d = subset.bit_count()
        assert len(histogram) <= d + 1
        largest = max(histogram.values())
        assert largest > 1 or d >= size
        counts.append((d, largest))
    return counts


def check_taps():
    cases = tests = live = total = fixed = 0
    for n in range(2, 11, 2):
        for t in range(1, n // 2 + 1):
            children = {}
            groups = []
            sizes = [n // t + (i < n % t) for i in range(t)]
            first = 0
            distributions = []
            for size in sizes:
                root = build_tree(first, size, children)
                groups.append(root)
                taps = [i for node, pair in children.items()
                        if node & root for i in pair]
                distributions.append(fibers(size, first, taps))
                first += size
            assert len(children) == n - t
            assert (len(children) - t + len(children) + len(children) - 1
                    + n == 4 * n - 4 * t - 1)
            yes = toy_yes(n, t)
            index = {x: i + 1 for i, x in enumerate(sorted(yes))}
            live_here = 0
            for x in range(1 << n):
                guard = any(x & l and x & r for l, r in children.values())
                masked = x if guard else 0
                assert guard == any((x & g).bit_count() > 1 for g in groups)
                assert (masked in yes) == (x in yes)
                tests += 1
                if x not in yes:
                    continue
                live += 1
                if guard:
                    assert index[masked] == index[x]
                else:
                    live_here += 1
                    reconstructed = 0
                    for g in groups:
                        y, depth = locate(x, g, children)
                        assert depth <= 1 + (g.bit_count() - 1).bit_length()
                        reconstructed |= y
                    assert reconstructed == x
            assert live_here == prod(size + 1 for size in sizes)
            total += live_here
            for observation in product(*distributions):
                d = sum(slot[0] for slot in observation)
                largest = prod(slot[1] for slot in observation)
                assert largest > 1 or d >= n
                assert largest >= ((n + t) // (d + t)) ** t
                fixed += 1
            cases += 1
    print("groupings, words, accepted, hidden product, fixed tap subsets",
          cases, tests, live, total, fixed)


if __name__ == "__main__":
    check_guards()
    check_feedback()
    check_taps()

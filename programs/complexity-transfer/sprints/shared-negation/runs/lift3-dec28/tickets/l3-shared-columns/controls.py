"""Small explicit checks for the shared-column proof. Standard library only."""

from collections import defaultdict
from itertools import combinations, product
from math import comb


def bits(mask):
    return (i for i in range(mask.bit_length()) if (mask >> i) & 1)


def subsets(items, k):
    for group in combinations(items, k):
        yield sum(1 << i for i in group)


# A logical four-cycle. Links 0 and 1 form one matching.
links = ((0, 1), (2, 3), (1, 2), (3, 0))
inc = tuple(sum(1 << j for j, e in enumerate(links) if i in e) for i in range(4))
menus = tuple(tuple(y for y in range(16) if y & ~mask == 0) for mask in inc)
words = [tuple(x & mask for mask in inc) for x in range(16)]
matching = (0, 1)


def exclusive(left, right):
    return sum(1 << e for e in matching
               if {((left >> i) & 1, (right >> i) & 1) for i in links[e]}
               == {(1, 0), (0, 1)})


def shared(left, right):
    return sum(1 << e for e in matching
               if all(left & right & (1 << i) for i in links[e]))


def mix(x, left, y, right):
    # For each endpoint, empty means one tuple is free to choose in the hybrid.
    return tuple(frozenset(word[i] for word, rows in ((words[x], left), (words[y], right))
                           if rows & (1 << i)) for i in range(4))


def forced_conflict(z):
    # A link can insist on opposite bits iff the endpoint demands are both fixed.
    for e, (i, j) in enumerate(links):
        a = {t >> e & 1 for t in z[i]}
        b = {t >> e & 1 for t in z[j]}
        if a.isdisjoint(b):
            return True
    return False


def possible_conflict(z):
    return any(forced_conflict(filled) for filled in product(*[
        (values,) if values else tuple((u,) for u in menus[i])
        for i, values in enumerate(z)
    ]))


def fibers():
    groups = defaultdict(list)
    for x, a, b in product(range(16), repeat=3):
        if a | b != 15:
            continue
        free = exclusive(a, b)
        for k in (1, 2):
            for t in subsets(bits(free), k):
                groups[k, x ^ t].append((x, a, b, t))

    total = compatible = changed = repairs = 0
    for (k, center), group in groups.items():
        for y, c, d, u in group:
            seen = set()
            inside = shared(c, d)
            for x, a, b, t in group:
                total += 1
                assert x ^ t == center == y ^ u and (x ^ y) == (t ^ u)
                hybrids = (mix(x, a, y, d), mix(y, c, x, b))
                for z in hybrids:
                    assert sum(len(row) > 1 for row in z) <= (x ^ y).bit_count() <= 2*k
                    if any(not row for row in z):
                        assert possible_conflict(z)
                        repairs += 1
                if any(possible_conflict(z) for z in hybrids):
                    continue
                compatible += 1
                changed += (x != y)
                assert t & ~u & ~inside == 0
                seen.add((x, t))
            # The full neighborhood is an upper bound on any mutually compatible fiber.
            assert len(seen) <= comb(k + inside.bit_count(), k)
    assert changed and repairs
    return len(groups), total, compatible, changed, repairs


def layer_branch(z):
    # Use only link 0 for the induced matching, 2 and 3 are the common vertices.
    def q(i, value):
        neighbor, bit = ((3, 3), (2, 2))[i]
        return any((a & 1) == value and (a ^ b) & (1 << bit) == 0
                   for a, b in product(z[i], z[neighbor]))

    common = any(not ((a ^ b) & 2) for a, b in product(z[2], z[3]))
    return common and (q(0, 0) or q(1, 1)) and (q(1, 0) or q(0, 1))


def layer():
    passed = 0
    for x in product(*menus):
        z = tuple((a,) for a in x)
        assert layer_branch(z) == (x in words)
        passed += layer_branch(z)
    doubled = ((0, 1), (4,), (0,), (0,))
    assert layer_branch(doubled) and forced_conflict(doubled)
    # Check the agreement fallback in both orientations of every positive proof.
    for x in range(16):
        a = 12 | (1 << (x & 1))
        b = 12 | (1 << (1 - (x & 1)))
        assert a | b == 15 and exclusive(a, b) == 1 and shared(a, b) & 1 == 0
    return 4**4, passed, 1


def physical():
    # Four-regular circulant on ten vertices. The first four edges form a path.
    v = 10
    edges = [(i, (i + step) % v) for step in (1, 2) for i in range(v)]
    mask = [sum(1 << e for e, pair in enumerate(edges) if i in pair) for i in range(v)]
    assert all(m.bit_count() == 4 for m in mask)
    path = 15
    addresses = [[sum(1 << e for e, flag in zip(bits(m), flags) if flag)
                  for flags in product((0, 1), repeat=4)] for m in mask]

    def weight(rows):
        return sum(map(len, rows))

    def coherent(rows, x):
        return all((m & x) in row for m, row in zip(mask, rows))

    def odd_cut(rows, a, b):
        # Prescribe endpoint demands and solve tree offsets on the cycle minus edge 9.
        assert a ^ b
        offsets = 0
        bit = 0
        for i in range(9):
            bit ^= (i == 0) ^ (a if i == 0 else b if i == 4 else 0)
            offsets |= bit << i
        for i, row in enumerate(rows):
            for t in row:
                value = ((offsets & mask[i]) ^ (t & path)).bit_count() % 2
                assert value == (i == 0)

    def paired_flags(rows, slopes):
        # Pair the consecutive vertices. Ignore the internal edge in the parity sum.
        flags = {0}
        for i in range(0, v, 2):
            local = {((a ^ b) & slopes).bit_count() % 2
                     for a, b in product(rows[i], rows[i+1]) if not (a ^ b) & (1 << i)}
            flags = {x ^ y for x, y in product(flags, local)}
        return flags

    cases = repaired = negatives = checks = 0
    for left, right in product(((0,), (1,), (0, 1)), repeat=2):
        rows = [{0, m & path} for m in mask[:5]]
        rows[0] = set(left)
        rows[4] = {b << 3 for b in right}
        rows.extend(set(a) for a in addresses[5:])
        rows[5] = set(addresses[5][:8])
        assert weight(rows) == 80 + len(left) + len(right) - 2
        cases += 1
        common = set(left).intersection(right)
        if common:
            assert coherent(rows, path * min(common))
        else:
            odd_cut(rows, left[0], right[0])
            negatives += 1
            assert 0 not in paired_flags(rows, path)
        for slopes in ((1 << 20) - 1, 1 << 7, path | (1 << 7)):
            assert paired_flags(rows, slopes) == {0, 1}
            checks += 1
        for k in range(3):
            for observation in combinations(range(v), k):
                t = min({1, 2, 3}.difference(observation))
                target = left[0] * ((1 << t) - 1) | right[0] * (path ^ ((1 << t) - 1))
                fixed = [row.copy() for row in rows]
                if left[0] != right[0]:
                    fixed[t].remove(0)
                    fixed[t].add(target & mask[t])
                assert weight(fixed) == weight(rows)
                assert all(fixed[i] == rows[i] for i in observation)
                assert coherent(fixed, target)
                repaired += 1
    return cases, negatives, repaired, checks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("fibers: centers with size, ordered pairs, compatible, changed, missing", fibers())
    print("layer: singleton assignments, passes, false pass at surplus one", layer())
    print("path: masks, forced negatives, observation repairs, paired checks", physical())

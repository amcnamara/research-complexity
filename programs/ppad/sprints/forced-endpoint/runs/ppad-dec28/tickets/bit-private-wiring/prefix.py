"""Small direct checks of the prefix-equality promise and transcript argument."""
from itertools import product
from functools import cache


def length(x, y):
    k = 0
    while k < len(x) and x[k] == y[k]:
        k += 1
    return k if all(a != b for a, b in zip(x[k:], y[k:])) else None


def depth(rows, cols):
    # Every nontrivial binary split by either speaker, ignoring free cells.
    matrix = [[length(x, y) for y in cols] for x in rows]

    def members(mask, size):
        return (i for i in range(size) if (mask >> i) & 1)

    def splits(mask):
        sub = (mask - 1) & mask
        while sub and sub > (mask ^ sub):
            yield sub, mask ^ sub
            sub = (sub - 1) & mask

    @cache
    def cost(r, c):
        bits = {matrix[i][j] & 1 for i in members(r, len(rows))
                for j in members(c, len(cols)) if matrix[i][j] is not None}
        if len(bits) <= 1:
            return 0
        candidates = [max(cost(a, c), cost(b, c)) for a, b in splits(r)]
        candidates += [max(cost(r, a), cost(r, b)) for a, b in splits(c)]
        return 1 + min(candidates)

    return cost(2 ** len(rows) - 1, 2 ** len(cols) - 1)


def full_products():
    domain = list(product(range(2), repeat=2))
    subsets = [[x for i, x in enumerate(domain) if mask >> i & 1]
               for mask in range(1, 2**len(domain))]
    count = 0
    for rows, cols in product(subsets, repeat=2):
        if any(length(x, y) is None for x, y in product(rows, cols)):
            continue
        count += 1
        for x in rows:
            j = max(i for y in cols for i in [length(x, y)])
            sample = next(y for y in cols if y[j-1] == x[j-1]) if j else ()
            assert sample[:j] == x[:j]
            for y in cols:
                assert length(x, y) == length(sample[:j], y[:j])
    return count


def fibres():
    # At two live positions with a two-bit alphabet, check the deterministic
    # separation by bit position and orientation, without asymptotic constants.
    boxes = list(product(range(4), repeat=2))
    heavy = 0
    for mask in range(1, 2**len(boxes)):
        C = [z for i, z in enumerate(boxes) if mask >> i & 1]
        groups = {}
        right = {}
        for u, v in C:
            right.setdefault(u, []).append(v)
        for u, vs in right.items():
            if len(vs) >= 2:
                a, b = vs[:2]
                j = (a ^ b).bit_length() - 1
                groups.setdefault((j, (a >> j) & 1), []).append((u, a, b))
        for pairs in groups.values():
            for (u, a, _), (w, _, b) in product(pairs, repeat=2):
                assert a != b
                assert length((u, a), (w, b)) == int(u == w)
        if groups:
            heavy += 1
            assert 4 * max(map(len, groups.values())) >= sum(len(v) >= 2 for v in right.values())
    return len(boxes), 2**len(boxes) - 1, heavy


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("fully promised nonempty rectangles", full_products())
    print("grid, nonempty sets, sets with a separated pair", *fibres())
    for q, p in [(2, 1), (2, 2), (2, 3), (4, 1)]:
        data = list(product(range(q), repeat=p))
        print("alphabet, positions, exact depth", q, p, depth(data, data))

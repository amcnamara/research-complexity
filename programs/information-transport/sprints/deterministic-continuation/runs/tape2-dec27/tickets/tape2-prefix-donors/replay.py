"""Finite checks of the observation rules. No circuit search or tape oracle."""
from collections import Counter
from itertools import combinations, product
from math import prod

K, Q, ELL = 4, 16, 2
indices = range(K)


def multiply(a, b, degree=ELL):
    modulus = {2: 0b111, 4: 0b10011}[degree]
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
        if a >> degree:
            a ^= modulus
    return z


def evaluate(coeff, point):
    val = 0
    for c in reversed(coeff):
        val = multiply(val, point) ^ c
    return val


def root_coeff(group):
    coeff = [1]
    for t in group:
        a = [multiply(t, c) for c in coeff] + [0]
        coeff = [x ^ y for x, y in zip(a, [0] + coeff)]
    assert coeff[-1] == 1
    assert tuple(i for i in indices if not evaluate(coeff, i)) == group
    return coeff


def two(word, i, r):
    coeff = [(word >> (ELL * j)) & 3 for j in range(2 * r)]
    return evaluate(coeff[:r + 1], i), evaluate(coeff[r + 1:], i)


def permute(word, offset, h):
    return sum(((word >> (j ^ offset)) & 1) << j for j in range(h))


def block(word, start, h):
    return (word >> start) & ((1 << h) - 1)


def check_blocks():
    """Compare normalized physical blocks with a permuted compact seed array."""
    hist = Counter()
    h, r = 8, 2
    seed = 0xBE31
    for offset, start in product(range(Q), range(0, Q, h)):
        tag, low = offset & -h, offset % h
        expected = block(seed, start ^ tag, h)
        physical = block(permute(seed, offset, Q), start, h)
        assert permute(physical, low, h) == expected
        for p in range(1 << h):
            restored = permute(p, low, h)
            blind = sum(two(restored, i, r) == two(expected, i, r) for i in indices)
            assert blind == K if p == physical else blind <= r
            hist[blind] += 1
    print("physical block tests by number of blind columns", dict(sorted(hist.items())))


def check_cover():
    """Check every family, with different flag sets for different raw values."""
    words = list(product(range(3), repeat=2))
    hidden = {(0, 1): (0, 1), (0, 2): (1, 2), (1, 1): (2, 3), (1, 2): (0, 3)}

    def projected(w, i):
        return tuple(v if v and i not in hidden[j, v] else None for j, v in enumerate(w))

    counts = Counter()
    for n in range(1, 1 << len(words)):
        family = [w for j, w in enumerate(words) if (n >> j) & 1]
        sizes = [len({projected(w, i) for w in family}) for i in indices]
        for t in (3, 4):
            for subset in combinations(indices, t):
                bound = prod(sizes[i] for i in subset)
                assert len(family) ** (t - 2) <= bound
                counts["checked"] += 1
                counts["one higher power fails"] += len(family) ** (t - 1) > bound
    print("moving flags", dict(counts))


def field_row(seed, z, r, group, scalar):
    """Physical p addresses with x innermost and s next, one edited block."""
    h = 2 * r * ELL
    coeff = root_coeff(group)
    difference = sum(multiply(scalar, c) << (j * ELL) for j, c in enumerate(coeff))
    raw = []
    for s, x in product(range(Q), repeat=2):
        offset = multiply(z, x, 4)
        bit = (seed[x] >> (s ^ offset)) & 1
        if x == 3 and s < h:
            bit ^= (difference >> ((s ^ offset) % h)) & 1
        raw.append(bit)
    assert any(raw[:Q * h])
    return bytes(raw)


def packets(seed, z, r, raw):
    h = 2 * r * ELL
    flagged = [False] * K
    for start, x in product(range(0, Q, h), range(Q)):
        offset = multiply(z, x, 4)
        word = sum(raw[(start + j) * Q + x] << j for j in range(h))
        a = permute(word, offset % h, h)
        b = block(seed[x], start ^ (offset & -h), h)
        for i in indices:
            flagged[i] |= two(a, i, r) != two(b, i, r)
    return tuple(raw if flag else None for flag in flagged)


def check_classes(J):
    r = K // J
    classes = [tuple(range(j * r, (j + 1) * r)) for j in range(J)]
    seed = [((x + 1) * 2141) & 65535 for x in range(Q)]
    cache = {}
    for j, group in enumerate(classes):
        for a in indices:
            z = 2 * j + 1
            raw = field_row(seed, z, r, group, a)
            observed = packets(seed, z, r, raw)
            assert observed == tuple(raw if a and i not in group else None for i in indices)
            cache[j, a] = raw, observed

    def view(values, i):
        sent = tuple(cache[j, a][1][i] for j, a in enumerate(values))
        # Place each class in a different class's indexed range.
        inspected = tuple(cache[j, a][0] for j, a in enumerate(values)
                          if i == classes[(j + 1) % J][0])
        return sent, inspected

    common, images = set(), [set() for _ in indices]
    pairs = 0
    for values in product(indices, repeat=J):
        common.add(tuple(cache[j, a][0] for j, a in enumerate(values)))
        for i in indices:
            donor = tuple(a if i not in classes[j] else 0 for j, a in enumerate(values))
            assert view(values, i) == view(donor, i)
            images[i].add(view(values, i))
            pairs += 1
    sizes = list(map(len, images))
    assert len(common) ** (K - r) == prod(sizes)
    print("classes", J, "raw vectors", len(common), "views", sizes, "matches", pairs)


if __name__ == "__main__":
    check_blocks()
    check_cover()
    check_classes(2)
    check_classes(4)

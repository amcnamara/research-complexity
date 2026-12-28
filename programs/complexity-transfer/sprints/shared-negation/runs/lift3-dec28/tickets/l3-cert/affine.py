"""Finite checks for rank.md. Run with python3 -B affine.py."""

from itertools import product


def hull(mask):
    # A subset of the binary plane of size 3 spans the whole plane.
    return 15 if mask.bit_count() == 3 else mask


def supported(lists):
    # Three groups on a triangle, each edge bit used at both ends.
    return sum(
        1 << a
        for a in range(8)
        if all(
            mask >> ((a >> i & 1) + 2 * (a >> ((i + 1) % 3) & 1)) & 1
            for i, mask in enumerate(lists)
        )
    )


def systems():
    images = {}
    covered = set()
    # All shared tables on triangle edges, odd charge (1, 0, 0).
    for table in product(range(4), repeat=3):
        word = tuple(
            sum(
                1 << (x + 2 * y)
                for x, y in product(range(2), repeat=2)
                if ((table[i] >> x ^ table[(i + 1) % 3] >> y) & 1) == (i == 0)
            )
            for i in range(3)
        )
        covered.update(product(*[subsets(t) for t in word]))
    for word in product(range(16), repeat=3):
        state = tuple(map(hull, word))
        answers = supported(state)
        assert supported(word) & ~answers == 0
        assert (not answers) == (word in covered)
        if answers:
            images[state] = answers
    print("list systems, covered words, live hull systems", 16**3, len(covered), len(images))
    return images


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            break
        sub = (sub - 1) & mask


def rank(state):
    return sum(m.bit_count().bit_length() - 1 for m in state)


def check():
    images = systems()
    pairs = tight = overlap = offers = 0
    for z, top in images.items():
        losses = {}
        for x, small in images.items():
            if any(a & ~b for a, b in zip(x, z)):
                continue
            d = rank(z) - rank(x)
            assert not small & ~top
            assert small.bit_count() * 2**d >= top.bit_count()
            pairs += 1
            tight += small.bit_count() * 2**d == top.bit_count()
            overlap += small.bit_count() * 2**d > top.bit_count()
            losses.setdefault(d, set()).add(small)
        targets = set()
        for h in range(rank(z) + 1):
            targets.update(losses.get(h, set()))
            left = targets.copy()
            chosen = 0
            while left:
                bit = max((1 << j for j in range(8) if top >> j & 1),
                          key=lambda b: sum(bool(b & w) for w in left))
                rest = {w for w in left if not bit & w}
                assert (len(left) - len(rest)) * 2**h >= len(left)
                chosen |= bit
                left = rest
            assert all(w & chosen for w in targets)
            assert chosen.bit_count() <= (1 << h) * len(targets).bit_length()
            offers += 1
    assert tight and overlap
    print("nested pairs, tight, strict, covers", pairs, tight, overlap, offers)


def spacing():
    trials = 0
    for width in range(1, 10):
        for h in range(width - 1, 45):
            b = (h + 1) // width
            for top in range(h + 1, 172):
                # Largest possible next bin, hence smallest possible gap.
                assert top // width - (top - h - 1) // width >= b
            for k in range(10):
                for j in range(k + 1):
                    n = 1 << (k - j)
                    for offset in range(n):
                        count = len(range(offset, n, b))
                        assert (count - 1) * b <= n - 1
                        assert b * count * 2**j <= b * 2**j + 2**k - 2**j
                        trials += 1
    print("prefix spacing cases", trials)


if __name__ == "__main__":
    check()
    spacing()

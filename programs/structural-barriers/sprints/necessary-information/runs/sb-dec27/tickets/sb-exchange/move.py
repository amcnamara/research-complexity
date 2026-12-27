"""Replay the auxiliary tiling and the two decoders, without listing supplier tuples."""
from itertools import combinations, product


def auxiliary():
    # Numeric blocks S0 and S2 in Table A.1, Lagarias and Shor, author's
    # version at https://math.mit.edu/~shor/papers/cube-tilings.pdf#page=40
    def block(words):
        return [tuple(map(int, digits)) for digits in words.split()]

    s0 = block("0000 0012 0213 0230 0332 1020 2100 2112 2220 2301 2322 3132")
    s2 = block("0211 1132 2303 3020")
    # Signed reflection gives the primed block and permutes S2.
    def reflect(w):
        a, b, c, d = w
        return (3-a, (b+2) % 4, 3-c, (1-d) % 4)

    assert set(map(reflect, s2)) == set(s2)
    blocks = {0: s0, 4: list(map(reflect, s0)), 2: s2}
    for i in [0, 4, 2]:
        blocks[i+1] = [tuple((x+1) % 4 for x in w) for w in blocks[i]]
    return [(a, *v, *w, d) for a, b, c, d in s0 + s2
            for v in blocks[b + 4 * int((a,b,c,d) in s2 and b < 2)]
            for w in blocks[c + 4 * int((a,b,c,d) in s2 and c < 2)]]


def check_code():
    code = auxiliary()
    assert len(code) == len(set(code)) == 2**10
    count = same = 0
    minimum = 11
    for a, b in combinations(code, 2):
        diffs = [abs(i-j) for i, j in zip(a, b)]
        count += 1
        assert 2 in diffs
        if all(d % 2 == 0 for d in diffs):
            same += 1
            minimum = min(minimum, diffs.count(2))
    assert minimum == 3
    print("auxiliary pairs, equal signatures, minimum distance:", count, same, minimum)


def check_layers(k):
    # Sixty-four cuts are enough even with four letters up to complementation.
    pairs = list(combinations(range(4), 2))
    masks = [sum(1 << (2*i + ((j >> i) & 1)) for i in range(k)) for j in range(64)]
    universe = (1 << (2*k)) - 1
    assert len(set(masks + [universe ^ a for a in masks])) == 128
    for m in masks:
        assert all((m >> (2*i) & 3) in (1, 2) for i in range(k))
    # The last three report forms on the four exceptional positions, as
    # in the parent two-index switch. The remaining k-3 forms are private
    # positions shared in pairs by the two common sets.
    extra = (3, 4, 5, 6)
    def independent(a, edge):
        return len({tuple((j & f).bit_count() % 2 for f in (a, *(extra[i] for i in edge)))
                    for j in range(8)}) == 8
    used = []
    for edge in pairs + pairs[:2]:
        other = tuple(i for i in range(4) if i not in edge)
        choices = {a for a in (1, 2) if independent(a, edge) and independent(3 ^ a, other)}
        assert choices
        used.append(min(choices))
    assert set(used) == {1, 2}
    # A decoder with one extra bit before the change uses parity on four letters.
    rows = [w for w in product((0, 1), repeat=4) if sum(w) % 2 == 0]
    assert all(len({(w[i], w[j]) for w in rows}) == 4 for i, j in pairs)
    print("width, first-axis choices:", k, used)


if __name__ == "__main__":
    check_code()
    for width in (7, 8, 16):
        check_layers(width)

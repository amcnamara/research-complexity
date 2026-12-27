"""Exhaustive checks on monotone continuation tables and static partitions."""

from itertools import product
from math import comb


def partitions(t):
    if t == 0:
        yield ()
        return
    top = 1 << (t-1)
    for blocks in partitions(t-1):
        yield blocks + (top,)
        for i, b in enumerate(blocks):
            yield blocks[:i] + (b | top,) + blocks[i+1:]


def tables(t):
    edges = [(x, x | 1 << i) for x in range(1 << t)
             for i in range(t) if not x >> i & 1]
    for table in product(range(2), repeat=1 << t):
        if all(table[a] <= table[b] for a, b in edges):
            yield table


def split(c, blocks):
    return any(0 < b & c < b for b in blocks)


def interpolate(t, actual, body, b):
    # Clamp when the first b bits agree. Count the literal binary gates.
    block = (1 << b)-1
    settings = set()

    def walk(i, prefix):
        if i == b and prefix in (0, block):
            return int(prefix == block), 0
        if i == t:
            settings.add(prefix)
            return body[prefix], 0
        l, n = walk(i+1, prefix)
        h, m = walk(i+1, prefix | 1 << i)
        assert l <= h
        bit = (actual >> i) & 1
        return l | (bit & h), n+m+2-int(i == b-1 and prefix == 0) - int(
            i == b-1 and prefix == (1 << i)-1)

    answer, bill = walk(0, 0)
    assert settings == {c for c in range(1 << t) if 0 < c & block < block}
    assert bill == 2*len(settings) == 2*((1 << t)-(1 << (t-b+1)))
    return (actual & ~block) | block*answer


def chains(t):
    cover = [[0]]
    for i in range(t):
        bit = 1 << i
        new = []
        for ch in cover:
            new.append(ch + [ch[-1] | bit])
            if len(ch) > 1:
                new.append([x | bit for x in ch[:-1]])
        cover = new
    assert sorted(x for ch in cover for x in ch) == list(range(1 << t))
    for ch in cover:
        assert ch[0].bit_count()+ch[-1].bit_count() == t
        assert all(x & y == x and (x ^ y).bit_count() == 1 for x, y in zip(ch, ch[1:]))
    assert len(cover) == comb(t, t//2)


def main():
    for t in range(1, 14):
        chains(t)
    for t, expected in [(2, 6), (3, 20), (4, 168)]:
        n = 1 << t
        rules = [(p, [c for c in range(n) if split(c, p)]) for p in partitions(t)]
        assert all(len(cuts) == n-(1 << len(p)) for p, cuts in rules)
        count = 0
        for body in tables(t):
            count += 1
            for a in range(n):
                for b in range(2, t+1):
                    assert body[interpolate(t, a, body, b)] == body[a]
                for p, cuts in rules:
                    helper = any(body[c] and c & a == c for c in cuts)
                    new = sum(g for g in p if helper or g & a == g)
                    assert body[new] == body[a]
        assert count == expected
        print(f"t={t}, {count} monotone tables, {len(rules)} partitions, "
              f"{n*count*len(rules)} simultaneous tests")
    print("Symmetric chain counts and coverage through t=13 passed.")


if __name__ == "__main__":
    main()

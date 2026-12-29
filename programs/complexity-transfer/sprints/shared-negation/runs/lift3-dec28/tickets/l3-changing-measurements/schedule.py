"""Every small interval and every compatible prefix at its promised weights."""


def check(n, x, a, g, stats):
    mod = 2*g+1
    counts = {(i, i+1): (x >> i) & 1 for i in range(n)}
    live = {}
    total = x.bit_count()

    def bottom(l, r):
        if r-l > 1:
            mid = (l+r)//2
            counts[l, r] = bottom(l, mid) + bottom(mid, r)
        return counts[l, r]

    def exterior(l, r, clip):
        size = r-l
        inside = counts[l, r]
        choices = set()
        for w in range(inside+1):
            guard = clip >= size+1-w
            assert guard == (total-inside+w >= a)
            if guard:
                assert w % mod not in choices
                choices.add(w % mod)
        live[l, r] = choices
        if size > 1:
            mid = (l+r)//2
            for u, v, sibling in ((l, mid, counts[mid, r]), (mid, r, counts[l, mid])):
                bits = sum(clip+sibling >= size+1-w for w in range(v-u+1))
                exterior(u, v, bits)

    def paths(l, r, states):
        if r-l == 1:
            p = (x & ((1 << r)-1)).bit_count()
            actual = {(w+before) % mod for w, before in states}
            expected = {w % mod for w in range(p+1) if w+total-p >= a}
            assert actual == expected
            stats[1] += len(expected)
            return
        mid = (l+r)//2
        left, right = set(), set()
        for parent, before in states:
            for u in live[l, mid]:
                for v in live[mid, r]:
                    if (u+v) % mod == parent:
                        left.add((u, before))
                        right.add((v, (before+u) % mod))
                        stats[2] += (u+v >= mod)
        paths(l, mid, left)
        paths(mid, r, right)

    bottom(0, n)
    exterior(0, n, max(0, n+1-a))
    paths(0, n, {(t, 0) for t in live[0, n]})
    stats[0] += 1


if __name__ == '__main__':
    counts = [0, 0, 0]
    for length in range(1, 11):
        for word in range(1 << length):
            t = word.bit_count()
            for start in range(t+1):
                for width in range(t+1-start, length+2-start):
                    check(length, word, start, width, counts)
    print("inputs, prefix residues, wrapped splits", *counts)
    assert min(counts) > 0

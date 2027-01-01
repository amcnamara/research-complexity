"""Fixed two-label display. A boundary basis, an empty cell and tied losses."""
from itertools import combinations, product


def main():
    pairs = list(combinations(range(6), 2))
    d = len(pairs)
    pure = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    samples = pure + [tuple(a+b for a, b in zip(u, v))
                      for u, v in combinations(pure, 2)]
    samples += [(1,)*d, (1, 2, 1, 1)+(0,)*(d-4), (10**35, 1, 1, 0)+(0,)*(d-4)]
    # All tests use integer numerators, with row denominator sum(w).
    G = []
    for s, t, *bits in product(range(2), repeat=8):
        row = []
        for a, b in pairs:
            j = bits[a]+bits[b]
            row.append(t*(1-s)+(s-t)*j+j*(j-1)//2)
        G.append(row)
    assert min(map(min, G)) == 0
    # h = 0, 1, 2 have readings 0, -w[0], -sum(w).
    # q = 0, 1 have readings 0 and w[2]-w[3].
    gamma = 64
    entries = contacts = lost = incompatible = 0
    for w in samples:
        hdef = (0, w[0], sum(w))
        qdef = (max(0, w[2]-w[3]), max(0, w[3]-w[2]))
        for h, q in product(range(3), range(2)):
            u, t = qdef[q], hdef[h]
            c = list(w)
            if h == 1:
                c[1] -= w[0]
            shifted = [z+u+t for z in c]
            assert min(shifted) >= 0
            # Each coordinate w[i]+u is the old column of its pair word.
            # The changed coordinate uses one comparison to h = 0.
            for i in range(d):
                adj = hdef[0] if h == 1 and i == 1 else t
                assert shifted[i] == w[i]+u+adj
            if h == 1 and c[1] < 0 and u == 0 and w[2] != w[3]:
                incompatible |= 1 << q
            for word in G:
                f = word.copy()
                if h == 1:
                    f[0] += word[1]
                correction = gamma-sum(f)
                assert correction >= 0
                paid = sum(a*b for a, b in zip(shifted, f)) + correction*(t+u)
                expected = sum(a*b for a, b in zip(w, word)) + gamma*(t+u)
                assert paid == expected
                entries += 1
                contacts += int(t+u == 0)
                lost += int(t+u > 0)
    assert incompatible == 3 and entries == contacts + lost
    print(len(samples), "prices,", entries, "entries,", contacts, "contacts,", lost, "losses")


if __name__ == "__main__":
    main()
